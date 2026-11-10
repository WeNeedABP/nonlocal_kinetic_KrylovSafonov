# Audit of direct clipped-curvature linear spatial fidelity

Date: 2026-11-10 UTC. Reviewer: `/root/transport_alternative`.

Candidate: `../notes/clipped_native_curvature_and_direct_linear_spatial_fidelity.md`,
frozen Git blob `78b977763852b4f062973019e640907d09d831bd`.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** The full clipped
curvature is an inherited CBRF result with its matching audit; the new
combination pays the linear receiving deficit on the unchanged original
law and then cancels its incoming weight on the ordinary FGT law. It
does not rely on DLF's removal law, and it does not pay the remaining
copied covariance or transport current.

The reviewer read the full frozen CFL and CBRF sources, fetched and read
the exact matching CBRF review, and rechecked CPB and the relevant FGT
interfaces. The reviewer authored FGT, which has its independent root
review; this provenance is disclosed. The new CFL combination was written
by root and independently reconstructed here.

## 1. The raw hypotheses pay both convex clipping clocks

Write \(f=W+p_0(W)-p_1(W)\), where \(p_0(u)=u^-\) and
\(p_1(u)=(u-1)^+\). The convex Tanaka formula for the actual stopped
raw semimartingale has the form
\[
 p_k(W_{t\wedge\tau})
 =p_k(W_0)+N_t^k+\int_0^{t\wedge\tau}p_k'(W_-)dB^W+C_k(t),
\]
with a nonnegative convexity clock \(C_k\). Its predictable jump
compensator and any continuous local-time term are both retained.
Since \(|p_k'|\le1\), the terminal positive part is bounded by the
true raw overshoot \(O\), and the initial positive part is nonnegative,
localization and expectation give
\(\mathbb EC_k(H)\le\mathbb EO+\mathbb E\operatorname{TV}(B^W)\).
These are precisely CFL1 inputs. Boundedness of the clipped field alone
would not have supplied this estimate.

For the paired jump remainders, evenness and the lower row give
\[
 dC_k\ge\frac\lambda2\int R_{k,w}\nu(dw)dt
\]
on the pre-exit occupation, with the actual receiving value at a possible
exit jump. The pointwise clipping identity is
\[
 \delta_w^2f
 =[1+p_0'(W)-p_1'(W)]\delta_w^2W+R_{0,w}-R_{1,w}.
\]
Consistent canonical corner subderivatives put its coefficient in
\([0,1]\). Thus
\(|\delta_w^2f|\le|\delta_w^2W|+R_{0,w}+R_{1,w}\), proving CFL2.
All terms on the right are integrated over the full receiving tail.
This matches CBRF6 and its independent audit, rather than replacing a
receiving overshoot by a live value or asserting a new clipping theorem.

## 2. Channel normalization and linear binary algebra are exact

CFL uses
\[
 K(v,dy)=h(v)[r(y)+r(2v-y)]dy,
\]
whose total rate is \(2h(v)\). In increment coordinates its density is
\(h(v)[r(v+w)+r(v-w)]\), so it is even. The natural-Student product
bound, together with \(h\le\epsilon r\), puts the entire channel
below the original row after one structural choice of \(\epsilon\).
It also bounds it by a fixed multiple of \(\nu\). No part is removed.

For binary \(I\), \(G_y=I+(1-2I)f_y\). Hence exactly
\[
 \int K(v,dy)G_y
 =2h(v)G_v+(1-2I)\int K(v,dy)(f_y-f_v)
 =2h(v)G_v+(1-2I)L_Kf.
\]
Evenness gives \(L_Kf=\frac12\int\delta_w^2f\,K(v,d(v+w))\).
There is no missing factor two in CFL4. Absolute curvature bounds
\(|L_Kf|\), while the live pre-exit term is bounded by
\(2\|h\|_\infty H\sup_t\mathbb E|F_t-I|\). These are paid by
CFL1--2, so the nonnegative receiving deficit in CFL5 is \(C_HD\).
No first absolute difference, source-count multiplier, or square-root
conversion has been inserted.

## 3. The ordinary FGT transform has the right receiver and endpoint factor

The original full row remains even when FGT is applied. Tilting the
initial independent product receiver by \(h/a_0\) cancels its initial
factor in the ground-state likelihood, leaving
\[
 Z_S=\frac{h(V_S)}{a_0}e^{-\int_0^S(L_qh/h)}.
\]
Its lower potential bound supplies a finite fixed-horizon upper bound.
The original field, true exit and all actual receiving values are the
same path observables under this different law.

The genuine product part \(h(v)r(y)dy\) transforms to
\(r(y)h(y)dy=a\eta(y)dy\). It therefore supplies the full reset
rate \(a\), not DLF's half-rate. The reflected part and all remaining
jumps are retained; the new full row is not being declared even.

Absolute averaging is exact for a binary tag and \(f\in[0,1]\):
\[
 |m_f-I|=\int\eta(y)|f_y-I|dy.
\]
Using \(\eta\le\|h\|_\infty r/a\) and the product part of \(K\)
then gives precisely CFL7, with no extra factor two. At every age,
retain \(h(V_t)\) in the likelihood and multiply that inequality
before taking expectations. CFL5 pays the resulting original-law
receiving integral. The same likelihood bounds the true exit probability;
the after-exit contribution is at most \(H\) times that probability.
This proves CFL8 with \(D+e\).

This is a statement about the particular classical spatial field on the
ordinary FGT law. A later ordinary posterior may use that field as a
comparison estimator, but is still the new law's own posterior. No
receiving trace of an old posterior is evaluated or identified here.

## 4. First-source and exponent restrictions are kept

For an actual first-source cohort, the native budgets must be inherited
by optional sampling of the stopped clipped label and restriction to
the original future subpath. Selecting the first source while the
pre-jump path is alive, while allowing the source itself to cause an
exit with its full product receiver, is one valid implementation.
The raw variation, curvature and overshoot then remain bounded by the
original quantities, and the selected source appears at most once.
Alternatively an already-exited history must retain its old stopped
state and be paid by its exit error. A fresh exit clock after the old
exit would not inherit these bounds. CFL explicitly excludes that
restart, consistently with the detailed DLF audit.

The linear receiving argument only needs \(M>m\). If FGT's higher
moment or full quadratic-bracket conclusions are later invoked, their
stronger stated choices of \(M\) remain necessary. CFL does not claim
those stronger conclusions for every \(M>m\).

## 5. The logarithmic face is conditional on the normalized sharp modulus

CFL9 is an additional input after the prescribed fixed-\(\alpha\)
classical limit. Under it, the DLF nearest-level-set argument applies
verbatim on this now specified ordinary FGT law. The levels
\(\varepsilon=\alpha z/[16(1+\sigma)]\) have separation at least
\(ce^{-z/4}\); the native bad-level mass is \(C/z\), and noise of
scale \(e^{-z}\) crosses the separation with exponentially small
probability. Observed time and birth coordinates remain in the
classifier. This proves CFL10 on its stated range.

Fixed-index classical smoothness does not itself give CFL9, and the
candidate does not use it that way. The true-exit and approximation
errors must first be removed in their inherited order. The resulting
same-law logarithmic face does not transfer through an unbounded
acceleration likelihood or estimate a signed covariance term merely
because it is small at its fine endpoint.

## Exact source checks

- CFL candidate: `78b977763852b4f062973019e640907d09d831bd`.
- CBRF: `research/2026-11-08-endpoint-communication/notes/native_clipped_curvature_and_relative_birth_refit.md`,
  `6f50d7b5b3974bedba713b407994f87787f7adf0`; matching independent
  review `scalar_audit_native_clipped_curvature_relative_refit.md`,
  `f203eb7d5be87333f7edfec2d4d9cf4029835f1b`. Both read in full.
- CPB: `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`; matching review
  `790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`.
- FGT: `../notes/fast_student_ground_state_native_transfer_and_jump_moments.md`,
  `fae39520f1f63fe17a4e092914784ccfa9e8b9be`; independent root review
  `e90ec477b6f2886374e38c06f4bc840e093b1900`.
- DLF: `c3c92502eb29eb6fb70f8c9886b7c8cec1a6abf7`; current review
  `4a4d475cea85b95e45e68d9ea9ccd7b097f8a49c`.

No amendment is requested. The new supported conclusion is direct linear
classical spatial fidelity on the ordinary FGT law, under the stronger
full clipped-curvature input. The target and the full current remain open.
