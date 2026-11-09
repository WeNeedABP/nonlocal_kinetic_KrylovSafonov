# Ballistic binary Fisher: a paid fine face and the full temporal ledger

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: BBF.
Status: **proved observation bound and exact temporal identities; closure open**.
Independent audit requested.

The ballistic covariance suggested by /root gives a positive binary
Fisher potential with a uniform native fine face. Its moving-direction
derivative has the desired spatial Fisher term. The remaining
color-minus-total Hessian, coefficient, and outer-source terms must all
be retained. In addition, the resulting uncertainty has the sign
`Risk minus Fisher`, so FPRC's positive `Risk plus potential` criterion
cannot be invoked without a different argument.

## 1. A Gaussian observation lemma with no source-density hypothesis

Let I be a binary tag, let Z be any phase-valued random variable jointly
distributed with I, and let G be an independent centered Gaussian of
covariance 2K, where K is strictly positive. Observe O=Z+G. Write P_i
for its two colored densities, P=P0+P1, u=P1/P, and U=u(1-u). Define

\[
\rho=\int P U,\qquad
\mathcal F_B=\int P\frac{(\nabla u)^TB\nabla u}{U},
\quad B\succeq0.
\tag{BBF1}
\]

The zero-color values are interpreted by continuity. Then

\[
\boxed{\quad
\mathcal F_B\le8\operatorname{tr}(BK^{-1})
\rho\log(e/\rho).
\quad}
\tag{BBF2}
\]

This is a full-phase bound for arbitrary source measures, without a
moment or absolute-continuity assumption on Z. In particular it applies
when the original phase law is singular.

To prove it, let
\(S=-\tfrac12K^{-1}G\), the Gaussian observation score. Conditional
differentiation gives

\[
\nabla u=U\{E[S\mid I=1,O]-E[S\mid I=0,O]\}.
\tag{BBF3}
\]

Conditional Cauchy--Schwarz and \(|a-b|_B^2\le2|a|_B^2+2|b|_B^2\)
therefore give

\[
\mathcal F_B\le2E[W S^TBS],\qquad
W=|I-u(O)|\in[0,1],\quad E W=2\rho.
\tag{BBF4}
\]

Put \(m_B=E[S^TBS]=\tfrac12\operatorname{tr}(BK^{-1})\).
If m_B=0 the assertion is immediate. Otherwise the Gaussian quadratic
form satisfies

\[
E\exp(S^TBS/(4m_B))\le e^{1/2}.
\tag{BBF5}
\]

Indeed, if its nonnegative Gaussian quadratic-form eigenvalues are
lambda_j, they sum to m_B, and
\(-\frac12\sum_j\log(1-\lambda_j/(2m_B))\le1/2\).
Weighted Jensen applied with the probability weight W/(2rho) yields

\[
E[W S^TBS]
\le8m_B\rho\{\tfrac12+\log(1/(2\rho))\}.
\tag{BBF6}
\]

Combining BBF4 and BBF6 proves BBF2. The bound at rho=0 follows by
continuity. This argument does not assume independence of W and S.

The logarithm is a genuine feature of this general observation bound.
For two equally weighted Gaussian observations of atoms at +/-a with
variance v, \(u'(x)=2aU(x)/v\), and
\(\mathcal F_{v/2}=2a^2\rho/v\). As v/a^2 tends to zero,
\(\log(1/\rho)\) has leading order a^2/(2v).

## 2. The ballistic potential and its native fine face

Fix a terminal parameter t and put h=t-s. In Galilean coordinates let
\(L_s=(-sI,I)^T\), \(E=(I,0)^T\), and
\(\Sigma_{s,t}=\int_s^tL_rL_r^Tdr\). Use the full covariance

\[
K_{s,t}=\beta L_tL_t^T+\beta h^2EE^T+\theta\Sigma_{s,t},
\qquad\beta,\theta>0.
\tag{BBF7}
\]

This is BPF's ballistic covariance. The covariance path need not be
Loewner monotone in h; no such monotonicity is used here.

For b>1 define

\[
B_{s,t}=\beta\{L_tL_t^T+(b-1)h^2EE^T\}.
\tag{BBF8}
\]

It is positive, and
\(B_{s,t}\preceq\max(1,b-1)K_{s,t}\). Thus, in phase dimension 2d,

\[
\mathcal F_{B_{s,t}}
\le16d\max(1,b-1)\rho(s,h)\log(e/\rho(s,h)).
\tag{BBF9}
\]

This bound is uniform down to h=0. At that face, BBF7 converges to the
fixed pure physical-velocity Gaussian of covariance 2beta. The limsup
of the observed binary risk is bounded by the risk for that limiting
observation: approximate an optimal limiting decoder by bounded
continuous decoders and use weak convergence of the colored observed
measures. This argument does not require monotone information fields.

Consequently any already paid native pure-velocity Gaussian fine-risk
estimate \(\int \rho(s,0)ds\le C D\) gives, on a fixed finite physical
interval, the averaged ballistic fine bound

\[
\limsup_{h\downarrow0}\int\mathcal F_{B_{s,s+h}}ds
\le C D\log(e/D),
\tag{BBF10}
\]

with the physical interval length included in C. Concavity of
\(r\log(e/r)\) gives the averaged estimate. The prerequisite is the
native same-law fine-risk statement, supplied by the OPRT/FST source
trace at a fixed vertical observation; BBF does not replace it with
a statement about a different prior.

## 3. Exact moving-direction algebra

For clarity the following temporal formulas are written in dimension
one. Let D=D_s and E=partial_y. Define the binary Fisher matrix entries

\[
F_{AB}=\int P\frac{(Au)(Bu)}U
=\sum_{i=0}^1\int P_i(A\log P_i)(B\log P_i)
-\int P(A\log P)(B\log P).
\tag{BBF11}
\]

The second equality is the exact variance decomposition of the two
color scores. Consider the more general quadratic form

\[
\mathcal Q_{a,b}
=\beta\{F_{DD}+a hF_{DE}+b h^2F_{EE}\},
\qquad a^2\le4b.
\tag{BBF12}
\]

Since \(D_s'=-E\) and h'=-1, its explicit moving-direction and weight
derivative is

\[
-\beta(2+a)F_{DE}-\beta(a+2b)hF_{EE}.
\tag{BBF13}
\]

Taking a=-2 and b>1 removes the mixed entry and gives exactly

\[
\mathcal Q_{-2,b}=\mathcal F_{B_{s,t}},\qquad
\text{explicit derivative}=-2\beta(b-1)hF_{EE}.
\tag{BBF14}
\]

Equivalently, \(D_s-hE=L_t^T\nabla\) is fixed in physical time, so
only the positive spatial weight \((b-1)h^2\) differentiates. This
explains the sign without an approximate commutator calculation.

## 4. The entire color-minus-total temporal remainder

The full physical observed equation from BBF7 is

\[
\partial_sP_i=D_s^2(a_iP_i)-2\beta hE^2P_i+j_i,
\quad a_i=N_i/P_i-\theta,
\tag{BBF15}
\]

where N_i is the same fixed-cutoff full tensor convolved by BBF7,
and j_i is its complete outer receiving action. For the total density,
\(a=N/P-\theta\), \(j=j_0+j_1\). In the parameter regime of BPF,
the coefficient a is positive; no spatial derivative of the original
rough row is assumed.

Let f_i=log P_i, f=log P, and take the fixed phase-coordinate matrix
B=B_{s,t} at this instant. For any pair (p,a_*) write

\[
g=\nabla\log p,\quad H=D^2\log p,\qquad
\mathcal C_D(a_*,p)=D_s\nabla a_*+(D_s\log p)\nabla a_*.
\tag{BBF16}
\]

Define

\[
\begin{aligned}
\mathcal H_B(p,a_*)={}&
-2\int p a_*\,|H L_s|_B^2
-2\int p\,\langle\mathcal C_D(a_*,p),H L_s\rangle_B\\
&+4\beta h\int p\,|H E|_B^2,
\end{aligned}
\tag{BBF17}
\]

and retain the full outer term

\[
\mathcal J_B=
\sum_i\int j_i\{\Psi_B(P_i)-\Psi_B(P)\},
\quad
\Psi_B(p)=-2\operatorname{tr}(B D^2\log p)
 -|\nabla\log p|_B^2.
\tag{BBF18}
\]

Applying TFC's exact first variation separately to the colors and total
gives

\[
\boxed{\quad
\frac d{ds}\mathcal F_{B_{s,t}}
=-2\beta(b-1)hF_{EE}
+\sum_i\mathcal H_B(P_i,a_i)-\mathcal H_B(P,a)
+\mathcal J_B.
\quad}
\tag{BBF19}
\]

This equality is first stated when differentiation and the displayed
integrations are legal, for example under a finite outer cutoff and
smooth approximation with finite displayed terms. BBF18 keeps the
color-minus-total combination *before* taking the full-tail limit.
Separate outer Fisher integrals may be infinite. TFC's one-sided bound
for a positive single-density Fisher functional is not automatically
an upper bound for their signed difference BBF18. Paying that full
relative outer action remains part of the proposed application.

## 5. Even a constant common local coefficient does not erase the Hessian difference

If a0=a1=a is a positive constant, the coefficient-gradient part of
BBF17 vanishes. The remaining velocity term is still a difference:

\[
-2a\left\{\sum_i\int P_i|D^2\log P_i\,L_s|_B^2
-\int P|D^2\log P\,L_s|_B^2\right\}.
\tag{BBF20}
\]

The bracket is not generally nonnegative. A direct one-dimensional
common heat example suffices. Take equally weighted Gaussian colors
with means +/-a0 and common variance v. Then

\[
\rho(v)=\frac{\sqrt v}{4a_0\sqrt{2\pi}}
e^{-a_0^2/(2v)}
\int_{\mathbb R}e^{-v y^2/(2a_0^2)}\operatorname{sech}y\,dy,
\qquad
F_{vv}(v)=\frac{4a_0^2}{v^2}\rho(v).
\tag{BBF21}
\]

The integral tends to pi as v decreases to zero, with a differentiable
O(v/a0^2) error. Hence

\[
\frac d{dv}\log F_{vv}(v)
=\frac{a_0^2}{2v^2}-\frac3{2v}+O(a_0^{-2})>0
\quad\text{for sufficiently small }v/a_0^2.
\tag{BBF22}
\]

Thus binary Fisher can increase under common heat. Treating it as a
convex single-density Fisher dissipation would give the wrong sign.
This is a diagnostic for the auxiliary local identity; it is not a
nonlocal native counterexample.

## 6. The sign of the candidate endpoint quantity

Let
\(\mathcal E=\int P[u\log u+(1-u)\log(1-u)]\), the convex binary
information (negative conditional Shannon risk). The negative spatial
diffusion in BBF15 contributes \(+2\beta hF_{EE}\) to E'. At b=2,
BBF14 cancels this term in

\[
\frac d{ds}\{\mathcal E+\mathcal F_{B_{s,t}}\}.
\tag{BBF23}
\]

Accordingly the uncertainty quantity with opposite sign is
`Shannon risk minus Fisher`. It need not be nonnegative: BBF21 already
has Fisher much larger than Shannon risk when the Gaussian colors are
well separated relative to their noise. Therefore the positive
`Risk plus potential` hypothesis of FPRC is not established by BBF23.

An endpoint argument remains conceivable. One would have to pay the
complete remainder in BBF19, use the actual sign of BBF23, and verify
that its coarse information floor survives the Fisher subtraction.
No such inequality is proved here.

## 7. The two-Student regulator and its exact remaining flux

There is a useful strengthened fine-bound variant. At fixed t let the
observation add two independent Student noises: W_v along L_t and
h W_x along E, both of fixed width H, followed if desired by the same
independent Gaussian kinetic copy. The pointwise relative score bounds
in the directions L_t and hE are uniform in h. They pass to every
colored convolved density. The log-odds identity then gives

\[
\mathcal F_{\beta\{L_tL_t^T+(b-1)h^2EE^T\}}
\le C_{d,k,b}\rho,
\quad \beta=H^2/2.
\tag{BBF24}
\]

Indeed each color log score is bounded by C/H, so the difference of the
two scores is bounded by 2C/H and \(\nabla u=U\nabla\log(P_1/P_0)\).
This is a full-phase, same-prior estimate, with no Gaussian log loss.

The physical shrinking-horizontal-noise flux is not constant in this
variant. For the finite-measure statement choose a radial Student
\(r_H(w)=cH^{-d}(1+|w|^2/H^2)^{-k}\) with k>(d+2)/2, and define

\[
s_H(w)=\frac{H^2+|w|^2}{2(k-1)}r_H(w),
\qquad-\nabla s_H(w)=w r_H(w).
\tag{BBF25}
\]

Shrinking its horizontal scale from hH at physical rate h'=-1 gives
the exact extra action \(-h\Delta_x S_{i,h}\), where S_i is the same
colored observation with the horizontal r_H factor replaced by s_H
before scaling by h. For a Gaussian, s_H=H^2r_H and this is precisely
\(-2\beta h\Delta_xP_i\). For Student, s_H has a fatter exponent;
S_i/P_i is not uniformly bounded by same-exponent scale comparability.

Thus BBF24 alone does not prove a bound on the derivative. The new flux,
its receiving color refit, and the outer marks must all be treated in
the same ledger. Keeping the Gaussian exact signs before introducing
this regulator avoids replacing the true flux by a constant one.

The stronger displayed restriction on k makes both r_H and s_H finite
measures. With only k>max(1,d/2), r_H is a probability and BBF25 remains
a distributional primitive, but s_H need not have finite total mass;
that weaker version is not used for a finite source-refit assertion here.

## 8. Provenance and next obligation

- BPF, `binary_polarization_matrix_potential_fine_face_gate.md`, blob
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`: ballistic covariance,
  exact negative spatial diffusion and physical segment leverage.
- TFC, `temporal_gaussian_fisher_commutator_and_fine_face.md`, blob
  `6fdd85f463629c88adff51386fee6708c09c94bf`: full scalar variable
  coefficient Fisher variation and its tail scope.
- FST v2, `fixed_segment_tensor_native_coarse_refit.md`, blob
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`: the native fixed
  velocity source trace and Student transport primitive.
- The ballistic Fisher choice and the two-Student regulator were
  proposed by /root in this window. BBF2, BBF19 and the explicit
  constant-heat sign test are the calculations supplied here.
- Version 1, blob `0056b7d58770f72ad4b4b033277f8afc41756653`, is preserved
  under `../versions/ballistic_binary_fisher_native_fine_face_and_full_ledger_v1.md`.
  Version 2 makes the Student finite-measure exponent restriction explicit,
  following /root/receiving_trace's independent audit comment.

The next required action is a same-law estimate of the full remainder
in BBF19, possibly using a coefficient potential and a genuinely signed
endpoint argument. The fine face and the explicit commutator term are
now available; the target remains unresolved.
