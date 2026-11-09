# Fast Student sources unify the all-order current and transport estimates

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: FAS.
Status: **proved all-\(\sigma\) extension and complete two-parameter
inequality; independent audit requested**.

This note uses one genuine product source and one fixed transported
velocity observation for every \(0<\sigma<2\). Faster fixed Student
tails give the receiving first moment needed for an \(O(\text{age})\)
free-flight estimate. ASC's signed fractional identity supplies the
copy-transport kernel without imposing a first moment on the ACTUAL
postbirth law. Thus PSC and GTF can be applied to the same source
at all orders. The complete resulting inequality still follows the
decreasing-age direction; its global schedule is an explicit
remaining obligation.

The source/observation choice was proposed independently by /root
and /root/receiving_trace. ASC's all-order entropy legality is due
to /root/native_regularization. Frozen originals are not modified.

## 1. One fixed pair of faster Students

Fix \(0<\sigma<2\) and choose
\[
0<\beta<\min(1,\sigma),\qquad
k_b,k_H>d+\max(\sigma,1+\beta).
\tag{FAS1}
\]
For fixed scales \(\ell,H>0\), use
\[
r_\ell(v)=c_b\ell^{-d}(1+|v|^2/\ell^2)^{-k_b/2},
\qquad
r_H(w)=c_HH^{-d}(1+|w|^2/H^2)^{-k_H/2}.
\tag{FAS2}
\]
Both have finite \(1+\beta\) moment and bounded relative
derivatives of every fixed order. They are fixed independently
of the native smallness, copy age and actual mean age.

Keep the original common kinetic law with its full increment-even
row \(q\in[\lambda,\Lambda]\), and its ORIGINAL immutable initial
tag. Choose smooth compactly supported incoming \(\kappa\ge0\)
and decrease its amplitude so that
\[
JF(t,x,v)=\kappa(v)\int r_\ell(v')F(t,x,v')\,dv'
\tag{FAS3}
\]
is dominated by the actual jump kernel. This is possible since
the receiving tail in FAS2 is faster than \(|v'|^{-d-\sigma}\)
and the incoming support is compact. These are marked actual
jumps, not additional resets.

Let \(S\) be the first such event after \(a\), and keep
\[
B_t=\zeta_tJ=m_t(dx,di)r_\ell(v)\,dv,\qquad
B=1_{a<t<b}\,dt\,B_t,\qquad b<T.
\tag{FAS4}
\]
Assume the same fixed-horizon source/descendant \(\beta\)-moment
and positive total birth-mass bound \(m_t(1)\ge m_0>0\) used in
QSR/GTF. FPC supplies the latter on a fixed short source strip.
No additional selection or Borel birth recoloring is included.

The observation is exactly
\[
k_\tau=g_\tau*(D_{-\tau})_\#r_H,\qquad
D_{-\tau}w=(-\tau w,w),\quad 0<\tau\le1,
\tag{FAS5}
\]
with genuine reflected additive stable copy amplitude
\(0<A_0<\lambda\). It retains physical time and satisfies TFV's
exact reflected equation. No spatial coarse noise is added.

## 2. Copy transport is legal at every order

ASC, read in full at its frozen hash below, proves
\[
y_v\cdot\nabla_xg_\tau
=A_0(L_{D_{-\tau}}-L_v)g_\tau
\tag{FAS6}
\]
as a signed distributional identity. Its small-mark second
differences and full large-mark \(\beta\)-moment imply that
this kernel and all required phase derivatives belong to
\(L^1_{\langle y\rangle^\beta}\) for \(\beta<\sigma\).
It does not estimate them by a nonexistent stable first moment.

For \(j_\tau=y_v\cdot\nabla_xk_\tau\), the extra term caused
by FAS5 is
\[
\int w\cdot\nabla_xg_\tau(\,\cdot-D_{-\tau}w\,)r_H(w)\,dw.
\tag{FAS7}
\]
The fixed \(1+\beta\) moment in FAS2 pays it and its derivatives.
ASC also proves the weak copied occupation equation, kinetic
chain rule, full-tail cutoff passage and the true cap traces
without a first moment of the actual law. Hence GTR10--12 and
GTR15 are valid for the present source for every \(0<\sigma<2\).

All copy norms and lower-floor inverse constants used below have
finite polynomial losses in \(\tau^{-1}\), by the unit-time
additive-copy bounds and exact kinetic scaling. The constants are
uniform over the unchanged bounded measurable physical rows.

## 3. The actual source has a first-order copied motion bound

SCW's colored copied birth-time derivative remains
\[
\partial_t(B_{t,i}*k)(o)=
\int\zeta_{t,i}(dx,dv)
\{v\kappa(v)\cdot\nabla_xK_o(x)
 +(L_q\kappa)K_o(x)-\kappa(v)\bar\kappa K_o(x)\},
\tag{FAS8}
\]
where \(K_o(x)=\int r_\ell(v')k(o-(x,v'))dv'\) and
\(\bar\kappa=\int r_\ell\kappa\).
The velocity in its transport coefficient is the compactly
supported INCOMING velocity. The receiving integration only
requires its \(\beta\)-moment. Thus the original-tag time
regularity and its weighted/velocity-derivative versions persist.

For actual motion, keep QSR12's backward-free-flight identity,
with the true physical row and its full tails. Its collision
part is \(O(u)\) in weighted \(L^1\), ordinary \(L^\infty\), and
after two output velocity derivatives, using phase derivatives
of the fixed copy through order four.

The product birth also makes its free-flight part \(O(u)\), now
at every order \(\sigma\). Indeed
\[
\begin{split}
&\int B_s(dx,dv,di)\int\langle o\rangle^\beta
 |k(o-(x+uv,v))-k(o-(x,v))|\,do\\
&\quad\le C_\tau u
\int B_s(dx,dv,di)|v|
                  [1+|x|^\beta+|v|^\beta]
\le C_{\tau,\ell}u .
\end{split}
\tag{FAS9}
\]
The mixed spatial/velocity factor splits by the exact product
FAS4. Only the spatial \(\beta\)-moment is required; the velocity
factor uses the receiving \(1+\beta\) moment. The same argument
works in \(L^\infty\), after two output velocity derivatives, and
for the signed kernel \(j_\tau\) from ASC.

Consequently there are finite powers of \(\tau^{-1}\) such that
\[
\|(B_{s,i}Q_{s,s+u})*k_\tau-B_{s,i}*k_\tau\|_*
\le C\tau^{-A}u ,
\tag{FAS10}
\]
with corresponding \(L^\infty\) bounds after \(D_v^j\), \(j\le2\).
Here \(\|\cdot\|_*\) includes the weighted \(L^1\) norm.
No first moment of the ACTUAL continuation is used in FAS10.
Its backward-free-flight collision part is the same all-order
argument as QSR12; its first moment is confined to the actual
product receiver at birth.

## 4. Birth scores and lower bound with the new tail powers

Let \(b_i(t,o)=B_{t,i}*k_\tau(o)\) and \(u_B=b_1/(b_0+b_1)\).
Moving output velocity derivatives onto \(r_\ell\) gives
\[
|D_v^jb_i|\le C_\ell b_i,\quad j=1,2,\qquad
\int|\delta_w^2u_B(o)|\,\nu(dw)\le C_\ell.
\tag{FAS11}
\]
These bounds are uniform in \(\tau\).

Before convolution with \(g_\tau\), the two fixed velocity
densities have the exact joint density
\[
H_\tau(x,v)=\tau^{-d}r_H(-x/\tau)r_\ell(v+x/\tau).
\tag{FAS12}
\]
Put \(m_b=k_b+k_H\), \(a_b=m_b-d\). Relative Student derivatives
and direct polynomial estimates give
\[
|D_x^jD_v^kH_\tau|\le C_{j,k}\tau^{-j}H_\tau,\qquad
H_\tau(z)\ge c\tau^{a_b}\langle z\rangle^{-m_b}.
\tag{FAS13}
\]
Convolution with \(g_\tau\) preserves the relative derivative
bounds. Restricting that convolution and the source spatial
measure to fixed balls of positive mass gives
\[
b_0(t,o)+b_1(t,o)\ge
c_*\tau^{a_b}\langle o\rangle^{-m_b},
\qquad a\le t\le b .
\tag{FAS14}
\]
This is a copied-birth lower bound. No physical transition density
is asserted.

## 5. Both exponential and gamma-two current estimates

Let \(\mu_h^{(j)}=B(R_h^T)^j\), \(j=1,2\), and write
\(P^{(j)}=\mu_h^{(j)}C_\tau\), with own posterior \(u_j\).
Their interior age densities are \(f_{j,h}\) from QSR. On the
birth strip divide both colors by the corresponding scalar
\(z_j(t)\). This changes no posterior. FAS8--10 and the
conditional mean-age bound give
\[
\max_{r\le2}\left\|D_v^r
 \left(P_i^{(j)}(t)/z_j(t)-b_i(t)\right)\right\|_\infty
\le C\tau^{-A_4}\min(h,t-a),\qquad j=1,2,
\tag{FAS15}
\]
for one finite \(A_4\).

The PSC quotient argument now applies with age power \(1\),
instead of its earlier fractional power. On a ball of radius
\(2R\), its sufficient smallness parameter is
\(\epsilon R^{m_b}\), where
\(\epsilon=C\tau^{-(A_4+a_b)}h\).
If this is small, both \(u_j\) are \(C_v^2\)-close to \(u_B\)
there. Hence their full paired curvature integral on \(|o|\le R\)
is at most \(C_\ell\). Globally, the genuine-copy bound remains
\[
\int|\delta_w^2u_j(o)|\,\nu(dw)\le C/\tau.
\tag{FAS16}
\]
The actual phase \(\beta\)-moment pays the output tail.
All physical coefficient labels stay attached to the actual
age population, and satisfy
\(|\operatorname{Cov}(I,q\mid O)|\le C u_j(1-u_j)\).
Keeping the nonpositive full physical square therefore gives
\[
\int_a^T\big(\mathcal T_h^{(j)}(t,\tau)\big)_+dt
\le C_\ell\operatorname{Risk}((\mu_h^{(j)})^oC_\tau)
       +C\tau^{-N_C}h^{\gamma_C},
\quad
\gamma_C=\beta/m_b>0,\quad j=1,2 .
\tag{FAS17}
\]
For example the unoptimized exponent
\(N_C=1+(A_4+a_b)\beta/m_b\) suffices. This is exactly
PSC's inner/tail proof with \(R\asymp\epsilon^{-1/m_b}\).
After \(b\), both interior masses integrate to \(O(h)\);
the gamma-two factor \((1+(t-b)/h)e^{-(t-b)/h}\) has this
same property. The full receiving tail is retained.

There is also a version needed directly by GTR. Keep its exponential
posterior \(u=u_1\), but the gamma-two coefficient covariance
\(c_Q\) and uncolored prior \(Q=P^{(2)}\). Then
\[
\begin{split}
&-\int Q^o(\bar q_Q-A_0)|\Delta_wu|^2\,d\nu\,do
  +2\int Q^o c_Q\Delta_wu\,d\nu\,do\\
&\qquad\le C_\ell\operatorname{Risk}(Q^o)
                  +C\tau^{-N_C}h^{\gamma_C}.
\end{split}
\tag{FAS18}
\]
Indeed \(|c_Q|\le C u_2(1-u_2)\), whereas the curvature
bound in FAS15--16 applies to \(u_1\) as well. The same
inner/tail split proves FAS18; no posterior or prior is
silently identified.

## 6. The all-order gamma transport estimate

GTF's proof after its kernel assumptions uses only the
\(\beta\)-moment, the signed kernel norms, source time
regularity and the \(O(u)\) motion estimate. FAS6--10 supply
all of them at every \(0<\sigma<2\). Its logarithmic
gamma/exponential ratio, the initial normalization, the scalar
subtraction after \(b\), and the source posterior cancellation
therefore apply unchanged.

Use the genuine copy's generic lower exponent
\(m_g=2(d+\sigma)\) for the copied ACTUAL descendants.
GTF then gives
\[
|\mathcal K_h|
=\left|-\mathcal L_u((BR_h^2-BR_h)T^TC_\tau)\right|
\le C\tau^{-N_T}h^{\gamma_T},\qquad
\gamma_T=\frac{\beta}{2m_g+\beta}>0 .
\tag{FAS19}
\]
ASC justifies this exact entropy pairing at every order.
In particular this extension does not reinstate a hidden actual
first-moment assumption.

The same first-order estimates extend QSR to the present source:
with \(\gamma_Q=\beta/(m_g+\beta)\),
\[
J(Q\mid P)\le
C\tau^{-N_Q}h^{1+\gamma_Q}
+C(1+h^{-1})e^{-(T-b)/h},
\tag{FAS20}
\]
\[
\|Q-P\|_{\rm TV}\le
C\tau^{-N_0}h+C(1+h^{-1})e^{-(T-b)/h}.
\tag{FAS21}
\]
QSR's compact interpolation uses the generic positive copy floor,
and the proof of its source-time/actual-motion estimates is now
FAS8--10. All initial, postbirth and true-cap faces are unchanged.

## 7. A complete two-parameter signed inequality

Let
\[
r(h,\tau)=\operatorname{Risk}(BR_h^TC_\tau)
\]
on the COMPLETE time/phase arrival space, including the true cap.
The all-order GTR identity of ASC has direction
\(\partial_\tau-\partial_h\), holding the birth, tag, actual
row, time cap and fixed Students unchanged.

Use FAS18 for the first two gamma collision terms and FAS19
for its transport/prior term. The remaining refit term in GTR10
is bounded, by even pairing and FAS16, by
\[
C\tau^{-1}\int Q^o|u_2-u_1|
\le C\tau^{-1}\sqrt{Q^o(1)J(Q\mid P)} .
\tag{FAS22}
\]
Its difference of reference squares is at most
\(C\tau^{-1}\|P^o-Q^o\|_{\rm TV}\).
Bayes risk is Lipschitz in total variation, so the risk in FAS18
may be replaced by \(r(h,\tau)\) at the FAS21 cost.

Combining the exact terms proves, for a.e. positive \(h,\tau\),
\[
\boxed{
(\partial_\tau-\partial_h)r(h,\tau)
\le C_\ell r(h,\tau)
 +C\tau^{-N}h^\gamma
 +C\tau^{-N}(1+h^{-2})e^{-(T-b)/(2h)}
},
\tag{FAS23}
\]
where
\[
\gamma=\min\{\gamma_C,\gamma_T\}>0
\tag{FAS24}
\]
and \(N<\infty\) is a sufficient fixed exponent. The square
root of the cap contribution in FAS22 explains the denominator
\(2h\) in FAS23's exponential; that term has not been
mistaken for the smaller original cap mass.

Every term of the complete collision/source/age identity has
been included. FAS23 is an actual full-current estimate in the
stated two-parameter family. Its constants are structural once
the fixed source, observation, moment and birth-mass parameters
are chosen; they do not differentiate the measurable row.

## 8. Faces and the remaining schedule obstruction

The complete observed arrival satisfies, for \(j=1,2\),
\[
\|\mu_h^{(j)}C_\tau-BC_\tau\|_{\rm TV}
\le C\tau^{-A}h+Ch
 +C(1+h^{-1})e^{-(T-b)/h}.
\tag{FAS25}
\]
This retains the scalar initial deficiency, all postbirth times
and the true terminal record. The product birth's tag posterior
depends only on \((t,x)\), so
\(\operatorname{Risk}(BC_\tau)\to\operatorname{Risk}(B)\)
as \(\tau\downarrow0\), exactly as in PSC26.

Thus a sufficiently fast INCREASING schedule
\(h(\tau)=\eta\tau^A\) gives both the native birth fine face
and integrable remainders in FAS17 and FAS19. For an ASR/OPRT
native family, \(\operatorname{Risk}(B)\le CD\).

But FAS23 follows the DECREASING characteristic
\(h+\tau=L\). Along it, the upper error
\(\tau^{-N}(L-\tau)^\gamma\) is not integrable at the
fine face \(\tau=0\) under the exponents proved here.
Equivalently, the favorable small-age estimate is valid in a
region where actual age is sufficiently small relative to copy
age; a complete characteristic from native zero copy need not
remain in that region.

The actual decreasing characteristic has its own paid native
fine face at \(h=L\) and product-birth coarse face at \(h=0\),
as treated separately by the receiving-trace agent. Those faces
do not change the error integral in FAS23.
No source inflow or \(h\)-derivative is omitted to substitute
the increasing schedule. Closing this global schedule gap, or
finding an additional native payment on its complementary
region, is the remaining obligation for this route.

## Frozen sources

- ASC, "all_order_signed_copy_commutator_and_gamma_two_entropy.md",
  3507c1c689110942907dffb21754f356616a8fe1.
- GTF, "gamma_resolvent_transport_refit_at_fixed_copy_floor.md",
  a3bc2cce5aff504b131d53db6d4468c32f977156.
- PSC, "product_birth_scores_control_short_actual_age_current.md",
  03efad28fe1f52d423ce4253a6cde9c6dc1738c4.
- GTR, "gamma_two_resolvent_full_current_and_transport_remainder.md",
  ebacd3ea016f40c164bdae0aeab26e90531c616d.
- QSR v2, 021ee2f2971ff65903a2f6c544bf7c9f722fa710;
  SCW, 6cb0c6842ea7db8081ee4385c8851b937975a7bb;
  TFV, 68c81526cb857e6d7cbc8a123e24260e9ea595f0.
