# A direct same-time contact route to the canonical overlap obstruction

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary reduction, author checked; independent review
requested. It simplifies the basic sharp-failure-to-overlap implication.
It does not supply the missing positive overlap bound.

Inputs fully read:

- STF, `same_time_sharp_failure_profiles_20261027a.md`,
  `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`;
- NPC, `near_extremal_parabolic_contact_projected_separation_20261027a.md`,
  `de5434dcea9a21f5884e8b07aa4c7bdfd4507dc3`;
- STE, `sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
  `a1de247bcedcfc1a67087f94cacc7252ab3a76b2`, with the complete separate
  reconstruction `sharp_temporal_extension_direct_audit_20261027a.md`,
  `7076955408faf1a59d95f86772bee6f2cbd0d5cf`;
- TRC/TVA, SAC, and CSO4--5 in
  `canonical_same_clock_overlap_reduction_20261027a.md`,
  `04968ccba7b34aa3f147df2648ad9d970a3085e4`.

The original CSO proof used WCE/WCR to select a weighted pair and
normalize its backward range. Here the raw STF unit pair already
supplies the NPC contact, and STE supplies the range. WCE/TIP remain
stronger for time-integrated purity of actual winning fibres.

## DSC1. Raw normalized same-time profile

Let u=u_alpha be an STF ancient continuous homogeneous viscosity
Pucci-sandwich profile. Write p=1+sigma and assume alpha is in the fixed
small range required by STF and STE. Its normalization is

\[
 u(0,0,0)=0,\qquad u(0,x_*,v_*)=1,
\]
\[
 \rho_0((x_*,v_*),(0,0))
       =(|v_*|^8+|x_*|^{8/p})^{1/8}=1,                    \tag{DSC1.1}
\]

and, for EVERY common time t<=0,

\[
 |u(t,x,v)-u(t,y,w)|
       \le P_\alpha(x-y,v-w),
 \qquad P_\alpha(a,b)=(|b|^8+|a|^{8/p})^{\alpha/8}.       \tag{DSC1.2}
\]

In particular |x_*|,|v_*|<=1. No full spacetime sharp seminorm is needed
for the contact calculation below.

Define the global pair envelope

\[
 F(t,v,w)=\sup_{x,y}2\{u(t,x,v)-u(t,y,w)
                                      -P_\alpha(x-y,v-w)\}.\tag{DSC1.3}
\]

It is finite above by zero and finite below at each fixed (t,v,w).
At (t,v,w)=(0,v_*,0) it equals zero, attained at the ACTUAL spatial
pair (x_*,0). Therefore the constant test zero is an upper contact
on a fixed pair-velocity neighborhood, with the past-time convention.
If an upper-semicontinuous envelope is used, it is still at most zero
and has the same equality/contact. No attainment at other parameters
is asserted or required.

## DSC2. Verify every controlled-contact hypothesis directly

Choose a fixed sufficiently small pair-velocity radius r_0. On its
ball about (v_*,0), with the spatial pair held at (x_*,0), the gauge
rho_0 stays bounded below by 1/2. The function P_alpha is smooth there
in velocities, and

\[
 |D_VP_\alpha|+|D_V^2P_\alpha|\le C\alpha.                 \tag{DSC2.1}
\]

The spatial power 8/p exceeds two because p<3. Thus the spatial
first derivatives exist even when x_*=0. At the unit pair,

\[
 (v_*\cdot D_x+0\cdot D_y)
                  P_\alpha(x-y,v-w)
  ={\alpha\over p}\,v_*\cdot x_*\,|x_*|^{8/p-2},          \tag{DSC2.2}
\]

with its continuous zero value at x_*=0. Its absolute value is at most
C alpha. More generally this is (v-w) dot D_a P at the pair.

Use NPC with tau=0, c=2, its pair cost equal to 2P_alpha, its buffer
zero, and its upper test phi=0. Its fixed-pair supporting function Q
is exactly P_alpha. The actual gap is one, all coordinates are in a
fixed compact, (DSC2.1) supplies the fixed-radius jets, and (DSC2.2)
supplies the required lower pair-transport bound. Since tau=0, all
favorable remote-receiver comparisons in NPC use only (DSC1.2).

This also identifies the classical compensating slopes explicitly:

\[
 p_1=D_vP_\alpha(x_*,v_*),\qquad
 p_0=-D_wP_\alpha(x_*,v_*)=p_1,
 \qquad |p_1|+|p_0|\le C\alpha.                           \tag{DSC2.3}
\]

At a classical raw contact the two spatial gradients likewise agree.
The conclusion below does not need pointwise derivatives of u.

The noncompact spatial supremum causes no approximation shortcut.
NPC3 uses a strict local pinning of the DESIGNATED actual pair before
TVA/TRC; it need not track other global winners, including diagonal
ones. The unit separation keeps the pinned velocity test away from
P_alpha's diagonal singularity. A terminal cap is handled by NPC3's
test epsilon/(-t): maximizing contacts lie at negative times, converge
to the designated cap contact, and its extra positive time derivative
improves the lower transport bound. No future extension of the ancient
profile is assumed. These are the exact existing viscosity interfaces
used here.

## DSC3. Pure physical fibres and macroscopic projected separation

NPC2 now gives

\[
 \int|u(0,x_*,v_*+j)-1-p_1\cdot j\chi(j)|\,
                                      |j|^{-d-\sigma}dj
 +\int|u(0,0,j)-p_0\cdot j\chi(j)|\,
                                      |j|^{-d-\sigma}dj
                                      \le C\alpha.         \tag{DSC3.1}
\]

Here chi is a fixed even compactly supported compensating cutoff equal
to one near zero. Choose one fixed absolute receiving annulus A_0
outside the unit velocity ball and outside that cutoff after shifting
by v_*; let rho be its uniform probability density. Since both stable
weights are bounded below on this common receiver set,

\[
 \int\rho(a)|u(0,x_*,a)-1|da
       +\int\rho(a)|u(0,0,a)|da\le C\alpha.                \tag{DSC3.2}
\]

Using the SAME receiving velocity in both values and then (DSC1.2),

\[
        1-C\alpha
       \le\int\rho(a)[u(0,x_*,a)-u(0,0,a)]da
       \le |x_*|^{\alpha/p}.                              \tag{DSC3.3}
\]

Hence, for sufficiently small alpha,

\[
                        c_*\le|x_*|\le1,                  \tag{DSC3.4}
\]

with c_*>0 structural. The raw unit gap therefore cannot be purely
velocital. This is a conclusion at the ORIGINAL raw STF spatial pair,
not at a newly weighted maximizing pair.

## DSC4. STE supplies a common bounded classical realization

Fix the large stopped spatial/velocity domain and receiving annulus
A_1 exactly as in CSO4, using the raw anchor bound |x_*|,|v_*|<=1 and
the fixed A_0 above. All these constants are independent of alpha.
Choose a fixed larger clipping radius R containing the equation and
receiving compacts with a margin. On the fixed backward time strip and
spatial neighborhood, STE6 gives

\[
        -a_R\le u(t,x,v)\le1+a_R\quad(|v|\le R),
        \qquad a_R=C\alpha(1+\log R)R^\alpha.              \tag{DSC4.1}
\]

Clip globally to [-a_R,1+a_R], with the constant enlarged so that
every required compact is unchanged. At base velocities in the fixed
equation ball the two-sided Pucci source debit is at most

\[
              C\alpha(1+\log R)R^{\alpha-\sigma}.          \tag{DSC4.2}
\]

For the already fixed R, both a_R and this source are O(alpha), with
constants uniform in the profile. This uses STE's sharp two-anchor
range directly; no WCR weighted levels or normalization factor M are
needed.

By continuity on the two initial receiving fibres, choose one common
time t_alpha in (-1/4,0) at which (DSC3.2) changes by at most alpha^2.
Its distance from zero may depend on the profile. It supplies the open
future margin needed by TVA, while [t_alpha-1,t_alpha] stays in the
fixed backward strip. The fixed structural future margin obtainable
from TIP6 is a separate stronger option, not claimed by this raw-contact
argument.

Apply ONE joint TVA/TRC construction, with receiving compact containing
both initial fibres and the complete stopped-domain receiving set A_1.
Take approximation and excess-range errors at most alpha^2. A common
affine normalization to [0,1] changes both initial averages only by
O(alpha), and keeps the source O(alpha). We obtain one bounded classical
F_alpha, one exact admissible kernel K_alpha, and source bounded by
C alpha on the required equation region, with

\[
 \int\rho F_\alpha(t_\alpha,0,a)da\le C\alpha,
 \qquad
 \int\rho[1-F_\alpha(t_\alpha,x_*,a)]da\le C\alpha.         \tag{DSC4.3}
\]

TVA's normalized (2-sigma) convention is converted to the physical
lambda,Lambda bounds exactly as in CSO3. Both starts use the SAME
approximation and kernel. No quantitative finite-proposal rate is
asserted.

## DSC5. The unchanged remaining overlap obligation

Subtract CSO4's independent finite baseline channel J from this same
kernel and run its two residual processes from the common rho velocity
law at positions 0 and x_*, using the same physical elapsed clock and
the same fixed stopped domain. CSO4's survival estimate gives mass at
least m_*>0 for both discounted projected occupations nu_alpha^- and
nu_alpha^+. SAC's first-jump identity, applied to F_alpha and 1-F_alpha,
gives, with m_alpha the common A_1 receiving mean,

\[
       \int m_\alpha\,d\nu_\alpha^-
          +\int(1-m_\alpha)\,d\nu_\alpha^+\le C\alpha.
\]

Therefore

\[
                  \|\nu_\alpha^-\wedge\nu_\alpha^+\|
                                               \le C\alpha.\tag{DSC5.1}
\]

The missing target-closing statement is still a uniform positive
lower bound for this ACTUAL unconditioned same-clock projected common
mass, under the specified full kernel class and fixed geometry. This
note adds no such lower bound. Its contribution is the more direct
chain STF -> raw controlled contact/NPC -> STE range -> joint TVA/SAC,
with exact purity and projected separation at the original normalized
pair. WCE's parabolic envelopes and TIP's integrated winning-fibre
purity remain separate useful information beyond this basic reduction.
