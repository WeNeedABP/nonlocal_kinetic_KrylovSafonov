# The full transport interface for a marginal-normalized entropy

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: MNT.
Status: **exact interface and fine-weight improvement; no closing inequality**.
Independent audit requested.

This complements /root/coefficient_potential's common-reference convex
potential calculation. Normalization by the observed spatial marginal
removes the fine-scale density inflation for a fixed vertical noise.
The constant mixed covariance operator has a clean relative-score formula.
The original unweighted current, or a physically evolved normalized risk,
still requires its own transport alignment. These are different issues.

## 1. The conditional-density bound is uniform in extra copy scale

Let mu be any phase probability, let r_H be a fixed bounded velocity
probability density, and let C be any independent common phase
convolution, including one whose x and v components are correlated.
Set

\[
P=(\mu*_v r_H)*C,\qquad m(x)=\int P(x,v)dv.
\tag{MNT1}
\]

Whenever the displayed densities exist, disintegration before drawing
the independent r_H noise gives

\[
0\le\frac{P(x,v)}{m(x)}\le\|r_H\|_\infty
\quad\text{for almost every x with }m(x)>0.
\tag{MNT2}
\]

Indeed, conditional on the observed x, the remaining velocity is an
arbitrary probability prior convolved with r_H. The noise r_H did not
enter that observed x. Correlation inside C does not change this fact.

The same assertion holds in Galilean coordinates only when m is the
*physical observed x* marginal. Taking the marginal in y=x-sv instead
would generally include the vertical noise in y and would be a different
normalization. In the GFT covariance
\(K=\beta L_sL_s^T+\theta\Sigma_{s,t}\), the beta term is pure vertical
in physical coordinates, so MNT2 applies.

For \(1<p<2\), write

\[
r=P/m,\qquad w=P^p m^{1-p}=P r^{p-1}.
\tag{MNT3}
\]

Then w<=\(\|r_H\|_\infty^{p-1}P\). There is no corresponding uniform
positive lower bound on w/P from MNT2 alone. This distinction matters
when a potential weighted by w is proposed to pay a current weighted by P.

## 2. The joint Hessian and the exact mixed contribution

For a scalar linear coefficient density N, define A=N/P and

\[
\mathcal V=\int F(P,N,m),\qquad
F(P,N,m)=N^2P^{p-2}m^{1-p}.
\tag{MNT4}
\]

The function F is homogeneous of degree one jointly in (P,N,m).
The matrix-valued version is the sum over entries. Under a common
constant positive-covariance heat flow of these three linear quantities,
the joint Hessian is

\[
-\partial_\eta\mathcal V
=\int w\left\{
2|\nabla A|_S^2
+4(p-1)A\langle\nabla A,\ell\rangle_S
+p(p-1)A^2|\ell|_S^2\right\},
\qquad \ell=\nabla\log(P/m).
\tag{MNT5}
\]

This is the common-reference identity communicated and independently
derived by /root/coefficient_potential. The formula follows by taking
the Hessian of MNT4; homogeneity removes a common density rescaling.
The bracket equals
\(2|\nabla A+(p-1)A\ell|_S^2
 +(p-1)(2-p)A^2|\ell|_S^2\), hence is nonnegative for S>=0.

At fixed physical time the common observation flow acts on m as well:
lift m as a function constant in v and use the spatial covariance block
of the same flow. Thus MNT5 is legal even when S mixes x and v.

In dimension one, the constant mixed physical operator
\(-2\beta\partial_x\partial_v\) also acts on all three quantities,
because its action on m(x) is zero. Its exact contribution to V is

\[
2\beta\int w\left\{
2A_xA_v+2(p-1)A(A_x\ell_v+A_v\ell_x)
+p(p-1)A^2\ell_x\ell_v\right\}.
\tag{MNT6}
\]

Consequently no separate \(\partial_x\log m\) term remains in THIS
joint homogeneous functional's mixed operator. The direction is
indefinite, so the positivity assertion for MNT5 is not available for
MNT6. In particular MNT6 is not a bound for the original unweighted
binary-risk mixed current.

For the conditional density entropy
\(\mathcal E=\int P^p m^{1-p}\), the same contribution is simply

\[
2\beta p(p-1)\int w\,\ell_x\ell_v.
\tag{MNT7}
\]

Direct integration by parts gives the same cancellation: the apparent
term \(\partial_x\log m\int w\ell_v\,dv\) is zero because
\(\int r^p\ell_v\,dv=p^{-1}\int\partial_v(r^p)dv=0\).
This cancellation uses the entire velocity integral with its legal
boundary limit, not a pointwise cancellation at each v.

## 3. The normalized binary risk under a common covariance operator

Let P=P0+P1, u=P1/P, and use the SAME m for both colors. Define

\[
H_p(u)=1-u^p-(1-u)^p,\qquad
\mathcal R_p=\int wH_p(u).
\tag{MNT8}
\]

Introduce

\[
B_p(u)=u^{p-1}-(1-u)^{p-1},\qquad
C_p(u)=u^{p-2}+(1-u)^{p-2}.
\tag{MNT9}
\]

For a common constant positive covariance direction S,

\[
\partial_\eta\mathcal R_p
=p(p-1)\int w\left\{
C_p(u)|\nabla u|_S^2
+2B_p(u)\langle\ell,\nabla u\rangle_S
-H_p(u)|\ell|_S^2\right\}.
\tag{MNT10}
\]

To verify it, subtract the two color entropy identities from the total
one, using
\(\nabla\log(P_1/m)=\ell+\nabla u/u\) and
\(\nabla\log(P_0/m)=\ell-\nabla u/(1-u)\).
Zero colors are obtained by approximation when the integrals are finite.

Under the mixed operator \(-2\beta\partial_{xv}\), the contribution is

\[
-2\beta p(p-1)\int w\left\{
C_p(u)u_xu_v
+B_p(u)(\ell_xu_v+\ell_vu_x)
-H_p(u)\ell_x\ell_v\right\}.
\tag{MNT11}
\]

These are full signed formulas. Neither expression has a general
favorable sign. As p tends to one, \(H_p/(p-1)\) tends to the binary
Shannon entropy, \(C_p\) tends to \(1/[u(1-u)]\), and \(B_p\) tends
to zero. The leading mixed term therefore retains the original
space-velocity posterior product.

## 4. Physical transport is a different operation on the marginal

The following equalities require a legal first velocity moment locally
in x, and sufficient regularity or an approximation/localization
argument for all integrations. They are first exact smooth moment
identities. The unrestricted stable problem at sigma<=1 does not
automatically supply a global first moment. No such moment is silently
added to the target.

Suppose the physical observed equations have the GFT form

\[
(\partial_s+v\partial_x)P_i
=\partial_v^2(N_i-\theta P_i)
-2\beta\partial_{xv}P_i+j_i,
\tag{MNT12}
\]

where each full outer receiving action satisfies \(\int j_i,dv=0\).
Put \(J(s,x)=\int vP(s,x,v)dv\). Then

\[
\partial_sm+\partial_xJ=0,
\qquad
(\partial_s+v\partial_x)m=v m_x-J_x.
\tag{MNT13}
\]

The second expression generally is not zero. In contrast, the constant
mixed covariance operator in Section 2 does act as zero on m.

For any homogeneous common-m functional, after the phase transport is
integrated away, its extra marginal contribution is its derivative
with respect to m times \(v m_x-J_x\). In particular, for MNT8 it is

\[
\mathcal T_{\rm marg}
=(1-p)\int (P/m)^pH_p(u)\,[v m_x-J_x]\,dx\,dv.
\tag{MNT14}
\]

For the conditional density entropy use H_p=1. For the tensor potential
MNT4 replace H_p(u) by A^2. In dimension d, replace v m_x-J_x by
\(v\cdot\nabla_xm-\nabla_x\cdot J\).

MNT14 is an observed-marginal transport term. It is not an actual-source
test of \(TW\) supplied by CPB, and its x derivative is not controlled
merely by the upper bound MNT2. If the tensor potential is differentiated
ONLY in copy age at fixed physical time, as FPRC permits, no physical
derivative of m is needed for that potential. But the intended risk
ledger still has to be specified: normalizing the risk itself introduces
MNT14; retaining the old risk requires matching its original weight and
current to the new potential.

## 5. What the fine-face improvement does establish

For a fixed pure-vertical Student observation, FST provides bounded
observed tensor labels A_i, preserved by any extra common convolution.
The nonnegative repaired polarization described in BPF,
\(Q_p=\Phi_p+M^2\mathcal R_p\), is then bounded by
\(C\int w u(1-u)\). MNT2 yields

\[
0\le Q_p\le C\|r_H\|_\infty^{p-1}
\int P u(1-u).
\tag{MNT15}
\]

Thus a paid fine native risk tending to zero also pays this potential,
with no power of the extra spatial observation scale. The earlier BPF
fine-factor optimization for an unnormalized density power does not
apply to MNT15. A fixed structural p>1 is now compatible with that
particular fine-face limit.

This does not establish convexity of the *polarization* Q_p under heat:
its total-minus-colored structure still has the signed derivative
identified in BPF. Nor does it control the full mixed current MNT11 or
the transport defect MNT14. For Gaussian coarse noise, the tensor label
has moment bounds rather than a uniform pointwise bound, so the simple
M^2 repair in MNT15 also needs a separate moment-compatible argument.

One alternative communicated by /root is to replace m by a comparable
same-exponent Student observation of the same source at a larger fixed
velocity scale. The ratio of the two observed densities is then bounded
above and below after every common copy, addressing the weight issue in
MNT3. Its reference spatial score remains part of any exact derivative;
it cannot be erased by the marginal identity \(\partial_vm=0\).

## 6. Dependencies and next exact action

- GFT, `gaussian_fixed_tensor_entropy_and_shear_geometry.md`, blob
  `b23ab2b0d716549e79b4621a2edfae7258285b9a`: physical equation MNT12
  and the full constant mixed covariance term.
- BPF, `binary_polarization_matrix_potential_fine_face_gate.md`, blob
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`: exact common-background
  polarization and its signed derivative limitation.
- FST v2, `fixed_segment_tensor_native_coarse_refit.md`, blob
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`: bounded fixed-Student
  coefficient labels and actual coarse receiving-refit payment.
- The common-reference Hessian MNT5 and its use to eliminate density
  inflation were independently proposed/derived by
  /root/coefficient_potential during this window. This note records the
  separate full transport interface; it does not claim that proposal as
  a completed current estimate.

The next executable step is a same-current inequality using a comparable
fixed reference and the full signed mixed flux, or a paid identity for
MNT14 in an explicitly normalized physical ledger. No target conclusion
is drawn from the fine-face improvement alone.
