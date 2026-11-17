# Independent audit of narrow convex fold production and source cancellation

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: HCP26 v1,
`../notes/native_narrow_convex_fold_components_and_complete_source_cancellation.md`.
Frozen candidate blob: `a0da25ee7d7aadba43aeafb0f228624ecdaeb839`.
Verdict: **NO_GAP_FOUND at the stated near-range/original-box production
and complete signed-ledger scope.** The global defect and the native
old-parent communication flux remain unpaid.

The complete candidate was read. Its frozen CPB, GSM, FPT, WMC, and
RFO inputs were inspected in the preceding independent WMC/RFO audits,
including the exact original comparison equation and the GSM good
sender restriction. The parent co-developed the adverse hinge geometry
with the author; this reviewer did not participate in that derivation
and reconstructed all four cases independently.

## 1. Actual-row margins and the crossing case

For positive \(D_H\) beyond the selector threshold,
\(\psi\ge1-\lambda/(4\Lambda)\) gives
\(q_{\rm fold}\le5\lambda/8\). GSM's additional error at a good
sender is at most \(\lambda/8\), so
\(q_s\le3\lambda/4\le k^*-\lambda/4\). For negative \(D_H\),
the analogous calculation gives
\(q_s\ge\Lambda+\lambda/4\ge k^*+\lambda/4\).
Thus HCP3 uses the actual smooth row and the correct margin.

At a sender \(-s_0\le a<s\), put
\(D=b+c-2a\), \(P=\delta^2h_s\), and
\(J_s=D+P\ge0\). Concavity of the central fold gives \(D_H\le D\).
The four cases yield:

- If \(D\le0\) and the high-row margin applies,
  \(k^*D+q_sP=q_sJ_s+(q_s-k^*)(-D)\ge(\lambda/4)P\).
  In its complement \(|D|\le L\epsilon_{\rm sel}r\), so the
  stable lower bound on \(q_sP\) pays the same conclusion with
  the displayed integrable selector error.
- If \(D>0\) and \(P\ge0\), both terms have the favorable sign.
- If \(D>0\), \(P<0\), and both receivers are at most \(1/2\),
  then \(D_H=D\) and \(|P|\le D\). The low-row margin gives
  \((\lambda/4)|P|\); below its threshold \(|P|\) itself is at
  most \(L\epsilon_{\rm sel}r\).
- If, say, \(b>1/2\), then \(h_s(b)=0\). From \(P<0\),
  \(h_s(c)<2(s-a)\), which implies \(c>2a-s\) whether or not
  \(c<s\). Consequently
  \(D>1/2-s\), while \(|P|\le2(s-a)\le4s_0\).
  This is the load-bearing crossing estimate. It gives
  \(k^*D+q_sP\ge\lambda(1/2-s_0)-4\overline Qs_0\).
  Under HCP4 this is more than sufficient for
  \((\lambda/4)|P|\). It permits arbitrary receiving overshoots;
  the near-range restriction belongs to the sender.

Thus one may use \(c_0=\lambda/4\) in the hinge inequality after
enlarging its structural error constant. With the generator's factor
\(1/2\), \(c_1=\lambda/8\) is a valid common coefficient. If
\(a>s\), the hinge is zero at the sender, its transport derivative
vanishes, and its two receiving values give a nonnegative increment;
the actual lower row alone gives the stronger coefficient
\(\lambda/4\). No sign of \(A_qW\) was inferred from the sign of
the folded generator.

## 2. Averaged profiles and their exact scope

The profiles obtained by averaging hinges against the smooth probability
\(\rho\) are smooth, convex, nonnegative, and globally Lipschitz with
constant at most \(2/s_0\). Their values at the two bits and their
disjoint supports are exact. Their raw growth is linear, rather than
silently clipped. The absolute second increment of the average is
bounded by the average of the absolute hinge second increments, so
HCP10 follows with the same favorable coefficient and a structural
error multiplied by \(1/\bar s\).

Reflection \(W\mapsto1-W\) leaves the central folded height and the
actual selector unchanged; its comparison residual changes sign.
This proves the second component without a new row. In the gray band
the component derivative vanishes and its convex receiving term is
nonnegative. The required original equation and the near-range sender
condition remain explicit; the calculation does not control far-range
or outside-box curvature by small probability.

## 3. Natural full-tail production inequality

The source coefficients
\(a_0=B_Z\) and \(a_1=B_Z+A_Z\) are the two actual immutable
Brier losses, hence lie in \([0,1]\). Adding \(\kappa\) and subtracting
the single constant \(\kappa\) preserves the exact bit loss. The
source error is bounded by the raw near-bit error because each
\(\phi_i\) has a fixed structural Lipschitz bound.

The product rule contains
\(\phi_i(W)D_Qa_i\),
\((a_i+\kappa)A_Q\phi_i(W)\), and
\(+\Gamma_Q(a_i,\phi_i(W))\). All age/copy dependence is inside the
current coefficients; no optimizer has been refitted. The definition
of \(E_i\) gives the global algebraic inequality
\[
 A_{q_s}\phi_i\ge c_1A_i-C(h_j+\epsilon_{\rm sel})-E_i.
\]
Multiplication by \(a_i+\kappa\ge\kappa\) supplies the displayed
\(\kappa A_i\) reserve.

WMC applies to the full product measure and the error
\(\phi_i(W)-\phi_i(I)\). Its mixed and ground small-mark terms can
each be assigned a sufficiently small structural multiple of
\(\kappa A_i\). The polynomial price in \(\kappa^{-1}\) follows
directly from its radius choice. The large ground correction needs
the distinct \(g\)-weighted raw error, supplied by RFO; it is not
replaced by an \(\eta\)-weighted pointwise comparison. This proves
the deliberately nonsharp positive-power remainder in HCP16, with
the full \(\sum\theta_i E_i\) defect retained.

No small-mass argument is used on that defect. The WMC translations
would also forbid simply restricting its product measure to good
receivers. The candidate correctly records both facts.

## 4. Complete product-source cancellation

Write \(e_i=\phi_i(W)-\mathbf1_{I=i}\) and
\(\theta_i=a_i+\kappa\). Since the birth label is immutable and
\(W\) has no auxiliary-age variable,
\[
 D_Q(\theta_i e_i)
 =e_iD_Qa_i+\theta_i A_Q\phi_i+\Gamma_Q(a_i,\phi_i).
\]
In the literal source commutator, expanding its physical generator
and using
\((p-v)\nabla_x\phi_i=T_p\phi_i-T_v\phi_i\) gives exactly
\[
 \mathcal C_B[\ell_\kappa-\ell_I]
 =\sum_iE_B e_i[(p-v)\nabla_xa_i-L_Qa_i]
   +\sum_iE_B\theta_i T_p\phi_i-E_BP_\kappa.
\]
In particular the mixed \(\Gamma_Q\) has the negative sign inside
this commutator, opposite its physical sign. The first term uses
RFO's velocity-weighted error and the current polynomial test bounds.

For the second term, convex Tanaka for \(\phi_i(F_{\rm raw})\)
pays its nonnegative compensator by its endpoint difference from the
immutable value \(\phi_i(I)\), the raw drift, and raw overshoot. Its
jump square is at most \(\operatorname{Lip}(\phi_i)^2\) times the
raw square. Thus the stopped old-parent HWT proof applies with the
same exact endpoint primitive or compact-time convention. This
justifies HCP21 without inventing a new product parent.

Adding the physical and commutator identities cancels \(P_\kappa\)
and gives HCP22. Both signs reverse together on the reverse
characteristic. The algebra therefore does not produce an extra
favorable source term beyond the immutable OPJ ledger.

HCP18 is correctly stated only as a test identity for a recent law.
Its displayed source optimizer need not minimize that recent law's
risk. If an exit sink is present, its loss is evaluated at the actual
receiving state, including the age-zero sink; the identity alone does
not provide a uniform raw-loss exit estimate or a lower bound on the
surviving row.

The result supplies a real, stronger pointwise component-production
input and an exact account of why this particular substitution does
not close the old-parent flux. Both that positive input and its
limitations are accepted at the frozen scope.
