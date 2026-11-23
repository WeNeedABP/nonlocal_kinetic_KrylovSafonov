# Strict headroom does not by itself pay the signed material price

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **KPC37**.
Status: exact finite linear-program calibration. This is not a native
kinetic history, not an obstruction to the complete current, and not
a negative regularity result.

## 1. Exact purpose and dependencies

KHG37, `repair_knapsack_curvature_headroom_and_exact_raw_gain.md`,
Git blob `81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`, proves an
actual raw-current gain with strict box and full-curvature headroom.
HCC37, `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with independent
audit `652943deb2e74e2d1736b35bb0d978ae25e29c83`, retains the signed
material term p c. HOC37,
`cf6aa27d153c094cf6489bedb5f551953ed97780`, retains that issue while
isolating a genuine risk-scale Gaussian core.

The example below records exactly why the raw gain and multiplier
times curvature cannot alone be renamed a payment of p c. The root
requested preservation of this algebraic check. No additional
posterior, Gaussian, source-field or actual-history realization is
asserted or needed for its stated purpose.

## 2. A one-cell strictly feasible problem

Let the controlled mark measure m have total mass one, and take

    d=-1, J_full=1, Abar=-epsilon^2,
    c=-1/2, p=epsilon, 0<epsilon<1,
    kappa_h=1/10, delta_0=2/5, delta=1/5,
    eta=1/10, Q_0=2, Q=11/5,
    r_ref=1, r_0=11/10.                              (P1)

These numbers satisfy KHG's numerical headroom conditions:

    delta=delta_0-2kappa_h, kappa_h=delta_0/4,
    Q=Q_0+2kappa_h,
    kappa_h<=r_0<=Q-kappa_h,
    c-int r_ref d dm=1/2>=eta+2kappa_h J_full,
    c-int r_0 d dm=3/5>=eta+kappa_h J_full.            (P2)

The full-curvature number equals the entire mark integral of |d|.
If desired, the scalar reference-source inequality can be realized
algebraically by choosing a>=delta_0, no exterior curvature,
L_1 f=d=-1, and Yf=C+a+2/5. Then

    Yf+aL_1 f+r_ref d+delta_0 J_full=C-1/5<=C,
    C+eta-Yf-aL_1 f-delta J_full=-1/2=c.

This scalar consistency check is not a claim that these data are
the derivatives of an actual native cap field or Gaussian risk.

## 3. Exact optimum, gain and shifted multiplier

The row constraint is r>=1/2. Since Abar is negative, the unique
optimal value is attained at r_*=1/2, giving

    V(c)=-(1/2)epsilon^2,
    lambda=epsilon^2,
    G=V(c)-int r_0 Abar dm=(3/5)epsilon^2.             (P3)

In fact Abar-lambda d=0, so KHG's exact identity K10 is entirely
its strict-constraint-slack term:

    G=lambda(c-int r_0 d dm)=(3/5)epsilon^2.

The retained completed value, however, is

    p c+V(c)=-(1/2)epsilon-(1/2)epsilon^2.             (P4)

The shifted coefficient and multiplier are

    C_comp=Abar+p d=-epsilon^2-epsilon,
    rho=lambda+p=epsilon^2+epsilon,
    C_comp-rho d=0.

Thus the exact shifted dual returns rho c, precisely P4. Its
nonnegative curvature gain is (rho-p)J_full=epsilon^2, whereas
the signed material debit has magnitude epsilon/2. The lower
constraint rho>=p does not change that separation of orders.

## 4. The conclusion is limited to an algebraic shortcut

For every fixed constant C, the nonnegative raw variation gain and
lambda J_full in this example are O(epsilon^2); they do not dominate
|p c|=epsilon/2 as epsilon tends to zero. Strict feasibility, box
headroom, surplus negative-curvature capacity and the exact shifted
dual therefore do not imply such a standalone payment.

A genuine complete-current argument can still use the favorable
material source, the full receiving Bregman, native paired receiver
geometry, the actual copy, or a sharper structural relation between
Abar, d and p. None of those relations is supplied by this finite
linear program. In particular P4 is not asserted to be the total
physical-plus-copy current of any feasible native history.
