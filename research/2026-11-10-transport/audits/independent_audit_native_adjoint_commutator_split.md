# Independent audit of the native/source adjoint split

Date: 2026-11-10 UTC. Reviewer: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the stated conditional native scope.**

## Exact object audited

Source:
`../notes/native_adjoint_commutator_split_and_reference_error.md`,
version 2, Git blob
`336f1067855d825b41fab7a7dab3a2e1499d31cd`.

The source preserves version 1
`fde67f44f9eb436afd72ddd3a5098f9193614755` at
`../versions/native_adjoint_commutator_split_and_reference_error_v1.md`.
This audit binds v2, including its explicit fixed-classical-index
terminal regularization paragraph.

I read the complete v2 bytes and reconstructed the generator split,
source-count integration, boundary signs, and the reference Duhamel
formula. I also checked the relevant exact CPB, CWF, GSR and NMS
interfaces and SOT's two-time comparison. The conclusion is an
auxiliary signed decomposition, not actual overlap or target closure.

## 1. Terminal reference smoothing is sufficient for the identity

Put a=t-r. In the d=sigma=1 reference of SOT,
\[
 U^t_r(x,v)=(\vartheta_j(t,\cdot)*c_{\kappa a^2})(x+av).
\]
For the fixed classical j, \(\vartheta_j\) is bounded and globally
spatially Lipschitz: clipping is a scalar Lipschitz operation, W_j
has its own bounded spatial derivative, and eta is a probability.

The first velocity derivative is bounded by a Lip(vartheta_j).
For the second, put one spatial derivative on the Lipschitz terminal
field and one on the Cauchy density:
\[
 \|D_v^2U^t_r\|_\infty
 \le a^2\,{\rm Lip}(\vartheta_j)
                     \|\partial_xc_{\kappa a^2}\|_1
 \le C\,{\rm Lip}(\vartheta_j).
\]
Thus there is no nonintegrable inverse-age Hessian in this particular
fixed-j identity. The reference full large-mark rate is finite.
For the natural row, DOP's small-mark bounds and its O(|w|) odd
part give the usual compensated integral, and its entire large-mark
rate is bounded. Consequently both full collision generators are
integrable up to the terminal face.

These fixed-j constants justify the Ito identity or a smoothing
limit. ANS never uses them in its uniform native estimates. Passing
them unchanged through the classical limit would not be legal,
and is not done.

## 2. The extended record makes the generator subtraction literal

Before the original exit, F is the clipped current classical field.
At a velocity jump causing exit, its recorded value is the actual
receiving clip(W_j), including the overshoot location. After exit
the recorded F is frozen, while phase continues.

The reference augmented process is assigned the same record-update
rule. Its own future exit time is not declared equal to the actual
one. The phase test U is independent of the record, so its backward
reference equation remains the ordinary one. The two augmented
generators have the same transport and the same exit-record rule
when evaluated at a given extended state.

Hence, with E=U-F,
\[
 ({\cal A}^g-{\cal A}^{ref})U
 =({\cal A}^g-{\cal A}^{ref})F
   +({\cal A}^g-{\cal A}^{ref})E.
\]
After the actual exit, both generator actions on the frozen record
F vanish. Before exit, their difference is precisely
\[
 (L_q-L_{ref})f+\Gamma_q(g,f)/g(V).
\]
A continuous position exit gives no new jump in the recorded F;
the common transport cancels in the difference. The possible
nonsmooth clipping corners are handled using the centered
curvature and the native clipping-compensator formulas, first
at finite annuli. No pointwise C2 assertion about clip(W_j) is
needed at the occupied corners.

## 3. The native component uses actual work on one law

The even original and reference rows give
\[
 |(L_q-L_{ref})f|\le C{\cal A}_f .
\]
The other term is the full ground-state correction, including
the whole receiving tail. It is not merely the bounded odd
small-mark drift.

CWF controls the actual count-weighted clipped curvature; NMS
controls the actual count-weighted complete correction at
\(\alpha\Phi_\sigma(\alpha)\). The count after exit causes no
problem for this term because DF is then zero. Both quantities
are evaluated on the original actual natural trajectory.

If the start is the correlated compact-velocity RFA population,
the exact GSR density has denominator g(V_0), bounded below on
that fixed compact support. Retaining its endpoint g(V_r)
still permits the NMS cancellation. One need not falsely use
a product-start normalization for that prior. The conditional
native assumptions remain necessary: RFA's instantaneous
frozen estimates do not supply them.

The source sum in ANS5 is legitimate Tonelli:
at each intermediate r, only earlier marked sources S can
contribute, their number is at most N_r, and the set of ages u
has length at most |U|. Thus the absolute native part is bounded
by
\[
 |U|\,E^g\int_0^T N_r|DF_r|\,dr.
\]
All later sources and jumps are retained. There is no replacement
of this descendant occupation by a product receiver.

## 4. The signed residual has the stated negative orientation

For the immutable bit,
\(\ell_I(z)=I+(1-2I)z\). The actual Ito formula for U gives
terminal loss MINUS birth reference loss:
\[
 E[\ell_I(U_t)-\ell_I(U_S)]
       =E\int_S^t(1-2I)DU_r\,dr .
\]
Conditioning first on the full prebirth record is valid even
for predictable future rows. The terminal time S+u and its
reference test are then fixed for the conditional calculation.

At the actual endpoint, U_t is the SAME receiving average
\(\vartheta_j(t,X_t)\), whose source-summed loss is paid by CWF.
At birth, averaging its future reference continuation over the
new eta receiver gives exactly SOT's reference terminal loss.
SOT13 supplies a positive lower bound of order omega for its
fixed source and age windows.

Subtracting the paid DF part therefore leaves
\[
 E\sum_{S\in J}1_{act}\int_U\int_S^{S+u}
      (1-2I)DE^{S+u}_r\,dr\,du
 \le-c_0\omega+C_T\alpha\Phi_\sigma(\alpha)+o_j(1).
\]
In particular the displayed sign is NEGATIVE. ANS7 is a
necessary property of a hypothetical native extension, not
a small upper bound on an error which can be discarded.

The terminal estimate ANS8 follows from
\[
 |U_t-F_t|\le|\vartheta_j(t,X_t)-I|+|F_t-I|.
\]
The same source-count reduction pays its integral. It provides
no estimate of E at intermediate times and no estimate of its
terminal trace under a reference law.

## 5. The original equation is inserted with the correct reference exit

At each interior classical point,
\[
 TW_j+L_{k_j}W_j=g_j,\quad |g_j|\le h_j,
\]
so its reference forcing equals
\(g_j+(L_{ref}-L_{k_j})W_j\), bounded pointwise by
\(h_j+C{\cal A}_{W_j}\). There is no coefficient derivative.

For e=U-W_j the reference generator gives the NEGATIVE of that
forcing. Thus the backward representation is
\[
 e(r,z)=E^{ref}_{r,z}\left[
 e(\widehat t,Z_{\widehat t})
 +\int_r^{\widehat t}
       (g_j+(L_{ref}-L_{k_j})W_j)(s,Z_s)\,ds\right].
\]
The plus sign on the integrated forcing is correct. The time
\(\widehat t=t\wedge\tau_j^{ref}\) uses the reference process's
own first exit and its true boundary value. Neither that
boundary term nor the reference forcing occupation is bounded
by an estimate on the actual original exit merely by notation.

ANS explicitly retains these distinctions. The pointwise
comparison does not identify the two occupation measures, and
the folded selector for W does not give a curvature sign for
E. This is exactly where the present proof stops.

## Verdict and exact remaining obligation

No material gap was found in ANS1--11 within the stated
hypothetical fixed-horizon native scope, with v2's terminal
regularization and the prescribed order of limits.

The new paid statement is the entire native-field component
of the source adjoint difference, ANS5. The unresolved part is
the negative reference-error commutator of ANS7, or a sufficient
actual/reference comparison for both forcing and terminal
terms in ANS11. This audit does not supply either comparison
and does not resolve or refute the target.

Exact dependencies checked:
CPB9c264371414cff9e6206dfe9c9abb6c36147c00d;
CWF41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
NMSdd50b8948b8b2512961c1e24f83f2c74c042882b and its root audit
7046edaa8e95cac95fa1aa56986cde156482ef55;
GSR3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
DOP998d6c31f1610640cf7a01d08b6c8466d52ad052;
SOT4233cfef2560b0f52c927dea7247ef1f55dede41.

No local runtime or numerical computation was used or claimed.
