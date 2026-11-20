# Independent audit of transported mixed barriers for nonvertical pairs

Date: 2026-11-19. Reviewer: root.
Exact source: e490bce5ed335d2e6205f1741e1cb437ce70e5ba,
notes/mollification_transported_mixed_barrier_spatial_gap.md.
Status: NO_GAP_FOUND in B1--B15 under the explicit original-law martingale,
sharp-modulus, nonvertical-pair and fixed-floor assumptions.
This does not prove a uniform cone reduction or the strict coarse gate.

The reviewer read the complete source and independently checked its full
receiver source, future comparison, exact births and two-radius algebra.

## 1. Births and receiving directions

The map B satisfies BX_*=V_*. Therefore the added penalty
L^8|v-Bx|^8 vanishes at both normalized opposite anchor differences.
R_L majorizes d_0 and equals one there. The barriers preserve both exact
own zero births; no assumption V_*=0 is hidden.

For F_L(x-tv-x_j,v-v_j), transport cancels exactly but a velocity jump w
moves the arguments by (-tw,w). The proof retains this direction.
On R_L=r above the fixed floor, the x term contributes t r^(-sigma)
to the first derivative and t^2 r^(-1-2sigma) to the second.
The mixed term contributes L||I+tB|| and its square. Hence the stated
K=1+T+L(1+T||B||) bounds the directional derivatives.

The floor makes the test constant below a positive radius. Its second
difference is bounded by C_delta alpha K^2|w|^2 at small K|w|.
For large K|w|, the uniform alpha log(2+K|w|)(1+K|w|)^alpha0
bound follows by separating initial radii comparable to the displacement
from larger radii. Integration after u=Kw gives the full, untruncated
C_delta alpha K^sigma source since alpha0<sigma. The x-power
8/(1+sigma)>2 has enough regularity for these second derivatives.

## 2. Correct original-law future comparison

The clipped ordinary power max(d_0,1-2delta)^alpha is below F_L.
This uses the actual lower floor and ell_delta(r)>=log r; it does not
assume that ell_delta is monotone in its transition.

Its derivative along the shear is at most C_delta alpha
because the radius derivative has degree 1-sigma, so the power derivative
is bounded by C_delta alpha r^(alpha-sigma). The clipped region is constant.

For the process born at its anchor,
Xi_s=(X_s-sV_s-x_j,V_s-v_j) starts at zero, has zero material drift,
and jumps by (-sw,w). The full source estimate thus applies to
F_L(eta-Xi_s). The identity z-Z_t=M_t(eta-Xi_t) is exact.
Applying the original martingale representation and same-time sharp
modulus proves the stated future upper and lower comparisons.
This is not a forward maximum-principle argument for a backward equation.
The resulting normalized H_i have the claimed nonnegativity, exact own
births and source bound, with fixed-stage residuals retained.

## 3. Spatial fibre separation

The difference of the two mixed deviations is
(I+tB)(v^0-v^1)-B(x^0-x^1). On T||B||<=1/2 its inverse has norm at most2.
Thus the velocity difference is at most4M/L+2||B||eta and
d_0(z^0-z^1)<=epsilon max(1,M).

For M>=1, one barrier is M^alpha, the other retains its floor, and the
sharp-modulus loss is at most epsilon^alpha M^alpha. For M<1, use both
floors and loss epsilon^alpha. Both cases give exactly

    H_0+H_1 >= (1-epsilon^alpha)/alpha-2c_delta.

All parameters are fixed before the small-alpha limit; no expansion of
an unbounded radius is used.

## 4. Quantitative scope

The result works for every stated nonvertical normalized pair, with
constants depending on ||B||=|V_*|/|X_*|. Uniformity over all native bad
pairs still requires an independently established cone reduction.
The time restriction and the source C_delta L^sigma remain real.
A finite-height fibre gap grows only logarithmically with L; increasing
the height through arbitrarily many scales is not free.
This is a checked auxiliary geometry extension, not a target theorem.
