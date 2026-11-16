# Audit of the lower-order actual spatial decoder and native communication

Date: 2026-11-16 UTC. Reviewer: /root/challenge_geometry.

CANDIDATE_VERSION: NSC26 v1,
../notes/native_lower_order_spatial_decoder_and_native_communication.md,
Git blob a9f8fb627d8ac9aeab4627d2aeb77187749c53dc.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent written reconstruction
after the author froze the complete candidate. I authored the inherited
LOR and IFC notes, suggested the spatial-decoder/compact-ball mechanism
before this candidate was written, and communicated its prospective
birth-fiber interface. This is therefore not a fresh-context or blind
review. I independently checked the written Gaussian direction, buffer,
Duhamel, source, ground-change, and two-color inequalities below.
This review is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the uniform actual fixed-gap spatial
decoder and the complete native contradiction under a uniform NSC1
moment for the ACTUAL smooth rows; full tails, original birth fibers,
positive coarse face, and the prescribed native limit. The result does
not establish NSC1 for an unrestricted target row or for later extremal
selections, construct arbitrary measurable-row laws, give a sign to the
immutable HBT source, or resolve the exact target. Section 7's elementary
hypothesis comparisons were checked. The entire older ASV and QGS proof
chains were not independently audited here.

VERDICT: **NO_GAP_FOUND at the declared actual-row proper-class scope.**

ISSUES: no substantive issue found. The extra uniform moment is required
for the actual rows throughout the limiting sequence, exactly as stated.
It cannot be dropped or inferred from the target ellipticity bounds.
The positive coarse face and compact genuine entrance data are explicit
native inputs; this review does not replace them by arbitrary positive
total color masses.

## 1. Initial-position score and pointwise spatial regularity

Conditionally on the stable subordinator, the kinetic reference noise
has covariance
\[
 C_h=2\int_0^h
 \begin{pmatrix}(h-r)^2 I&(h-r)I\\(h-r)I&I\end{pmatrix}\,dS_r.
\]
After conjugating by \(D_h=\operatorname{diag}(hI,I)\), its quadratic
form on \((\xi,\eta)\) is twice the integral of
\(|(1-r/h)\xi+\eta|^2\). The two intervals
\([h/8,h/4]\) and \([3h/4,7h/8]\) have uniformly separated values of
\(1-r/h\). The sum of the minima of these two quadratic forms is bounded
below by a structural multiple of \(|\xi|^2+|\eta|^2\). Hence
\[
 D_h^{-1}C_hD_h^{-1}\ge
 c\min(S(I_1),S(I_2))I.
\]
The first spatial score concerns the direction \((e,0)\), not
\((he,e)\), which is the initial-velocity direction. Its conditional
squared score is at most
\(C h^{-2}\min(S(I_1),S(I_2))^{-1}\). Since the reciprocal of a minimum
is at most the sum of the two reciprocals, the exact subordinator
negative-moment formula gives expectation at most
\(C h^{-2-2/\sigma}\).

Gaussian integration by parts, first conditionally and then with
Cauchy--Schwarz, proves NSC5 for every initial point and bounded terminal
function. No spatial-density premise or exceptional initial-position
set enters. Interpolating its derivative estimate with the elementary
\(2\|F\|_\infty\) difference bound gives NSC6 with exponent
\(a_x=\gamma(1+1/\sigma)\). Its time singularity is integrable exactly
for the displayed range \(\gamma<\sigma/(1+\sigma)\).

## 2. The two-half-buffer actual Duhamel step

LOR17 applies to the existing actual field \(F_j=gU_j\), at every point,
using the uniform original-row lower-order moment. At times with at
least \(\Delta/2\) reward gap it provides the uniform velocity Zygmund
bound with
\(\ell=\min(\Delta/2,\ell_0,1)\). For an original source time
\(t\le T_1-\Delta\), all times \(t+h\), \(0\le h\le\ell\), remain in that
half-buffer region. This justifies using the same velocity bound
throughout the full spatial Duhamel integral.

Original increment evenness gives
\[
 L_{b_j}F=\frac12\int b_j(z,w)\delta_w^2F\,\nu_\sigma(dw).
\]
For \(|w|\le1\), the inequality \(|w|^\beta\le|w|^\vartheta\) gives
NSC7; on all large marks boundedness and the complete finite stable
tail suffice. This pairing is on the original row after the exact
ground conjugation. It is not incorrectly imposed on the natural row.

NLA supplies each actual smooth field and the finite individual
derivative bounds needed for the pointwise variation-of-constants
identity. Those individual bounds are absent from NSC8 and all later
constants. The spatial seminorm of the Duhamel forcing integrates as
\[
 C(1+K_\vartheta)\ell^{-\beta/\sigma}
            \int_0^\ell h^{-a_x}\,dh.
\]
The definition of \(\ell_0\) gives
\((1+K_\vartheta)\ell^{1-\beta/\sigma}\le C\), reducing this to
\(C\ell^{-a_x}\), the same order as the terminal semigroup term.
Thus NSC11 is a uniform estimate of the SAME actual field, not a
replacement semigroup or law.

The decoder is
\[
 \Theta_j=Z^{-1}\int g(v)F_j(v)\,dv.
\]
Its spatial seminorm is bounded by
\(Z^{-1}\|g\|_1[F_j]_{C_x^\gamma}\). Both \(g\in L^1\) and \(Z>0\)
are fixed. No tail division by \(g\) occurs, and the complete receiver
\(\eta=g^2/Z\) remains in the formula.

## 3. Literal receiving fidelity and the retained source coordinate

I reopened NLA Sections 1, 3, 5, and 6. The genuine first-source
cohort has its original observed birth \(S\), compact sender position,
and a product receiver. For the selected NLA choice \(r_0=r\), the
natural initial receiver is exactly \(\eta\). The normalized total
first-source mass is one fixed positive mass; no individual fiber
normalization is used to improve an error.

Before the reward, \(U_j(t,Z_t)=E^g[Y_j\mid\mathcal F_t]\), and for
each immutable bit \(I\in\{0,1\}\),
\[
 |U_j(t,Z_t)-I|=E^g[|Y_j-I|\mid\mathcal F_t].
\]
NLA19 counts the actual constant-rate reset receivers. Its compensator
is exactly
\[
 E^g\int_S^{T_1}a_*\int\eta(v)|U_j(t,X_t,v)-I|\,dv\,dt\le Cd_j.
\]
For a binary \(i\), affinity gives
\(|\Theta_j(t,x)-i|=\int\eta|U_j(t,x,v)-i|\).
This is NSC14--15 without a posterior replacement or Jensen loss.
The interval \(S+[a,b]\) lies inside the pre-reward source strip when
\(T_0+b\le T_1-\Delta\), so NSC16 follows with only the structural factor
\(a_*^{-1}\). Random birth times are retained in the integral.

## 4. Original compact path event and the natural-law lower ball

I re-read IFC1--4 and the full independent root audit
16419b906d46597c472a4c94db5d26783bde9312. Its theorem is for the
existing full original process, permits predictable feedback, and
supplies a radius-independent compact velocity path on the successful
event. The starting positions and the restricted initial velocities
here form one fixed compact. Its constants are uniform over all
retained times and ages \(c\in[a,b]\). The actual NLA original row is
available globally, so no confinement inside the unit target cylinder
is silently imposed.

At a deterministic starting velocity \(v_0\), the natural prefix
density is
\[
 \frac{g(V_{S+c})}{g(v_0)}
       \exp\!\left(-\int_S^{S+c}V_{g,j}(t,Z_t)\,dt\right).
\]
On the IFC event it is bounded below by the positive constant displayed
in NSC17--18. At these smooth stages this is the actual conservative
ground change, including its canonical drift and every large mark.
Restricting initial \(\eta\) to \(|v_0|\le R_v\) costs only a fixed
positive probability independent of the color and birth fiber.

Consequently each full natural colored fiber has
\(\mu^g_{j,i,S,c}(B_r(0))\ge c_rm_i(S)\). The proof uses an event to
lower-bound its mass and keeps all failed paths in the original
population. It conditions neither the law nor the decoder on success.
No spatial or phase density is needed. Only one fixed positive radius
is used in the contradiction; the precise IFC exponent is not essential.

## 5. Fixed error floor and why coarse overlap is the correct input

Choose \(r>0\) before all native limits with \(M_\gamma r^\gamma\le1/4\).
At each \(j,S,c\), either \(\Theta_j(S+c,0)\ge1/2\), in which case the
color-zero error is at least \(1/4\) throughout the ball, or it is below
\(1/2\), in which case the color-one error is at least \(1/4\).
The two colored lower-ball bounds therefore give NSC20.

This step does not require a positive lower bound for each individual
\(m_i(S)\), nor a common choice of paying color across times or fibers.
Both colors are summed before integration. It produces the exact
quantity \(\int\min(m_0,m_1)\,d\kappa\).

For every coarse observation that retains \(S\), the Brier risk on
fiber \(S\) is at most the loss of either constant predictor, namely
\(m_0(S)\) or \(m_1(S)\). This proves NSC22 for any finite horizon
measure of mass \(M_L\). Positive total masses of the two colors on
disjoint birth fibers would not suffice, but the claimed positive
coarse Brier face does: it supplies the lower bound \(b_*/M_L\).
This distinction is correctly preserved by the candidate.

Combining the lower floor with literal receiving fidelity gives NSC23,
uniform in the smooth index and small native error. The constants
require fixed structural entrance compact, gap, age interval, positive
coarse face, and the uniform NSC1 moment. First removing the individual
classical/reward errors at fixed \(\alpha\), and then letting
\(\alpha\downarrow0\), contradicts the fixed floor. The radius is not
shrunk after selecting the error.

## 6. Provenance and hypothesis comparisons

I checked the exact QGS statement and its quadratic-action premise,
and reopened the ASV row class and target-facing conclusion. This
review credits those older theorems at their stated scopes; it does
not re-audit their entire dependency chains.

Finite absolute residual activity implies quadratic residual activity
because the residual is bounded. Conversely NSC's example
\(b=\epsilon A(z)|w|^{\gamma_0}\), with
\(0<\gamma_0\le\sigma/2\) and
\(\vartheta>\sigma-\gamma_0\), has a finite NSC1 moment but infinite
quadratic action wherever \(A\ne0\). It correctly distinguishes the
row classes, without asserting novelty relative to every older method.

NSC1 implies the small-mark logarithmic square budget because
\[
 |b|^2|w|^\sigma\le\|b\|_\infty |b||w|^\vartheta,\qquad |w|\le1.
\]
Its finiteness also forces \(a_0\in[\lambda,\Lambda]\). Replacing only
\(|w|>1\) by \(a_0\) then gives ASV's global augmented class; the
difference in the equation of a bounded full-tail solution is a
bounded source. This supports the candidate's explicit decision not
to claim a new target regularity regime.

MOST_FRAGILE_STEP_RECONSTRUCTED: the same actual harmonic decoder has a
uniform spatial modulus on a fixed reward buffer. A single fixed ball
then forces one color to pay an error, while the original observed
birth record is retained. The coarse Brier face supplies precisely the
fiberwise color overlap needed to integrate that debit. Neither total
color mass alone nor a law conditioned on a steering event is used.

SOURCE_AND_HYPOTHESIS_CHECKS: exact NSC candidate hash verified; LOR17,
IFC1--4 and its root audit, NLA's actual initial transform and NLA19,
the original/full natural ground identity, and the two older stated
proper-class premises were inspected as specified above. All outputs
remain conditional on the uniform actual-row NSC1 premise.
