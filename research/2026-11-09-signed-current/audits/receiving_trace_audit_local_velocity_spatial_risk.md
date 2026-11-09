# Audit of local high-velocity occupation and physical spatial risk

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.

CANDIDATE_VERSION: `notes/local_high_velocity_occupation_and_spatial_risk.md`, blob `95e55f1f376c6c09b45a84e560550b4e779a189e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker read and reconstructed the complete note. This reviewer had independently suggested the expanding receiver ball and the OST first-block refinement before the root supplied the distinct bounded-Dynkin-test proof. That contribution is disclosed; this is additional scoped scrutiny, not formal verification or a wholly uninvolved review.

SCOPE_CHECKED_AND_NOT_CHECKED: the actual-law local velocity tail, its localization for every stable order, posterior trace averaging, risk projection, parameter optimization, and stated limitations are checked. OPRT's common-family trace theorem is used at its frozen version; native existence and common-family construction are not re-proved here. No copied current, spatial density, common overlap, or target Hölder estimate is checked.

VERDICT: NO_GAP_FOUND in the written auxiliary scope.

## 1. Dynkin test, including sigma at most one

For the positive coordinate test
\(\Phi=R^{-1}\zeta(e\cdot x/A)\chi(e\cdot v/R)\), the transport derivative is
\((e\cdot v)(AR)^{-1}\zeta'\chi\). It is nonnegative globally because
\(\chi=0\) when \(e\cdot v\le R/2\), and is at least \(c/A\) on the stated
slab with \(e\cdot v\ge R\). The boundedness, monotonicity and cutoff
conditions listed in the source are enough; the sign of \(\zeta\) itself is
irrelevant to this transport sign.

Even pairing gives
\(|\delta_w^2\Phi|\le C R^{-1}\min(|w|^2/R^2,1)\). Its stable integral is
\(C R^{-\sigma-1}\) for the entire range \(0<\sigma<2\). The first-derivative
compensation is zero on symmetric finite annuli by evenness, and the small
jump limit is square integrable. No first absolute moment is used.

At exits of increasing phase balls, the true postjump value of \(\Phi\) is
bounded, and the collision term has the displayed uniform bound. The exit
times increase to \(T\), indeed eventually equal \(T\) pathwise once the ball
contains that càdlàg sample path. Thus both true endpoint values converge by
bounded convergence, the collision integral by dominated convergence, and
the nonnegative transport integral by monotone convergence. This justifies
LHV8 and proves its integrability rather than presuming it for \(\sigma\le1\).

The face bounds use the weak-critical velocity tail at both \(0\) and \(T\).
Its truncation/Doob proof remains valid for history-dependent even rows and
the stated initial tail. Changing to negative coordinate directions and
using \(|V|>R\Rightarrow |V_j|>R/\sqrt d\) produces the full vector bound;
fixed small threshold ranges are absorbed in the structural constants.

## 2. The receiving version under an ordinary spatial marginal

Disintegrate ordinary occupation as
\(dt\,\mu_t^X(dx)\,\mu_{t,x}(dv)\). For a measurable time-space-velocity set
\(A\), the sum of all cutoff receiving measures vanishes on \(A\) exactly
when, for ordinary \((t,x,v)\),
\[
\int \mathbf1_A(t,x,v')q(t,x,v,v'-v)|v'-v|^{-d-\sigma}dv'=0.
\]
The strictly positive row implies that this is equivalent to the fiber
\(A_{t,x}\) being Lebesgue-null, since the excluded singleton \(v'=v\)
is null. Conversely any positive-Lebesgue fiber is seen by a positive
cutoff jump from every incoming velocity for some cutoff. This proves the
stated equivalence of null sets with \(dt\,\mu_t^X(dx)dv'\), without asserting
that ordinary phase occupation has a density or that the uncut receiver
pushforward is sigma-finite. The weighted cutoff construction in OPRT is
sufficient. Therefore \(g_R\) is independent of arbitrary trace values
outside the receiving support, modulo ordinary spatial occupation.

On \(|v|\le R\), every \(v'\in B_R\) has distance at most \(2R\), so Jensen
and the lower kernel bound give the coefficient
\(C R^{d+\sigma}/|B_R|=C R^\sigma\). This reconstructs the dimension
cancellation in LHV12.

## 3. Risk decomposition and optimization

The position posterior minimizes squared error among functions of \(X_t\).
Conditional orthogonality at the full phase, with the same spatial cutoff,
gives
\[
\mathbb E[1_{|X|\le A}(I-g_R)^2]
=\mathbb E[1_{|X|\le A}b(1-b)]
 +\mathbb E[1_{|X|\le A}(b-g_R)^2].
\]
The first term is at most \(r(t)\); split the second at \(|V|=R\), use
LHV12 inside and the loss bound one outside. This gives exactly LHV14.

Balancing \(R^\sigma E_T\) and \(ABR^{-\sigma-1}\) gives
\(R=(AB/E_T)^{1/(2\sigma+1)}\) and the exponent
\((\sigma+1)/(2\sigma+1)\). The separate handling of \(E_T=0\) and
\(E_T>AB\) is valid. For fixed box and native \(E_T,r\le C\delta\), this
exponent exceeds one half throughout the permitted stable range.

The global-tail calculation is also correct: adding only \(CA^{-\sigma}\)
and optimizing the box radius yields \(A\asymp\delta^{-1/(2\sigma)}\) and
returns exponent one half. Thus no global rate improvement is concealed in
the local theorem.

## 4. Source and hypothesis checks

LHV1--3 need no lower ellipticity or Markov property. LHV10 onward require
OPRT's common pointwise family and its actual state row, plus a positive
lower bound. The initial weak-critical tail is explicit and is not inferred
from an arbitrary subcritical moment. Compact initial support is a sufficient
native special case. The citations to OST, RTC and QVE correctly retain prior
global results and identify the narrower local gain.

MOST_FRAGILE_STEP_RECONSTRUCTED: localization of the nonnegative transport
term is legitimate without \(\mathbb E|V_t|<\infty\), because both bounded
faces and the uniformly bounded collision contribution converge before
monotone convergence is used for transport. The receiving-null-set argument
also uses the full lower row and all cutoffs, rather than ordinary phase
absolute continuity.

ISSUES: no material gap found. Applying the local risk estimate inside a
copied-current rectangle still creates its real spatial transport/boundary
flux, as the candidate states. That remaining flux cannot be deleted on the
basis of this audit.
