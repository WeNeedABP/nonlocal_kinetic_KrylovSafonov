# A finite-group stationary entropy ceiling and its flux-LP diagnostic

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: FSE26, version 1.
Status: complete finite nonkinetic corollary of the independently audited
LMS26 sector inequality; numerical diagnostic is explicitly separate.
No continuum stationary realization or kinetic target conclusion is claimed.

## 1. Exact finite theorem

Let G be a finite abelian group with N elements and uniform probability H.
Let nu(z)>=0 be symmetric under z -> -z, with its support generating G.
Define the irreducible symmetric translation-invariant generator

    L f(x)=sum_z nu(z)[f(x+z)-f(x)].

Let q(x,z) be an actual even row, q(x,z)=q(x,-z), satisfying
0<lambda<=q<=Lambda. Suppose pi is any stationary probability for

    L_q f(x)=sum_z nu(z)q(x,z)[f(x+z)-f(x)].

Write rho=N pi for its density relative to H and

    theta=((Lambda-lambda)/(Lambda+lambda))^2.

Then

    Ent_H(rho)=sum_x pi(x)log[N pi(x)]<=theta log N.       (FSE1)

More strongly, if P_h=exp(hL), and k_h is its probability-kernel
density relative to H, then for every h>=0,

    Ent_H(P_h rho)<=theta Ent_H(k_h).                     (FSE2)

The theorem holds for any such reference jump rates, not only a stable
grid. It is a universal finite stationary benchmark. Its proof does not
assert that the coefficient theta is attained by a stationary row.

## 2. Proof by the complete latent pair

For h>0, k_h is strictly positive. Regard the source state Y~pi as the
latent variable and set

    j_Y(x)=k_h(x-Y),    rho_h(x)=E j_Y(x),
    A_h(x,z)=E[q(Y,z)j_Y(x)]/rho_h(x).

Convolving the stationary forward equation with P_h gives

    L*_(A_h)rho_h=0.

There is no transport commutator in this nonkinetic finite setting.
For each physical mark z, q(Y,z) is the SAME latent coefficient at
the two output points. Apply the audited logarithmic-mean sector
inequality LMS11 and then sum over the paired reference jumps.
With D the reference entropy dissipation,

    0=J_(A_h)(rho_h)
       >=c[D(rho_h)-theta D(k_h)],
    c=(lambda+Lambda)/4.                                (FSE3)

The complete joint production equals D(k_h) by translation invariance
and the latent source's probability normalization. No source-label
or spatial-density premise is needed.

Both densities evolve by the same auxiliary convolution semigroup, so

    -partial_h Ent_H(rho_h)=D(rho_h),
    -partial_h Ent_H(k_h)=D(k_h).

Irreducibility on the finite group gives P_h rho ->1 and k_h->1 as
h tends to infinity. Integrating FSE3 from h to infinity proves FSE2.
Finite-state entropy is continuous at h=0, using 0log0=0, and

    k_0=N 1_(x=0),    Ent_H(k_0)=log N.

Sending h to zero proves FSE1. In particular lambda=Lambda gives
the correct conclusion rho=1.

This direct proof is exact finite mathematics. It is not an inference
from approximate plots or from a continuum discretization limit.

## 3. The tested stationary flux polytope

The implementation is
../experiments/fourier_stationary_flux_entropy_lp.py.

Its state space is the cycle Z/NZ. Nonzero offsets m have positive
weights obtained by integrating the periodized one-dimensional stable
density over the grid cell centered at m; 20-point Gauss-Legendre
quadrature evaluates those positive integrals. The entire vector is
symmetrized and normalized to total rate one. That overall time-rate
normalization does not affect stationarity. Every nonzero group
offset is retained.

Group offsets are partitioned by dyadic distance
floor(log2(min(m,N-m))). The multiplier is allowed to depend arbitrarily
on the departure state and the band, but is constant within a band's
offsets. It is therefore even. Normalize the upper multiplier to one
and the lower multiplier to 1/kappa, where kappa=Lambda/lambda.

For each state i and band k, introduce

    a_(i,k)=pi_i q_(i,k).

Let L_k be the symmetric translation-invariant generator of the
reference offsets in that band. The constraints are the linear system

    sum_k L_k a_k=0,
    (1/kappa)pi_i<=a_(i,k)<=pi_i,
    pi_i>=0,          sum_i pi_i=1.                       (FSE4)

One stationary equation is redundant and is omitted from the solve,
but its residual is checked afterward together with all other rows.
The number of variables is N(1+number_of_bands)=O(N log N).
The explicit band matrices retain O(N^2) nonzeros overall; no claim
of O(N log N) matrix sparsity is made.

Maximizing one pi_i is a linear program and has a global optimum in
this finite polytope. Reported numerical values are solver optima
subject to the displayed floating-point tolerances and residual
checks; they are not rational/interval proof certificates.

Entropy maximization is different: entropy is convex, so maximizing
it over the polytope is not a convex minimization problem. The script
iterates linear objectives with gradient log(N pi_i)+1, from a point
mass optimum and independently chosen exposed faces. This produces
feasible entropy values and an exact-arithmetic monotone ascent
heuristic, not a certified global entropy maximum. The source code
and JSON both record that distinction.

## 4. Setup checks and the initial pilot

The code checks three elementary regimes before every sweep:

- kappa=1: irreducibility forces the uniform stationary law.
- A single coefficient band: stationarity forces pi_i q_i constant,
  so the point-mass optimum is kappa/(kappa+N-1).
- N=2: the one-band formula is again exact.

It records the complete stationarity residual, mass normalization,
ellipticity-constraint violation, nonnegativity, and recovered row
bounds for every saved feasible vector. Flux vectors and reference
weights are saved in companion compressed arrays, so the feasibility
check can be reproduced independently.

The pilot uses sigma=1, grids N=32,64,128, and contrasts 2,4,16.
At N=128 its best found feasible entropy ratios are

    kappa=2:   Ent/log N =0.0195799473,  theta=0.1111111111,
    kappa=4:   Ent/log N =0.0772587840,  theta=0.3600000000,
    kappa=16:  Ent/log N =0.2912112886,  theta=0.7785467128.

The corresponding numerically optimal point masses are approximately

    0.0277569084,   0.0790387418,   0.3363941633.

All pilot complete-stationarity residuals are below 1e-14, and the
largest displayed feasibility errors are of floating-point scale.
Exact records:
../outputs/fourier_stationary_flux_lp_pilot.json
and ../outputs/fourier_stationary_flux_lp_pilot.npz.

These values fall substantially below the rigorous ceiling FSE1.
They neither show that a better universal ceiling holds nor establish
an asymptotic scaling law. The entropy search has no global certificate,
the grids are finite, and the admissible band partition is a restriction.

A larger predetermined sweep over sigma in {0.5,1,1.5}, kappa in
{4,16}, and N in {64,128,256,512} was launched separately. Its records
are saved incrementally to
../outputs/fourier_stationary_flux_lp_sweep.json and its companion npz.
Until its execution completes, that file is a partial run rather than
a final table. No additional grid expansion is required by this note.

## 5. Relation to the actual inherited concentration constructions

RLO,
research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md
(26b7c0f7d7e7a2b22dad4939a4993b34905bcac7), was read fully. It supplies
actual stable-comparable singular velocity occupation through a
specific finite-shell limit and marked reset. It is not a singular
actual-X occupation theorem. Its glued common-row nonuniqueness
construction must also be distinguished from a single continuous
Fourier-measure row.

GSF,
research/legacy-root/notes/2026-10-25c/geometric_shell_focus_integrability_20261025c.md
(1e212dc58dc9425eef19c04ab04c1bd068d9f6f1), and GSL
(80fb29fcfca86ca2ceba9cf56745ca29eee545c2) were also read fully.
They already make a fixed geometric shell ratio possible using one
microscopic Poisson corrector. Their invariant bias gives exponentially
small Haar sets carrying a fixed positive mass, a positive stationary
fractal component, and an actual focus obstruction to sufficiently
large projected occupation exponents. GSF's proved threshold is

    q>1+(log L)/c0,

with its explicitly defined structural L and c0. It does not supply
a uniform L2 obstruction from those written constants.

The present finite diagnostic probes how much concentration can be
achieved relative to the NEW sharp pair-sector entropy ceiling. It
does not replace the actual construction obligations in RLO/GSF/GSL.
A continuum limit would need its own generator convergence,
stationarity, tightness, and exact-law identification, and a kinetic
application would additionally need literal transport and the correct
time/source scope. None is asserted here.

The outstanding task is actual communication for the two native
populations. Even a sharp stationary entropy ceiling or a genuine
singular adjoint example does not by itself prove or refute backward
classical Holder regularity.
