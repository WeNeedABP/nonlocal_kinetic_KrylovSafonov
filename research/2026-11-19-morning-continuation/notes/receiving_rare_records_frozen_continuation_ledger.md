# Genuine rare records followed by source-preserving spatially frozen laws

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **RFP32**, version 1.
Status: proved auxiliary packet/source ledger and conditional communication
criterion; independent audit requested. The unrestricted target is open.

This combines PRM31's real first records, SXF32's changed law with its own
proved source inequality, and the already established NDF spatial theorem.
It does not identify a center position with an original contact position.
It retains the rare-record height, actual physical clocks, immutable color,
complete receiving values, and every honest exit.

## 1. Exact inputs and the law being used

Read sources:

- PRM31 v2,
  ../../2026-11-18-late-continuation/notes/communication_compatible_center_first_record_budget.md,
  blob ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f.
- SRS32 v1, receiving_source_paid_common_time_packets.md,
  blob 1964af5881b58a91fe8b37b799a36e3e7034216a.
- SXF32 v1, receiving_source_preserving_spatial_freeze.md,
  blob 52c3503d3eecd72e8671396618aa92694e887f23; independent
  audit 16cd192a2046b2b5043728e25d7cb337590cdd6c.
- NDF, ../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md,
  blob 0f184cb691962419934f90accfa723bed27e1a36.
- ZBU32, native_zero_birth_union_source_budget.md,
  blob 13364903477669cc33c67f721b252a011b191c57.
- ARH32, receiving_actual_rare_height_lag_sharpness.md,
  blob 01eab7646c32e8016d78ee792ae05577a0936255.

Let h_i>=0, i=0,1, be the two original classical fields, with the full
sub-stable receiving growth and original pointwise source assumptions
of UGL/SXF. Use the SAME compatible metric
\[
 Q_t(x,c;y,v)=\frac{|x-y-(t-T_*)(c-v)|^2}{2\delta}
                   +b|c-v|^2 .
\]
For this note use the SEPARATE envelopes
\[
                  U_i(t,x,c)=\inf_{y,v}(h_i+Q_t).       \tag{RFP1}
\]
The immutable label is i. There is no union-envelope color switch to
be silently identified with that label. Every source contact of U_i
belongs to the original h_i. The one-field specialization of UGL/SXF
supplies the same source and full receiving-curvature ledgers.

The range of this particular freezing result is 0<sigma<1. Fix
sigma<kappa<2-sigma, epsilon>0, and a positive upper-core cutoff rho.
At a deterministic prescribed spatial path xbar(t), the SXF law uses
the position-independent row
\[
 \bar q_i(t,c,w)=m-\frac{\Lambda}{2}
 \frac{\delta_w^2U_i(t,\bar x(t),c)}
 {\sqrt{(\delta_w^2U_i(t,\bar x(t),c))^2+
                \epsilon^2\min(|w|^\kappa,1)^2}},
\]
outside |w|<=rho, and the constant upper row Lambda+lambda/2 inside
that core. Here m=(Lambda+lambda)/2.

This is SXF's explicit finite-interlacing strong Markov family. It is a
NEW continuation law. Its source inequality is independently proved on
its own honest safe set; it is not inferred by transferring the old
q_U occupation budget.

Write
\[
 A'_i=A_i+E_{\rm fr}(H,r,\delta,b,S,\epsilon,\kappa)
                   +E_{\rm core}(\rho,\delta,b,S),     \tag{RFP2}
\]
where the complete full-tail expressions are exactly SXF13 and SXF16.
Their premises include
\[
 r\le1,\qquad r^2\le\frac{\lambda\epsilon}{128\Lambda D},
 \quad D=(2\delta)^{-1},\quad
 S=\sup|t-T_*|.
\]
Stop when U_i reaches H, when |X-xbar| reaches r, or when a true
original source contact exits its valid region. At that stop retain
the literal original receiving/center exit values. The SXF source
gives, with structural positive c_*,
\[
 E U_i(\theta)+c_*E\int(A_{h_i}+A_{U_i})\,dt
                       \le U_i(\text{birth})+A'_i E\theta. \tag{RFP3}
\]
Elapsed time in RFP3 is measured from the specified birth. The full
absolute second-difference quantities have no receiving cutoff.

## 2. Start only at the true received center

Use the scalar PRM construction, so d=1 in this application. The
following conditional future argument itself holds in every dimension
if a corresponding vector record joining is supplied.

Let pi be PRM's finite joining of actual first-record histories, mass
m_rec>0, over the common line label (beta,c). For each color the true
receipt time T_i is in [s,s+h], and the RECEIVED CENTER is
\[
                   X_i(T_i)=\beta+(T_i-s)c,\qquad C_i(T_i)=c.
                                                               \tag{RFP4}
\]
Let the true original candidate at that record be (Y_i,V_i+w_i), with
its old contact penalty Q_i. Keep its actual bound
\[
 \int [h_i(T_i,Y_i,V_i+w_i)+Q_i]\,d\pi\le B_i.           \tag{RFP5}
\]
At the center in RFP4, the old shifted original candidate is a legal
competitor. Hence
\[
               \int U_i(T_i,X_i(T_i),c)\,d\pi\le B_i. \tag{RFP6}
\]
This is the only conversion of the record height that is used.

Given the complete joined packet, set
\[
                         \bar x(t)=\beta+(t-s)c.
\]
Start, independently for the two colors conditional on that packet,
the explicit row of Section 1 at its own true time T_i and its
received CENTER in RFP4. The row can depend on the entire fixed
packet through beta,c,T_i and the deterministic field U_i. There is
no anticipation of either newly sampled future. Both future laws
are Borel kernels and have total conditional mass one.

For all observation times t in J=[s+2h,s+3h], their genuine ages lie
in [h,3h]. The physical observation time is exactly the same for
both colors; their starts have not been reset to a fictitious time.

By RFP3 and RFP6, for the honest stopped futures through s+3h,
\[
 B'_i:=B_i+3m_{\rm rec} A'_i h
\]
pays their terminal U_i and all the curvature in RFP3. In particular
the mass of paths that reach height H is at most B'_i/H. This bound
includes packets whose birth height already exceeds H; stop them at
birth and retain their literal nonnegative value.

The upper-row stable maximal bound, conditional on the packet, gives
\[
 \Pr\left(\sup_{T_i\le t\le s+3h}|X_i(t)-\bar x(t)|>r\right)
              \le C h^{1+\sigma}r^{-\sigma}.           \tag{RFP7}
\]
Indeed X_i-bar x is the time integral of C_i-c. Apply the velocity
maximal bound at threshold r/(3h), with fixed dimensional constants.

Thus the total lost mass for color i is bounded by
\[
 \ell_i\le B'_i/H
       +C m_{\rm rec}h^{1+\sigma}r^{-\sigma}
       +e_{{\rm dom},i}.                              \tag{RFP8}
\]
The final term is the ACTUAL original source-domain exit mass. At
fixed finite parameters in ZBU's classical growing boxes it tends
to zero as j tends to infinity; this requires the same all-contact
and literal-overshoot check as UGL/SXF. No source estimate is used
after that exit.

## 3. A uniform spatial overlap for the unconditioned frozen futures

Here is an elementary consequence of NDF which is useful to keep
separate from any contact-image conclusion.

Consider any two of the unconditional future laws in Section 2,
conditional on one joined packet, at one t in J. Put
\[
 k=1+\sigma^{-1},\qquad
 Z_i=\frac{X_i(t)-\bar x(t)}{h^k}.
\]
Galilean translation by c and kinetic scaling by h preserve the
fixed row bounds and position independence. The two ages become
numbers in [1,3]. NDF therefore gives densities p_i with
\[
 \|p_i\|_\infty\le C_0,\qquad
 \|\nabla p_i\|_\infty\le C_1,\qquad
 E|Z_i|^\beta\le C_2,\quad 0<\beta<\min(1,\sigma).       \tag{RFP9}
\]
The constants depend only on the structural tuple and beta, not on
the packet, rho, metric, coefficient derivatives, or absolute c.

For completeness, these bounds imply a positive overlap uniformly
over the two rows. Choose R so C_2/R^beta<=1/4. Some z_0 in B_R has
\[
 p_0(z_0)\ge a_0:=3/(4|B_R|).
\]
By the gradient bound, p_0>=a_0/2 on a ball B_r0(z_0), where r_0>0
is structural. The finite-reset tube construction in NDF gives a
uniform positive probability eta_0 that the other normalized
position lies in this ball. To see why its hypotheses fit, start
the normalized velocity at zero, choose a bounded polygonal
velocity path whose integral lies at z_0 over the given age in
[1,3], and require a sufficiently narrow velocity tube. The finite
reset/tube lower bound is uniform for targets z_0 in B_R and ages
in [1,3]. It uses the actual position-independent velocity family;
it never conditions its generator on an accepted future event.
Since p_1<=C_0,
\[
 \int\min(p_0,p_1)\,dz
 \ge \frac{a_0}{2C_0}\Pr(Z_1\in B_{r_0}(z_0))
 \ge \vartheta_0>0.                                  \tag{RFP10}
\]
The same conclusion follows if harmless constants in a_0 are
decreased to account for a density supremum attained only by a
limit.

This proves overlap of SPATIAL marginals. It proves no velocity or
full phase density. In particular it is compatible with AVS's
x-independent rows with singular phase occupation.

The densities can be chosen jointly measurable by NDF's Fourier
inversion. Their pointwise minimum defines a measurable common
spatial submeasure. Integrating over the joined packet and t in J
gives a common component of the two extended center occupations
(with beta,c retained), of mass at least
\[
                         \vartheta_0m_{\rm rec}h.      \tag{RFP11}
\]
On restricting both marginals to their honest safe futures, the
common mass is at least
\[
                  h[\vartheta_0m_{\rm rec}-\ell_0-\ell_1].
                                                               \tag{RFP12}
\]
This is the elementary inequality for common parts after deleting
submeasures. No source law is assigned to the maximal coupling:
each marginal remains a submeasure of its own already constructed
changed law.

For use below, disintegrate each center occupation over its spatial
projection and retained packet, then couple the two conditional
velocity/contact laws by their product over the common spatial
submeasure. Its two lifted marginals are still dominated by the
original extended occupations. All these are standard Borel spaces,
so the disintegrations and the lifted finite measure can be chosen
measurably. No terminal velocity density is used.

## 4. Literal original receivers can be paid on that common center component

One may additionally restrict each center velocity to
\[
                      |C_i(t)-c|\le M h^{1/\sigma}.
\]
The upper-row tail removes at most C M^{-sigma}m_rec h from each
occupation. Choose structural M large after vartheta_0 is fixed.

For each retained common label c, choose a common probe-velocity
density uniform on a ball of radius M h^{1/sigma} centered at
c+4M h^{1/sigma}e, with one fixed unit e. This ball lies at distance
between 2M h^{1/sigma} and 6M h^{1/sigma} from every retained center
velocity. Therefore its density rho_c(u) obeys
\[
 \rho_c(u)\le C_M h\,|u-C_i(t)|^{-d-\sigma},\qquad
 \int_{\operatorname{supp}\rho_c}|u-C_i|^{-d-\sigma}\,du
                                      \le C_M/h.      \tag{RFP13}
\]
There is no singular near-zero mark integral in this annular probe.

Let (Y_i,V_i) be the true source contact of U_i at this actual center
and time, with penalty Q_i. The literal original receiving value
for center probe u is
\[
                 H_i^{\rm rec}(u)
                    =h_i(t,Y_i,V_i+u-C_i)+Q_i.         \tag{RFP14}
\]
The original opposite receiver is nonnegative. Hence pointwise
\[
 H_i^{\rm rec}(u)
 \le|\delta_{u-C_i}^2h_i(t,Y_i,V_i)|+2U_i(t,X_i,C_i).
\]
Using RFP13, the source RFP3, and the ordinary stopped-height bound
at each physical time yields
\[
 \int_J\!\int\!\int H_i^{\rm rec}(u)\rho_c(u)\,du\,
                 d(\text{retained occupation})\,dt
                                      \le C_M h B'_i. \tag{RFP15}
\]
Here the retained measure is dominated by its own actual future
law. The receiving integral is an ordinary full-curvature estimate;
it is not a newly forced physical jump. All original receiving
values in RFP14 are kept.

If the bracket in RFP12 and the velocity restriction leave
vartheta m_rec h>0, the normalized sum of literal candidate
heights in RFP14 is thus at most
\[
                      \frac{C_M(B'_0+B'_1)}
                                   {\vartheta m_{\rm rec}}.
                                                               \tag{RFP16}
\]
This is a genuine same-time, common-center-position receiver
construction. The rare normalization B_i/m_rec remains present.

## 5. The exact contact-image distinction

At a common center position x and common probe center velocity u,
write the original offsets before probing as
\[
 a_i=x-Y_i-(t-T_*)(C_i-V_i),\qquad d_i=C_i-V_i.
\]
The ORIGINAL receivers from RFP14 are
\[
 (Y_i,V_i+u-C_i)
       =\bigl(x-a_i-(t-T_*)d_i,\ u-d_i\bigr).           \tag{RFP17}
\]
Thus common (t,x,u) for the centers does not give common original
position. The two original positions differ by
a_1-a_0+(t-T_*)(d_1-d_0). NDF contains no assertion about the
pushforward under either actual contact map.

There are two possible legitimate next interfaces.

1. Use the already proved native fixed-metric finite-height
   separation: choose a candidate height cap H_rec, then choose the
   metric so every pair in RFP17 of penalty <=H_rec has kinetic
   distance <=exp(-L), with L>2H_rec plus the exact barrier constants.
   Markov's inequality applied to RFP16 then produces a forbidden
   pair only if all parameter and retained-mass inequalities close.

2. Prove an additional same-time common ORIGINAL contact-image
   component, retaining the full source and literal receivers. Such
   a result would bypass the finite-distance comparison, but is not
   supplied by center density or by pointwise classical smoothness
   at each approximation index.

For example a scalar smooth proximal map can have derivative
\[
                       \frac{dY}{dX}
                         =\frac1{1+\delta h''(Y)}
\]
at a strictly convex local well. Center density alone imposes no
lower bound on this derivative. This is an explanation of the
missing implication, not a native counterexample: exact paired
source and receiving work could constrain its averaged collapse.

## 6. What the displayed native certificates permit, and do not permit

With zero-birth ZBU fields and a short record window h at unit
spatial separation, PRM's explicit carrier choice C_* comparable
to h^{-1} gives
\[
 m_{\rm rec}\asymp h^{1+\sigma},\qquad
 B_0+B_1\le C h.
\]
The AVAILABLE normalized height certificate is consequently of
order h^{-sigma}. To retain a fixed portion through RFP8 and RFP16
by these certificates requires caps at least that large.

A native metric sufficient for separation at cap H_rec has
delta bounded above by a structural multiple of
H_rec^{-1}exp[-2(1+sigma)L]. SXF's full-tail absorption then requires
\[
 r\le C\sqrt{\epsilon/H_{\rm rec}}\,
                    \exp[-(1+\sigma)L].
\]
The strip failure in RFP7 is small only if the displayed sufficient
comparison permits
\[
       h^{1+1/\sigma}\ll r .
\]
Thus these specific bounds ask for h exponentially small in L,
while the certified height and required L grow at least as
h^{-sigma}. They do not supply a small-h compatible parameter
regime. This is a limitation of the combined sufficient
certificates, not a lower bound on the actual native loss.

ARH32 already shows that a generic original receiving-height
estimate cannot improve B/m_rec merely by conditioning on genuine
rare records. It is not the exact complementary native family.
RCL32 likewise keeps the success probability when a crossing level
density is concentrated. Neither calibration rules out a new
native signed, source-sensitive, or contact-image argument.

The concrete next action is therefore to use the paired native
source to control a measurable defect of the ACTUAL contact
pushforwards, or obtain an improved joint receiving-height/lag
balance on the SAME rare records. Replacing the original receiver
positions in RFP17 by their common centers would skip precisely
the unresolved step.
