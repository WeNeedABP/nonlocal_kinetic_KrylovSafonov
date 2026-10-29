# The local ASN coefficient has an explicit positive harmonic function and hits the phase origin

Date: 2026-10-29. Author: `/root/coupling`.

**Status:** proved local auxiliary theorem, independent review requested.
This note concerns sigma=2, outside the exact nonlocal target. It does
not assert an excursion law, a Markov selection, or a nonlocal transfer.

Frozen input read in full:
`coupling_local_adjoint_non_l2_stationary_density.md` (ASN), Git blob
`e0634a8be2224f59bc04179863bde509efe1697f`. Its actual finite-law realization
`trace_local_finite_law_non_l2.md` (FL), Git blob
`9bdcd7d0cc39f3bafc6eaaee75bfe98dd960aa84`, was also read in full.

## LHH1. Statement and conventions

Fix 2<gamma<3 and the exact ASN profiles g, phi, and angular coefficient
a_ang=g/phi. Put kappa=gamma-2 in (0,1), and let C>0 denote their common
angular phi tail coefficient. Thus

    g(z)~A_+ z^(-gamma)             as z->+infinity,
    g(z)~A_- |z|^(-gamma)           as z->-infinity,
    phi(z)=C|z|^(-gamma)+O(|z|^(-gamma-3)),

with the differentiated tail estimates supplied by the explicit ASN
formulas. Write a_+=A_+/C and a_-=A_-/C. Define

    p(z)=exp(-integral_0^z s^2/[3a_ang(s)] ds),
    H(z)=[g(z)/p(z)] integral_z^infinity p(s)/g(s)^2 ds. (LHH1.1)

The integral is finite at every finite z, since p decays exponentially
in a positive multiple of z^3 at positive infinity. All its factors
are strictly positive. Values of a_ang at its isolated discontinuity
do not affect the integral.

There is a positive continuous function h on phase space minus the
origin, extended by h(0,0)=0, given by

    h(x,v)=|x|^(kappa/3)
                 H(sign(x)v/|x|^(1/3)),             x!=0,
    h(0,v)=(3/C)|v|^kappa.                          (LHH1.2)

It is homogeneous of degree kappa under (x,v)->(r^3 x,rv), comparable
to R^kappa for R=(x^2+v^6)^(1/6), and satisfies

    (v partial_x+a(x,v)partial_vv)h=0                (LHH1.3)

off x=0, with the exact ASN coefficient a. It is locally Lipschitz
in x and C2 in v away from the phase origin. Its spatial derivative
can have different one-sided limits at x=0; this causes no extra
term along the finite-variation spatial coordinate.

For any actual continuous kinetic law with that coefficient, h is a
true stopped martingale between any two positive h levels. In
particular every such law defined on all positive times hits the
phase origin almost surely from each nonzero initial state. The
finite-horizon conclusion and its stopping estimate below require
only a law on that finite horizon. No Markov property is used.

## LHH2. Exact angular adjoint identity

The ASN equation can be written

    g''+(z^2 phi/3)'+(kappa z/3)phi=0.               (LHH2.1)

The formal adjoint operator to this equation is

    B_kappa H=a_ang H''-(z^2/3)H'+(kappa z/3)H.

Direct differentiation of (LHH1.1), using p'/p=-z^2/(3a_ang), gives
the constant Wronskian identity

    gH'-g'H-(z^2/3)phi H=-1.                        (LHH2.2)

Differentiating this identity and inserting (LHH2.1) yields

    phi B_kappa H=0.

This can first be done on each smooth piece and then across the
interfaces. At L_*, g and g' and phi are continuous, so (LHH2.2)
makes H and H' continuous; the equation makes H'' continuous there.
At zero, g is C2, g''(0)=0 and p'/p=O(z^2). Differentiating the
first-order equation for H shows that both limits of H'' at zero
equal zero. Thus H is C2 at zero as well. The possible jump of phi
does not produce a defect: its distributional contribution in
(LHH2.1) is multiplied by z^2. This proves the angular equation
with the exact piecewise ASN profiles.

## LHH3. Tail estimates and regularity at the spatial axis

For completeness, the quadrature has the following differentiated
asymptotics, with j=0,1,2:

    H^(j)(z)=D_z^j[(3/C)|z|^kappa
                        +D_pm |z|^(kappa-3)]
                    +O(|z|^(kappa-4-j)),            z->+/-infinity,
    D_+=-a_+(3/C)kappa(kappa-1)>0,
    D_-= a_-(3/C)kappa(kappa-1)<0.                   (LHH3.1)

Here is a direct way to verify the expansion, including its error
bounds. On either tail set Q=z^2/(3a_ang)>0 and f=g^(-2). Successive
integration by parts in the integral of p f, using p'=-Qp, starts
with p f/Q. The next term is obtained by applying Q^(-1)D_z to
f/Q. Each repetition decreases the polynomial order by three.
At the negative endpoint the upper compact part of the integral is
exponentially smaller than the lower-end contribution; the same
integration-by-parts identities apply. The explicit g and phi have
symbol expansions on both tails, with all differentiated remainders.
Applying the identities three times before differentiating bounds
the remainders in (LHH3.1) for j<=2.

The first quadrature term is 3/(phi z^2). Its leading coefficient
is 3/C. The next term, together with the signed |z|^(-3) correction
in phi from ASN7/ASN11, gives D_pm in (LHH3.1). Equivalently, after
the justified differentiated expansion, these constants follow by
inserting it in B_kappa H=0: the diffusion leading term is
a_pm(3/C)kappa(kappa-1)|z|^(kappa-2), and the transport correction
is respectively +D_+ or -D_- times |z|^(kappa-2).

The leading term in (LHH3.1) proves continuity of (LHH1.2) at x=0
away from v=0. It also gives

    kappa H-zH'=O(|z|^(kappa-3)),
    H''=(3/C)kappa(kappa-1)|z|^(kappa-2)
                                      +O(|z|^(kappa-5)).

Consequently h_x is bounded on every compact set avoiding the phase
origin, with finite one-sided limits at x=0. The second velocity
derivative converges from both sides to the second derivative of
(3/C)|v|^kappa. This proves the claimed local spatial Lipschitz and
vertical C2 regularity. On kinetic annuli, homogeneity gives

    |h_x|<=C R^(kappa-3),
    |h_v|<=C R^(kappa-1),
    |h_vv|<=C R^(kappa-2).                           (LHH3.2)

Finally H/(1+|z|)^kappa has finite positive limits and is positive
continuous on compact sets. Hence cR^kappa<=h<=CR^kappa globally.

## LHH4. The stopped Ito identity is valid for the actual coefficient

Let an actual law satisfy

    X'=V,       d<V>_t=2a(X_t,V_t)dt,

with V a continuous local martingale. Stop on an annulus
epsilon<=h<=R_level. All derivatives in (LHH3.2) are bounded there.
The sole spatial interface is x=0. An absolutely continuous real
function has derivative zero almost everywhere on each of its level
sets. Thus the set of times with X=0 and V!=0 has Lebesgue measure
zero. On the stopped annulus the phase origin is excluded, so the
whole spatial interface has zero time occupation.

Mollify h in x on a slightly larger annulus and apply the ordinary
Ito formula (with a harmless outer extension). The vertical second
derivatives converge uniformly on compact subsets avoiding the
origin. Spatial derivatives remain bounded and converge at every
point off x=0. Dominated convergence along the stopped path, using
the zero interface occupation, passes the drift. The vertical first
derivatives pass in the stopped martingale by the Ito isometry.
This proves the generalized Ito identity

    h(Z_(t wedge tau))=h(Z_0)
                  +integral_0^(t wedge tau) h_v(Z_s)dV_s. (LHH4.1)

No derivative of a, hidden spatial local time, or continuity of a
on the interface is used. Since h is bounded between the stopping
levels and the integrand is bounded on the annulus, this is a true
stopped martingale.

## LHH5. Hitting probabilities and a finite time estimate

Start at z with 0<h(z)<R_level, and set

    tau_epsilon=inf{t:h(Z_t)<=epsilon},
    tau_R=inf{t:h(Z_t)>=R_level},
    tau=tau_epsilon wedge tau_R.

While h<=R_level, comparability gives |V|<=C R_level^(1/kappa).
The stopped identity for V^2 and a>=lambda imply

    E(t wedge tau)<=C R_level^(2/kappa)/lambda.       (LHH5.1)

The bound is independent of epsilon. Indeed the velocity at the
stopping time still obeys that bound, because the phase path is
continuous. Letting t tend to infinity proves that tau is finite
almost surely for a globally defined law. Optional stopping in
(LHH4.1) then yields the exact gambler's-ruin identity

    P_z(tau_epsilon<tau_R)
                  =[R_level-h(z)]/[R_level-epsilon]. (LHH5.2)

As epsilon decreases to zero, the inner hitting times increase on
the event of reaching every inner level before tau_R. Estimate
(LHH5.1) makes their limit finite. Continuity of the phase path and
h comparable to R^kappa identify the limiting state as the phase
origin, before the outer exit. Conversely any origin hit reaches
every inner level. Therefore

    P_z(tau_0<tau_R)=1-h(z)/R_level,
    E_z(tau_0 wedge tau_R)
                         <=C R_level^(2/kappa)/lambda. (LHH5.3)

For a law available only up to a finite horizon T, the same stopped
calculation and Markov inequality give

    P_z(tau_0<tau_R, tau_0<=T)
       >=1-h(z)/R_level-C R_level^(2/kappa)/(lambda T). (LHH5.4)

This follows first with epsilon>0 and then by the same monotone
inner-level passage; it does not presume continuation beyond T.
Thus states sufficiently near the origin have a fixed positive
probability of hitting it during any prescribed positive horizon.

For a globally defined nonexplosive law, let R_level increase to
infinity in (LHH5.3). Bounded a prevents explosion of V, and X is its
time integral. The probability of an eventual origin hit is one.
The argument also holds conditionally after a stopping base time;
it uses only the stopped martingale identities, not a Markov property.

## LHH6. Actual finite-law relevance and the remaining clock step

The exact coefficient a is realized by FL's finite actual law with
initial density q and with two-sided marginal bounds. That density
charges every neighborhood of the origin. Applying (LHH5.4) after
conditioning on a sufficiently small initial neighborhood shows a
positive probability of an origin hit before any fixed positive
horizon. This is a statement about that actual local law, not merely
the stationary adjoint equation.

Origin hitting alone does not determine the integrability of a
singular spatial clock. A separate cutoff argument for h (or a
positive concave power of h) can test that question without assuming
a recurrent Markov extension or an excursion law. That argument is
kept separate so its singular derivative and nonlocal-tail obligations
can be audited explicitly. No such excursion or nonlocal conclusion
is included in LHH1--5.
