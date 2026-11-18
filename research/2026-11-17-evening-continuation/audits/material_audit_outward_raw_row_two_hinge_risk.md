# Independent audit of OHR28: outward row and two-hinge risk

Date: 2026-11-18 UTC. Reviewer: /root/material_time.
Status: **NO_GAP_FOUND, within the stated scope.**

Reviewed source: ../notes/product_outward_raw_row_and_two_hinge_risk.md,
OHR28 version 2, Git blob c2f42ef9e90a6543b4bff4cf436664d85c125702.
Exact version 1 is preserved by its author at
../versions/product_outward_raw_row_and_two_hinge_risk_v1.md,
blob 485e7abbe4f85748536657f48cff857d905ee5ba.

This is an independent reconstruction of the new actual row, the two hinge
semimartingales, and their stated risk faces. It does not establish the unpaid
padding-weighted bracket current OHR14, and it does not claim the original
Holder problem is resolved.

## 1. The new actual law is legitimate and is not the CPB law

The recovered classical comparison identity is

    T W+L_(k*)W=g,  |g|<=h_j,  lambda<=k*<=Lambda.

With m=(Lambda+lambda)/2, the displayed OHR row has range

    m-Lambda/2=lambda/2,
    m+Lambda/2=Lambda+lambda/2.

Its dependence on the paired increment delta_w^2 W makes it increment-even.
At fixed j, continuity in the base variables follows from the classical field,
the continuous selector chi and psi, and the positive continuous smoothing
epsilon_sel(t). Continuity at w=0 is not needed: the row is evaluated for w!=0
and has the uniform stable bounds. Version 1 did not explicitly declare time
continuity of epsilon_sel; version 2 makes this needed choice explicit and gives
epsilon_sel(t)=alpha^2/(1+t)^2.

The row depends on the common classical field only. No original bit, output
observation, optimized decision, or prospective horizon appears in its
definition. The same fixed-j continuous-even stable-row realization invoked
in CPB therefore applies, with ACTUAL bounds lambda/2 and Lambda+lambda/2.
AHB range and true-box maximal estimates use those upper bounds directly on
this new law. No density change or transfer of old-law future bit fidelity is
used here.

## 2. The outward inequalities and global hinges

For D=delta_w^2 W and a=epsilon_sel r(w),

    D psi(D/a)>=|D|-a.

On the lower tail chi=1,

    (k*-q)D
      =(k*-m)D+(Lambda/2)D psi(D/a)
      >=(lambda/2)|D|-(Lambda/2)a.

The upper-tail formula is its sign reflection. Since the generator convention
contains a factor 1/2, the favorable native coefficient is lambda/4 and the
smoothing error is (Lambda/4)epsilon_sel int r nu, exactly as in OHR.

For u0=(delta-W)+, the lower-tail derivative is -1. Thus its generator is
-L_q W plus the complete nonnegative convex jump remainder. For
u1=(W-1+delta)+, the upper-tail derivative is +1. Both give OHR6. A sender
strictly outside a hinge's support has zero material derivative and zero
current loss, while every actual arriving hinge value is nonnegative.
The fixed-j Tanaka/convex approximation retains the same favorable remainder
at a corner. Therefore both global inequalities b ui>=-e_j are valid,
including arbitrary real receiving values.

The proof uses delta<1/3 precisely to keep each active hinge inside the
region where chi is its corresponding constant. It makes no claim that
|T W|+|L_q W| is controlled on the whole box-only population. The separately
stated own-gray stopped estimate has the required original-side restriction.

## 3. Capped fold, first moments, and the full bracket

The identity

    H_delta=delta-u0-u1=min(W,delta,1-W)

is exact on all real W. On either tail its slope is opposite the favorable
outward W drift. On the plateau its material derivative is zero and all
nonlocal loss is its full nonnegative concavity remainder. The lower actual
row lambda/2 gives the factor lambda/4 in front of the paired remainder.
Thus OHR8 follows without a cross-half plateau error.

At every stopped endpoint, including the true box receiver,

    -O_*<=H_delta<=delta.

Initial near-bit fidelity gives E H_delta,0<=C alpha. Integrating OHR8,
retaining its positive reserve, and using E O_*<=C alpha gives the stated
active-tail curvature budget. Also

    E H_delta,+<=E H_delta+E O_*,
    H_delta^2<=delta H_delta,+ +O_*^2.

This proves OHR9 from the first and second raw overshoot moments on the
NEW law. No assertion about E|W_t-I| for later times is required.

Since delta<1/3, the hinge supports are disjoint. Hence

    u0^2+u1^2=(u0+u1)^2=(delta-H_delta)^2.

For the exact stopped semimartingales, including the triggering jump,

    E int sum_i Gamma_q(ui)
      =E[sum_i ui,H^2-sum_i ui,0^2]
          -2 E int sum_i ui b ui
      <=E[U_H^2-U_0^2]+2 E int e_j U.

Expand U^2=delta^2-2delta H_delta+H_delta^2. The negative endpoint H is
controlled by O_*, the positive initial H by initial near-bit fidelity,
and the final square by OHR9. This gives
C(alpha delta+alpha^2), with the displayed selector/classical errors.
This is a bound on the sum of TWO fixed actual brackets, not on an
output-dependent surrogate.

## 4. Coarse and fine faces

For real W and I in {0,1},

    |u_i(W)^2-delta^2 1_(i=I)|
      <=C delta |W-I|+C dist(W,[0,1])^2

with the hinge/bit index convention of OHR. (The lower hinge is nonzero
for the lower bit; swapping both indices changes nothing.) On the initial
population this uses only the original L1 bit error and the raw range
second moment. It gives O(alpha/delta+alpha^2/delta^2) for the normalized
squared colored priors. It does not require a second moment of the full
initial error or later raw-bit fidelity.

The real-label diameter claim OHR12 is correct, including labels outside
[0,1]. If both candidate hinges are nonzero somewhere in a label set, that
set contains a value below delta and another above 1-delta, so its diameter
is strictly larger than 1-2delta. Therefore a set of diameter below this
threshold has a single hinge that is zero throughout.

At a fixed output, the good latent population is defined by the same
independent standardized Gaussian noise cutoff. The sharp same-time
modulus bounds its label diameter by the displayed fine-scale expression.
For delta=alpha log L, R_f=L^(-K_f), K_f>2, and M^2=B0 log L,
the logarithmic expansion has deficit
K_f alpha log L+o(alpha log L), which exceeds 2delta after the fixed-alpha
classical limit.

Choose the vanishing coordinate separately at each output. Its bad-noise
mass is bounded by (1+O_*/delta)^2 times that Gaussian tail. The observation
Gaussian is independent of the native path and O_*, so integrating outputs
factors the tail probability. E O_*^2=O(alpha^2) yields OHR13.
This argument needs no raw phase localization or expanded interval.

The true box sink uses its actual quadratic receiving loss.
At fixed alpha the prescribed R_j sequence makes
(delta+M_j)^2 R_j^(-beta)/delta^2 tend to zero. No receiver is projected
to a boundary and no nonphysical prior replaces the actual one.

For a fixed probability rho, Holder gives the outer-power fine bound.
Deterministic output padding remains exactly the PKC convention; it is
not a population of added particles.

## 5. SGS and the explicitly unpaid term

For either fixed coordinate, SGS applies to the scalar f=ui with loss
f^2/delta^2. The same minimization proof works for the zero-length interval.
The native drift b ui>=-e_j contributes only its stated unfavorable error.

At an optimized output the chosen index is one of TWO fixed coordinates.
Its actual square increment is bounded by their sum BEFORE integrating
the added Gaussian score. Therefore the Gaussian second moment in SGS
and the actual bracket estimate OHR10 can legally be combined. Taking
the padded derivative bound p epsilon^(p-1) gives precisely

    C p epsilon^(p-1)
       [alpha/delta+alpha^2/delta^2].

The lower covariance coefficient is structural and the outer Euler clock
is O(p), with the NEW actual row constants. Those facts do not remove
the displayed bracket debt. At p=1 its padding factor disappears but
the structural clock need not be below one.

## Conclusion of this audit

No mathematical gap was found in OHR28 version 2. The correction from
version 1 is the explicit continuous choice of selector smoothing.
The new-row declaration, all raw receivers, the actual full stable
generator, the initial-to-coarse order, and the fixed-alpha-before-j
limit are preserved. The result provides a cleaner native two-coordinate
problem; its final clock-weighted bracket absorption remains open.

Fixed authorized research window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
