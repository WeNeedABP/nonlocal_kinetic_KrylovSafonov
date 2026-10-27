# Fresh reconstruction of the time-dependent Hilbert-factor Holder theorem

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.

Candidates reviewed in their entirety:

- HHC, `hilbert_factorization_holder_corollary_20261027a.md`,
  frozen Git blob `91d0e17d7e2a61655f7f81243d59059d028f830a`.
- THF, `time_dependent_hilbert_factor_entropy_20261027a.md`,
  frozen Git blob `eff91afb0c68f258a3da65c19a9ef658eb9bef95`.

**Verdict: NO_GAP_FOUND in the stated proper-class theorem and its
time-dependent entropy extension.** This review does not establish the
unrestricted all-order target. The additional Hilbert factor norm remains
a genuine parameter in every resulting estimate.

## HCA1. Provenance and scope

This is a newly resumed separate LLM worker, with inherited project context,
but no participation in the derivation of FRA/HFA/THF/HHC. The reviewer
directly reconstructed the arguments below, not just the status paragraphs.
This is mathematical scrutiny, not formal verification or an external
expert review.

The complete FRA/HFA arguments were read, including FRA6's weak-law,
low-density and low-order justifications. Their frozen versions are
`2f510031b18ab0f23d485fe1b806a6c45185c454` and
`c925537ab77f4b2a0c4c42ca44f89dcf37324e93`. The existing factorized entropy
audit was read and its scope checked: it predates THF/HHC and cannot by
itself certify their new closure. This report supplies that later check.

The reviewer also read the complete CB growth/covering proof and its CB7
actual-process interface, RF3--RF5's original-coefficient adaptation,
PH1--PH2's actual jump-hitting and confinement proofs, and NB2's complete
tail iteration and exact-domain conversion, together with the saved NB2
audit. The local materialized old Markdown copies may have an extra terminal
newline; the established remote sources remain the authoritative old files.
In particular the retrieved remote NB and partial-audit blobs are
`98b0ccf67dd52113fa215e4a5e93707b4d44edf3` and
`495158bbb82be7efbb9d3ffed321efda0d6c8710`.

The geometric external input was checked afresh in the primary text:
Imbert--Silvestre, arXiv:1608.07571v3, Section10, Corollary10.2 and
Lemma10.9, https://arxiv.org/html/1608.07571v3#S10 . Only its measurable-set
covering theorem is used. Its Boltzmann/nonlocal PDE regularity theorem has
extra hypotheses and is not applied to the present kernels.

## HCA2. The actual entropy calculation and its Hilbert parameter

With Fourier transport `partial_t-xi.partial_eta`, the two-oblique symbol
Q_h in FRA3 gives exactly the remaining positive velocity coefficient
`B_eff-lambda/2` and two positive oblique stable generators of amplitude
lambda/4. The negative/positive signs are fixed by integrating the
derivative of `|eta-b_i r xi|^sigma` in r. This distributional integration
also covers sigma<=1.

For positive p,p' and b,b'>=ell, orient p'>=p and write
`b'p'-bp=b'(p'-p)+p(b'-b)`. The adverse logarithmic cross term is controlled
by Young's inequality and `log(r)/(r-1)<=1`. Thus the coefficient error has
the weight min(p,p'), which is no larger than the symmetrized quadratic
posterior weight. No upper density-ratio bound is needed.

For the Hilbert factorization, the coefficient difference is at most
C times the Hilbert norm of the posterior-label difference. The small-leg
identity `D_0=A D_1-epsilon D_2` must be traversed in that order: the short
leg first, so the density mismatch is proportional to epsilon^sigma times
the D_2 Hellinger energy. The Hilbert triangle/Young inequality preserves
this calculation without a component count. Choosing epsilon by the fixed
product R_H=BC absorbs the mismatch into the positive oblique entropy
dissipation.

At fixed physical time the vector quadratic perspective is at most B^2.
Its h derivative pays the same nonnegative vector increment energies.
Finite-dimensional projections are used only to justify this perspective
identity and monotone convergence; they never replace the actual physical
multiplier, so no projected coefficient is falsely assumed elliptic.
The resulting constant depends on R_H, with no Hilbert-dimension factor.

FRA6's Gaussian subordination proof supplies every negative covariance
moment using separated clock intervals; a spare positive moment below
sigma controls weighted derivative norms. The combined transport
commutator, rather than either raw first-velocity-moment term separately,
has the stated weighted L1 bound. The entropy chain rule in Galilean
coordinates is consequently valid also below order one. Conservative
law moments and the positive reference density pay both signs of the
physical entropy edges. No stopped-law entropy boundary is dropped:
stopped occupation is dominated only after the conservative estimate.

## HCA3. Why arbitrary physical-time dependence of the increment factor is valid

THF permits c=c(t,w), independent of phase and auxiliary h. At each physical
t, its increment operator still commutes with phase convolution. The
physical derivative is taken only of p_h=P_h rho_t; it introduces no time
derivative of b or c. The posterior vector q_h=P_h(b(t,.)rho_t) is
differentiated only in h, with physical time frozen. Hence the two distinct
uses of time do not generate an omitted coefficient derivative.

The reference regularization is the delicate new point. A single admissible
vector at all physical times need not exist. THF uses instead
`b_ref(t)=integral b(t,z)rho_t(dz)`. Fubini gives an admissible pairing with
c(t,w) for almost every w at each relevant time, and its norm is bounded
by B. Adding delta g to p and delta b_ref(t)g to q preserves all factor and
ellipticity bounds. Again only p is differentiated in physical time.
The extra physical forcing consists of bounded fixed-time operators on g,
not a derivative of b_ref. In the auxiliary identity b_ref is frozen.
The reference errors therefore have exactly the integrable estimates in
FRA6, uniformly in arbitrary temporal oscillation of the factors.

This would fail if c depended on the physical phase variable, or if the
factor were reselected as h changed. Neither enlargement is in THF/HHC.

## HCA4. Representatives, extension and explicit processes

HHC's a.e. factorization is repaired before constructing any actual law.
The exceptional increment section is null at EVERY good base, not merely
at almost every base under Lebesgue measure. Outside the full-base-measure
good set the kernel is replaced by the constant lambda. Adding one scalar
Hilbert coordinate expresses this extension with factor product at most
R_H+lambda. Increment-null bound/evenness repairs do not change any actual
generator at a good base, even if a prospective base law is singular.

Replacing all increments below delta by constant lambda adds one further
coordinate and has factor product at most R_H+2lambda. This is independent
of delta. Kinetic scaling, Galilean translation and the backward spatial
reflection preserve the norm bounds and the allowed c(t,w) form.

For each delta>0, the additive truncated stable noise plus finitely many
accepted proposals is a literal measurable recursion. It gives actual
nonexplosive laws, the exact even compensator, zero symmetric drift and
strong Markov restart. It does not assert well-posedness of a raw infinite-
activity Borel martingale problem. THF applies to these existing laws.
After normalizing the comparison boxes, the initial beta moment is
structurally bounded. Thus the phase occupation L log L bound is uniform
over every starting point and delta used in the proof.

The density split `M|A|+C/log M` supplies both required interfaces:
joint-null base sets have zero time occupation, and projected sets before
bounded-velocity exit have a quantitative modulus tending to zero. There
is no lost physical-time coordinate in the projection.

## HCA5. The original coefficient is retained in classical comparison

The essential-bound clipping leaves all continuous interior values and
derivatives unchanged. Fubini preserves the equation almost everywhere in
the base. For `g=1+/-u+H(t+1)`, multiplication by a nonnegative velocity
cutoff which is one near the stopped region yields G=g there and
`L_k G<=L_k g`, because g is globally nonnegative at receiving velocities.

The ORIGINAL represented coefficient is then truncated below delta.
The centered second difference gives the absolute error
`C Lambda ||D_v^2G|| delta^(2-sigma)`. A positive time correction pays that
error. Its Hessian constant may depend on this fixed function because
delta is sent to zero before the structural conclusion is used. No
minimizing Pucci kernel is selected; such a selection could leave the
Hilbert class and would invalidate the argument.

The a.e. supersolution inequality holds along the actual cutoff process
because its exceptional joint base set has zero occupation. The compact
velocity support justifies the jump formula without any exterior derivative
assumption. Adding the velocity-independent time correction changes only
the transport derivative. All actual exit/overshoot payoffs retain their
nonnegative sign.

## HCA6. Growth, covering, tail iteration and the exact domain

PH1 uses the projected occupation modulus only to pay the projection of
the small complement of a high set. The lower stable intensity into the
remaining abundant velocity fibres then supplies a uniform hitting
probability. PH2's small-time even stable maximal estimate pays exit.
CB2's finite change-of-law support construction is used only for open
boxes, where the controlled small-error path is sufficient. Its bound is
uniform in the cutoff process; it is not incorrectly applied to arbitrary
measurable target sets.

These facts give CB3's entire-stack inclusion. CB4's finite doubling
chain gives a polynomial upper bound on high-cylinder radii. HHC correctly
passes delta to zero for each fixed original supersolution and finite
configuration BEFORE applying the deterministic covering recurrence.

The primary Corollary10.2 has the factor `(m+1)/m` multiplying
`(1-c mu)(|F cap Q_1|+C m r_0^sigma)`, exactly as CB5 uses. Lemma10.9's
union-of-delayed-cylinders factor is its reciprocal. The proof's stray
inverted intermediate factor does not affect the stated corollary or
CB5's independently checked recurrence. Choose m after mu, then the
comparison radius, then the level multiplier. The geometric recurrence
has a genuine contraction and a summable leakage term, yielding the
half-measure-to-late-value lower bound.

NB2's nested intervals control every exterior velocity scale. The
clipping source is estimated only on the half velocity ball and has the
explicit radial tail tending to zero as beta decreases to zero, with
beta<sigma. The extra factor1/2 in its iteration radius accounts for that
margin. The time/space/velocity localization remains strictly in the
target equation region, including when the later point approaches time1.
The full velocity strip is available at every step. The intrinsic modulus
therefore gives the stated Euclidean exponent beta/(1+sigma), and the
amplitude is bounded by the original essential solution and source norms.

## HCA7. Accepted conclusion and unresolved full target

The result is the exact requested interior estimate for every order
0<s<1 in the additional class
`k(t,x,v,w)=<b(t,x,v),c(t,w)>`, with strongly measurable bounded Hilbert
factors and constants additionally depending on their norm product R_H.
There is no remaining actual-process-existence or projected-occupation
premise for this proper-class classical theorem. Arbitrary Hilbert
dimension and arbitrary physical-time dependence of c are covered.

The Walsh family in HFA keeps lambda,Lambda fixed but forces R_H to grow
at least as a constant times sqrt(N). Consequently this theorem gives
neither uniform estimates for the unrestricted target nor a counterexample
to that target. The more general same-clock overlap / exact measurable
spatial-label exclusion problem remains open.
