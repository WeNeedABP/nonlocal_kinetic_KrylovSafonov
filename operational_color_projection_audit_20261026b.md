# Independent audit of the instantaneous-color operational projection

Date: 2026-10-26. Reviewer:
`/root/clock_hessian/general_prior_passive`.
Candidate: `operational_instantaneous_color_projection_20261026b.md`,
frozen git blob `08a8c004c63292b294fd808adbe5d73bc279a10b`.
Verdict: NO_GAP_FOUND in OIP1--4 and the stated limitations of their
weak-PDE conclusion.

The complete candidate was read. The conditional measure identities,
FCR-weighted norm estimate, test-function signs and dual norms, and the
actual smooth PDE countercheck were reconstructed independently below.
This audit does not independently re-retrieve or certify the external
Hao--Zhang theorem quoted in OIP5. Conditional on the hypotheses recorded
there, the stated failure of direct application is evident; no external
theorem is needed for OIP1--4.

## OPC1. Conditional projection before external Gaussian observation

Disintegrate the current hidden law over Z_s and write all measures
relative to p=Law(Z_s). Then

    Q/p=E[zeta|Z], A/p=E[kappa|Z]=abar,
    C/p=E[kappa zeta|Z].

Since f_r(Z) is a deterministic function of the CURRENT phase,
D/p=E[zeta-f_r(Z)|Z] and R/p=E[kappa(zeta-f_r(Z))|Z]. Therefore

    K=C-abar Q=R-abar D,
    K/p=E[(kappa-abar)(zeta-f_r(Z))|Z].

Both the covariance identity and its interpretation are exact. Conditional
Jensen and the fixed upper bound on kappa give the three squared L2(p)
bounds by C E|zeta-f_r(Z)|^2; the conditional variance of zeta is bounded
by the same error because its mean is the optimal predictor. No phase
density is required. The argument would not apply unchanged after adding
an external observation Gaussian, because f_r(Z) would then not be a
function of the observed variable; the candidate correctly warns of this.

## OPC2. Original energy and the full leverage weight

The two terms in
|zeta-f_r(Z)|^2<=2|zeta-f(H)|^2+2|f_r(Z)-f(H)|^2
are precisely the terminal-martingale and instantaneous colors covered
by FCR. Conditional projection averages rather than changes the actual
current prior. Integrating its Jensen bound with
(q-s+A_h)^(-1) therefore gives exactly the all-q, all-0<h<H cost
C H E[1+log(1+C T/(H E))]. There is no missing tail or cutoff in this
step, and the E=0 interpretation is continuous.

Also J/p=E[a_s b_s|Z], so
||J||_(p,2)^2<=L^2 E b_s^2. Brownian martingale isometry on each frozen
current interval gives integral_0^q E b_s^2 ds no larger than the terminal
color increment square relative to f(H). Integrating all q and the actual
physical occupation yields L^2 E with the ORIGINAL collision energy.
The additional copied-h integration multiplies this latter bound by H;
it does not introduce a leverage weight for J.

## OPC3. Weak equations, signs and dual estimates

For a test psi, Ito's product rule gives

    d E[zeta psi(Z_s)]/ds
       =E[kappa zeta psi_vv+a_s b_s psi_v].

Thus partial_s Q=partial_vv C-partial_v J, while
partial_s p=partial_vv A. Integrating against a test compactly supported
inside the Brownian interval gives
integral(Q psi_s+C psi_vv+J psi_v)=0. Substitution of
Q=f_r p+D and C=f_r A+R yields OIP3.2 with exactly the displayed signs.
The memory-defect equation uses C=abar Q+K, again without derivatives of
any measurable coefficient.

For D and R, weighted Cauchy--Schwarz pairs the paid norm
integral ||D||^2/(q-s+A_h), respectively R, with the dual factor
integral p(q-s+A_h)|psi_s|^2 or |psi_vv|^2. For J, unweighted
Cauchy--Schwarz uses the copied-h factor H E and the dual
integral p|psi_v|^2. This reconstructs both factors in OIP3.3.
The product measure includes ds exactly once. The tests are required to
have the displayed finite dual norms, so no hidden bound on their
second derivatives is asserted.

These equations hold within each fixed physical-age/current interval.
They are derivative errors in a measure-valued weak equation, not a
bounded-source local kinetic PDE for f_r. Formally dividing by p would
introduce the score drift 2 partial_v(abar p)/p and cannot be justified
from these estimates alone, as the candidate says.

## OPC4. Instantaneous drift and actual solution countercheck

M_s=P_(q-s)T(B_s) is a Brownian martingale with differential a_s dB_s.
At fixed physical age, Ito therefore gives

    d f_r(Z_s)=kappa_s f_vv ds+a_s f_v dB_s,
    d(zeta-f_r(Z_s))=(b_s-a_s f_v)dB_s-kappa_s f_vv ds.

The source term has not disappeared merely because zeta-f_r is small in
an integrated L2 norm. No variation bound for that difference process
follows from its values alone.

For the stated constant stable kernel, its Fourier multiplier on sin(Nv)
is -c N^sigma. With sigma<beta<2,
f_N=1/2+N^(-beta)sin(Nv) lies in [0,1] for large N and is a stationary
classical solution with h_N=-L f_N. Its source norm is c N^(sigma-beta),
its original Gamma is bounded by C N^(sigma-2beta), and both tend to zero.
For the identity map kappa=1/2, the instantaneous second derivative has
supremum (1/2)N^(2-beta), which diverges. The example satisfies the actual
target's constant-kernel hypotheses and tests precisely the claimed
operational-source replacement; it is not a Holder counterexample.

The conditional projection and its paid weak defects are therefore valid,
while the needed observability estimate for the disjoint graph clocks,
disclosure seams and these dual norms remains genuinely unproved.
