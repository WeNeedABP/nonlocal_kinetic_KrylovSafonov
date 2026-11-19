# Uniform affine forecast charts, including a possible focus

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **UFC32**, version 1.
Status: exact algebraic lemma, rescaling closure and uniform NDF interface.
The full proper-class PDE corollary is recorded separately by `/root/native_law`.
This is not an argument that arbitrary original kernels belong to this class.

## 1. The coefficient class and its exact blowup parameters

Write sigma=2s. Consider the extra hypothesis that, for two real constants
b,c not both zero, the original stable multiplier can be written

    k(t,x,v,w)=q(t, b x+(c-b t)v, w),

where q is Borel, even in w, and between lambda and Lambda. Multiplying
b,c by one nonzero constant can be absorbed into q, so normalize
|b|+|c|=1 when convenient. No regularity of q in its phase argument is
assumed. The case b=0 is the existing position-independent row class.

Under the exact Galilean kinetic change

    t=t0+r^sigma t',
    x=x0+v0 r^sigma t'+r^(1+sigma)x',
    v=v0+r v',

put

    L=|c-b t0|+|b| r^sigma>0,
    b'=b r^sigma/L,       c'=(c-b t0)/L.

Direct cancellation of the v0*t' terms gives

    b x+(c-bt)v
      =b x0+(c-bt0)v0
           +r L [b' x'+(c'-b't')v'].                 (UFC1)

Thus the rescaled multiplier has exactly the same form with
|b'|+|c'|=1 and the same stable bounds. The phase offset and nonzero
factor rL are absorbed into its arbitrary Borel q. No continuity is
used to take a small-coefficient limit. In particular, b' tending to
zero is not interpreted as approximate position independence.

The time-reversed sharp-profile law used in XIH has X'=-V. After
centering its initial time at zero, its forecast coordinate is

    Y=bX+tau(t)V,       tau(t)=c+bt.                  (UFC2)

Any nonzero common normalization of b,c is again harmless. We use
|b|+|c|=1 in what follows.

## 2. Two fixed blocks suffice uniformly

For every such pair b,c, at least one of the two closed intervals

    I_1=[1,2],           I_2=[4,5]

satisfies

    1/8 <= |tau(t)| <=5     for every t in I_k.       (UFC3)

If |b|<=1/8, then |c|>=7/8 and for 1<=t<=5,
|c+bt|>=7/8-5/8=1/4. Both intervals work. Otherwise let t_*=-c/b.
If t_*<=3, every point of I_2 is at distance at least one from t_*;
if t_*>3, every point of I_1 is at distance at least one. Therefore
|c+bt|>=|b|>1/8 on the chosen interval. The upper bound follows from
|c|+5|b|<=5. This proof includes a focus tau=0 elsewhere in the
time strip and includes either sign of tau on the selected block.

For an arbitrary sequence of such parameters, one of these SAME two
blocks works on an infinite subsequence. This elementary finite choice
is all that is needed before a weak limit; no convergence of q is
required. Observations can be restricted to the latter half of the
chosen block, namely [3/2,2] or [9/2,5].

## 3. Exact full generator on the chosen block

On a block satisfying UFC3 set

    A=X/tau,       r(t)=integral_(inf I_k)^t tau(u)^(-2)du.

For the backward transport X'=-V, the semimartingale product rule gives

    dY=tau dV,       dA=-Y tau^(-2)dt,       dA/dr=-Y. (UFC4)

The jump variable in Y is eta=tau w. The stable measure transforms
as nu(dw)=|tau|^sigma nu(deta), including when tau is negative,
and dt=tau^2 dr. Hence the exact full generator is

    -y.grad_A + (1/2) integral qtilde(r,y,eta)
                                      delta_eta^2 nu(deta),
    qtilde=|tau|^(sigma+2) q(t,y,eta/tau).            (UFC5)

Every small and outer mark is present. There is no additional drift:
the mark transformation is linear, the row is even, and the paired
truncations stay symmetric. No absolute first moment of the stable
outer tail is assumed. The transformed row is independent of A.

If the original full row lies in [ell,U], the transformed bounds are

    ell 8^(-sigma-2) <= qtilde <= U 5^(sigma+2).      (UFC6)

For observation in the latter half of the block, the elapsed r time
is between 1/50 and 64. The scalar spatial conversion X=tau A has
factor between 1/8 and 5. All constants are therefore uniform over
b,c, over the selected block and over the coefficient q.

## 4. What the established NDF theorem gives here

Use the complete NDF statement and its existing independent audit,
`research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
blob `0f184cb691962419934f90accfa723bed27e1a36`, and audit blob
`6c5efb72f3213cace9b093f862d74cadf1b161c6`. The application is to an
ACTUAL consistent common velocity family for UFC5; a formal projected
generator or two separately Markovized tags does not suffice.

For the genuine finite-interlacing original law, the transformed
velocity family is Markov and common to all positions and both tags.
The same is true after removing the one fixed original finite receiving
channel J(w) from XIH: the residual multiplier q(t,Y,w)-J(w)/nu(w)
still depends only on t,Y,w, and retains the original residual lower
bound. A spatial cutoff of the coefficient must not be inserted.

NDF applied with UFC6 and the uniform elapsed clock gives an integrable
stretched-exponential Fourier majorant for each tagged ORIGINAL spatial
marginal on the latter half-block. It is integrable against every fixed
polynomial, uniformly in b,c and the classical cutoff stage. Equivalently,
the original spatial densities have uniform bounds on every fixed
spatial derivative there. This does not assert a phase density or a
velocity density.

Conditioning at the beginning of the block is legitimate: NDF is
uniform over its initial state, and the already fixed common coefficient
is not recomputed after conditioning on a tag. Initial positions only
contribute Fourier phases. The source law and all earlier receipts are
retained; no law is restarted with a new coefficient chosen from its tag.

## 5. Proper-class closure interface and its limits

The existing XIH proof, `position_independent_exact_holder.md`, blob
`94d5aba1342b871016686e06c4137afea11b685e`, and its independent audit
`c7f67091f5850bac927673bf26b7548d2c4cdea8`, use position independence
to obtain a uniform spatial Fourier bound on an actual residual law
before the inner and outer limits. UFC1--6 supply the same bound for
the affine forecast class on one fixed later observation block, even
if the forecast focus lies in the original interior region.

For each fixed alpha choose a subsequence of the classical stages with
the same block. At the outer alpha limit, choose a subsequence with that
same block again. Continuous positions pass their Fourier transforms at
every deterministic time; the uniform majorant gives continuous limiting
spatial densities. The XIH immutable spatial-label and full-support
contradiction can then be tested at a time in this block. Its remaining
original-law, channel-removal and sharp-failure interfaces are the ones
that the separate proper-class corollary must explicitly retain.

This lemma makes no claim that a general coefficient k(t,x,v,w) can be
represented by one d-dimensional affine forecast coordinate. It does
not show smallness of FCF32's common-row source defect on an arbitrary
native profile. The unrestricted target remains open.
