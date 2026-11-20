# Independent audit: small-floor barriers and future two-colour compactness

Date: 2026-11-19. Reviewer: `/root/kinetic_mollification`.
Verdict: **NO_GAP_FOUND** in the stated barrier, source, deterministic
paired-contact compactness and fixed-alpha classical-transfer scopes.

Frozen candidate:
`notes/root_small_floor_barriers_and_two_colour_contact_compactness.md`,
blob `dbcd04ebd430f3ff726be9009ba895f32bc24c99`.

Read completely: the candidate; the quantitative cone source
`4a6711adc189d4be761ff27f1fc9906d98a22a21` and its matching audit
`b086cdd1f707c991b7d5205d074340bf8fbc441d`; original ZBU32
`13364903477669cc33c67f721b252a011b191c57`; and MAP29
`e9f02d2a93d73c5b5c2eb4af031deccbac603d63` with its full audit
`a58028c2d0efe333b45b133ed3beffce84c4996d` at the pinned main.

## 1. Barrier floor and source cost

On the transition interval log r<=0, so 0<=chi<=1 gives
chi log r>=log r. The radius one lies in the exact logarithmic
region, giving exact anchor value one. The stated lower floor follows
from r>=1-2delta whenever chi is nonzero, and
-log(1-2delta)<=4delta for delta<1/8.

On that thin annulus |log r|<=C delta. Consequently one cutoff
derivative costs O(1), and two cost O(1/delta); the alpha factor in
the exponential is retained. The eighth-power gauge has C2 regularity
away from its zero because 8/(1+sigma)>2, and the barrier is constant
around that zero. The anisotropic large-radius estimates give bounded
first and second Euclidean derivatives and
|v.grad_x B|<=C alpha r^(alpha-sigma). Thus B4 has the stated signs,
orders and delta dependence.

For B5, the inner integral is bounded by

    C(alpha/delta)int_0^delta r^(1-sigma)dr
                         =C alpha delta^(1-sigma)/(2-sigma).

The middle integral uses the uniform first derivative and is
C alpha int_delta^1 r^(-sigma)dr. On the whole outer tail, the
radial increment estimate with a fixed power strictly between the
exponent ceiling and sigma is integrable. If desired that power can
also be chosen below min(1,sigma), as in MAP's moment passage.
No far receiver or annular drift is omitted. The displayed all-order
A_sigma(delta) is therefore valid.

## 2. Actual future-predicted comparison

At intermediate time r the test argument is
`z-(X_r+(t-r)V_r,V_r)`. Its explicit time derivative cancels the
physical free transport exactly. Its actual mark is -J_(t-r)w;
evenness and the absolute paired estimate B5 give drift at most
C_delta alpha. The initial argument is z-zbar_i(t), yielding B6.

MAP/MRP supplies the ORIGINAL own law on which U(t,Z_t^i) is a
uniformly integrable martingale of expectation i. This is the input
needed before integrating the unit same-time modulus. The subcritical
barrier growth and stable upper moment bounds justify the stated true
tail/optional-stopping passage at fixed delta. Thus B7 is a deterministic
bound at every receiver, not an extrapolation from birth-time continuity.

The centered opposite barrier has material derivative
(v-v_opposite).grad_x B and the full vertical stable action from B5.
Together with the original homogeneous equation these give B9, with a
finite C0_delta. Its possible divergence as delta shrinks is retained.

## 3. One bounded contact without a forecast hypothesis

For m>=A>=1 the two barriers in B11 are exact powers. The concavity
estimate is

    (M+m+A)^alpha-M^alpha
       <=alpha(m+A)M^(alpha-1)<=2alpha m^alpha.

The second inequality uses M>=m and alpha<1, with the correct
direction for the negative exponent. Hence
`(1-2alpha)m^alpha<=1+2alpha H`. Taking logarithms and using
log(1+2alpha H)<=2alpha H and
-log(1-2alpha)<=4alpha for alpha<=1/4 gives B12 exactly.
If m<A the contact was already bounded. This is uniform in alpha
and does not assume either witness was previously in a compact.

## 4. The cone step and uniform radius

With one contact bounded, bounded forecast a and c imply that an
escaping other contact has |x_large-x_small|=O(|v_large|), while
its kinetic distance grows like |v_large|. Since 1+sigma>1, the
old cone condition eventually holds with a uniform threshold.

The metric triangle inequality gives |D-R_large|<=C. For large radius,
the mean-value formula therefore bounds

    |D^alpha-R_large^alpha|/alpha
                                  <=C R_large^(alpha0-1)

uniformly for all 0<alpha<=alpha0. The other new barrier contributes
only c_delta after division by alpha. Thus B14 is correct.

The choices 2H+c_delta<=3beta/16 and sufficiently large radius make
its right side less than beta/2, while D>=1 makes its left side at
least beta. This is a uniform contradiction. The OLD beta is fixed
before delta is chosen; its theorem is already a property of U.
The new, potentially larger source constant does not redefine beta,
so the argument is not circular.

## 5. Classical correction and scope

On the approximation box, uniform approximation and the nonnegative
ZBU correction bound native h_i by corrected h_(i,j) plus the stated
vanishing fixed-alpha error. Outside twice that box the 2M_j correction
dominates the bounded raw field and leaves a height of order 1/alpha.
For sufficiently small alpha this excludes all fixed low levels.

Strict height buffers can absorb delta_j/alpha. There is ample margin
in B14: for instance allowing H to increase from beta/16 to 3beta/32
still leaves 2H+c_delta<=beta/4. Thus the fixed-alpha classical limit
does not silently require a uniform rate in alpha. Every original
receiver remains the corrected complete field.

The deterministic witness formulation follows by pairing any candidate
with one opposite-colour witness in the same bounded forecast strip.
The source correctly does not infer that witness inside a rare selected
reset cohort. It also does not turn its new compactness into a relative
communication estimate or a proof of the target.
