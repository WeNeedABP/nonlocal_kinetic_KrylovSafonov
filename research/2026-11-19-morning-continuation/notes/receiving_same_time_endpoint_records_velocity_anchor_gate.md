# Same-time endpoint records and the same-position native anchor gate

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **SER32**, version 1.1.
Status: auxiliary actual-record theorem in every dimension; conditional
native exclusion for 0<sigma<1. Independent audit requested.
No unrestricted Holder theorem, nor a uniform velocity Holder estimate
for the original target class, is yet claimed.

The new record label is (actual receipt time, predicted free endpoint).
It gives up equality of the receiving center velocities, while retaining
their quantitative closeness when the two starting positions coincide.
This avoids the asynchronous physical clocks of PRM's common-line label.
It does not reset a clock or assign source to a free bridge.

## 1. Exact inputs and scope

The following complete sources were read:

- PRM31 v2, ../../2026-11-18-late-continuation/notes/communication_compatible_center_first_record_budget.md,
  ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f.
- SRS32, receiving_source_paid_common_time_packets.md,
  1964af5881b58a91fe8b37b799a36e3e7034216a.
- SXF32, receiving_source_preserving_spatial_freeze.md,
  52c3503d3eecd72e8671396618aa92694e887f23; audit
  16cd192a2046b2b5043728e25d7cb337590cdd6c.
- RFP32, receiving_rare_records_frozen_continuation_ledger.md,
  282e8d17553d4456b897b92004ac8cc193740035; audit
  927c829e7e13f417553765bb9156837d0284a70f.
- NDF, ../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md,
  0f184cb691962419934f90accfa723bed27e1a36.
- ZBU32, native_zero_birth_union_source_budget.md,
  13364903477669cc33c67f721b252a011b191c57.

Use SEPARATE compatible envelopes U_i=inf(h_i+Q_t) of the two original
nonnegative classical fields, with
\[
 Q_t(x,c;y,v)=\frac{|x-y-(t-h)(c-v)|^2}{2\delta}
                       +b|c-v|^2.                     \tag{SER1}
\]
The focus is the actual final observation time h. Each color has its
own actual UGL center law before its original source exit, with
structural even stable bounds q_- and q_+. The immutable color i is
not changed by the selector.

At a genuine center jump, retain the literal shifted old contact
candidate. Its height is U_i(post)+G, with G>=0 the full same-penalty
receiving gap. The actual source law supplies, for its honest stopped
experiment, the interface
\[
 E U_i(\theta)+c_G E\sum_{s\le\theta}G_{\Delta C_s}
       +c_A E\int_0^\theta(A_{h_i}+A_{U_i})\,ds
                         \le b_i+A_i E\theta,          \tag{SER2}
\]
with fixed positive structural c_G,c_A. It is enough to retain any
smaller fixed coefficients from UGL's source/gap decomposition.
PRM's record-height argument is exactly the use of this interface.
Let C_src=max(1,c_G^{-1}).

The record construction below only needs 0<sigma<2. The subsequent
spatial freezing uses the proved SXF range 0<sigma<1.

## 2. A genuine common record measure in every dimension

After one common Galilean translation suppose
\[
 |X_i(0)|\le R h,\quad |C_i(0)|\le M_0,\quad
             0\le R\le1,\qquad 0<\eta\le1/4.          \tag{SER3}
\]
The equal-position case is X_0(0)=X_1(0)=0, and then R=0.

Fix M=M_0+1. Before a first tag, use the predictable prequiet gate
that the center velocity has stayed in B_M and the original source
is still valid. In this gate, for 0<t<=eta h,
\[
                         |X_i(t-)|\le Rh+Mt.          \tag{SER4}
\]
Choose a fixed unit vector e and the fixed ball
\[
 A=B_1(ae),\qquad a=8(M+2),
\]
and consider target endpoints y in hA.

For a current sender (X,C) and actual time t, define
\[
 c_y=\frac{y-X}{h-t},\qquad
 w_y=c_y-C,\qquad
                      y=X+(h-t)(C+w_y).              \tag{SER5}
\]
The last expression is the free endpoint at the ACTUAL time h
following the current received center. Uniformly on SER3--4 and
y in hA, there are fixed constants 0<c_-<c_+<infinity, depending
only on M and dimension, such that
\[
              c_-\le|w_y|\le c_+,\qquad |c_y|\le c_+ .
\]
The choice of A away from the bounded possible senders ensures the
strict lower bound. The Jacobian from w to y is (h-t)^d. Therefore
the actual jump intensity in this label is
\[
 q(t,w_y)|w_y|^{-d-\sigma}(h-t)^{-d}\,dy\,dt
                             \ge b_*h^{-d}\,dy\,dt,   \tag{SER6}
\]
where one fixed b_*>0 can be used for every R<=1 and eta<=1/4.

Reserve this finite channel while the gate is open, by ordinary
thinning of actual jumps. Its total tag rate is the constant
\[
                              k_*=b_*|A| .
\]
The reserved channel need not itself be increment-even. The complete
original row is unchanged; no evenness or zero drift is asserted for
the row conditioned on avoiding the tag.

At every t<=eta h, the mass of prequiet histories with no earlier tag
is at least
\[
          1-Cq_+t-k_*t-e_{\rm pre}(t).                 \tag{SER7}
\]
This is a union bound using the original stable velocity maximal
estimate and the tag compensator. It is not a conditional-generator
calculation. Here e_pre is the honest original source-exit probability
while the prequiet center remains in the displayed compact region.
In the classical native application that compact is all-contact-valid
for sufficiently large j, so e_pre is zero. More generally supply an
actual bound making SER7 at least 1/2.

For sufficiently small h, the two projected FIRST-record measures
therefore both dominate
\[
 \zeta(dt,dy)=\frac{b_*}{2}h^{-d}
        {\bf1}_{(0,\eta h)}(t){\bf1}_{hA}(y)\,dt\,dy ,
 \qquad
                     m_{\rm rec}=\frac{k_*}{2}\eta h. \tag{SER8}
\]
Each record law is the actual first reserved jump, with its entire
history and literal receivers. Retain zeta by its own Radon--Nikodym
acceptance factor, then join the two retained histories over the
common (t,y). Their receipt times are now EXACTLY equal.

The two receiving center velocities are c_i=(y-X_i(t-))/(h-t).
Consequently
\[
 |c_0-c_1|
 \le\frac{|X_0(0)-X_1(0)|+2Mt}{h-t}
 \le\frac{2R+2M\eta}{1-\eta}.                          \tag{SER9}
\]
For identical initial position, the R term is zero. Their free
center endpoints at h are exactly the common y, in every dimension.

## 3. Source payment through the actual receipt

Stop each original source experiment at its first reserved tag,
prequiet/source exit, or eta h. The nonnegative terminal term and
all actual realized gaps stay in SER2. At a retained tag,
\[
 h_i(t,Y_i,V_i+w_i)+Q_i=U_i(t,X_i(t-),c_i)+G_{w_i}.
\]
Thus
\[
 \int[h_i(t,Y_i,V_i+w_i)+Q_i]\,d\pi_i
                  \le C_{\rm src}(b_i+A_i\eta h)=:B_i,
 \quad
 \int U_i(t,X_i(t-),c_i)\,d\pi_i\le B_i.               \tag{SER10}
\]
Rejected and untagged actual gaps are not deleted from the source
calculation; they are simply nonnegative terms that can be dropped
after the full stopped estimate.

At zero birth,
\[
                     \frac{B_i}{m_{\rm rec}}
                   \le\frac{2C_{\rm src}A_i}{k_*}.    \tag{SER11}
\]
In particular reducing eta does NOT cause a 1/eta loss in this
source certificate. The pre-receipt source runs only for eta h.
For nonzero birth its exact cost b_i/(eta h) remains; it cannot be
discarded. The ZBU limit takes j to infinity at fixed alpha and at
the already selected positive eta,h before this term is removed.

## 4. Actual frozen futures meet at a common spatial center

Given the joined packet, let both colors start the explicit SXF
upper-core law at the received CENTER (X_i(t-),c_i) and at its true
common receipt time t. Freeze its spatial row along its own
\[
                    \bar x_i(s)=X_i(t-)+(s-t)c_i .
\]
These two lines satisfy bar x_i(h)=y. Their newly sampled futures are
actual Borel strong Markov kernels, conditional on the already known
packet. Each is stopped honestly at height H, distance r from its
own line, or its true original source-domain exit.

Let E_i be the complete SXF freezing plus upper-core source debit,
with the fixed parameters H,r,delta,b,epsilon,kappa,rho. Put A'_i=A_i+E_i.
The source pays
\[
 B'_i=B_i+m_{\rm rec}A'_i h                         \tag{SER12}
\]
for terminal U_i and the full source curvature. The deleted mass is
at most
\[
 \ell_i\le B'_i/H
          +C m_{\rm rec}h^{1+\sigma}r^{-\sigma}
          +e_{{\rm dom},i}.                           \tag{SER13}
\]
The literal stopped height and overshoots remain in this inequality.

Conditional on any joined packet, both unconditional frozen spatial
laws at time h have free center y and age h-t in [3h/4,h]. After
normalization by h^(1+1/sigma), NDF's density/gradient bounds and
its finite-reset tube lower bound are uniform in the row, packet,
metric, and absolute receiving velocity. The elementary proof
RFP9--10 therefore gives a common SPATIAL component of mass at least
vartheta_0>0. In particular no comparison of two spatial centers
separated by t(C_0(0)-C_1(0)) is made. That difference was removed
exactly by the two distinct c_i in SER5, before the future was sampled.

Integrating and removing honest failures leaves common terminal
center-position mass at least
\[
                  \vartheta_0m_{\rm rec}-\ell_0-\ell_1. \tag{SER14}
\]
Lift it by conditional contact/velocity kernels as in RFP32. Its two
marginals remain dominated by their original frozen future laws.
No full phase or terminal velocity density is required.

For any zeta_v>0, the actual velocity maximal bound removes at most
C m_rec h zeta_v^(-sigma) from either marginal to arrange
|C_i(h)-c_i|<=zeta_v. On the remainder SER9 implies
\[
 |C_0(h)-C_1(h)|
             \le\frac{2R+2M\eta}{1-\eta}+2\zeta_v.    \tag{SER15}
\]
Terminal height is paid directly by SER12. No curvature at one
unpriced deterministic time is used.

## 5. A compatible parameter order for same-position sharp native anchors

Here the additional native premise is EXACTLY ZBU's unit sharp
same-time modulus in its displayed kinetic metric, together with
its zero-birth original fields and source rates A_i bounded by one
structural A_* after the classical limit. Suppose further that the
two normalized anchors have the same spatial position.

The result is that such a family cannot persist for alpha tending
to zero when 0<sigma<1. This is a statement about that exact sharp
family. A velocity-only seminorm normalization does not automatically
supply ZBU's unit joint modulus; Section 6 keeps that issue separate.

All choices below are made before alpha or j varies.

First, SER8 fixes k_*>0 and Section 4 fixes vartheta_0>0 from the
structural tuple and a fixed bound on the normalized anchor velocities.
Let
\[
                       K_0=1+\frac{4C_{\rm src}A_*}{k_*}.
\]
Choose a common height cap H so large that every Markov deletion
B'_i/H and the final terminal sum-height deletion can together use
at most vartheta_0 m_rec/4 once B'_0+B'_1<=2K_0 m_rec.
For example H>=100 K_0/vartheta_0 is sufficient after increasing
the harmless structural factor.

Next choose L with
\[
                         L>2H+2c_0+10,              \tag{SER16}
\]
where c_0 is ZBU's lower barrier constant. Choose eta>0 and zeta_v>0
so small, and b so large, that
\[
 \frac{2M\eta}{1-\eta}+2\zeta_v+2\sqrt{H/b}
                                             \le e^{-L}/2.
\]
Choose delta so small that
\[
                       [2\sqrt{2\delta H}]^{1/(1+\sigma)}
                                             \le e^{-L}/2. \tag{SER17}
\]
Now fix all SXF parameters: sigma<kappa<2-sigma, epsilon>0,
a source-safe r>0 satisfying its full-tail absorption, and rho>0.
Their finite source debit E_i is bounded uniformly using S<=1.
It can be very large; it is FIXED at this stage.

Only now choose h>0 sufficiently small that

- the prequiet probability in SER7 is at least 1/2;
- (A'_0+A'_1)h<=1;
- C h^(1+sigma)r^(-sigma) and C h zeta_v^(-sigma) together
  use at most the assigned fixed fraction of vartheta_0;
- the complete original time/source buffer contains [0,h].

This is possible because all earlier parameters are fixed.
There is no h^(-sigma) height requirement in SER11.

At fixed alpha, let j tend to infinity so the birth terms
b_i/(eta h), source-domain exit masses divided by m_rec, and
classical approximation errors vanish. A positive common-position
submeasure remains after the terminal height cap and velocity
deletions. At one of its pairs, both actual contacts satisfy
\[
 h_i(h,Y_i,V_i)\le H,\qquad Q_i\le H.
\]
Because the metric focus is the actual final time h and the centers
have the same position X,
\[
 |Y_0-Y_1|\le2\sqrt{2\delta H},\qquad
 |V_0-V_1|\le2\sqrt{H/b}+|C_0(h)-C_1(h)|.
\]
Thus SER15--17 put their original kinetic distance at most e^(-L).
The original contacts are inside the approximation box for large j,
by the same all-contact localization used in ZBU.

ZBU12 gives the original raw-profile difference
\[
 W_j(h,Y_1,V_1)-W_j(h,Y_0,V_0)
                       \ge1-2\alpha(H+c_0)-o_j(1).
\]
The EXACT unit sharp modulus gives the upper bound
e^(-alpha L)+o_j(1). In the prescribed j then alpha order,
\[
                        1\le e^{-\alpha L}
                                     +2\alpha(H+c_0)
\]
is impossible for all sufficiently small alpha by SER16.

This proves the stated same-position sharp-native exclusion in
every dimension for sigma<1. It uses genuine receipt time, its own
future source law, common spatial centers only at the final time,
and the actual original contact comparison. No receiving fiber
has been replaced by a center value.

The same proof tolerates a sufficiently small fixed initial
spatial separation, provided SER9's extra term 2R/(1-eta) fits
the velocity margin and |X_0(0)-X_1(0)|<=2R h for the h selected
above. That is a fixed narrow cone of sharp native anchor geometries,
not every unit kinetic separation.

## 6. The unresolved conversion to a target estimate

VM25 and VSI already prove that a uniform velocity Holder seminorm
for original solutions would imply the requested joint estimate:

- ../../legacy-root/notes/2026-10-25/velocity_modulus_interpolation_20261025.md,
  5ac0e9e16884740a83678312b98953d597b4e08d;
- ../../2026-11-03-evening/counter_velocity_to_spatial_holder.md,
  4369b44379c4f9cd1d0c30fc3977f2fce97babfa.

Their velocity-to-spatial constant is not one. A blowup normalized
only by a bad velocity seminorm may therefore have a joint modulus
C d^alpha with C>1. Substituting that into Section 5 would leave
C e^(-alpha L), whose limit is C, and would invalidate the
first-order contradiction. No such substitution is made.

This terminal constant is not, by itself, an impossibility result.
If a velocity-normalized family already supplied the SAME structural
zero-birth source A_*, one could at each fixed sufficiently small
alpha choose L=L(alpha) so that C exp(-alpha L)+2alpha(H+c_0)<1,
then choose h last and take its classical limit. The more serious
missing premise is that the usual barrier based on C d^alpha has
own-anchor height (C-1)/alpha. Its contribution divided by the rare
record mass does not vanish as h decreases. A proof must therefore
recover the nonnegative zero-birth source with the required rate;
changing only the terminal comparison constant is not enough.

Conversely the existing unit joint sharp family can have a
substantial spatial anchor separation. SER's small-time common
record mass then reverts to the rare ballistic scale, with the
height competition recorded in RFP32. The proof has not shown that
a worst joint pair can be chosen in the same-position cone.

The next precise task is a sharp-pair selection/normalization that
retains unit control, zero birth, and an O(h) actual source on this
geometry, or a direct quantitative original velocity estimate that
does not incur the nonunit spatial normalization. Until that is
proved, SER32 is an auxiliary native geometric gate, not a solution
of the original target in sigma<1.
