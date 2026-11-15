#!/usr/bin/env python3
"""Optimize a common increment-even row in a finite kinetic surrogate.

This is a numerical diagnostic, NOT a target proof or PDE counterexample.
Both position and velocity are periodic finite grids. Transport is an exact
grid permutation; stable jumps are periodized quadrature and use positive
Euler substeps. One common row, depending on time block, x, v, and dyadic
absolute jump size, evolves both colors. The row is never selected using
the hidden color. We maximize terminal spatial Brier discrimination of two
adjacent initial positions with the same product velocity law.

The controls are a finite-dimensional, nonconvex optimization. Reported
values are achieved values, not upper bounds or certified optima. Velocity
periodization, jump quadrature, finite time splitting and discretized
controls are all material limitations. No target-level inference is valid
without a separate continuum/classical realization.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.special import gamma, zeta


class Probe:
    def __init__(self, level=1, contrast=4., sigma=1., horizon=.5,
                 blocks=8, radius=16., min_substeps=4):
        self.level = level
        self.nx = 16 * 4**level
        self.nv = int(2 * radius * 2**level)
        assert self.nv % 2 == 0
        self.hv = 2.**(-level)
        self.dx = 1. / self.nx
        self.dt = self.dx / self.hv
        self.nt = int(round(horizon / self.dt))
        self.horizon = self.nt * self.dt
        self.blocks = min(blocks, self.nt)
        self.edges = np.linspace(0, self.nt, self.blocks + 1, dtype=int)
        self.contrast = float(contrast)
        self.sigma = float(sigma)
        self.radius = float(radius)
        vindex = np.arange(self.nv) - self.nv // 2
        self.v = self.hv * vindex
        xpos = np.arange(self.nx)[:, None]
        self.transport_index = (xpos - vindex[None, :]) % self.nx
        self.adjoint_index = (xpos + vindex[None, :]) % self.nx

        # The usual one-dimensional fractional-Laplacian normalization.
        c_sigma = sigma * 2.**(sigma-1) * gamma((1+sigma)/2) / (
            np.sqrt(np.pi) * gamma(1-sigma/2))
        j = np.arange(1, self.nv)
        weights = c_sigma * self.hv**(-sigma) * self.nv**(-1-sigma) * (
            zeta(1+sigma, j/self.nv) + zeta(1+sigma, 1-j/self.nv))
        wrapped = np.minimum(j, self.nv-j)
        band = np.floor(np.log2(wrapped)).astype(int)
        self.nb = int(band.max()) + 1
        kernels = np.zeros((self.nb, self.nv))
        kernels[band, j] = weights
        self.rates = kernels.sum(axis=1)
        self.symbol = np.fft.rfft(kernels, axis=-1).real - self.rates[:, None]
        self.min_substeps = int(min_substeps)
        self.nsub = max(self.min_substeps, int(np.ceil(self.dt * contrast * self.rates.sum() / .75)))
        self.ds = self.dt / self.nsub
        eta = (1+self.v*self.v)**(-(1+sigma))
        eta /= eta.sum()
        self.initial = np.zeros((2, self.nx, self.nv))
        self.initial[0, self.nx//2, :] = eta
        self.initial[1, self.nx//2+1, :] = eta
        self.forward_calls = 0

    def control(self, seed=0, start="lower"):
        shape = (self.blocks, self.nb, self.nx, self.nv)
        if start == "lower":
            return np.ones(shape)
        if start == "middle":
            return np.full(shape, (1+self.contrast)/2)
        rng = np.random.default_rng(seed)
        return 1+(self.contrast-1)*rng.uniform(.1, .9, shape)

    def collision(self, rho, q):
        # q is the actual sender coefficient; the adjoint convolves q*rho.
        fq = np.fft.rfft(q[:, None, :, :] * rho[None, :, :, :], axis=-1)
        gain = np.fft.irfft(
            fq * self.symbol[:, None, None, :], n=self.nv, axis=-1
        ).sum(axis=0)
        return rho + self.ds * gain

    def transport(self, rho):
        return np.take_along_axis(rho, self.transport_index[None, :, :], axis=1)

    def transport_adjoint(self, p):
        return np.take_along_axis(p, self.adjoint_index[None, :, :], axis=1)

    def step(self, rho, q):
        for _ in range(self.nsub):
            rho = self.collision(rho, q)
        return self.transport(rho)

    @staticmethod
    def objective(rho, need_gradient=False):
        m = rho.sum(axis=-1)
        total = m[0]+m[1]
        diff = m[0]-m[1]
        ratio = np.divide(diff, total, out=np.zeros_like(diff), where=total>0)
        disc = float(np.dot(diff, ratio))
        tv = .5*float(np.abs(diff).sum())
        brier = .25*(float(total.sum())-disc)
        metrics = dict(discrimination=disc, spatial_tv=tv, brier_risk=brier,
                       mass0=float(m[0].sum()), mass1=float(m[1].sum()),
                       minimum_density=float(rho.min()))
        if not need_gradient:
            return metrics
        terminal = np.stack([2*ratio-ratio*ratio, -2*ratio-ratio*ratio])
        return metrics, np.broadcast_to(terminal[:, :, None], rho.shape).copy()

    def forward(self, q, checkpoints=False):
        self.forward_calls += 1
        rho = self.initial.copy()
        saved = []
        for b in range(self.blocks):
            if checkpoints:
                saved.append(rho.copy())
            for _ in range(self.edges[b], self.edges[b+1]):
                rho = self.step(rho, q[b])
        return rho, saved

    def value_gradient(self, q):
        rho, checkpoints = self.forward(q, checkpoints=True)
        metrics, p = self.objective(rho, need_gradient=True)
        grad = np.zeros_like(q)
        for b in reversed(range(self.blocks)):
            # Recompute one block, retaining only its substeps, to limit memory.
            state = checkpoints[b]
            block_states = []
            for _ in range(self.edges[b], self.edges[b+1]):
                sub = []
                for _ in range(self.nsub):
                    sub.append(state)
                    state = self.collision(state, q[b])
                block_states.append(sub)
                state = self.transport(state)
            for sub in reversed(block_states):
                p = self.transport_adjoint(p)
                for state in reversed(sub):
                    fp = np.fft.rfft(p, axis=-1)
                    lp = np.fft.irfft(
                        self.symbol[:, None, None, :] * fp[None, :, :, :],
                        n=self.nv, axis=-1)
                    grad[b] += self.ds * (state[None, :, :, :] * lp).sum(axis=1)
                    p = p + self.ds * (q[b, :, None, :, :] * lp).sum(axis=0)
        return metrics, grad

    def metadata(self):
        return dict(level=self.level,nx=self.nx,nv=self.nv,hv=self.hv,
                    dx=self.dx,dt=self.dt,nt=self.nt,nsub=self.nsub,min_substeps=self.min_substeps,
                    horizon=self.horizon,blocks=self.blocks,bands=self.nb,
                    sigma=self.sigma,lambda_=1.,Lambda=self.contrast,
                    velocity_radius=self.radius,
                    initial_position_separation=self.dx,
                    maximal_euler_outgoing_mass=float(self.ds*self.contrast*self.rates.sum()),
                    scope="periodic finite kinetic diagnostic; no continuum certificate")


def verify_gradient():
    p = Probe(level=0, contrast=3., blocks=3, horizon=.5, radius=4.)
    q = p.control(seed=1729, start="random")
    val,g = p.value_gradient(q)
    rng = np.random.default_rng(20261115)
    direction = rng.normal(size=q.shape)
    direction /= np.max(np.abs(direction))
    predicted = float((g*direction).sum())
    errors=[]
    for eps in [1.e-3, 3.e-4, 1.e-4]:
        a=p.objective(p.forward(q+eps*direction)[0])["discrimination"]
        b=p.objective(p.forward(q-eps*direction)[0])["discrimination"]
        finite=(a-b)/(2*eps)
        errors.append(dict(epsilon=eps,finite_difference=finite,
                           adjoint=predicted,absolute_error=abs(finite-predicted)))
    assert errors[-1]["absolute_error"]<1.e-7, errors
    assert abs(val["mass0"]-1)<1.e-12 and abs(val["mass1"]-1)<1.e-12
    assert val["minimum_density"]>-1.e-14
    return dict(test="central directional difference of the full controlled flow",
                metadata=p.metadata(),metrics=val,checks=errors)


def optimize(args):
    model=Probe(args.level,args.contrast,args.sigma,args.horizon,args.blocks,args.radius,args.min_substeps)
    q=model.control(args.seed,args.start)
    began=time.monotonic()
    history=[]
    for iteration in range(args.iterations+1):
        metrics,grad=model.value_gradient(q)
        bang=np.where(grad>0,model.contrast,1.)
        direction=bang-q
        gap=float((grad*direction).sum())
        item=dict(iteration=iteration,elapsed_seconds=time.monotonic()-began,
                  frank_wolfe_directional_gain=gap,**metrics)
        history.append(item)
        print(json.dumps(item),flush=True)
        if iteration==args.iterations or gap<=args.tolerance:
            break
        step=min(.5,2./(iteration+2.))
        accepted=False
        for attempt in range(12):
            candidate=q+step*direction
            new_metrics=model.objective(model.forward(candidate)[0])
            if new_metrics["discrimination"] >= metrics["discrimination"]+1.e-4*step*gap-1.e-14:
                q=candidate;accepted=True;break
            step*=.5
        item["accepted_step"]=step if accepted else 0.
        item["line_search_attempts"]=attempt+1
        if not accepted:
            item["stop_reason"]="line search did not find an improving finite step"
            break
    rho,_=model.forward(q)
    result=dict(metadata=model.metadata(),seed=args.seed,start=args.start,
                optimization="projected bang-bang Frank-Wolfe direction with ascent backtracking; local only",
                history=history,final=model.objective(rho),forward_calls=model.forward_calls,
                elapsed_seconds=time.monotonic()-began,
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                numpy_version=np.__version__,precision="float64",
                control_sha256=hashlib.sha256(q.tobytes()).hexdigest(),
                control_statistics=dict(minimum=float(q.min()),maximum=float(q.max()),
                    mean=float(q.mean()),std=float(q.std()),
                    separate_velocity_rms=float(np.sqrt(np.mean((q-q.mean(axis=-1,keepdims=True))**2)))),
                final_spatial_marginals=rho.sum(axis=-1).tolist(),
                control_slice_first_block_first_band=q[0,0].tolist())
    out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    if args.save_control:
        np.savez_compressed(out.with_suffix(".npz"),q=q,final=rho)
    print(json.dumps(dict(saved=str(out),final=result["final"],
                         elapsed_seconds=result["elapsed_seconds"])),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify-gradient",action="store_true")
    parser.add_argument("--level",type=int,default=1)
    parser.add_argument("--contrast",type=float,default=4.)
    parser.add_argument("--sigma",type=float,default=1.)
    parser.add_argument("--horizon",type=float,default=.5)
    parser.add_argument("--blocks",type=int,default=8)
    parser.add_argument("--radius",type=float,default=16.)
    parser.add_argument("--min-substeps",type=int,default=4)
    parser.add_argument("--iterations",type=int,default=30)
    parser.add_argument("--seed",type=int,default=0)
    parser.add_argument("--start",choices=["lower","middle","random"],default="lower")
    parser.add_argument("--tolerance",type=float,default=1.e-11)
    parser.add_argument("--save-control",action="store_true")
    parser.add_argument("--output",default="results/common_row_discrimination.json")
    args=parser.parse_args()
    if args.verify_gradient:
        result=verify_gradient(); Path(args.output).write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps(result),flush=True)
    else:
        optimize(args)
