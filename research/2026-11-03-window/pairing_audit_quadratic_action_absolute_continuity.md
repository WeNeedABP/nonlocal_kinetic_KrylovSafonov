# Independent audit of finite quadratic row action and absolute continuity

Date: 2026-11-03. Auditor: /root/intrinsic_pairing.
Candidate read completely:
`root_quadratic_row_action_absolute_continuity.md`,
Git blob `2a98c340aaf79e3daba612cc45794f5bede2e937`.

Verdict: **NO_GAP_FOUND in the stated proper class.**
The actual full-row hypotheses alone do not imply the required finite
quadratic action. The expected-action result is one-sided absolute
continuity/entropy, and does not assert common overlap.

## AQA1. Stopping an extended action and splicing

The action is the nonnegative predictable integral
\[
 A_t=\int_0^t\!\int (a-a_0)^2/a\,d\nu ds.
\]
It may become infinite immediately. Stopping before a level crossing
still yields a bounded action: where the accumulated integral is finite
it is continuous; a possible instant onset of infinity can be stopped
at its first time, before the subsequent divergent contribution.
The candidate's pre-stop convention or harmless \(R+1\) convention
therefore pays the bounded-action claim, including this case.

Retaining the actual process up to that stop and using independent
additive increments afterward is an explicit adapted splice.
The original process may remain as an unused background process in
the filtration. Before the stop the physical predictable row is the
original one, and afterward it is \(a_0\). No claimed original source
identity uses the spliced future. On \(A_T<R\) the two physical paths
coincide, which is exactly the coupling needed later.

If the row depends on auxiliary history that cannot be reconstructed
from the physical path alone, the phrase “finite-action physical
component” is interpreted as the physical pushforward of
\(1_{\{A_T<\infty\}}P\) on that actual augmented space.
The proof correctly uses this formulation; it need not assert that
the action is intrinsically measurable from \((X,V,I)\) alone.

## AQA2. Positivity and the true exponential martingale

With \(\theta=a_0/a^R\), its range is a fixed compact subset of
\((0,\infty)\). The compensated integrand \(\theta-1\) has quadratic
action exactly \(A^R\le R\).
Both inequalities
\[
 |\log\theta|\le C|\theta-1|,
 \qquad
 |\log\theta-\theta+1|\le C(\theta-1)^2
\]
hold on that compact range. Thus the logarithmic compensated integral
has finite quadratic variation and its correction has finite variation.
The stochastic exponential has a finite real logarithm and is strictly
positive at the terminal time.

For \(r\ge1\) or \(r\le0\), the scalar convexity remainder
\[
 \theta^r-1-r(\theta-1)
\]
is nonnegative and bounded by \(C_r(\theta-1)^2\).
The product decomposition in QAC5 has the correct sign. Its stochastic
exponential factor is a nonnegative local martingale, hence a
supermartingale; the finite-variation factor is bounded by \(e^{C_rR}\).
This proves QAC6 for every local stopping approximation.
In particular \(r=2\) gives uniform integrability of the localized
density process and therefore a true martingale with initial
conditional mean one. The initial phase and immutable label
distribution is preserved.

The finite-mark formulas pass through compensated \(L^2\) limits.
Strict positivity follows from the logarithmic representation, so the
negative powers used later have no hidden zero-density event.

## AQA3. The changed physical characteristics

Under \(Q^R=Z_TP^R\), integration by parts against compensated test
martingales gives the jump compensator \(a_0\nu\,dt\).
The only canonical drift correction is
\[
 \int_{|w|\le1}w(a_0-a^R)\,\nu(dw)dt.
\]
Its absolute integrability follows from
\[
 \int |w||a_0-a^R|\,d\nu dt
 \le
 \left(\int |w|^2a^R\,d\nu dt\right)^{1/2}
 \left(\int (a_0-a^R)^2/a^R\,d\nu dt\right)^{1/2}
 \le C\sqrt{TR}.
\]
The remaining vector integrand is odd, so that correction is exactly
zero. No first moment of the large stable tail is required.
There is no continuous velocity martingale correction.

The deterministic characteristics imply the conditional stable
Fourier increment identity. Iterating it gives independent additive
increments relative to the incoming enlarged filtration and hence
the fixed physical reference law. This does not invoke uniqueness
for a measurable state-dependent martingale problem.
The pathwise relation \(X'=V\) is preserved by the change of measure.

For \(p>1\),
\[
 E_{Q^R}Z_T^{-p}=E_{P^R}Z_T^{1-p}\le e^{C_pR}.
\]
This is the inverse likelihood moment used for the endpoint estimate;
it is not a reverse equivalence assertion for the unstopped original law.

## AQA4. Finite-action localization and expected entropy

For a physical-path event \(H\) null under the fixed additive reference,
bounded-action equivalence gives \(P^R(H)=0\). The explicit coupling
therefore gives \(P(H,A_T<R)=0\). A countable union proves absolute
continuity of the finite-action pushforward component, without an
exponential moment or a reference-law action assumption.

The sign and compensator in the logarithmic mean are also correct:
\[
 E_{P^R}[-\log Z_T]
 =
 E_{P^R}\int
     [a^R\log(a^R/a_0)-a^R+a_0]\,d\nu dt.
\]
On the structural compact coefficient interval this convex remainder
is at most \(C(a^R-a_0)^2/a^R\). Its martingale term is integrable by
the stopped quadratic action. Thus the mean is at most
\(C E_P A_{T\wedge\tau_R}\le CM\).

Relative entropy contracts under physical pushforward. The explicit
coupling also gives total variation convergence of the spliced
physical laws to the original one when \(EA_T<\infty\).
The variational formula for entropy passes the bound to the limit.
Consequently the candidate never needs a true exponential martingale
at the unbounded original action level.

## AQA5. Phase density, scaling, and concentration

The additive kinetic characteristic exponent is
\[
 c a_0\int_0^t|\eta+(t-u)\xi|^\sigma du.
\]
After \(u=tr\), positivity and homogeneity on the finite-dimensional
space of affine functions imply its lower bound by
\[
 c[t|\eta|^\sigma+t^{1+\sigma}|\xi|^\sigma].
\]
This argument is valid for \(\sigma<1\) as stated; it does not
use convexity of the power. Fourier inversion therefore gives a
bounded smooth phase density. The two frequency Jacobians give
exactly \(t^{-d-2d/\sigma}\).
An arbitrary initial phase mixture preserves the bound.

Combining the inverse likelihood \(L^p\) moment with this reference
density gives QAC10 by ordinary Hölder. Applying the same stopping
construction at horizon \(t\) justifies using \(A_t<R\) there.
Every velocity graph or velocity hyperplane over the position has
zero reference phase volume by Fubini, so it receives no finite-action
component mass.

For an event with probabilities \(m\) and \(q\), binary entropy gives
\[
 H(P\mid R)\ge m\log(1/q)-\log2.
\]
Substitution of the upper reference phase probability gives the
displayed logarithmic concentration modulus.
An independent uniformly distributed observation time retains the
same path entropy and gives the stated occupation version, with
the interval normalization included in its constant.

A logarithmic modulus is uniform integrability, not an unproved
power \(L^{1+\varepsilon}\) estimate. Two disjoint densities can
each have finite entropy relative to one reference, so the candidate
correctly refuses an expected-action overlap conclusion.
A coefficient discrepancy bounded away from zero on all sufficiently
small marks has infinite action despite arbitrarily small fixed
contrast. This preserves the proper-class boundary throughout.
