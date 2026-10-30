# Reconstruction audit of the common-state narrow-cap field

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
Source: `current_common_state_narrow_cap_field.md` (NCF), final reviewed
git-blob hash `4590b4f1ea7698d90135d2d112aff62c77958577`.
Verdict: NO_GAP_FOUND in the new construction and its exact stated scope,
conditional on the frozen MRP/STE/TSC/OLU/AHB interfaces.

The reviewer proposed the paired-cap curvature inequality during the
collaboration and independently reconstructed the full assembled proof,
including the author's narrower caps, common sum estimate, BV repair,
and all-horizon passage. This is not a formally independent derivation of
every individual ingredient, nor a formal verification of the inherited
dependency tree.

## ANC1. Common row and sharp repaired field

For 0<alpha<=1/4, kappa=1/2-alpha lies in [1/4,1/2). The row is explicitly
independent of the initial I, even in w, and continuous in the base for
each nonzero mark. Its interval is exactly [lambda/2,Lambda+lambda/2].
No common-Markov selection or uniqueness conclusion follows merely from
that state formula, and none is asserted.

The three pieces of g_alpha are exact. They match continuously at
kappa and 1-kappa, fix 0 and 1, and have maximal slope
1/(1-2alpha)<=1+4alpha. The maximal difference from the identity on
[0,1] is alpha, attained at the two cap thresholds. Outside that interval
the clipped maps both equal the same endpoint. Hence the original
anchors remain exact, the clipped repair differs from the original
clipped field by at most alpha, and the modulus loses only 1+O(alpha).
The overshoot scales by exactly 1/(2kappa), so AHB applies with uniform
constants and the unchanged initial moment assumptions.

## ANC2. Exact soft-source coefficient and both concavity compensators

On Y_i=i+(1-2i)U<=kappa, e_i gamma>=2alpha, including the kink and any
range overshoot. With delta=alpha^2 eta m0, the scalar parabola bound gives

    e_i(q-k)D U <=-(lambda/2)|D U|+a delta/(4e_i gamma)
                <=-(lambda/2)|D U|+(a/8)alpha eta m0.

The paired generator halves this error. Thus the source coefficient
c_*=(a/16)int m0 nu is correct. The same deterministic source is inserted
in BOTH cap decompositions. Above an inactive cap its slope is zero and
its concavity correction is favorable; at the kink the active estimate
still applies with the left slope one. A possible continuous field
martingale contributes favorable local time and is not discarded.

For the paired concavity gap J_i>=0,

    D C_i=e_i s_i D U-J_i,
    |D C_i|<=s_i|D U|+J_i.

The original controlled drift pays (lambda/4)s_i|D U| on E_n, while
the actual cap jump correction pays (1/2)q_n J_i, at least
(lambda/4)J_i. Thus A_i dominates (lambda/4)int_(E_n)|D C_i|.
Adding and using 2kappa D G=D C0-D C1 gives exactly
(lambda kappa/2)int_(E_n)|D G|. This proof pays receivers crossing a
cap as well as the active departure region. It does not rely on passing
a discontinuous indicator through a weak limit.

## ANC3. The cap sum pays BOTH branches and its L2 source

The global identities

    kappa-dist(u,[0,1])<=c0(u)+c1(u)<=2kappa,
    |c0(u)+c1(u)-kappa|<=|u-i|,  i=0,1,

hold in all five scalar regions, including both exterior tails. They
give initial sum kappa+O(alpha) and terminal sum at least kappa-O_T.
Taking expectations of the two cap decompositions therefore pays
E(A0+A1)<=C alpha+EO_T+2s_alpha(T)<=C D_alpha(T) on the MIXED law.
There is no hidden restriction of the second compensator to its own tag.

For A=A0+A1 and Y=C0+C1-kappa-2s_alpha, the upper bound is the exact
kappa and the lower bound is -O_T-2s_alpha(T). The A Y product identity
thus gives

    EA_T^2/2<=kappa EA_T+E[A_T(O_T+2s_alpha(T))].

The same endpoint estimate holds at every bounded localization. The
AHB L2 overshoot bound, Cauchy--Schwarz, and Fatou prove
EA_T^2<=C(D_alpha(T)+D_alpha(T)^2), with constants independent of the
horizon. There is no extra factor alpha^(-1) after the narrow-cap source
payment: kappa stays bounded below and the factor 2alpha in the active
sign was already paid by the alpha^2 soft threshold.

## ANC4. Exact state identification and global source repair

At fixed alpha the smooth-test generator is continuous in state and its
tail outside E_n has uniform bound C_phi int_(E_n^c)m0 nu. Thus the
actual path/control limit identifies the displayed q_alpha itself.
For each fixed annulus, |D C_i| is continuous in the field values;
the common moment envelope removes compact localization. Passing both
supermartingales with that curvature clock and then increasing annuli
retains full curvature domination. The cap fields have no predictable
jumps, so their Doob--Meyer compensators are continuous. A diagonal
finite-horizon construction leaves the same prescribed row identified
on one global law; local decomposition uniqueness makes the compensators
consistent. Martingale-problem uniqueness is not being assumed.

Subtracting the cap identities cancels the two deterministic sources
EXACTLY. The repaired field's source is (A1-A0)/(2kappa), with total
variation and squared total variation bounded by the preceding estimates.
Its corrected martingale is square integrable from the field envelope
and A's L2 bound. Optional sampling with I initially measurable then
gives the stated deficit at EVERY bounded stopping time.

Clipping adds convexity compensators whose total expected mass is at
most the terminal overshoot plus twice the original source variation.
The clipped source is therefore O(D_alpha(T)). To pay its energy one
squares the clipped TAG DEFICIT I+(1-2I)B, which has the same jump
energy and has terminal square bounded by its terminal deficit. This
was clarified explicitly in the final reviewed source. Squaring B
without its initial edge would have left an order-one mixed mean.

Finally |G_T-I|^2 is bounded by a constant times the clipped deficit
plus the squared overshoot. Subtracting S^G and using its L2 bound
proves the corrected martingale bracket and un-clipped jump energy
estimate O(D+D^2). Possible continuous field martingale energy is
included in that bracket throughout.

## ANC5. Exact research consequence

At each fixed horizon, one common deterministic continuous state row
now carries a single field with the original anchor values, a sharp
1+O(alpha) modulus, O(alpha) global absolute velocity curvature,
O(alpha) BV source and jump energy, and O(alpha) optional deficits.
The original field's slight nonlinear repair and the row's exact
dependence on the original U are both explicit.

The optional deficits give the literal capped receiver estimate; the
unchanged OLU geometry and stable moments yield the fixed-s spatial tag.
The full curvature gives small action on this ONE repaired field.
Neither conclusion makes the tagged forward defect vanish on arbitrary
compact smooth tests, gives a scalar law, or supplies a mixed-current
upper bound. Those remaining obligations are accurately stated in NCF.
