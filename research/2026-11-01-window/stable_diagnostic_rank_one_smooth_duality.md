# Smooth backward duality for a time-dependent rank-one stable stage

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: complete auxiliary candidate; independent audit requested.
This supplies finite-stage marginal uniqueness for the proposed joint
focal construction. It propagates smooth tests; it does not assert
smoothing from arbitrary initial data or uniform bounds across stages.

## RSD1. Statement

On a finite-dimensional torus T^N, let 0<sigma<2 and let A_t be the
self-adjoint Fourier multiplier

    A_t exp(i xi.z)=|e(t).xi|^sigma exp(i xi.z),

where e is bounded and continuous on a finite interval [s0,s1].
Let a(t,z) be positive, bounded above and below, C^1 in time, and
smooth and periodic in space, with all needed derivatives bounded
on that interval. For every smooth periodic terminal test phi there
is a smooth-in-space, C^1-in-time solution of

    partial_t u=a(t,z) A_t u,      u(s1)=phi.          (RSD1)

The solution is bounded by ||phi||_infinity. Every narrowly continuous
finite-measure solution with locally bounded total variation of

    partial_t rho=-A_t(a rho)                         (RSD2)

is uniquely determined by its initial measure on this interval.

No lower bound for |e(t).xi| in transverse directions is assumed.
In particular e(t)=(g(t),1) on the joint (y,v) torus is permitted,
even when individual nonzero modes have zero multiplier at some times.

## RSD2. A directional multiplier estimate

Write A=A_t and define D_m(u)=||A^(1/2)u||_(H^m).
For every integer j>=1 and m>=j, uniformly in t,

    ||A D^(m-j)u||_2
             <=epsilon D_m(u)+C_epsilon ||u||_(H^m). (RSD3)

The notation covers each spatial derivative of the indicated order.
Indeed A has symbol ell(xi)=|e(t).xi|^sigma<=C|xi|^sigma.
At high frequencies,

    sqrt(ell(xi)) <xi>^(-j)
                  <=C <xi>^(sigma/2-j) ->0.

Thus ell(xi)<xi>^(m-j) is at most epsilon times
sqrt(ell(xi))<xi>^m at sufficiently high frequencies. The remaining
finite frequency region is bounded by C_epsilon <xi>^m. Taking
Fourier norms proves RSD3. This is valid at ell=0 as well and uses
only the upper order sigma<2, not ellipticity of the full symbol.

## RSD3. Weighted Sobolev energy for smooth approximations

Reverse time so that the equation is

    partial_t v=-a A_t v,

with smooth initial value. First add epsilon0 Delta v, 0<epsilon0<=1.
For each multiindex beta with |beta|<=m set w=D^beta v and use
the weighted energy int |w|^2/a. Since spatial derivatives commute
with A_t, differentiation gives

    (1/2)d_t int |w|^2/a
      =-||A_t^(1/2)w||_2^2
       -sum_(0<gamma<=beta) C_(beta,gamma)
           int (w/a)(D^gamma a) A_t D^(beta-gamma)v
       -(1/2)int |w|^2 a_t/a^2
       +epsilon0 int (w/a) Delta w.                 (RSD4)

The Laplacian term is at most

    -c epsilon0 ||grad w||_2^2+C epsilon0 ||w||_2^2,

by integration by parts and Young's inequality; the coefficient
constants depend on the fixed a and its first spatial derivatives.
Every commutator term has a bounded multiplication coefficient
(D^gamma a)/a and a lower derivative A_t D^(beta-gamma)v.
Use RSD3 and Cauchy--Schwarz, then Young's inequality. Summing over
beta and choosing the small absorption constants gives

    d_t E_m(v)+c D_m(v)^2
              +c epsilon0 ||grad v||_(H^m)^2
                        <=C_m E_m(v),               (RSD5)
    E_m(v)=sum_(|beta|<=m)int |D^beta v|^2/a.

E_m is equivalent to ||v||_(H^m)^2. The constants may depend on
the finite stage and its smooth coefficient norms, but are independent
of epsilon0. The derivative of e(t) is not taken in this calculation.
Uniform boundedness and continuity of e suffice.

## RSD4. Construction and removal of the added Laplacian

For each fixed epsilon0>0, a direct heat-semigroup Volterra construction
gives the smooth regularized solution:

    v(t)=exp(epsilon0 t Delta)v(0)
           -int_0^t exp(epsilon0(t-r)Delta) a(r) A_r v(r) dr.

On H^m, A_r loses sigma derivatives and smooth multiplication by a
is bounded on the corresponding Sobolev spaces. Heat regularization
restores them with kernel C_(epsilon0)(t-r)^(-sigma/2). This kernel
is locally integrable because sigma<2, so Picard iteration is a
contraction on a sufficiently short interval. Iteration covers the
finite stage, with RSD5 ruling out growth obstruction. Applying the
same argument for every m produces consistent smooth solutions.

RSD5 yields uniform bounds in every H^m. The equation gives uniform
time-derivative bounds in H^(m-2), because A_t has order sigma<2
and epsilon0<=1. Compact Sobolev embedding on the torus and
Arzela--Ascoli therefore give a subsequence converging in continuous
time in every fixed lower Sobolev norm. A diagonal choice yields
a spatially smooth limit. Passing the integral equation in those
norms proves partial_t v=-a A_t v. Continuity of a and e makes its
right side continuous in every fixed lower Sobolev norm, so the
limit is C^1 in time and solves the equation classically.

The stable line multiplier is a positive-jump generator with minus
sign. At a spatial maximum, A_t v>=0 and Delta v<=0; hence the
regularized maximum principle gives ||v(t)||_infinity<=||v(0)||_infinity.
The bound passes to the limit. The m=0 energy also gives uniqueness
of smooth solutions. Reversing time proves RSD1.

## RSD5. Exact finite-measure duality

Let rho solve RSD2 in the weak sense. Use the smooth backward solution
u from RSD1 as a time-dependent test. Piecewise-time approximation
of u, its continuous time derivative, and its spatial derivatives
justifies this test under the finite total-variation bound. Self-
adjointness of A_t gives

    d_t int u(t,z)rho_t(dz)
       =int a A_t u rho_t-int A_t u a rho_t=0.

Thus int phi d rho_(s1)=int u(s0) d rho_(s0). Smooth periodic tests
separate finite measures, proving uniqueness. In particular, once
an actual smooth-stage SDE law and a positive smooth explicit forward
density both satisfy RSD2 with the same initial measure, they are
the SAME marginal law. No extra absolute continuity or transverse
ellipticity theorem is needed for that identification.

The argument is finite-stage only. Its coefficient constants may grow
without bound along an infinite frequency cascade. Any terminal
construction must separately retain the bounded stochastic integral,
path limit, and weak density comparison through the accumulation time.
