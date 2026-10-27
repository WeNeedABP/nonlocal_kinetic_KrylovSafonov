# Small contact energy and source do not control an increase of order

Date: 2026-10-27. Author: /root.
Status: complete elementary diagnostic, author checked; separate review
requested. This tests a proposed improvement of QOC using WCE/NPC's
O(alpha) fibre budgets. It is not a counterexample to Holder regularity
or to the established parameter-openness theorem.

## COL1. A bounded classical example with all the small quantities

Fix d>=1 and 0<sigma<2. Choose a nonzero nonnegative smooth radial
function phi supported in {1<|v|<2}, with ||phi||_infinity<=1.
Let 0<alpha<min(1,sigma)/2 and 0<epsilon<1/4, and put

    g_epsilon(v) = -alpha epsilon^sigma phi(v/epsilon).

This is a smooth bounded stationary function, independent of (t,x).
It vanishes on B_epsilon, has global maximum zero at the origin, and
is supported in the annulus epsilon<|v|<2 epsilon. The constant zero
function is therefore a genuine global upper contact, with all of its
velocity jets zero.

Use the PHYSICAL constant stable generator

    L_r g(v) = PV integral [g(v+w)-g(v)] |w|^(-d-r) dw.

For r=sigma, exact scaling gives

    L_sigma g_epsilon(v) = -alpha (L_sigma phi)(v/epsilon).

The fixed smooth compact phi has bounded L_sigma phi. Thus

    ||g_epsilon||_infinity <= alpha epsilon^sigma,
    ||L_sigma g_epsilon||_infinity <= C_phi alpha.

Taking any fixed constant coefficient a in [lambda,Lambda] and
h_epsilon=-a L_sigma g_epsilon makes g_epsilon an ACTUAL bounded
classical solution of the exact kinetic equation on the target domain,
with ||h_epsilon||_infinity<=C alpha and the same fixed ellipticity.
All receiving velocities are defined, and no conditional principal
value convention is used.

The global velocity C^alpha seminorm is at most
C alpha epsilon^(sigma-alpha). Indeed the smooth bump has
|phi(z)-phi(z')|<=C min(1,|z-z'|), and hence a uniformly bounded
C^alpha seminorm for alpha in the stated range. The kinetic/Euclidean
same-time spatial dependence is absent.

At the contact, its absolute stable-weighted fibre budget is exactly

    integral |g_epsilon(w)-g_epsilon(0)| |w|^(-d-sigma) dw
      = alpha c_phi(sigma),

where

    c_phi(r) = integral phi(z)|z|^(-d-r) dz > 0.

Thus the relevant contact jets, full fibre budget, bounded source and
global small modulus all have the intended small size.

## COL2. The unpaid logarithmic moment

At that same contact,

    integral |g_epsilon(w)| |w|^(-d-sigma) |log|w|| dw
      = alpha c_phi(sigma) log(1/epsilon) + O_phi(alpha).

This follows by w=epsilon z; log|z| is bounded on the fixed annulus.
The first fibre moment being O(alpha) gives no O(alpha) bound for
the logarithmically weighted moment. Epsilon may be arbitrarily small
even at fixed alpha, and all assertions of COL1 remain true.

For any fixed 0<delta<2-sigma,

    L_(sigma+delta) g_epsilon(0)
      = -alpha epsilon^(-delta) c_phi(sigma+delta).

In contrast, L_sigma g_epsilon(0)=-alpha c_phi(sigma).
Therefore no estimate of the form

    |L_(sigma+delta) g(0)-L_sigma g(0)|
      <= C alpha omega(delta),   omega(delta)->0,

can hold uniformly under just the small-quantity hypotheses in COL1.
For each fixed delta>0 the left side divided by alpha is unbounded
as epsilon decreases. The order derivative at sigma is already of
size alpha log(1/epsilon), up to a bounded O(alpha) term.

Normalized extremals have an additional smooth positive factor
2-r. On every compact order interval below two, that factor changes
none of these conclusions. At the upper contact every centered
difference is nonpositive, so the extremals are simply the relevant
fixed lambda or Lambda multiple of this same calculation.

For a decrease of order sigma-delta, the corresponding value is
-alpha epsilon^delta c_phi(sigma-delta). The difference remains
O(alpha), but is not o_delta(alpha) uniformly in epsilon. This
distinction is relevant when deciding the direction of a proposed
continuation step.

## COL3. Exact implication and limitation

The diagnostic blocks a specific shortcut: substituting an O(alpha)
contact fibre budget, an O(alpha) source, and small touching jets for
the smooth global velocity-jet norm in PEC/QOC does not supply uniform
continuity in the order. Arbitrarily fine, arbitrarily small-amplitude
negative receiving bumps carry a finite collision contribution and an
unbounded logarithmic radial moment.

The example has vanishing oscillation and does not have a unit high/low
failure gap. It is already in the position-independent constant-kernel
class, where regularity is known. An argument using the global unit gap,
two coupled contacts, a new signed cancellation, or stronger tail/radial
information is not excluded. The exact all-order target remains open.
