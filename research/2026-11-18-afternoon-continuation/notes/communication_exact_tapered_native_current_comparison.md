# Exact comparison of the two tapered native currents after auxiliary terms are paid

**NAC30 v1, 18 November 2026. Author: /root/communication.**

This note extends ETP30's actual-minimizer dilation stability to the exact inverse-kernel mark term. Subtracting the resulting TWO EXACT identities gives a valid comparison of their total native positive currents. The two optimizing decisions remain distinct. This does not claim that a pointwise native amplification survives reoptimization.

Use the fixed-\(\delta\), early-gray taper schedule and actual laws of ETP30:
\(g=\alpha A\), \(A\to\infty\), \(A=o(\log(1/\alpha))\),
\(\eta=C_Mg\), fixed sufficiently large \(m,q\), and
\(r_f=e^{-\sigma KA}\). The normalized FQS observation is the same for both functionals. The base loss is
\[
 \ell_a(H)=c_qg^{-m}\delta^{-q}(g-H)_+^m(a_i-H)_+^q.
\]
The augmented loss adds the tapered PCM term from ETP30 (18), with any finite cutoff \(N\) fixed before the classical limit. Write \(a_0(t,y)\), \(a_1(t,y)\) for their actual constrained minimizing decisions, and \(Q=E_1-E_0\). ETP30 gives
\[
 0\le Q\le C\alpha^\chi,\qquad
 \int G|\sqrt{\ell_{a_1}}-\sqrt{\ell_{a_0}}|^2\,d\mu\,dy\le Q,
 \tag{1}
\]
with fixed \(0<\chi\le1/(2r_0)\), \(r_0>2\). All constants below are independent of finite \(N\).

## 1. The finite power expansion has controlled decision variation

For one color and one fixed real \(H\), use ETP's nonnegative expansion
\[
 \ell_a(H)=\sum_p\ell_p(a,H).
\]
Each component is indexed by its hinge power \(p\). The common normalization is suppressed temporarily.

For \(a\le g\), put \(d=g-a\), \(t=(a-H)_+\). The components are
\[
 f_k(a)={m\choose k}d^{m-k}t^{q+k},\qquad0\le k\le m.
\]
Where \(t>0\), the sum of the absolute values of their derivatives is at most the sum of the positive and negative derivative parts:
\[
 \begin{split}
 \sum_k|f_k'|
 &\le q(d+t)^m t^{q-1}
             +2m(d+t)^{m-1}t^q\\
 &\le(1+2m/q)\,q(g-H)_+^m(a-H)_+^{q-1}.
 \end{split}
 \tag{2}
\]
Here \(t\le d+t=g-H\). Where \(t=0\), all components and their derivatives vanish. The right side of (2) is \((1+2m/q)\partial_a[(g-H)_+^m(a-H)_+^q]\).

For \(a\ge g\), put \(t=(g-H)_+\). Every component
\[
 {q\choose k}(a-g)^{q-k}t^{m+k}
\]
is nondecreasing in \(a\), so the sum of its absolute derivatives is exactly the derivative of the full loss. At \(a=g\), all components except the common power \(m+q\) vanish, and the two expansions match continuously.

Integrating these bounds between any two allowed decisions yields
\[
 \boxed{\quad
 \sum_p|\ell_p(a_1,H)-\ell_p(a_0,H)|
       \le C_{m,q}|\ell_{a_1}(H)-\ell_{a_0}(H)|.
 \quad}
 \tag{3}
\]
For color one the own decision is \(\delta-a\); the same statement holds after reversing the interval. No derivative of the actual optimizing decision in physical time appears in (2)--(3).

## 2. The absolute FQS inverse-kernel bound

For each fixed power \(p\) in the finite base or augmented expansion, put
\[
 Z_p(t,z,y)=(p-1)
          \frac{L_{\rm row}G^{-1/(p-1)}}{G^{-1/(p-1)}}.
\]
FQS gives its uniform upper bound \(C/r\). Its negative part is uniformly bounded as well, so
\[
 |Z_p|\le C_{m,q}/r,\qquad r_f\le r\le1.
 \tag{4}
\]

To check the additional assertion, pair the actual \(+w,-w\) marks at normalized \(|h|\le1\). The uniformly bounded first and second logarithmic kernel derivatives bound the ABSOLUTE paired second difference of \(G^{-1/(p-1)}\), multiplied by \(p-1\), by \(C|h|^2\). Its stable integral is finite. For \(|h|>1\), each ratio minus one is at least minus one, so the negative part is bounded by \((p-1)\) times the finite large-mark mass. The positive part is the existing full-tail FQS estimate. All powers are fixed and finite. The fixed observation amplitude is included in the constant.

This proof retains the entire original mark measure and the original increment-even row.

## 3. Comparing the mark terms at the two actual decisions

The base exact inverse-kernel term is
\[
 {\cal M}_0(a)=\int dy\sum_i E[
        1_{\rm live,I=i}G\sum_p\ell_{p,i}(a,H)Z_p].
\]
Using (3)--(4) and then (1),
\[
 \begin{split}
 |{\cal M}_0(a_1)-{\cal M}_0(a_0)|
 &\le\frac C r\int G|\ell_{a_1}-\ell_{a_0}|\,d\mu\,dy\\
 &\le\frac C r\sqrt Q.
 \end{split}
 \tag{5}
\]
The second amplitude factor in the last Cauchy inequality is uniformly bounded by ETP's fixed raw moments.

The augmented component is a positive integral of tapered power-\(q-1\) hinges, with powers between \(\min(m,q-1)\) and \(m+q-1\). Its entire positive-component sum is its added particle loss. Therefore (4) and ETP's KKT estimate for that added loss at \(a_1\) give
\[
 |{\cal M}_{\rm added}(a_1)|\le C\alpha^\chi/r.
 \tag{6}
\]

Combining (1), (5) and (6),
\[
 \boxed{\quad
 |{\cal M}_1-{\cal M}_0|
       \le C\alpha^{\chi/2}/r.
 \quad}
 \tag{7}
\]

ETP's independent actual-minimizer calculation gives the same bound for the auxiliary dilation difference:
\[
 |{\cal D\!il}_1-{\cal D\!il}_0|
       \le C\alpha^{\chi/2}/r.
 \tag{8}
\]

Equations (7)--(8) compare terms of the exact identities; they do not substitute one optimizer into the derivative of the other envelope.

## 4. A valid subtraction of exact native identities

For \(k=0,1\), denote the nonnegative native current measure by
\[
 d{\cal N}_k^T=d{\cal C}_k^T+{\cal R}_k^Tdt,
\]
where the clock and all true Fenchel receiving remainders are those of that functional at its own current minimizing decision. Its exact current is
\[
 dE_k^T=d{\cal N}_k^T
       -({\cal M}_k^T+{\cal D\!il}_k^T+{\cal S}_k^T)dt-dD_k^T.
 \tag{9}
\]

Subtract (9) before making any one-sided replacement. For \(w=r_T^{-\gamma}\), \(\gamma\ge0\) fixed, integration by parts gives
\[
 \begin{split}
 \int_0^{T-r_f}w(d{\cal N}_1^T-d{\cal N}_0^T)
 ={}&[wQ^T]_0^{T-r_f}
       -\gamma\int_0^{T-r_f}r_T^{-\gamma-1}Q^Tdt\\
 &+\int_0^{T-r_f}w[
       ({\cal M}_1^T-{\cal M}_0^T)
       +({\cal D\!il}_1^T-{\cal D\!il}_0^T)
       +({\cal S}_1^T-{\cal S}_0^T)]dt\\
 &+\int_0^{T-r_f}w\,d(D_1^T-D_0^T).
 \end{split}
 \tag{10}
\]

Every term on the right tends to zero after the fixed-\(\alpha\) classical limit and then \(\alpha\downarrow0\), also after averaging \(T\) over a fixed positive interval:

- The coarse \(Q\) is exactly zero because \(K_0=0\).
- The fine and unsigned age terms are bounded by \(C\alpha^\chi(1+A)e^{C A}\).
- Equations (7)--(8) give \(C\alpha^{\chi/2}(1+A)e^{C A}\).
- The two source terms together cost \(C(\alpha/A)e^{C A}\).
- Both true middle removal secants are exactly zero. The sum of the actual opposite receiving prices is \(C\sqrt\alpha\,e^{C A}\), and both original box tails vanish first at fixed \(\alpha\).

These bounds vanish because \(A=o(\log(1/\alpha))\). In this comparison one may use any fixed \(\gamma\); an integrable inverse-kernel exponent is not needed for these particular errors because their actual \(\alpha\)-powers dominate the entire declared age window.

Thus
\[
 \boxed{\quad
 \lim_{\alpha\downarrow0}\limsup_{j\to\infty}
 \left|
 \int_{\cal T}\int_0^{T-r_f}
      r_T^{-\gamma}(d{\cal N}_1^T-d{\cal N}_0^T)\,dT
 \right|=0.
 \quad}
 \tag{11}
\]
If a classical limit of the individual currents is not chosen, interpret (11) as the displayed estimate for their signed difference at each prelimit. No separate convergence or finiteness uniform in \(\alpha\) of the two positive currents is asserted.

## 5. What (11) does and does not establish

This proves a legitimate comparison of exact native currents. It resolves, for this two-scale tapered PCM perturbation, the auxiliary-decision and inverse-kernel errors that would make an informal subtraction invalid.

At the SAME decision, the augmented particle current has its extra nonnegative clock term and extra nonnegative full receiving remainder. But (11) uses \(a_1\) for the augmented current and \(a_0\) for the base current. Small ordinary observation risk does not automatically imply stability of a possibly concentrated native work measure under that decision change.

Accordingly, the next remaining obligation is precise: prove that the desired native amplification survives this actual reoptimization, or derive another native comparison that keeps both decisions. It would be invalid to erase that distinction and infer that a positive extra current has vanishing mass from (11).

The base taper's own \(1/g\) scale remains larger than the typical slope of the paid decision-scale perturbation, as quantified in ETP30. Neither (11) nor its positive remainders remove that separate scale tradeoff.

The unrestricted research target is still unresolved.

## 6. Sources

- ETP30 v1: `20486e40ead791c69f849ca896fa73d73ca697d1`.
- ETP independent audit: `e0ad9db06e7b13cb084caa4b8133bb1b7b708fcd`.
- FQS30 v1: `39c3b06d8d93225dcef4cca9979c689f843f0c6a`.
- PCM30 v1: `9bbea091aa535bb5df6aa661aa952f50c62ba3b1`.
- FNH30 v1: `dea844896c405a7027642b6d49dd67c5190eb1f7`.

This source is new and pending independent audit.
