# Unverified finite-band candidate for large integrated centered label current

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: **CONDITIONAL / NOT AUDITED / NOT AN ESTABLISHED OBSTRUCTION**.
This records a concrete next calculation. It must not be summarized as a
counterexample to a full-current inequality or to the classical target.
The completed TAC and CWH results do not depend on this candidate.

## Candidate on periodic velocity observations

Let V be Haar-uniform on a velocity circle. Choose superlacunary integer
frequencies n_j, j=1..N, and put S_N(v)=sum_j cos(n_j v). Choose a hidden
sign B with conditional mean

    b(v)=E[B|V=v]=epsilon_0 sign S_N(v),  0<epsilon_0<<1.

Fourth-moment counting for sufficiently lacunary frequencies should give
||S_N||L1>=c sqrt(N), hence

    sum_j |b_hat(n_j)|>=c epsilon_0 sqrt(N).

Use disjoint even mark bands |w|~n_j^(-1), and on band j set

    k(B,v,w)=a0-epsilon B sign(b_hat(n_j)) cos(n_j v),

with fixed epsilon small enough for stable ellipticity. The coefficient
is increment even. At the formal prior X=0, B is hidden from phase, so
this is initially a predictable tag-dependent coefficient, not yet a
common Borel state kernel with the tag visible in position.

Periodize only the velocity coordinate of the triangular observation
kernel. Its observed density is uniform in observed velocity, with a
spatial-noise marginal g_h(x). Conditional on observed x, let T_(h,x)
be convolution by the conditional velocity noise. Then

    m=T b,    q_j=T cos(n_j v),    n_j^aux=T[b cos(n_j v)],
    Cov(B,k_j|observation)
        =-epsilon sign(b_hat(n_j))[q_j-m n_j^aux].

The exact passive second-moment current is the saved finite-band formula

    T_h=int p_h int [2 Cov(B,k_w|O) Delta_w m
                               -E(k_w|O)(Delta_w m)^2]nu(dw).

The leading q_j term, after even-mark pairing and velocity integration,
is positive and proportional to

    epsilon |b_hat(n_j)| int_0^1 dh int_band_j nu(dw)
        (1-cos(n_j w)) int g_h(x)|Phi_(h,n_j)(x)|^2 dx,

where Phi is the conditional velocity-noise characteristic function.
Jensen bounds the last integral below by the square of the unconditional
characteristic function. On h~n_j^(-sigma) this is bounded below by a
positive constant; band mass times h length is also constant. Thus the
leading sum should be at least c epsilon epsilon_0 sqrt(N).

The ordinary negative energy term is bounded independently of N by AE4
for the ONE posterior label b, whose range is O(epsilon_0). For the
nonlinear covariance term, periodic integration by parts gives

    int m n Delta_w^2 m
      =-int n(v+w)(Delta_w m)^2
       -int m(v) Delta_w n Delta_w m.

Since |m|,|n|<=epsilon_0, Cauchy over all bands and smoothing times,
together with AE4 for each label b cos(n_j v), suggests an upper bound
C epsilon epsilon_0^3 sqrt(N)+C epsilon epsilon_0^3. For epsilon_0
sufficiently small, the leading square-root growth would survive.

## Unpaid interfaces

1. The periodic-velocity version of all posterior identities and AE4
   must be proved with the exact triangular smoother and normalizations.
   The formal Fourier/integration-by-parts calculations are not a proof
   on Euclidean phase space.
2. Encode the hidden B by X=delta B with delta>0 and use the common
   state coefficient sign(X) cos(n_j V). At every fixed positive smoothing
   cutoff, a continuity argument should recover the latent calculation as
   delta decreases to zero, but the complete integrated-current convergence
   has not been written or independently checked.
3. Passing from Haar velocity to a finite Euclidean initial probability
   requires a controlled periodization/localization argument. It must not
   introduce an N-dependent constant that absorbs the claimed growth.
4. The lower Fourier sum, nonlinear error bound and all signs/factors
   need a full fresh audit. No exact theorem currently relies on them.
5. Even if all these steps succeed, the result would only obstruct a
   prior-uniform integrated auxiliary CURRENT bound. It would not provide
   an actual fixed-positive-time sharp two-anchor PDE failure family.

Next executable action: prove the periodic observation identity and the
nonlinear energy estimate exactly before attempting the Euclidean lift.
The remaining global two-anchor/actual-time equation is a separate issue.

## Final-window scope clarification (16:57 UTC; still UNVERIFIED)

A possible refinement uses an actual compact Euclidean initial law with
V uniform on [0,2 pi), X=delta B, and observes only the velocity coordinate
modulo 2 pi after adding the triangular noise. Thus the periodic algebra
need not posit circle-valued physical dynamics. This is a COARSENED
observation of the Euclidean law, however. It does not identify its current
with the unwrapped triangular observation current used elsewhere. No such
identification or comparison has been proved.

The proposed sharpened calculation is as follows, retained only as a
continuation sketch pending a complete fresh audit. Take n_j=10^j. Pairing
resonances in the fourth moment of S_N should give L4(S_N)^4<=C N^2;
interpolation with L2(S_N)^2=N/2 then gives the stated L1 lower bound.
At delta=0 and with wrapped observations, the marginal observed velocity
is exactly Haar-uniform, so the displayed Fourier current calculation
has no nonconstant velocity-density integration-by-parts error. The
conditional noise characteristic satisfies

    int g_h(x)|Phi_(h,n)(x)|^2 dx
      >= |E exp(-i n noiseV_h)|^2 = exp(-c h |n|^sigma).

Consequently each band |w| in [1/n_j,2/n_j] has a proposed positive
leading payment bounded below uniformly in j. If AE4 transfers to the
wrapped observation with the same constants, its payment for b is
C epsilon_0^2, while its summed payment for the N labels b cos(n_j v)
is at most C N epsilon_0^2. The displayed integration by parts and
Cauchy would then bound the nonlinear term by
C epsilon epsilon_0^3(1+sqrt(N)). This is the specific estimate to audit.

For each fixed N, one could first discard h below a positive epsilon_N,
then send delta to zero on [epsilon_N,1]. A complete argument would need
posterior continuity, integrable mark domination for the full negative
energy, and the exact quotient version of AE4. The common state kernel
would use sign(X) in place of B on the finite union of bands; ordinary
finite-band proposal construction realizes an actual law. None of this
pays the UNWRAPPED observation comparison, the physical transport
current, or the global sharp two-anchor PDE equation.

Final status: the candidate remains UNVERIFIED and is not an established
obstruction. The next action is a complete audit of the scoped wrapped
observation calculation, followed by a separate proof or disproof of the
unwrapped comparison. No completed theorem in this research window
depends on this sketch.
