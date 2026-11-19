# Independent audit of SER32

Date: 19 November 2026 UTC. Reviewer: `/root/alternative`.
Source: `../notes/receiving_same_time_endpoint_records_velocity_anchor_gate.md`.
Frozen blob: `01d62343d95c45991d15217a0069da84fb23d7b7`.
Verdict: **NO_GAP_FOUND** in the all-dimensional actual record theorem
and the conditional same-position UNIT-SHARP native exclusion for
0<sigma<1. This is not an audit of a target or velocity-Holder theorem.

I read the complete note. UGL32, PRM31 v2, ZBU32, SXF32 and NDF were
read completely earlier in this same window. SRS32 and RFP32 were
reread for the immediately preceding RFP audit, whose exact blob is
927c829e7e13f417553765bb9156837d0284a70f. The new record label, its
source-duration cancellation and the parameter ordering are checked
directly below.

## 1. Joint source/gap interface

UGL gives one source bound with nonnegative terminal U and full
original-contact/envelope curvature. Its expected realized gap sum
is bounded by a structural multiple of the same curvature integral:
int G_w nu<=(A_h+A_U)/2, followed by the actual q upper bound and
the compensator identity. Splitting the curvature coefficient into
two smaller fixed parts therefore gives the simultaneous interface
SER2 with one right-hand budget. It does not add two full separate
budgets without adjusting their coefficients. The true exiting gap
and postvalue remain included, as UGL requires.

## 2. Actual first-record measure and its full-dimensional Jacobian

On the predictable prequiet gate, the original center position is
within Rh+Mt. With eta<=1/4, R<=1, and the declared remote fixed
ball A, w_y=(y-X)/(h-t)-C is bounded above and bounded away from
zero uniformly. This holds in every dimension. The map w to y is
affine with determinant (h-t)^d, giving the lower label intensity
b_* h^(-d) dy dt on hA.

Thinning only marks this finite subchannel of the ORIGINAL jump
measure; it does not alter the complete even row. Its rate while
enabled is the constant k_*. The union bound on actual velocity
escape, prior tag and original source exit gives SER7, without
conditioning the remaining generator to be even. The first-tag
compensator then proves the common lower measure SER8 at every
receipt time in (0,eta h). The Radon--Nikodym retention and joining
over (t,y) are legitimate standard-Borel finite-measure operations.

The receiving center velocities are allowed to differ. Their
difference is exactly (X_1(t-)-X_0(t-))/(h-t), so SER9 follows.
Both future free endpoints at the SAME fixed time h are y. No
physical-time replacement, free bridge source, or common receiving
velocity assertion enters this identity.

## 3. Receipt height and frozen future

Stopping the original experiment at the first tag or its honest
failure retains its actual U and all earlier realized gaps. At a
retained record, old-contact receiving height plus its old penalty
equals U_post+G. Multiplying the source bound by
max(1,c_G^(-1)) proves SER10. At zero birth the ratio B_i/m_rec is
bounded independently of BOTH eta and h, because the original
source is run only for eta h and m_rec=k_* eta h/2. This is the
essential cancellation; a general b_i still costs b_i/(eta h).

After conditioning on the complete joined packet, the new SXF
futures are born at their actual equal receipt time and their
literal received centers. Their deterministic spatial reference
lines both reach y at h. Conditional future durations and the
entire reference lines are known before the new futures are sampled.
SXF supplies its OWN source; no original-law occupation estimate
is transferred to it. Its finite error contributes m_rec E_i h,
as stated, not an unnormalized E_i h term.

The honestly stopped height and spatial-tube failures have exactly
the SER13 bounds. The unconditional spatial transition kernels
have age between 3h/4 and h; after Galilean/kinetic normalization,
NDF's constants are structural independently of the row, metric
and packet. The RFP density/gradient/tube argument gives a uniform
common spatial component about the exact same center y. Deleting
the two honest failures loses at most ell_0+ell_1, and conditional
velocity/contact lifts preserve marginal domination. Velocity
deviations larger than zeta_v cost at most C m_rec h zeta_v^(-sigma).
No phase or velocity density has been assumed.

## 4. Parameter order and original-contact comparison

For the exact same-position unit-sharp native family, A_* is
structural and the entrance tends to zero by the original ZBU
barriers. Thus the chosen terminal/source cap H can be fixed from
A_*, k_* and vartheta_0 before sharpening the metric. The remaining
choices eta,zeta_v,b,delta make the displayed contact distances
small. SXF's freezing/core error can be arbitrarily large but is
finite at those fixed choices; h is then chosen last to make its
NORMALIZED future cost E_i h small. The pre-record source ratio
does not increase when h is decreased. This removes the rare
unit-spatial-gap height conflict present in RFP32.

The metric focus h depends on the final chosen time, but its
source constants remain bounded by the predeclared bound S<=1.
The common-row and envelope construction is made only after that
choice, so there is no anticipation in any actual future law.

At the common terminal center position X, focus h removes the
velocity-offset contribution to the original contact position.
Hence |Y_0-Y_1|<=2sqrt(2delta H), while the velocity difference
is bounded by SER15 plus 2sqrt(H/b). The two original contacts,
rather than their centers, therefore have kinetic distance at
most exp(-L). All-contact localization puts them in the original
approximation box in the prescribed fixed-alpha then j limit.

Their nonnegative original field heights yield the lower raw
profile difference 1-2alpha(H+c_0)-o_j(1); the exact unit sharp
modulus yields exp(-alpha L)+o_j(1). With L>2H+2c_0+10, the first
order inequality fails for sufficiently small alpha. Every source,
terminal height, true exit and actual original contact used in
this contradiction has a stated budget.

## 5. Scope of the remaining normalization gate

The audited conclusion requires the original UNIT-SHARP joint
modulus and the accompanying STRUCTURAL zero-birth source rate.
The theorem does not establish that a worst unrestricted sharp
pair lies at the same spatial position.

A terminal modulus C_alpha d^alpha alone can be accommodated by
choosing L large at one fixed small alpha. What does not follow
automatically is the same zero-birth source with an A_* independent
of the unwanted spatial modulus: multiplying MAP's barrier by a
constant can introduce (C_alpha-1)/alpha birth height, and replacing
it by a cusp can create a nonstructural running source. Thus the
actual barrier/source normalization, not merely an algebraic
terminal factor, remains essential. This clarification does not
change the note's stated restricted exclusion or its conclusion
that an original velocity estimate is unproved.

No revision of the mathematical claim is requested.

## Version clarification checked after the initial audit

SER32 v1.1 at `ac9c1cc7ec2967fccf3eeb8ec680136c2337a38f` adds the
terminal-constant/zero-birth distinction in its Section 6, without
changing the preceding formulas. I read that added paragraph and
verified the new blob. Its statement agrees with Section 5 of this
audit: at a fixed alpha a terminal factor C can be absorbed by L,
while the structural zero-birth source is an additional requirement.
The verdict above covers this clarification as well.
