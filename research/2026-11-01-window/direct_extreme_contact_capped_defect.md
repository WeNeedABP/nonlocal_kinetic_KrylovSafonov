# Near-extreme shared values can cap a singular contact-defect cost

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact conditional contact estimate. It identifies information
not present in an arbitrary pair/triple cost and does not supply the
near-extreme contact or a complete oscillation argument.

## ECD1. Exact capped stable integral

Fix 0<alpha<sigma<2, delta>0 and A,eta>0. Put

    phi_delta(w)=(delta^2+|w|^2)^(alpha/2)-delta^alpha.

Then

    integral min(eta,A phi_delta(w)) |w|^(-d-sigma)dw
      <=C_(d,sigma,alpha) A^(sigma/2) eta^(1-sigma/2)
                                      delta^(-sigma(2-alpha)/2). (ECD1)

Concavity of r^(alpha/2) gives the global bound
`phi_delta(w)<=(alpha/2)delta^(alpha-2)|w|^2`. Set
`b=(alpha/2)A delta^(alpha-2)` and split the radial integral at
`r_*=(eta/b)^(1/2)`. Its exact quadratic-cap value is

    |S^(d-1)| b^(sigma/2) eta^(1-sigma/2)
                                      [1/(2-sigma)+1/sigma].

This proves ECD1 for all parameters. The uncapped scaling bound is
`C A delta^(alpha-sigma)`, so the sharper combined form is

    integral min(eta,A phi_delta)nu
       <=C A delta^(alpha-sigma)
             min(1,[eta/(A delta^alpha)]^(1-sigma/2)). (ECD2)

In particular, at fixed A, this capped cost tends to zero whenever

    eta=o(delta^(sigma(2-alpha)/(2-sigma))).          (ECD3)

The power is an explicit sufficient relation, not a hidden exchange
of the contact and penalty limits.

## ECD2. Why the cap is legitimate for an actual shared solution

Let g be bounded above by M and let a high base satisfy `g(z)>=M-eta`.
For the centered velocity increment,

    Delta_w^2 g(z)<=2eta.

Suppose a genuine contact comparison additionally gives
`Delta_w^2 g(z)<=2A phi_delta(w)` for the residual row under study.
For any even row bounded by Lambda nu,

    L_res g(z)
       <=Lambda integral min(eta,A phi_delta(w))nu(dw). (ECD4)

No absolute bound on the negative increments is needed: they have a
favorable sign and may simply be retained or discarded. The identical
statement applies to `-L_res g` at a base within eta of the global
minimum, using the centered increment of -g.

The comparison must hold for the actual receiving values of this same
g. If a localization penalty contributes another nonnegative centered
cost b(w), use `min(eta,a+b)<=min(eta,a)+min(eta,b)` and pay that cost
explicitly. A global quadratic bound `b(w)<=B|w|^2` costs at most
`C B^(sigma/2)eta^(1-sigma/2)`. Thus a fixed smooth localization has a
vanishing near-extreme cost, but a diverging penalty curvature requires
a corresponding quantitative choice of eta.

## ECD3. Relation to the midpoint obstruction

TPM proves that, above its contrast threshold, a coupling-based
regularized midpoint penalty has generator at least
`c delta^(alpha-sigma)` before any solution values are used.
ECD does not contradict that statement. It uses a second bound on
the ACTUAL centered solution increment, supplied by its near-global
extremal value, and integrates the minimum of the two bounds.

For a high/high/low triple, the common stable lower row can be coupled
synchronously, while unmatched endpoint rows have the high sign and
the unmatched center row has the low sign. If a softened triple
contact bounds their separate centered increments by the displayed
defect penalty, ECD pays these residuals through ECD1 rather than the
uncapped TPM generator. This is a possible legitimate use of shared
solution structure unavailable to an arbitrary geometric cost.

There are two remaining obligations. First, the actual triple contact
must put every relevant base within the required eta of the same
global bounds; merely being above 3/4 or below -3/4 gives a fixed cap
and does not pay a shrinking penalty. Second, all other transport,
parameter-boundary and localization terms must be controlled on
that contact. Neither obligation is supplied by ECD.

In particular one cannot choose eta freely after seeing an arbitrary
contact, replace its solution by independently normalized fibers, or
assert ECD3 without proving that this quantitative extremality is
available. The Holder and arbitrary-row oscillation gates remain open.
