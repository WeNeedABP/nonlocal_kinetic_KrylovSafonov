# A spatial moment suffices for the full Gaussian-receiver passive budget

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary candidate; independent reconstruction requested.
This extends the audited FPG frozen full-phase receiver experiment to an
unbounded spatial prior with one positive moment. It does not propagate the
product law in physical time.

## GPM1. Statement and exponents

Use the full-phase standard stable copy and original physical/channel
current conventions of FPG. Let (X,F), 0<=F<=1, be arbitrary, with F a
spatial color or the conditional mean of a latent label as allowed there.
Let V~N(0,tau Id) independently of (X,F). Assume for some beta>0 that

    M_beta=E|X-x_0|^beta<infinity.

Write p=1+sigma, let M_c=2(d+sigma) be ISS's vertical polynomial likelihood
exponent, and put

    gamma=sigma/(M_c+2+sigma),
    kappa=2gamma/(beta+2),
    theta=kappa/[1+p beta kappa/sigma]>0.

Then the ENTIRE absolute passive budget satisfies

    integral_0^infinity B_abs(h)dh
       <=C [M_beta/tau^(p beta/2)]^theta.               (GPM1.1)

Constants depend on beta and the fixed structural copy/current bounds.
In particular, for a fixed spatial moment bound, the budget tends uniformly
to zero as the fresh Gaussian velocity variance tends to infinity. No
compact spatial support, density, spatial modulus, or velocity tail cutoff
is needed. A zero moment means X=x_0 almost surely and the current vanishes.

The estimate is intended for the small dimensionless-moment regime; its
power bound remains valid for all positive M_beta and tau. Better large-
moment growth can be obtained from the universal C/h bound, but is not
needed for the asserted smallness.

## GPM2. Good/bad spatial mixture controls both information and its gradient

Translate x_0 to zero. At a fixed h define

    L=h^(p/sigma), r=h^(1/sigma), delta=M_beta/L^beta.

Fold the independent Gaussian velocity into the copy only for posterior
estimates, exactly as in FPG3. The resulting density l_h inherits

    |grad_v l_h|<=C r^(-1)l_h,
    |grad_x l_h|<=C L^(-1)l_h,
    |D_x D_v l_h|<=C (Lr)^(-1)l_h.

Split the hidden spatial prior into G={|X|<=R} and its complement, with
bad probability epsilon<=M_beta/R^beta. Let p_g,p_b be their UNNORMALIZED
observed densities and let m_g,m_b be their conditional color posteriors.
Put q_b=p_b/(p_g+p_b). Then

    m=(1-q_b)m_g+q_b m_b,
    integral p q_b=epsilon,
    |grad_v q_b|<=C r^(-1)q_b(1-q_b),
    |grad_v m_b|<=C r^(-1).                            (GPM2.1)

These follow directly from the relative velocity score bound. If a
component has zero mass, omit it. The relative score bound does not require
compactness of that component.

For R/L sufficiently small, the good component satisfies FPG's compact
prior bounds without needing its variance factor:

    |m_g-E[F|G]|<=C R/L,
    |grad_v m_g|<=C (R/L) r^(-1).                     (GPM2.2)

The good conditional mean differs from E F by at most epsilon. Since
0<=m_b,m_g<=1, the mixture formula and integral p q_b^2<=epsilon yield

    integral p|m-E F|^2
       +r^2 integral p|grad_v m|^2
                      <=C[(R/L)^2+epsilon].            (GPM2.3)

For delta sufficiently small choose

    R/L=delta^(1/(beta+2)).

Then both terms on the right are at most C delta^(2/(beta+2)). For the
remaining delta range use the universal bounded-color energy and velocity
score estimates, adjusting the fixed constant. Thus, with

    e_h=min(1,delta^(2/(beta+2))),

one has for ALL h

    integral p|m-E F|^2<=C e_h,
    integral p|grad_v m|^2<=C r^(-2)e_h.               (GPM2.4)

This is an information/gradient estimate of the actual posterior, not a
claim that the physical kernel becomes independent of the actual V.

## GPM3. Finite mark split keeps the original conditional copy

Use the original k_h conditional on (X,V) in the signed pairing. Its total
likelihood increment energy satisfies I(h)<=C/h. For mark cutoff A>=1,
ISS's polynomial translation comparison gives

    p(o+(0,w))<=C(1+|w|/r)^(M_c) p(o).

Integrating the gradient along the observed segment, using GPM2.4, and then
integrating original stable marks |w|<=Ar gives

    D_small(h)<=C h^(-1) A^(M_c+2-sigma) e_h.           (GPM3.1)

The same upper-envelope calculation applies to the absolute Gaussian-
channel budget. The ordinary absolute pairing inequality (which DOES keep
its nonnegative D term) yields

    B_small(h)<=C h^(-1)[A^K e_h+A^(K/2)sqrt(e_h)],
    K=M_c+2-sigma>0.                                  (GPM3.2)

For the complementary marks boundedness of the posterior/color first
variation and the stable tail give

    B_large(h)<=C h^(-1) A^(-sigma).                  (GPM3.3)

No translated-likelihood polynomial is integrated on that large-mark
region. This avoids a divergent tail estimate.

If 0<e_h<=1, choose A=e_h^(-1/(K+2sigma)). Then
A^K e_h=e_h^(2sigma/(K+2sigma)), so its term is no larger than the balanced
square-root/tail terms. Consequently

    B_abs(h)<=C h^(-1) e_h^gamma
             <=C h^(-1) [M_beta h^(-p beta/sigma)]^kappa. (GPM3.4)

The case e_h=0 is constant color at one spatial point, and follows by the
zero-current observation or a limiting argument. The original stable
multiplier may depend arbitrarily on (X,V,w) subject to the usual even
bounds throughout.

## GPM4. Integrate with the independent Gaussian fine bound

FPG2's Gaussian derivative calculation did not require spatial compactness;
it gives for every h

    B_abs(h)<=C tau^(-sigma/2).

Combine it with GPM3.4, and put a=p beta kappa/sigma>0. The elementary
integral of the minimum of a constant and a power gives

    integral_0^infinity
       min(tau^(-sigma/2),M_beta^kappa h^(-1-a))dh
       <=C M_beta^(kappa/(1+a))
                           tau^(-sigma a/(2(1+a))).

Since sigma a=p beta kappa, this is exactly GPM1.1. The dimensionless form
also verifies the kinetic scaling. All copied horizons and every stable
mark scale are included; no endpoint or receiving-tail term is dropped.

## GPM5. What remains for actual resets

This estimate applies to each actual FGR Gaussian receiving population
whose spatial prior has the stipulated moment. Thus compact conditioning
of a birth is no longer required merely to obtain its frozen all-horizon
budget. The GRB balance still contains the evolved T_res, the reset
Bregman term, and all rectangle edges. GPM changes none of those identities
and does not claim their closure. A family with a uniform spatial moment
and increasing receiving variance would have vanishing FROZEN birth
budgets; transferring that fact through the actual renewal evolution is
still a separate theorem.
