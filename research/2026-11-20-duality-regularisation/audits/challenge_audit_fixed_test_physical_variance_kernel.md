# Independent audit of the fixed-test physical-variance identity

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE FPK34 source
`notes/mollification_fixed_test_physical_variance_kernel_identity.md`,
exact blob **f871b3e9fd1011d03dd496fe453e90452a2ca0a8**, together with
the complete PMG34 source **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**.
The full-row chart FPC34 **d05b22bd34f2d9a132ad34081ee10e68aa004e40**
was authored by this reviewer; this audit is an independent check of
FPK's new signed kernel recombination, not an independent audit of
that common input. The strict-future source SFC34 was separately
reviewed in `challenge_audit_strict_future_clock_rectangle.md`.

**Verdict: NO_GAP_FOUND in the stated fixed-test, finite-classical,
bounded-cap, compensated full-row identity.** Its explicit distinction
between the physical-variance mirror and the exogenous-clock observer
is necessary. No sign or entropy coercivity is established by this audit.

## 1. Exact carrier and scalar generator

The physical Gaussian endpoint mixture is weighted by
`c_a m(theta)theta^(-1-a)dtheta`. At elapsed physical variance ell,
the raw conditional density is `gamma_ell h_(theta-ell)/m(theta)`.
The Jacobian of `(theta,s)->(q,ell)` is theta. Combining it with the
actual elapsed element theta ds gives exactly K4, with power
`(q+ell)^(-1-a)` and no surviving scalar row normalizer. Dropping
the theta bracket factor would give the wrong kernel.

For the Doob backward operator
`D=(1/2)Delta+grad log h.grad-partial_q`, both U and V are martingales.
The ordinary diffusion chain rule applied to `F(U)phi_q(V)` gives
one-half F'' times |grad U|^2, the cross term
`F'(U)(J grad U).grad_v phi`, and one-half J^2:Hess_v phi.
The explicit q dependence of the mirror subtracts `b Delta_v phi`.
Multiplication by h gives exactly K8, since h is caloric. There is
no missing drift or derivative of the frozen source row.

The Gaussian convention is the repository's heat kernel K_C, whose
covariance is 2C. Thus the covariance C+bqDD^T contributes precisely
`partial_q phi=b Delta_v phi`, consistent with K5 and K8.

## 2. Resolvent sign and both true boundaries

For R_a in K9, integrate `partial_ell gamma_ell` by parts. The lower
boundary is `-q^(-1-a)delta_0`; the integral left over is
`-partial_q R_a`. Hence K10 has the stated plus sign between
partial_q and one-half Delta. Integrating the operator
`(1/2)Delta-partial_q` against R_a gives a POSITIVE q=0 boundary
and a NEGATIVE xi=0 line source. These are exactly the two signs in K11.

The substitution t=|xi|^2/(2ell) gives K12's constant
`2^a pi^(-d/2)Gamma(a+d/2)`. At q=0, h=k, U=u and V=xi almost
everywhere, so the receiving boundary contains the literal original
k and receiving height. At xi=0, evenness gives V_q(0)=0, while
U_q(0)=P_q(k u)(0)/P_qk(0). This is the actual physical-q arithmetic
entrance, not a physical-pre height. Substituting the common compensator
c_i gives exactly K13.

## 3. Limits and the scope which must remain

At small q, the even row cancels the linear term in a smooth receiving
height, giving m_i(q)-u_i(0)=O(q). The smoothed fixed test has the same
O(q) mirror increment. Bounded receiving heights and tests control the
large-q tail. The stable receiving integral uses even second differences,
which are O(|w|^2) at the classical source. These justify the displayed
compensated ENDPOINT limits in K13.

The integrated right side is first defined by the finite-theta bridge
identity. K13 does not assert separate absolute integrability of its
matrix, height-current and convex-source pieces. This distinction is
correct: convergence of their signed sum would not prove convergence
of its pieces. The passive b=0 specialization admits a separate positive
Riesz majorant when d+sigma>2, but that is an additional argument and
does not remove this qualification from the general formula.

Holding a physical-base test fixed is legitimate in the linear SFC
tangent. Replacing it by each current optimal entropy test would create
the omitted theta/profile derivative and invalidate K7's claimed frozen
form. Likewise the physical-q mirror creates entrance covariance
C+b theta DD^T and rate m(theta)theta^(-1-a), whereas SFC deletes
C+bQDD^T at the exogenous rate. FPK explicitly retains this mismatch.

Finally the original-kernel residual k-lambda/2 is a genuine fixed full
row to which K1--K13 apply. A normalized transported-Q residual has
the extra theta-dependent Gaussian subtraction from FPC and cannot
borrow the former's fixed-row derivative identity. K5 records this
limitation accurately. No target conclusion or native matrix absorption
follows from the audited identity alone.
