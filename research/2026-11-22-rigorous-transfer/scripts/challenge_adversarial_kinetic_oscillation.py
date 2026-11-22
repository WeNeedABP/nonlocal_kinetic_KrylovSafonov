#!/usr/bin/env python3
"""Adversarial common-row kinetic oscillation screening, sigma=1.

Numerical diagnostic only: no certified optimum, continuum estimate, or
classical counterexample is asserted.  The objective is the discrete
L-infinity operator norm of one prescribed final point difference,
maximized over 0<=u0<=1 exactly for every trial row, and then over one
shared source-even row by nonconvex ascent.

Antecedent: research/2026-11-15-continuation/code/
common_row_resolved_kinetic_probe.py (869a022794e8329b1eb04f55a09c0b41d340af5e).
The present objective, cell-integrated mark weights, small-cell correction,
exact upwind transport semigroup and Fourier checks are different.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad

EXECUTED_CODE_SHA256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def stable_cell_kernels(nv, radius, cuts, small_correction=True):
    """Full real Cauchy mark measure, cell integrated after periodization.

    A coefficient is constant on each PHYSICAL |w|-band, including the
    final band to infinity.  Nonzero offset cells receive their exact
    |w|^-2 masses. The zero offset cell is mass lumped to zero; its
    singular central part is replaced by its second moment times the
    centered second difference. Other remote zero-offset cells have
    the usual O(hv^2) quadrature omission.
    """
    assert nv % 2 == 0
    period = 2.0 * radius
    hv = period / nv
    cuts = np.asarray(cuts, dtype=float)
    assert cuts[0] == 0 and np.all(np.diff(cuts) > 0)
    assert cuts[-1] <= radius
    nb = len(cuts)
    kernels = np.zeros((nb, nv), dtype=float)
    jj = np.arange(1, nv)
    left = (jj - .5) * hv
    right = (jj + .5) * hv
    # Integral of (pi/P)^2 csc^2(pi*w/P).
    all_weights = (np.pi / period) * (
        1 / np.tan(np.pi * left / period)
        - 1 / np.tan(np.pi * right / period)
    )

    def positive_integral(lo, hi):
        return 0.0 if hi <= lo else 1.0 / lo - 1.0 / hi

    for band, (lo, hi) in enumerate(zip(cuts[:-1], cuts[1:])):
        for j in range(1, nv):
            value = 0.0
            # All finite bands lie inside [-radius,radius].
            for alias in (-1, 0, 1):
                a = (j - .5) * hv + alias * period
                b = (j + .5) * hv + alias * period
                value += positive_integral(max(a, lo), min(b, hi)) if min(b, hi) > max(a, lo) else 0.
                # Negative mark interval [-hi,-lo].
                aa, bb = max(a, -hi), min(b, -lo)
                if bb > aa:
                    value += positive_integral(-bb, -aa)
            kernels[band, j] = value
    kernels[-1, 1:] = all_weights - kernels[:-1, 1:].sum(axis=0)
    assert kernels.min() > -1.e-10, kernels.min()
    kernels[kernels < 0] = 0.
    correction = np.zeros(nb)
    if small_correction:
        uppers = list(cuts[1:]) + [np.inf]
        for band, (lo, hi) in enumerate(zip(cuts, uppers)):
            a, b = max(0., lo), min(hv/2, hi)
            if b > a:
                # int_a^b w^2*w^-2 dw / hv^2, for the paired difference.
                correction[band] = (b-a)/hv**2
                kernels[band, 1] += correction[band]
                kernels[band, -1] += correction[band]
    assert np.max(np.abs(kernels[:, 1:] - kernels[:, :0:-1])) < 1.e-8
    rates = kernels.sum(axis=1)
    fs = np.fft.rfft(kernels, axis=-1)
    assert np.max(np.abs(fs.imag)) < 1.e-8
    symbol = fs.real-rates[:, None]
    return kernels, rates, symbol, correction


class Probe:
    def __init__(self, nx=32, nv=64, control_x=None, control_v=None,
                 contrast=4., horizon=1., steps=64, blocks=8,
                 radius=2., xperiod=2., separation=None, cfl=.7,
                 cuts=(0., .25, .5, 1., 2.), small_correction=True,
                 mark_mode="fixed", paired_engine="numpy"):
        self.nx, self.nv = int(nx), int(nv)
        self.ncx = self.nx if control_x is None else int(control_x)
        self.ncv = self.nv if control_v is None else int(control_v)
        assert self.nx % self.ncx == 0 and self.nv % self.ncv == 0
        self.rx, self.rv = self.nx//self.ncx, self.nv//self.ncv
        assert self.nx % 2 == 0 and self.nv % 2 == 0
        self.radius, self.xperiod = float(radius), float(xperiod)
        self.dx, self.hv = xperiod/self.nx, 2*radius/self.nv
        self.x = (np.arange(self.nx)-self.nx//2)*self.dx
        self.v = (np.arange(self.nv)-self.nv//2)*self.hv
        self.contrast, self.horizon = float(contrast), float(horizon)
        self.nt, self.blocks = int(steps), int(blocks)
        assert self.nt % self.blocks == 0
        self.dt = self.horizon/self.nt
        self.edges = np.linspace(0, self.nt, self.blocks+1, dtype=int)
        self.cuts = tuple(float(x) for x in cuts)
        self.kernels, self.rates, self.symbol, self.correction = stable_cell_kernels(
            self.nv, radius, cuts, small_correction)
        self.mark_mode = mark_mode
        self.paired_engine = paired_engine
        self.accelerator = None
        if mark_mode == "paired":
            # Independent controls on every paired nonzero receiving cell.
            # Assign the same coefficient to all its physical mark aliases;
            # this defines an even, stable-comparable full-line row. Tie the
            # singular central cell to the nearest-neighbour control.
            full_kernel = self.kernels.sum(axis=0)
            self.offsets = np.arange(1, self.nv//2+1)
            self.kernels = np.zeros((len(self.offsets), self.nv))
            for band, offset in enumerate(self.offsets):
                self.kernels[band, offset] = full_kernel[offset]
                self.kernels[band, -offset] = full_kernel[-offset]
            self.rates = self.kernels.sum(axis=1)
            self.symbol = np.fft.rfft(self.kernels, axis=-1).real-self.rates[:, None]
            self.correction = np.r_[self.correction.sum(), np.zeros(len(self.offsets)-1)]
            self.pair_weight = full_kernel[self.offsets].copy()
            # The antipodal cell is a single receiving cell, not two.
            self.pair_weight[-1] *= .5
            ids = np.arange(self.nv)[None, :]
            self.plus_indices = (ids+self.offsets[:, None]) % self.nv
            self.minus_indices = (ids-self.offsets[:, None]) % self.nv
            if paired_engine == "native":
                from challenge_paired_accel import Accelerator
                self.accelerator = Accelerator()
            else:
                assert paired_engine == "numpy"
        else:
            assert mark_mode == "fixed"
        self.nb = len(self.rates)
        self.nsub = max(1, math.ceil(self.dt*contrast*self.rates.sum()/cfl))
        self.ds = self.dt/self.nsub
        self.small_correction = small_correction
        # Smooth periodic exterior, exactly b(v)=v on |v|<=1.25.
        inner = min(1.25, radius*.625)
        z = np.clip((np.abs(self.v)-inner)/(radius-inner), 0., 1.)
        a = np.zeros_like(z)
        b = np.zeros_like(z)
        np.exp(-1/np.maximum(z, 1.e-300), out=a, where=z>0)
        np.exp(-1/np.maximum(1-z, 1.e-300), out=b, where=z<1)
        cutoff = np.divide(b, a+b, out=np.zeros_like(z), where=a+b>0)
        self.speed = self.v*cutoff
        xi = 2*np.pi*np.fft.rfftfreq(self.nx, d=self.dx)
        # Exact Markov semigroup for positive upwind transport.
        self.transport_generator = (
            np.abs(self.speed)[None, :]/self.dx
            * (np.exp(-1j*xi[:, None]*self.dx*np.sign(self.speed)[None, :])-1)
        )
        self.transport_symbol = np.exp(.5*self.dt*self.transport_generator)
        self.sep_cells = 1 if separation is None else int(round(separation/self.dx))
        assert 1 <= self.sep_cells < self.nx//2
        self.separation = self.sep_cells*self.dx
        self.terminal = np.zeros((self.nx, self.nv))
        self.terminal[self.nx//2+self.sep_cells, self.nv//2] = 1.
        self.terminal[self.nx//2, self.nv//2] = -1.
        self.calls = 0

    def control(self, start="lower", seed=0):
        shape = (self.blocks, self.nb, self.ncx, self.ncv)
        if start == "lower":
            return np.ones(shape)
        if start == "middle":
            return np.full(shape, (1+self.contrast)/2)
        rng = np.random.default_rng(seed)
        return 1+(self.contrast-1)*rng.uniform(.1, .9, size=shape)

    def expand(self, q):
        if q.shape[-2:] == (self.nx, self.nv):
            return np.ascontiguousarray(q)
        tx = (np.arange(self.rx)/self.rx)[None, None, None, :, None]
        xpart = (1-tx)*q[:, :, :, None, :]+tx*np.roll(q, -1, axis=-2)[:, :, :, None, :]
        xpart = xpart.reshape(self.blocks, self.nb, self.nx, self.ncv)
        tv = (np.arange(self.rv)/self.rv)[None, None, None, None, :]
        ans = (1-tv)*xpart[:, :, :, :, None]+tv*np.roll(xpart, -1, axis=-1)[:, :, :, :, None]
        return ans.reshape(self.blocks, self.nb, self.nx, self.nv)

    def restrict_gradient(self, g):
        z = g.reshape(self.blocks, self.nb, self.ncx, self.rx, self.ncv, self.rv)
        tv = (np.arange(self.rv)/self.rv)[None, None, None, None, None, :]
        z = (z*(1-tv)).sum(axis=-1)+np.roll((z*tv).sum(axis=-1), 1, axis=-1)
        tx = (np.arange(self.rx)/self.rx)[None, None, None, :, None]
        return (z*(1-tx)).sum(axis=3)+np.roll((z*tx).sum(axis=3), 1, axis=2)

    def transport(self, f, adjoint=False):
        sym = self.transport_symbol.conj() if adjoint else self.transport_symbol
        return np.fft.irfft(np.fft.rfft(f, axis=0)*sym, n=self.nx, axis=0)

    def band_operator(self, f):
        if self.mark_mode == "paired":
            plus = f[:, self.plus_indices].transpose(1, 0, 2)
            minus = f[:, self.minus_indices].transpose(1, 0, 2)
            return self.pair_weight[:, None, None]*(plus+minus-2*f[None, :, :])
        return np.fft.irfft(
            self.symbol[:, None, :]*np.fft.rfft(f, axis=-1)[None, :, :],
            n=self.nv, axis=-1)

    def collision(self, f, q):
        if self.accelerator is not None:
            return self.accelerator.forward(f,q,self.pair_weight,self.ds)
        return f+self.ds*(q*self.band_operator(f)).sum(axis=0)

    def collision_adjoint(self, rho, q):
        if self.accelerator is not None:
            return self.accelerator.adjoint(rho,q,self.pair_weight,self.ds)
        if self.mark_mode == "paired":
            a = q*rho[None, :, :]
            plus = np.take_along_axis(a, self.plus_indices[:, None, :], axis=-1)
            minus = np.take_along_axis(a, self.minus_indices[:, None, :], axis=-1)
            return rho+self.ds*(self.pair_weight[:, None, None]*(plus+minus-2*a)).sum(axis=0)
        return rho+self.ds*np.fft.irfft(
            np.fft.rfft(q*rho[None, :, :], axis=-1)*self.symbol[:, None, :],
            n=self.nv, axis=-1).sum(axis=0)

    def step(self, f, q, adjoint=False):
        f = self.transport(f, adjoint)
        for _ in range(self.nsub):
            f = self.collision_adjoint(f, q) if adjoint else self.collision(f, q)
        return self.transport(f, adjoint)

    def pullback(self, q):
        self.calls += 1
        qq = self.expand(q)
        rho = self.terminal.copy()
        for b in reversed(range(self.blocks)):
            for _ in range(self.edges[b], self.edges[b+1]):
                rho = self.step(rho, qq[b], adjoint=True)
        return rho

    def objective(self, q, return_covector=False):
        rho = self.pullback(q)
        value = float(np.maximum(rho, 0).sum())
        return (value, rho) if return_covector else value

    def forward(self, q, f0, checkpoints=False):
        self.calls += 1
        qq = self.expand(q)
        f = f0.copy()
        saved = []
        for b in range(self.blocks):
            if checkpoints:
                saved.append(f.copy())
            for _ in range(self.edges[b], self.edges[b+1]):
                f = self.step(f, qq[b])
        return f, saved

    def value_gradient(self, q):
        value, rho0 = self.objective(q, return_covector=True)
        f0 = (rho0>0).astype(float)
        fT, checkpoints = self.forward(q, f0, checkpoints=True)
        agreement = abs(value-float((self.terminal*fT).sum()))
        assert agreement < 2.e-11, agreement
        qq = self.expand(q)
        grad = np.zeros_like(qq)
        rho = self.terminal.copy()
        for b in reversed(range(self.blocks)):
            f = checkpoints[b]
            saved = []
            for _ in range(self.edges[b], self.edges[b+1]):
                f = self.transport(f)
                sub = []
                for _ in range(self.nsub):
                    sub.append(f)
                    f = self.collision(f, qq[b])
                saved.append(sub)
                f = self.transport(f)
            for sub in reversed(saved):
                rho = self.transport(rho, adjoint=True)
                for f in reversed(sub):
                    if self.accelerator is None:
                        grad[b] += self.ds*rho[None, :, :]*self.band_operator(f)
                    else:
                        self.accelerator.gradient(grad[b],f,rho,self.pair_weight,self.ds)
                    rho = self.collision_adjoint(rho, qq[b])
                rho = self.transport(rho, adjoint=True)
        return value, self.restrict_gradient(grad), dict(
            minimum_fT=float(fT.min()), maximum_fT=float(fT.max()),
            initial_covector_mass=float(rho0.sum()),
            dual_agreement_error=agreement,
            initial_positive_mass=float(np.maximum(rho0, 0).sum()),
            initial_negative_mass=float(np.maximum(-rho0, 0).sum())), f0, fT, rho0

    def metadata(self):
        return dict(nx=self.nx, nv=self.nv, control_x=self.ncx, control_v=self.ncv,
                    xperiod=self.xperiod, velocity_radius=self.radius,
                    dx=self.dx, hv=self.hv, separation=self.separation,
                    separation_cells=self.sep_cells, horizon=self.horizon,
                    steps=self.nt, blocks=self.blocks, dt=self.dt,
                    collision_substeps=self.nsub, collision_dt=self.ds,
                    largest_outgoing_euler_mass=float(self.ds*self.contrast*self.rates.sum()),
                    sigma=1., kernel_lambda=1., kernel_Lambda=self.contrast,
                    mark_mode=self.mark_mode,
                    paired_engine=self.paired_engine,
                    native_source_sha256=(self.accelerator.source_sha256 if self.accelerator else None),
                    native_wrapper_sha256=(self.accelerator.wrapper_sha256 if self.accelerator else None),
                    number_mark_controls=self.nb,
                    mark_bands=(list(self.cuts)+["infinity"] if self.mark_mode == "fixed" else
                                "one per paired receiving cell; coefficient repeated on all physical aliases"),
                    small_cell_correction=self.small_correction,
                    small_cell_correction_rates=self.correction.tolist(),
                    band_rates=self.rates.tolist(),
                    minimum_mark_over_kinetic_separation=self.hv/math.sqrt(self.separation),
                    upwind_transport_max_diffusion_coefficient=float(np.abs(self.speed).max()*self.dx/2),
                    upwind_transport_sd_bound=float(math.sqrt(self.horizon*np.abs(self.speed).max()*self.dx)),
                    transport="exact positive upwind semigroup; Strang half steps",
                    collision="source-row explicit Euler; exact cell-integrated Cauchy marks and central second-moment correction",
                    scope="periodic finite grid; optimized achieved value only; no continuum or classical certificate")


def verify(output):
    out = {}
    model = Probe(nx=12, nv=16, control_x=6, control_v=8, contrast=3.,
                  steps=12, blocks=3, horizon=.3, separation=1/6)
    q = model.control("random", seed=1729)
    val, grad, metrics, f0, fT, rho0 = model.value_gradient(q)
    rng = np.random.default_rng(2911)
    d = rng.normal(size=q.shape); d /= np.max(np.abs(d))
    pred = float((grad*d).sum())
    differences = []
    for eps in (1.e-3, 3.e-4, 1.e-4, 3.e-5):
        # Fix u0 for the differentiability check; Danskin's direction is
        # separately checked on the exact free-u0 objective below.
        plus = float((model.terminal*model.forward(q+eps*d, f0)[0]).sum())
        minus = float((model.terminal*model.forward(q-eps*d, f0)[0]).sum())
        finite = (plus-minus)/(2*eps)
        free = (model.objective(q+eps*d)-model.objective(q-eps*d))/(2*eps)
        differences.append(dict(epsilon=eps, adjoint=pred, fixed_initial_finite_difference=finite,
                                free_initial_finite_difference=free,
                                absolute_error=abs(finite-pred)))
    assert differences[-1]["absolute_error"] < 1.e-7, differences
    ones = np.ones((model.nx, model.nv))
    assert np.max(np.abs(model.forward(q, ones)[0]-1)) < 1.e-11
    positive = np.zeros_like(ones); positive[3, 5] = 1
    qq=model.expand(q)
    for b in reversed(range(model.blocks)):
        for _ in range(model.edges[b],model.edges[b+1]):
            positive=model.step(positive,qq[b],adjoint=True)
    assert abs(positive.sum()-1)<1.e-11
    assert positive.min()>-1.e-13
    assert fT.min()>-1.e-13 and fT.max()<1+1.e-13
    out["gradient_and_markov"] = dict(metadata=model.metadata(), objective=val,
                                     metrics=metrics, directional_checks=differences,
                                     positive_adjoint_mass=float(positive.sum()),
                                     positive_adjoint_minimum=float(positive.min()))

    # Cell quadrature against the exact full periodic Cauchy symbol.
    symbols=[]
    for nv in (32,64,128,256,512):
        kernels,rates,symbol,corr=stable_cell_kernels(nv,2.,(0.,.25,.5,1.,2.))
        for mode in (1,2,4):
            exact=-np.pi*(2*np.pi*mode/4.)
            observed=float(symbol.sum(axis=0)[mode])
            symbols.append(dict(nv=nv,mode=mode,observed=observed,exact=exact,
                                relative_error=abs(observed-exact)/abs(exact)))
    out["continuum_velocity_fourier"] = symbols

    # Exact semidiscrete full kinetic matrix in each spatial Fourier mode.
    # This isolates time splitting from velocity/space discretization.
    benchmark=[]
    for nt in (8,16,32,64):
        p=Probe(nx=16,nv=24,contrast=1.,steps=nt,blocks=1,horizon=.4,cfl=.3*8/nt)
        kernel=p.kernels.sum(axis=0)
        ids=np.arange(p.nv)
        L=kernel[(ids[None,:]-ids[:,None])%p.nv]
        L=L-np.diag(np.full(p.nv,p.rates.sum()))
        for xm,vm in ((1,0),(2,1),(3,2)):
            f0c=np.exp(1j*2*np.pi*vm*(p.v+2)/4)
            # Transport upwind generator is complex; collision is real.
            A=L+np.diag(p.transport_generator[xm])
            exact=expm(p.horizon*A)@f0c
            actual=f0c.copy()
            half=p.transport_symbol[xm]
            for _ in range(p.nt):
                actual*=half
                for _ in range(p.nsub):
                    actual+=p.ds*(L@actual)
                actual*=half
            benchmark.append(dict(nt=nt,spatial_mode=xm,velocity_mode=vm,
                                  absolute_max_error=float(np.max(np.abs(actual-exact))),
                                  exact_maximum=float(np.max(np.abs(exact))),
                                  collision_dt=p.ds))
    out["semidiscrete_kinetic_fourier"] = benchmark
    # Fixed physical-band controls embed exactly in the resolved paired
    # class after averaging their positive cell weights. Check both the
    # source generator and its true receiver adjoint, including Nyquist.
    pf = Probe(nx=12,nv=16,contrast=3.,steps=12,blocks=3,horizon=.3)
    pp = Probe(nx=12,nv=16,contrast=3.,steps=12,blocks=3,horizon=.3,mark_mode="paired")
    qf = pf.control("random",seed=23)
    weights = pf.kernels[:, pp.offsets]/pf.kernels[:, pp.offsets].sum(axis=0)
    qp = np.einsum("tbxy,bj->tjxy",qf,weights)
    rr = np.random.default_rng(24).normal(size=(pf.nx,pf.nv))
    lift_errors = dict(
        forward_collision=float(np.max(np.abs(pf.collision(rr,qf[0])-pp.collision(rr,qp[0])))),
        adjoint_collision=float(np.max(np.abs(pf.collision_adjoint(rr,qf[0])-pp.collision_adjoint(rr,qp[0])))),
        free_initial_objective=abs(pf.objective(qf)-pp.objective(qp)))
    assert max(lift_errors.values()) < 1.e-11, lift_errors
    vp,gp,mp,fp,_,_=pp.value_gradient(qp)
    dp=np.random.default_rng(25).normal(size=qp.shape); dp/=np.abs(dp).max()
    ep=1.e-4
    finite=float((pp.terminal*(pp.forward(qp+ep*dp,fp)[0]-pp.forward(qp-ep*dp,fp)[0])).sum())/(2*ep)
    predicted=float((gp*dp).sum())
    out["paired_mark_verification"]=dict(lift_errors=lift_errors,objective=vp,metrics=mp,
        gradient_adjoint=predicted,gradient_finite_difference=finite,
        gradient_absolute_error=abs(predicted-finite))
    assert abs(predicted-finite)<1.e-7
    pn = Probe(nx=12,nv=16,contrast=3.,steps=12,blocks=3,horizon=.3,
               mark_mode="paired",paired_engine="native")
    vn,gn,mn,*_=pn.value_gradient(qp)
    out["native_loop_verification"]=dict(objective_difference=abs(vn-vp),
        gradient_max_difference=float(np.max(np.abs(gn-gp))),metrics=mn,
        source_sha256=pn.accelerator.source_sha256,
        wrapper_sha256=pn.accelerator.wrapper_sha256)
    assert abs(vn-vp)<1.e-11 and np.max(np.abs(gn-gp))<1.e-11
    out["code_sha256"]=EXECUTED_CODE_SHA256
    out["numpy_version"]=np.__version__
    Path(output).parent.mkdir(parents=True,exist_ok=True)
    Path(output).write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out),flush=True)


def main(args):
    model=Probe(nx=args.nx,nv=args.nv,control_x=args.control_x,control_v=args.control_v,
                contrast=args.contrast,horizon=args.horizon,steps=args.steps,blocks=args.blocks,
                radius=args.radius,separation=args.separation,cfl=args.cfl,
                small_correction=not args.no_small_correction,mark_mode=args.mark_mode,
                paired_engine=args.paired_engine)
    q=model.control(args.start,args.seed)
    if args.initial_control:
        q=np.load(args.initial_control)["q"]
        assert q.shape==model.control().shape,(q.shape,model.control().shape)
    if args.lift_fixed_control:
        assert args.mark_mode == "paired"
        qf=np.load(args.lift_fixed_control)["q"]
        assert qf.shape[-2:]==(model.ncx,model.ncv)
        assert model.blocks % qf.shape[0] == 0
        qf=np.repeat(qf,model.blocks//qf.shape[0],axis=0)
        kf=stable_cell_kernels(model.nv,model.radius,model.cuts,model.small_correction)[0]
        weights=kf[:,model.offsets]/kf[:,model.offsets].sum(axis=0)
        q=np.einsum("tbxy,bj->tjxy",qf,weights)
        assert q.shape==model.control().shape,(q.shape,model.control().shape)
    output=Path(args.output)
    output.parent.mkdir(parents=True,exist_ok=True)
    log=output.with_suffix(".jsonl")
    began=time.monotonic()
    history=[]
    baseline={}
    for name,c in (("constant_lower",1.),("constant_upper",model.contrast)):
        baseline[name]=model.objective(np.full_like(q,c))
    def save(final=False):
        result=dict(metadata=model.metadata(),seed=args.seed,start=args.start,
                    baselines=baseline,history=history,
                    elapsed_seconds=time.monotonic()-began,forward_adjoint_calls=model.calls,
                    optimization="exact free-u0 sign selection; nonconvex Frank-Wolfe row ascent with Armijo",
                    code_sha256=EXECUTED_CODE_SHA256,
                    numpy_version=np.__version__,precision="float64",
                    final=bool(final),control_sha256=hashlib.sha256(q.tobytes()).hexdigest(),
                    control_statistics=dict(minimum=float(q.min()),maximum=float(q.max()),
                         mean=float(q.mean()),std=float(q.std()),
                         near_lower_fraction=float(np.mean(q<1+1.e-3*(model.contrast-1))),
                         near_upper_fraction=float(np.mean(q>model.contrast-1.e-3*(model.contrast-1))),
                         band_means=q.mean(axis=(0,2,3)).tolist()))
        output.write_text(json.dumps(result,indent=2)+"\n")
        np.savez_compressed(output.with_suffix(".npz"),q=q,f0=f0,fT=fT,rho0=rho0,
                            x=model.x,v=model.v)
    with log.open("w") as stream:
        for it in range(args.iterations+1):
            value,grad,metrics,f0,fT,rho0=model.value_gradient(q)
            direction=np.where(grad>0,model.contrast,1.)-q
            gap=float((grad*direction).sum())
            item=dict(iteration=it,objective=value,frank_wolfe_gap=gap,
                      elapsed_seconds=time.monotonic()-began,**metrics)
            history.append(item)
            print(json.dumps(item),flush=True)
            stream.write(json.dumps(item)+"\n");stream.flush()
            save()
            if it==args.iterations or gap<args.tolerance or time.monotonic()-began>args.max_seconds:
                item["stop_reason"]=("iterations" if it==args.iterations else
                                     "small_directional_gap" if gap<args.tolerance else "runtime_budget")
                break
            step=min(.5,2./(it+2.))
            accepted=False
            for attempt in range(12):
                trial=q+step*direction
                trial_value=model.objective(trial)
                if trial_value>=value+1.e-4*step*gap-1.e-13:
                    q=trial;accepted=True;break
                step*=.5
            item["accepted_step"]=step if accepted else 0.
            item["line_search_attempts"]=attempt+1
            if not accepted:
                item["stop_reason"]="line_search_failed"
                break
        save(final=True)
    print(json.dumps(dict(saved=str(output),objective=history[-1]["objective"],
                          elapsed_seconds=time.monotonic()-began,
                          baseline=baseline)),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--verify",action="store_true")
    ap.add_argument("--nx",type=int,default=32)
    ap.add_argument("--nv",type=int,default=64)
    ap.add_argument("--control-x",type=int)
    ap.add_argument("--control-v",type=int)
    ap.add_argument("--steps",type=int,default=64)
    ap.add_argument("--blocks",type=int,default=8)
    ap.add_argument("--contrast",type=float,default=4.)
    ap.add_argument("--horizon",type=float,default=1.)
    ap.add_argument("--radius",type=float,default=2.)
    ap.add_argument("--separation",type=float)
    ap.add_argument("--cfl",type=float,default=.7)
    ap.add_argument("--no-small-correction",action="store_true")
    ap.add_argument("--iterations",type=int,default=20)
    ap.add_argument("--max-seconds",type=float,default=240.)
    ap.add_argument("--start",choices=("lower","middle","random"),default="lower")
    ap.add_argument("--seed",type=int,default=0)
    ap.add_argument("--initial-control")
    ap.add_argument("--lift-fixed-control")
    ap.add_argument("--mark-mode",choices=("fixed","paired"),default="fixed")
    ap.add_argument("--paired-engine",choices=("numpy","native"),default="numpy")
    ap.add_argument("--tolerance",type=float,default=1.e-9)
    ap.add_argument("--output",required=True)
    args=ap.parse_args()
    verify(args.output) if args.verify else main(args)

