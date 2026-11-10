# The native part of the source adjoint commutator is paid

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **ANS**.
Status: incremental exact split of SOT's adjoint gate; independent audit
requested. Version 2. The remaining reference-error commutator is not estimated.
Version 1 fde67f44f9eb436afd72ddd3a5098f9193614755 is preserved at
versions/native_adjoint_commutator_split_and_reference_error_v1.md.
Version 2 only spells out terminal regularization at a fixed classical index.

This records what the actual CPB equation and folded comparison DO pay
in SOT21. The calculation retains the actual source births, full future,
and extended true-exit record. It does not substitute a reference
occupation for the native one.

## 1. Fix the exact two generators and the observed terminal field

Use SOT's source window J, age window U, active subpopulation, and actual
natural law. Let
\[
 \vartheta_j(t,x)=\int\eta(v)f_j(t,x,v)\,dv,\qquad
 f_j=\operatorname{clip}_{[0,1]}W_j .
\]
For a selected source time S=s and an age u in U, put t=s+u and
\[
 U^t_r(z)={\cal P}^{\rm ref}_{r,t}\vartheta_j(t,\cdot)(z),
              \qquad s\le r\le t ,
\]
where the reference is exactly SOT's complete additive stable process.
The newly sampled source velocity is eta in BOTH initial expectations.
Write
\[
 {\cal D}_r={\cal A}^g_r-{\cal A}^{\rm ref},\qquad
 (\partial_r+{\cal A}^{\rm ref})U^t_r=0 .
 \tag{ANS1}
\]
The full actual natural row, including odd compensated action and all
large marks, is in A^g. Both phase generators have the same transport
v.partial_x.

At fixed j, vartheta_j is bounded and spatially Lipschitz. Positive
backward age smooths it. In SOT's d=sigma=1 setting, the integrated
Cauchy noise has scale proportional to (t-r)^2, so
||D_v U||_infinity <= (t-r)Lip(vartheta_j) and
||D_v^2 U||_infinity <= C Lip(vartheta_j).
The second estimate follows by placing one spatial derivative on the
kernel and one on the Lipschitz terminal function. The full large-mark
rates of the reference and natural generators are finite. Thus the
collision terms are integrable up to the terminal face at each fixed j.
One may equivalently smooth the terminal field and then pass to it.
These finite-j derivative constants justify identities only; they are
not inserted into any uniform native estimate below.

The stopped native field F_j is a function on the extended record:
before its original exit it equals f_j(r,Z_r); after that exit its
value is frozen. Extend the reference phase process with the SAME
rule for recording a field exit and then freezing its recorded value.
This is a reference generator on an augmented state, not a change of
the actual exit. U^t is independent of that extra record, so ANS1 is
unchanged. On the actual trajectory set
\[
 E^t_r=U^t_r-F_j(r).
\]
Linearity of the two augmented generators gives
\[
 {\cal D}U^t={\cal D}F_j+{\cal D}E^t .                \tag{ANS2}
\]
At a true exit-causing velocity jump, both generators use the actual
receiving clipped W_j value. After the exit, D F_j=0 on the frozen
record. No unstopped classical drift is introduced after that time.

## 2. The entire native-field part is small on the required source sum

Before exit, in the symmetric-cutoff sense,
\[
 {\cal D}F_j
    =(L_{q_j}-L_{\rm ref})f_j+
                \frac{\Gamma_{q_j}(g,f_j)}{g(V)} .
 \tag{ANS3}
\]
The transport cancels. Since the original q_j and the reference row
are even and bounded stable rows,
\[
 |(L_{q_j}-L_{\rm ref})f_j|\le C{\cal A}_{f_j}.
\]
The second term in ANS3 is the COMPLETE natural Doob field correction,
not only its small-mark drift.

CWF pays the count-weighted clipped curvature; NMS pays the same
actual ground-state correction with rate alpha Phi_sigma(alpha).
All fields, rows and count records in these estimates are the native
ones. Hence
\[
 E^g\int_0^T N_r|{\cal D}F_j(r)|\,dr
     \le C_T\alpha\Phi_\sigma(\alpha)+o_j(1).         \tag{ANS4}
\]
This can first be proved at finite mark cutoffs and then passed using
the absolute centered curvature and the NMS product bound. It does
not require pointwise C2 regularity of the clipped field at its corners.

Campbell/Tonelli supplies the useful exact consequence
\[
 \begin{split}
 E^g\sum_{S\in J}1_{\rm act}\int_U
       \int_S^{S+u}|{\cal D}F_j(r)|\,dr\,du
 &\le |U|\,E^g\int_0^T N_r|{\cal D}F_j(r)|\,dr\\
 &\le C_T\alpha\Phi_\sigma(\alpha)+o_j(1).
 \end{split}                                                       \tag{ANS5}
\]
At each intermediate time r, eligible earlier sources are a subset
of those counted by N_r. This is a paid source-descendant work bound,
with no new occupation domination premise.

The asserted native input is exactly the hypothetical fixed-horizon
extension input in SOT17. It is not supplied by RFA's frozen deficits.
For an original correlated compact-velocity start, the same work transfer
uses the bounded per-state GSR likelihood; a product-start cancellation
must not be asserted for that initial law.

## 3. Exact sign and size of the unpaid remainder

For fixed immutable bit I, let ell_I(v)=I+(1-2I)v.
It is nonnegative on[0,1]. Ito's formula for U^t under the actual law
gives, for each actual source and age,
\[
 E^g[\ell_I(U^t_t)-\ell_I(U^t_S)]
   =E^g\int_S^{S+u}(1-2I){\cal D}U^t_r\,dr .
 \tag{ANS6}
\]
The identity is conditional on the source's full prebirth record and
then integrated by Campbell. Later sources remain in the actual
generator; they are not erased.

At t=S+u, U^t_t=vartheta_j(t,X_t). The summed terminal loss is at most
the CWF count-weighted spatial loss, hence O(alpha)+o_j(1).
At birth, the expectation of ell_I(U^t_S) is exactly the additive
REFERENCE terminal loss from the actual spatial source m_i(s) and
the fresh receiver eta. SOT13 and its common-part argument therefore
give a lower bound c a|J||U|omega for its integral over s,u.

Combining ANS2,5,6 yields the necessary residual inequality
\[
 \boxed{\quad
 E^g\sum_{S\in J}1_{\rm act}\int_U\int_S^{S+u}
       (1-2I){\cal D}E^{S+u}_r\,dr\,du
 \le-c_0\omega+C_T\alpha\Phi_\sigma(\alpha)+o_j(1).
 \quad}                                             \tag{ANS7}
\]
The constants include the fixed source rate and windows. Thus on a
diagonal with alpha Phi_sigma(alpha)=o(omega), a hypothetical native
extension would have to generate a NEGATIVE reference-error
commutator of order omega. The native-field component cannot supply it.

Also, its actual terminal error is small:
\[
 E^g\sum_{S\in J}1_{\rm act}\int_U
       |E^{S+u}_{S+u}|\,du
 \le E^g\int_0^T N_t
       (|\vartheta_j(t,X_t)-I|+|F_j(t)-I|)\,dt
 \le C_T\alpha+o_j(1).                              \tag{ANS8}
\]
This is not a claim that E is small at intermediate times or under
the reference law. ANS7 is a necessary mechanism, not a contradiction:
its left side has not been bounded below by a smaller error.

## 4. What CPB's pointwise equation gives, and where its measure changes

Inside the original classical box, CPB5 gives an even comparison row k_j:
\[
 TW_j+L_{k_j}W_j=g_j,\qquad |g_j|\le h_j .
\]
Therefore the reference forcing of the RAW classical field satisfies
\[
 (\partial_r+{\cal A}^{\rm ref})W_j
   =g_j+(L_{\rm ref}-L_{k_j})W_j,\qquad
 |(\partial_r+{\cal A}^{\rm ref})W_j|
        \le h_j+C{\cal A}_{W_j}.                    \tag{ANS9}
\]
This is pointwise and involves no derivative of k_j.

For the raw difference e=U^t-W_j, the reference equation is consequently
\[
 (\partial_r+{\cal A}^{\rm ref})e
      =-[g_j+(L_{\rm ref}-L_{k_j})W_j] .
 \tag{ANS10}
\]
Duhamel along the reference process, stopped at its OWN first exit from
the comparison box, reads
\[
 e(r,z)=E^{\rm ref}_{r,z}
   \left[e(\widehat t,Z_{\widehat t})
       +\int_r^{\widehat t}
            [g_j+(L_{\rm ref}-L_{k_j})W_j](s,Z_s)\,ds\right],
 \quad \widehat t=t\wedge\tau_j^{\rm ref}.
 \tag{ANS11}
\]
This formula retains its true reference boundary value. That exit is
not the actual original path's exit record.

The absolute forcing in ANS11 is indeed h_j+C A_W, but it is now
integrated against REFERENCE descendants. CPB/CWF control the same
work against the ACTUAL occupation. Their pointwise equation alone
does not compare those two measures. Likewise ANS8's actual terminal
error is not an estimate of the reference terminal term in ANS11.
Any treatment of the reference boundary must keep it separately;
it cannot be deleted by citing the actual exit estimate.

The folded comparison selects q_j from delta_w^2 min(W_j,1-W_j).
It gives coercivity for W_j and its clipping remainders on that chosen
law. It gives no sign for delta_w^2 E^t and no domination of the
reference forcing measure. Applying its negative-curvature sign
to E^t would change the field for which the row was selected.

## 5. Exact remaining action

ANS5 is a genuine paid part of the source adjoint comparison.
ANS7 locates the required unestimated contribution, with its correct
sign and scale. ANS9--11 show that inserting the native pointwise
equation does not remove the occupation mismatch.

A closing argument must now bound the two colored reference-error
commutators strongly enough to contradict ANS7, or prove an appropriate
actual/reference occupation comparison for the forcing and terminal
terms in ANS11. No such assertion is supplied here. No actual source
overlap or target resolution is claimed.

Exact sources:
SOT4233cfef2560b0f52c927dea7247ef1f55dede41 and audit
256a89b530804e9d48959ec4e0084e61dcb622b3;
CPB9c264371414cff9e6206dfe9c9abb6c36147c00d;
CWF41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
NMSdd50b8948b8b2512961c1e24f83f2c74c042882b;
GSR3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
All source/age and exit conventions remain those of these exact files.

Written and preserved through the functioning GitHub connector after
the local executor outage. No local numerical computation is claimed.
