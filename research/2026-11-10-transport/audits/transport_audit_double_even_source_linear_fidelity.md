# Audit of double-source removal and linear spatial fidelity

Date: 2026-11-10 UTC. Reviewer: `/root/transport_alternative`.

Candidate: `../notes/double_even_source_removal_and_linear_spatial_fidelity.md`,
frozen Git blob `c3c92502eb29eb6fb70f8c9886b7c8cec1a6abf7`.

**Verdict: NO_GAP_FOUND in the stated auxiliary theorem, under the explicit
stopped-field input DLF1, and in the conditional classifier consequence
under DLF12.** The ordinary un-stopped posterior uses the error parameter
\(D+e\), as already displayed for the spatial risk in Section 4. The
first-source application must retain the original exit convention; a
valid optional-sampling implementation is reconstructed in Section 7
below. No high-reset limit, spatial minorant or target theorem is audited.

The reviewer read the complete frozen DLF, the complete CPB source and
its matching review, and the relevant exact source/cohort and channel
statements. The reviewer authored FGT; its independent root audit is
listed below. This is an independent review of DLF's new removal and
linear-fidelity argument, not a claim of independent authorship or a
second independent review of FGT itself.

## 1. Double reservation is genuine and preserves evenness

In increment coordinates, the channel density is
\[
 K(v,d(v+w))=\frac{h(v)}2[r(v+w)+r(v-w)]dw.
\]
It is even in \(w\), positive, and has total rate \(h(v)\). Since
\(h(v)\le\epsilon r(v)\), the elementary natural-Student product
bound gives \(K(v,d(v+w))\le C\epsilon\nu(dw)\): at least one of
\(|v|\), \(|v+w|\) is at least \(|w|/2\), and the other Student
factor is bounded. The reflected summand is identical after replacing
\(w\) by \(-w\).

Choose \(\epsilon\) so that \(2K\le(\lambda/2)\nu\). Two disjoint
marks with this same density then fit below the original physical row.
After deleting the first one, the remaining full row is even, lies below
the old upper bound and is at least \(3\lambda/4\), hence certainly
at least \(\lambda/2\). The second reserved copy is still present.
This is a full-tail channel estimate, not a compact-mark truncation.

## 2. The removal likelihood is normalized and changes the correct drift

Let \(N_K\) count the first reserved mark, with predictable intensity
\(h(V_c)\). The process
\[
 L_c=e^{\int_0^c h(V_a)da}1_{\{N_K(c)=0\}}
\]
is the stochastic exponential for deleting that finite channel. Its
local martingale equation follows directly from the counting compensator.
On a fixed horizon it is bounded by \(e^{H\|h\|_\infty}\), so it is a
true mean-one martingale, conditional on the initial tagged phase as well.
The initial product law is therefore unchanged. Multiplicative
factorization at stopping times gives the common residual Markov family
with row \(q^-=q-K/\nu\).

Because the original predictable finite variation \(B\) is continuous,
the martingale jump at a marked velocity jump equals the actual jump
of the stopped field. Before the true exit this is
\(f(t,X,y)-f(t,X,V)\), including its actual receiving value if the
jump exits. Deleting its compensator consequently subtracts
\(\int K[f(y)-f(V)]dc\) from the old drift, which is exactly DLF4.
The drift sign is correct. At an exit jump the stopped stochastic
integral uses the predictable indicator through the exit; replacing
that indicator by the strict pre-exit one in its \(dc\)-compensator
does not change the integral.

The new local martingale is a true martingale. Indeed the field is
bounded, the old \(\operatorname{TV}(B)\) remains integrable under
the bounded likelihood, and the total variation of the newly removed
bounded-field drift is at most \(H\|h\|_\infty\). Thus its pathwise
supremum has an integrable majorant. No velocity first moment is needed
for this bounded-field calculation, even when the finite receiver itself
has an infinite first absolute moment.

## 3. The linear receiving-deficit identity is exact

For binary \(I\),
\(G=|F-I|=I+(1-2I)F\). This is an affine identity, so no Tanaka
remainder or square-root conversion occurs. With \(k=h(V)\) before
exit and zero afterwards, DLF4 gives
\[
 dG=dN+(1-2I)dB+kG\,dc-\int K(V,dy)G_y\,dc.
\]
Set \(A_c=e^{-\int_0^c k_a da}\). Product differentiation cancels
the \(kG\) term, leaving
\[
 A_HG_H+\int_0^H A_c\int K(V_c,dy)G_y(c)dc
 =G_0+\int_0^H A_c\,dN_c
        +\int_0^H A_c(1-2I)dB_c.
\]
The martingale integral has zero expectation: \(A\) is bounded with
bounded variation, and integration by parts bounds it by an integrable
multiple of the supremum of the preceding true martingale. The terminal
deficit is nonnegative. Since \(e^{-H\|h\|_\infty}\le A_c\le1\),
the original initial error and transferred old variation prove DLF5.

Stopping the same identity at any bounded age \(S\) gives
\(\mathbb E^-G_S\le C_HD\). Also
\[
 |f(t,X,y)-f(t,X,V)|\le G_y+G_c
\]
before exit, so the removed-channel drift has total variation bounded
by the paid receiving deficit plus
\(\|h\|_\infty\int_0^H\mathbb E^-G_cdc\). This proves DLF6.
The original exit event is the same path event under both laws and has
probability at most \(e^{H\|h\|_\infty}e\).

## 4. The second source and the ground-state normalization are correct

The row \(q^-\) meets FGT's original even stable hypotheses. Its
ground-state potential \(L_{q^-}h/h\) has the required uniform lower
bound. Replacing the birth receiver by \(r_0h/a_0\) cancels the
initial factor in the multiplicative likelihood, giving exactly
\[
 Z_S=\frac{h(V_S)}{a_0}e^{-\int_0^S(L_{q^-}h/h)}.
\]
It is uniformly bounded on the fixed horizon for all bounded stopping
ages. The field and exit observable have not changed, but their laws have.

The product half of the remaining reserved copy is
\(h(v)r(y)dy/2\). Its transformed density is
\(r(y)h(y)dy/2=(a_*/2)r_h(y)dy\), a genuine constant reset.
The deleted first copy is not reused in this statement. The reflected
half of the surviving copy and every other physical mark remain.

If the later use requires FGT's quadratic bracket, its stronger stated
choice of \(M\) must be imposed; DLF's linear estimate itself does not
need that bracket. Moreover the ordinary phase posterior after exit
uses \(D+e\), not just \(D\): the phase estimator \(f\) and stopped
field \(F\) agree only before exit. Testing an ordinary posterior by
\(f\) gives the required risk bound with that error. FGT then rebuilds
its own changed-law posterior and receiving trace. No old/new trace
identification or unchanged decomposition of \(F\) after the ground-state
transform is needed for DLF11.

## 5. The incoming weight cancels without changing the receiver

Because \(f\in[0,1]\) and \(I\) is binary,
\[
 |m_f(t,x)-I|=\int r_h(y)|f(t,x,y)-I|dy.
\]
Using \(r_h\le\|h\|_\infty r/a_*\) and retaining only the product
half of the deleted even channel gives exactly
\[
 h(v)|m_f(t,x)-I|
 \le\frac{2\|h\|_\infty}{a_*}
          \int K(v,dy)|f(t,x,y)-I|.
\]
At each deterministic age, use the density \(Z_c\) rather than
discarding its endpoint \(h(V_c)\). Its exponential factor is bounded
by the lower potential estimate. Integrating the displayed inequality
under \(P^-\) and using DLF5 proves the pre-exit part of DLF11.
The after-exit part is at most \(H\) times the bounded-likelihood
transfer of the same exit probability. This proves the full
\(C_H(D+e)\) bound for the particular classical spatial field.

The removed channel need not be present in the new law for this estimate:
its receiving deficit was proved by the exact drift-removal identity.
Its values are the pointwise classical receiving values, not an arbitrary
extension of a posterior to an off-occupation receiver. The surviving
second channel supplies the distinct constant reset used later.

## 6. The conditional logarithmic trace estimate has the stated range

Under DLF12, two opposite level sets have separation at least
\[
 d_\epsilon
 =e^{-(1+\sigma)C_1}(1-2\epsilon)^{(1+\sigma)/\alpha}
 \ge e^{-(1+\sigma)C_1-4(1+\sigma)\epsilon/\alpha}
\]
for \(\epsilon\le1/8\). The last inequality follows from
\(\log(1-2\epsilon)\ge-4\epsilon\) on that interval.
If the actual point lies in its own level set and the added displacement
is less than \(d_\epsilon/3\), nearest-set classification is correct.
The probability of failing the first condition is at most
\(C\alpha/\epsilon\). Empty level sets cause no exception: a point
whose own set is empty necessarily belongs to this already paid event.
The closed sets have a measurable distance classifier because the field
is continuous in space and jointly measurable in its observed parameters.

With \(\epsilon=\alpha z/[16(1+\sigma)]\), the imposed
\(\alpha z\le1+\sigma\) actually gives \(\epsilon\le1/16\).
The separation is at least \(c e^{-z/4}\), whereas the Gaussian scale
is \(e^{-z}\). Its first absolute moment bounds the tail by
\(Ce^{-3z/4}\). Thus the error, and hence the binary Bayes risk, is
\(C/z\) for \(z\ge z_0\). Observed age and birth time determine the
physical time used in the field, so no time averaging hides a label.

The normalized prefactor \(e^{C_1\alpha}\) is essential. A fixed
prefactor greater than one would insert an \(e^{-c/\alpha}\) separation
cost and would not give this conclusion on the same range. DLF states
its normalized modulus as an additional hypothesis and explicitly
retains the fixed-\(\alpha\) classical limit. This review does not
upgrade arbitrary fixed-index smoothness to that hypothesis.

## 7. A valid first-source realization of DLF1

The conditional theorem starts from DLF1. For a concrete CPB application,
one can select the first product-source event in the birth strip while
the **pre-jump** path is still before its original exit. Allow an exit
caused by that very source jump, with its full overshooting receiver.
The predictable survival indicator depends on the incoming history,
so the post-source velocity still has the full product receiver \(r_0\).
This selection removes at most the original small exit probability from
the unrestricted first-source mass.

Let \(S\) be that source time. The original stopped binary deficit has
the affine martingale identity, so optional sampling yields
\(\mathbb E[1_{\{S\ {m selected}\}}|F_S-I|]\le C D_0\).
The subsequent variation up to \((S+H)\wedge\tau\) is a subintegral
of the original stopped variation, with no event-count multiplier:
there is at most one selected source. Strong Markov continuation and
optional sampling give the shifted true martingale on this finite cohort.
Since \(S\le\tau\), the shifted stopped field is exactly the same
classical field stopped at the same original exit. These facts prove
DLF1 with the inherited budget, up to its stated structural constants.

An alternative is to carry the original already-exited flag and stopped
history and pay its \(e\) contribution explicitly. What is not justified
is to choose a source after the old exit, restart a new exit clock there,
and charge the resulting later work to the original pre-exit variation.
The candidate says its cohort input must be checked and does not make
that invalid restart. Any concrete application should state which of
the valid conventions it uses. Full receiving tails and an exiting
source overshoot are retained in the first convention above.

## Exact inputs and remaining scope

Read or previously reconstructed at their matching versions:

- CPB: `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`; matching audit
  `receiving_trace_audit_classical_prelimit_bridge.md`, blob
  `790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`.
- DCA: `research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md`,
  blob `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, for the actual
  first-source product, immutable observed birth time and buffered horizon.
- ERN: `research/2026-11-09-signed-current/notes/even_refreshed_risk_native_faces_and_transport_ledger.md`,
  blob `925e0cfa0a573dad110e80a968e440b4c627c9c2`; matching audit
  `a39b9b806f9d56df3368b8fb95866321768248f6`. Its product/reflected
  domination was rechecked directly in Section 1 of this review.
- FGT: `../notes/fast_student_ground_state_native_transfer_and_jump_moments.md`,
  blob `fae39520f1f63fe17a4e092914784ccfa9e8b9be`, and independent
  root audit `e90ec477b6f2886374e38c06f4bc840e093b1900`.

The audit verifies the new linear receiving-deficit mechanism on its
specified successive laws. It does not prove a uniform high-reset
trace, commute the native and zero-noise limits, or resolve the target.
