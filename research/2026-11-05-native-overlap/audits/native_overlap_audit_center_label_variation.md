# Independent audit: fixed-fiber native center-label variation

Date: 2026-11-06. Auditor: `/root/native_overlap`.

Source: `../notes/root_native_center_label_variation.md` (NCL),
frozen Git blob `e83a29d1bd6b04befbb53aefdbd56c96af15392b`.

**Verdict: NO_GAP_FOUND in the stated fixed-fiber, fixed-height scope.**
The complete proof was read and reconstructed. This verdict does not
assert regularity of a conditional center law or control of a moving
physical fiber.

## 1. Native attainment and uniform winning-velocity separation

The revised source explicitly handles the original Borel exterior.
Coercivity alone would not make a general Borel infimum attained, but
here an approximate minimizing sequence below `H+1` is confined to one
fixed phase compact by NUP's lower barrier. That compact is classical
for all sufficiently large native indices. Continuity there gives the
first minimizer. Its competitor bound then confines every nearby
center's minimizers to a second fixed classical compact. This is the
correct native-index order, and no exterior continuity is added.

The competitor calculation is correct:

    D(c)<=H+2sqrt(bH)|c-c0|+b|c-c0|^2.

For `c0 in B_R` and `c in B_(R+2)`, the distance is at most `2R+2`,
giving the stated Hhat. Positivity gives
`|v-c|<=sqrt(Hhat/b)` for every winner, hence the displayed V.

On this fixed compact, NUP8 puts all winning W values within
`A alpha_j` of zero or one. Opposite winning values therefore differ
by at least `1-2A alpha_j`. The native same-time seminorm is
`1+alpha_j eta_j` with `eta_j->0`, so

    |v1-v0|^alpha_j >= 1-(2A+1)alpha_j.

When the latter error is at most one half, the logarithmic inequality
`log(1-r)>=-2r` gives the uniform separation
`delta=exp[-2(2A+1)]`. The exact coefficient tending to one at rate
`o(alpha_j)` is essential and has been retained. The argument would
not work with an unrelated fixed Holder constant greater than one.

The two active color sets are compact. The closed minimizing graph
is contained in a compact center/velocity set, and the gap in W values
around one half makes each color subset relatively closed. Thus the
distance separator used later has its stated values on all active
velocities.

## 2. Convex Hessian measure and the BV composition

The displayed Legendre representation of phi is exact. Differentiability
of the finite convex potential makes its active velocity unique almost
everywhere, and `g=grad phi` is bounded by V on the larger center ball.
Its Hessian is a positive matrix measure. Integration by parts against
a cutoff supported in `B_(R+2)` and equal to one in `B_(R+1)` gives

    Delta phi(B_(R+1))<=C_d V(R+2)^(d-1).

The unit-width cutoff annulus has gradient integral of that order.
For a positive semidefinite matrix, both its operator norm and its
Frobenius norm are bounded by its trace, so the trace measure controls
the matrix variation needed in the composition argument.

The separator

    F(v)=min(1,dist(v,A0)/delta)

is globally `1/delta`-Lipschitz and equals the actual zero/one label on
the active velocity sets. Mollification preserves this Lipschitz
bound. Mollifying the convex potential preserves positivity of its
Hessian, and its gradients converge in local L1. Thus

    |grad(F_eta(g_epsilon))|
                       <=delta^(-1)tr D^2 phi_epsilon

passes, against compactly supported vector tests, to the claimed
distributional BV bound for `F(g)`. This argument covers all singular
and jump parts of the gradient without evaluating a jump chain rule.
Since the composition is zero/one almost everywhere, the perimeter
interpretation is exact.

## 3. Translation and independent Gaussian estimate

For `|z|<=1/2`, all line segments between centers in `B_R` and their
translates stay inside `B_(R+1)`. Integrating the gradient difference
for the mollified convex function, using positivity of its Hessian,
then passing to local L1 limits gives

    int_(B_R)|I(c+z)-I(c)|dc
       <=C_d delta^(-1)V(R+2)^(d-1)|z|.

This proves the stated translation estimate directly; it does not
require a representative of I continuous on its jump set. In one
dimension monotonicity of g implies that each alternating color
change consumes at least delta of its velocity range, so the stated
finite alternation bound follows from total range at most `2V`.

For an independently sampled center with density at most M, multiply
the translation integral by M and then average over the independent
Gaussian increment. Its truncated first absolute moment is at most
`epsilon E|Z|`. The Gaussian tail for increments larger than one half
has the displayed exponential bound, with dimensional constants.
The larger controlled center ball includes all centers on the
retained event. Arbitrary labels outside it only affect the discarded
tail probability.

## 4. Exact scope of the conclusion

The result gives uniform finite perimeter and a linear L1 center
translation modulus at one physical fiber, under fixed height and
compact bounds. Its constants may grow exponentially with that
height. The NCL9 probability estimate additionally requires a bounded
independent center density.

The actual Brownian center marginal does not imply that the center
conditional on the selected position has such a density. Nor does
this proof control changes of the fixed slice in time or position.
These limitations are explicit in NCL and were preserved in this
audit. The result supplies center geometry for a possible subsequent
trace argument, not initial-label retention or native spatial overlap.
