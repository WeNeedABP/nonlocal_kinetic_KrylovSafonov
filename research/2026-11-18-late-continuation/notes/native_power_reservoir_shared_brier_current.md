# A power reservoir retains the full shared-output Brier square

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NPR31**, version 2.
Status: proved native full-mark current and complete zero-clock conditional
reduction; independent audit requested. The signed coefficient covariance
gate remains open.

This construction stays on the original common CPB law. A decreasing power
of its nonnegative strict folded height has an exact convexity surplus.
After the source and product cross are minimized only once, that surplus
leaves a positive deformation of the frozen-row Brier square. A sufficiently
small fixed power pays the entire genuine tempered observer copy at every
mark. No cap stop, branch stop, Doob change of law, relative-entropy debit,
or singular age clock is introduced.

## 1. The actual law and feature

Use NFC31's strengthened deterministic barrier on the original CPB row.
On every declared classical stage, up to the true expanding box, write

\[
 {\cal B}=\partial_t+v\cdot\nabla_x+L_q,\qquad
 q_0\le q(t,z,w)=q(t,z,-w)\le q_1,
\]
\[
 F=H+B\ge0,\qquad
 {\cal B}F\le-c\,{\cal N},\qquad
 {\cal N}=A_W+\int R_w\,\nu(dw)+A_B\ge A_F .          \tag{NPR1}
\]

The negative folded-corner measure is favorable. The barrier also has the
DFB properties used in NBL31: it dominates twice the raw overshoot, tends
uniformly to infinity at literal true-box receivers at fixed alpha, and
has initial expectation O(alpha). At the exact anchor laws its initial
value is at most C alpha, after the classical j limit.

The color I is the original anchor bit and is never refreshed. Let
mu_i,t be its true-box-live measure under this same law. There is no
additional stopping. The original native clipped-bit estimate gives

\[
 \sum_i\int |\operatorname{clip}W-i|\,d\mu_{i,t}
                    \le C\alpha+o_j(1),             \tag{NPR2}
\]

uniformly on the fixed physical strip. All constants can depend on the
fixed structural parameters.

Choose k=theta/alpha, with theta>0 fixed, and a fixed 0<m<1 to be
specified below. Put

\[
 U=1+kF,\qquad h=U^{-m},\qquad 0<h\le1.              \tag{NPR3}
\]

For a true receiver write s=h'/h=(U/U')^m. The exact convex chain rule,
with the native drift in NPR1 retained, gives

\[
 {\cal B}h\ge {mk\over U}\,h\,c{\cal N}
            +h\int q\,\Phi_m(s)\,\nu(dw),
\]
\[
 \Phi_m(s)=s-1+m(s^{-1/m}-1)\ge0.                    \tag{NPR4}
\]

This is a full-mark identity before the displayed lower bound. In particular
it does not replace the true receiving F by a stopped or clipped value.
At a fixed classical stage the small-mark Bregman defect is O(|w|^2).
For large marks, its only growing term is linear in F', which is permitted
by the inherited fixed-alpha polynomial range bound 2alpha<sigma
(the same construction already takes alpha<=beta/8). Every
actual compensated drift is included.

## 2. Exact source/cross minimization at the shared output

Use a positive normalized observer G_r in the free chart
Xi_r(x,v)=(x+rv,v). At one fixed t,r define

\[
 P_i(y)=\int G_r(y-\Xi_rz)h(z)\,d\mu_i(z),\quad
 P=P_0+P_1,\quad u=P_1/P,
\]
\[
 \beta_0=u^2,\quad\beta_1=(1-u)^2,\qquad
 E=\int{P_0P_1\over P_0+P_1}\,dy,
\]
\[
 B_i(z)=\int G_r(y-\Xi_rz)\beta_i(y)\,dy.             \tag{NPR5}
\]

As usual zero colors are omitted. Otherwise all P_i and B_i are positive.
Euler homogeneity gives sum_i int h B_i dmu_i=E. The beta_i are the
current minimizing Brier first variations; no derivative of the decision
is inserted in the envelope formula.

For a physical mark w, put B_i'=B_i(z+(0,w)). This is the same current
decision at the actual receiving phase. The feature-product cross is
q h(s-1)(B_i'-B_i). Add exactly the convexity term in NPR4. Direct
one-variable minimization gives

\[
 B\Phi_m(s)+(s-1)(B'-B)
 =sB'+mB s^{-1/m}-B'-mB
 \ge-D_m(B,B'),                                      \tag{NPR6}
\]
\[
 D_m(B,B')=B'+mB-(m+1)
                   B^{m/(m+1)}(B')^{1/(m+1)}\ge0 .
 \tag{NPR7}
\]

The minimizer is s=(B/B')^{m/(m+1)}. Allowing every s>0 is a lower bound
for the actual receiver, so no receiver-cap assertion is needed.
The same actual receiving h is used for all output values before this
minimization.

The function D_m is jointly convex and homogeneous of degree one,
because the weighted geometric mean is concave. Thus Jensen under the
same probability density G_r gives

\[
 D_m(B_i,B_i')\le
 \int G_r(y-\Xi_rz)
       D_m(\beta_i(y),\beta_i(y+D_rw))\,dy,\quad
 D_rw=(rw,w).                                        \tag{NPR8}
\]

There is no refitted receiving prior in NPR8.

## 3. The precise positive square that survives

For each mark define the actual same-source colored numerators

\[
 N_i^w(y)=\int G_r(y-\Xi_rz)q(t,z,w)h(z)\,d\mu_i(z),
 \quad N^w=N_0^w+N_1^w,
\]
\[
 {\cal W}^w=(1-u)N_1^w-uN_0^w
       =P u(1-u)(\bar q_1^w-\bar q_0^w).             \tag{NPR9}
\]

A prime now denotes the output translation y to y+D_rw and
delta u=u'-u. Increment evenness and translation of the output integral
give the exact physical frozen-row Brier identity

\[
 J_q=
 \iint N^w(\delta u)^2\,dy\,\nu(dw)
 +\iint\delta{\cal W}^w\,\delta u\,dy\,\nu(dw).
 \tag{NPR10}
\]

Equivalently its first integral has the symmetric density
(N^w+(N^w)')/2. No source--receiver exchange symmetry is used.

Combining NPR6--10 consumes the feature convexity source and its product
cross exactly once. The remaining positive term is

\[
 {\cal D}_{q,m}
 =\sum_i\iint N_i^w
   \big[(\delta u)^2-D_m(\beta_i,\beta_i')\big]\,dy\,\nu(dw).
 \tag{NPR11}
\]

This is nonnegative. To see the exact amount retained, write a=sqrt(beta_i),
b=sqrt(beta_i'), and t=b/a. In both colors |b-a|=|delta u|. Direct algebra
gives

\[
 (a-b)^2-D_m(a^2,b^2)
 =a^2\big[1-m-2t+(m+1)t^{2/(m+1)}\big]\ge0.          \tag{NPR12}
\]

The bracket and its first derivative vanish at t=1, while its second
derivative is

\[
 {2(1-m)\over1+m}\,t^{-2m/(1+m)} .
\]

The integral Taylor formula therefore yields the useful global bound

\[
 (a-b)^2-D_m(a^2,b^2)
 \ge {1-m\over1+m}
       \max(1,b/a)^{-2m/(1+m)}(a-b)^2 .              \tag{NPR13}
\]

The endpoint cases follow by limits. At m=1 all of this square is spent;
as m decreases to zero, its local retained fraction tends to one.
NPR11, rather than an unrelated additional Dirichlet energy, is the
square available in the rest of this note.

## 4. The actual tempered observer is paid at all marks

Fix TKH29's actual additive kinetic observer with age-r jump intensity

\[
 a_r(w)\nu(dw)=a\,e^{-|w|/r^{1/\sigma}}\nu(dw),
 \qquad 0<a\le q_0/8.                               \tag{NPR14}
\]

Its positive self-similar density has the exact shape identity
partial_r G_r=L_{a_r,D_r}G_r and a finite structural relative-gradient
bound

\[
 |D_rw\cdot\nabla\log G_r|\le L|w|r^{-1/\sigma}.
 \tag{NPR15}
\]

After integration along a line, this holds as a likelihood-ratio bound
at every mark size, not only infinitesimal marks. Positive mixtures
preserve the same bound for log P_i and log P. Consequently, with
eta=|w|r^{-1/sigma},

\[
 {u'\over u},\quad {1-u'\over1-u}\le e^{2L\eta}.
 \tag{NPR16}
\]

Choose m>0 sufficiently small that

\[
 m\le1/3,\qquad {4mL\over1+m}\le1 .                  \tag{NPR17}
\]

All choices are fixed before alpha tends to zero. Equations NPR13--17
give

\[
 {\cal D}_{q,m}\ge {1-m\over1+m}
  \iint e^{-4mL\eta/(1+m)}N^w(\delta u)^2\,dy\,\nu(dw).
 \tag{NPR18}
\]

The exact backward observer-copy debit is

\[
 {\cal D}_{\rm copy}
 =\iint a e^{-\eta}P(\delta u)^2\,dy\,\nu(dw).
 \tag{NPR19}
\]

Since N^w>=q_0 P, NPR14 and NPR17 imply

\[
 {\cal D}_{\rm copy}\le\tfrac12{\cal D}_{q,m}.
 \tag{NPR20}
\]

The exponential tempering in NPR14 is essential to this all-mark payment.
No original physical large mark has been removed or replaced by the copy.

## 5. The resulting native current and its exact unresolved term

Let dD_box^h be the actual Brier secant loss at literal true-box receivers.
For continuous losses this is the first-variation loss; for finite removals
use the exact concave secant. Since 0<=beta_i<=1, it is bounded by the
removed h mass. The complete current proved above is

\[
 dE\ge
 \left[{\cal X}_q+\tfrac12{\cal D}_{q,m}+{\cal S}_{\rm native}\right]dt
                  -dD_{\rm box}^h ,
 \tag{NPR21}
\]
\[
 {\cal X}_q=\iint\delta{\cal W}^w\,\delta u\,dy\,\nu(dw),
 \qquad
 {\cal S}_{\rm native}
 =c\sum_i\int {mk\over1+kF}\,h B_i\,{\cal N}\,d\mu_i .
 \tag{NPR22}
\]

Positive singular source measures from the fold can be retained in
S_native. All formulas are first valid at positive observation floor and
finite classical stage; annular truncation and the exact positive
identities pass to full marks.

For a row independent of the latent source and original color,
N_i^w=q(t,w)P_i, so W^w=0. Thus NPR21 gives a genuinely nonnegative current
apart from the literal box receipt. In particular the negative
constant-row sourcewise profile currents in NHP31 are not imported here.

For the actual general common row the remaining coefficient covariance
X_q is signed. No inequality in this note absorbs it. In particular one
must not spend D_q,m a second time when estimating X_q or S_native.

## 6. Coarse, fine, and true receiving faces on these very populations

At the exact anchor laws, F_0<=C alpha and hence
h_0>=(1+C theta)^{-m}. The two initial positions lie in the fixed
normalized compact geometry. Positivity and continuity of TKH's fixed
coarse observation density give a structural positive coarse E, uniformly
for horizons in a fixed compact positive interval. This remains true
after the classical j limit.

There is no hard cap. For the fine face make only a static decomposition
of the same weighted prior. A wrong original branch,
|clip W-I|>=1/2, has mass O(alpha) by NPR2 and h<=1.
On the correct branch, the raw overshoot barrier implies

\[
                         F\ge |W-I|.                \tag{NPR23}
\]

For any L_alpha tending to infinity, the remaining sources with
F>=alpha L_alpha have weighted mass at most

\[
                   (1+\theta L_\alpha)^{-m}.        \tag{NPR24}
\]

Every other source is within alpha L_alpha of its original raw bit.
The sharp same-time alpha modulus then gives their opposite-color
phase separation at least exp(-4L_alpha-C), after the classical limit.
For any fixed K>0 choose

\[
 L_\alpha={K\over16}\log(1/\alpha),\qquad
 r_f=\alpha^{\sigma K},\qquad R=\alpha^{-K/2}.
 \tag{NPR25}
\]

The physical size of the standardized TKH noise ball is at most
C r_f^{1/sigma}R, which is smaller than that separation for small alpha.
The opposite good-source central output supports are disjoint. The
actual exponential TKH tail, bounded Brier first variations under
addition of the discarded static masses, and NPR24 give

\[
 E_f\le C e^{-c\alpha^{-K/2}}
       +C(1+\theta L_\alpha)^{-m}+C\alpha+o_j(1)
 \longrightarrow0.                                 \tag{NPR26}
\]

This is an unweighted fine-face limit. It is not claimed to pay an
additional r_f^{-gamma} factor.

At fixed alpha, the minimum true-box receiving F tends to infinity.
Therefore h_receiver=(1+kF_receiver)^{-m} tends uniformly to zero.
The total literal receiving h mass, and hence D_box^h, tend to zero.
This uses the actual receiver; setting it to zero beforehand would
not justify NPR21.

The order remains j to infinity at fixed alpha and positive floor,
then alpha to zero with NPR25.

## 7. A sufficient signed gate, and the next actual obligation

At a fixed positive horizon, or integrated over a fixed horizon interval
with the original actual populations, the sufficient remaining estimate is

\[
 \liminf_{\alpha\downarrow0}\liminf_{j\to\infty}
 \int_0^{T-r_f}
   \left[{\cal X}_q+\tfrac12{\cal D}_{q,m}
                      +{\cal S}_{\rm native}\right]dt\ge0 .
 \tag{NPR27}
\]

Then NPR21 contradicts the positive coarse face and NPR26.
This gives a zero-clock reduction with all sources and receiving faces
already paid, but NPR27 is not proved.

The next mathematical action is to use the actual common folded selector
and the original material-bit control to estimate X_q against these
specific retained terms. Replacing I by the raw or clipped W must retain
the weighted product terms and the moving posterior; NPT31's warning
that its main derivative can reconstruct the energy still applies.

## Frozen provenance

- NFC31: native_common_fold_strict_curvature_near_cap.md,
  56d129073524b79e267918b34ce2af341689fe97.
- NBL31: native_nonnegative_barrier_exponential_ledger.md,
  44420c59906d769e7c42df891bcd838bf6ba6009, for global receiver/barrier facts.
- CPB v2: classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d.
- TKH29 v2: native_tempered_kinetic_horizon.md,
  5ed5d24c8d0f77d25510feb963c16cd8cf63296e.
- PBS29 v1: native_positive_brier_square_and_prior_heat.md,
  208b71a3c871059dfeadddb36c26dec525af736c.
- SFC31 v1: root_stopped_fold_original_law_brier_current.md,
  24bd3f7d59611b6ee95cb570e597268a128a5a6a, for the same sharp fine geometry.
  This note uses only a static prior split and introduces none of its stops.
- NPT31: native_posterior_covariance_and_material_test_control.md,
  63dad1856cec0e5bc8ef8281d73c9754c26355cf.


## Version note

Version 1, Git blob d27fffd2d0604a5d9e4f087ebf9c39338475d78c,
is retained under ../versions. The independent audit noticed that the
actual NBL barrier can grow like |w|^(2alpha). Version 2 explicitly
states its already inherited 2alpha<sigma tail restriction; no current,
face, or gate formula changes.
