# Independent audit of localized post-averaging near-cancellation current

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **LPC28-AUDIT**, version 1.
Verdict: **NO_GAP_FOUND** in the stated one-time scope.

## Frozen source and convention

Audited `notes/product_localized_reservoir_risk_near_cancellation_current.md`,
LPC28 v1, git blob `e3cf473ee802d3c3d3de5123484a0230967e74b8`.

The object is the POST-AVERAGING functional

    E=int [min(Q0,Q1)-K(P-Q0-Q1)]_+,

with its genuine moving output gate, true common-field receiver
profiles, and the original raw coordinate equation. This differs
from a per-particle convex transform. The audit reconstructs the
gate, all paired marks, source derivatives and complete covariance
derivative, including the outer zero boundary.

## 1. Exact Gaussian gate and source size

For two equal Gaussian sources at +/-d and equal squared height s,
the positive gate condition is precisely

    rho < p0/(p0+p1) < 1-rho,
    rho=K(1-s)/s.

With rho=(1+exp(2aH))^{-1}, a=|d|, this is |n.Y|<H.
The normal marginal reduces the full-dimensional output integral
without changing source masses.

On the positive half-gate the minimizing source is the blue source
at normal mean -a. Its old supporting cost is

    Psi(t,v)=(K B_H(t)+C_H(t))v^2-K B_H(t).

At v=f_H, t=-a, its value equals the integrated total risk because
the two equal source masses and the reflection symmetry sum to one.
Expanding the exact normal integrals gives

    E=s_H a phi(a) H^2/2+O(H^4),
    T_H=2 f_H(K B_H(-a)+C_H(-a)) ~ H.

The expansion is valid with the factor s_H retained; its own
H-dependence does not remove the order H^2 statement. The
material tangent is order H, and is the derivative in the RAW
own height f, not in its square.

## 2. All-mark signed sublevel profiles

The inverse-cost profile satisfies Psi(t,r_H(t))=E exactly.
Its smooth cap is nondecreasing, no larger than min(r,1), and
equals the identity on a neighborhood of the occupied source.
Thus every actual receiver has old cost <=E, and both source
paired cost curvatures are nonpositive for every stable mark.

The asserted cap exists: take a smooth derivative decreasing
from one to zero over a symmetric interval around one, with
integral equal to half the interval length. The resulting cap
lies below the identity and below one, and joins both stated
constant pieces smoothly.

The displayed exact difference r_H(t)^2-K/(K+1) is strictly
positive. The cap transition stays above f_*>sqrt(K/(K+1)).
Therefore no receiver in this construction is removed by the
proposed gray/cap stop. This is a true receiving statement, not
an estimate at its sender.

## 3. Full stable paired curvature

The Gaussian tail bound makes the capped receiver exactly one
for |t|>=C0 sqrt(log(e/H)). On each fixed source neighborhood,
B_H and C_H have uniform C2 expansions, and r_H is a constant
f_* plus an O(H) C2 perturbation. Hence the compensated pair is
O(H h^2) at small marks.

For intermediate marks, the exponential-family derivative gives
|C_H/B_H-1/2|<=C H|t|. This implies the global lower deviation
v_H-f_H>=-C H sqrt(log(e/H)). Its contribution over marks bounded
away from zero is of that same smaller order. On the full tail
both receivers equal one, giving a fixed positive paired
increment. Thus

    int D_H nu >= c [log(e/H)]^{-sigma/2}

for every fixed 0<sigma<2 and sufficiently small H. Absolute
integrability follows from the compensated quadratic small-mark
bound and bounded full tails. No tail is discarded.

## 4. Current orientation and actual original equation

The original raw jet T f=-L_k f yields the material contribution

    -(k/2) T_H int D_H nu.

The physical current is one half the source-mass integral of q
times the complete signed old-cost curvature, which is
nonpositive. All actual square birth is already inside the
receiving cost. In particular, replacing T(f^2) by -L_k(f^2)
would be an incorrect stronger adverse calculation; LPC28 does
not do that.

The two source masses sum to one, so no extra factor two is
missing. Combining the order-H material tangent and the full
paired integral gives

    J<=-c H [log(e/H)]^{-sigma/2},
    E~H^2.

The estimate applies to each bounded positive even q, with any
finite upper bound. The sign of its physical term is independent
of that upper bound. At the occupied sources, a sufficiently
wide sign-selected row also makes b_q f a positive multiple of
the absolute paired curvature. This is correctly stated only
at the snapshot sources.

## 5. The exact covariance boundary is retained

With f_H and rho_H held FIXED, write
A=sqrt(d^T Gamma^{-1}d), ell_H=2aH. The exact risk is

    s_H int_0^{ell_H/(2A)}
       [(1-rho_H)phi(A+y)-rho_H phi(A-y)]dy.

Its expansion is s_H phi(A)ell_H^2/(8A)+O(ell_H^4),
uniformly with one A derivative near a. Under covariance
increment L_vel L_vel^T,

    dA/dGamma=-(a b^2)/2 at Gamma=Id,
    d log(phi(A)/A)/dA=-(A+1/A).

Their product is (a^2+1)b^2/2, the asserted positive ratio.
This calculation uses the TRUE moving gate and includes all
positive-part boundary contributions. A shrinking covariance
in this direction contributes negatively for small H; it
cannot repair the physical loss.

The general LZR28 decomposition E=B-H_aux, with
H_aux=min(Q0,Q1,K R), is consistent with this result. It does not
permit keeping only one of the two Gaussian interface signs.

## 6. Realization and native limitations

Distinct spatial slices allow one smooth common raw field with
the declared own-coordinate profiles and opposite coordinates
zero. The original time jets at the sources are consistent with
one constant original row. If a strict range buffer is desired,
the cap one can be replaced by any fixed cap 1-eta>f_*:
sublevel monotonicity remains favorable and the full tail
increment is still a fixed positive number. This optional
modification is not needed for the written snapshot claim.

The initial source deficit stays near a positive constant when
K is fixed. Thus the example does not satisfy the actual
vanishing native initial deficit or a complete future-strip
original PDE history. The small native reservoir may still
enter a joint time-integrated estimate, and LPC28 explicitly
leaves that possibility open.

No further repair is requested. The exact target remains open.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
