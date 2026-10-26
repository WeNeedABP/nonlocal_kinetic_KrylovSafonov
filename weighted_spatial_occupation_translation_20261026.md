# Weighted strip martingales remove the spatial localization loss

Date: 2026-10-26. Authors: `/root` (weighted Lp proposal),
`/root/quantitative_coupling` (complete reconstruction).
Status: complete auxiliary candidate, self-checked; separate review pending.

The RTO translation estimate extends to unrestricted actual scalar paths
with no assumed spatial range. A weighted Lp strip-martingale estimate
uses only a velocity moment strictly below sigma. This removes the
localization exponent loss in FKC1. For sigma<1, the finite-variation
argument gives a still stronger bound for the same full actual class.
No joint time-space occupation estimate is inferred.

Complete sources read: RTO `random_spatial_occupation_translation_20261026.md`,
frozen `443131e4a8be125956d5538e43d7340b05f17863`; WOC
`finite_variation_occupation_clock_comparison_20261026.md`, frozen
`66457ce963eabdf3dc7edf3a3b1ccd8a8001a0f7`; VS `velocity_slab.md`, frozen
`59ae9843af5ab056e8dc9808e5e761868002d73b`; SVB
`sublinear_velocity_barrier_20261025.md`, frozen
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`; and FKC
`factorized_kernel_clock_comparison_20261026.md`, frozen
`768c061ff4ba79bef0c1d1d5e7eccad9b08e53f4`.

## WRT1. Actual-law hypotheses and the improved exponent

Let X_t=X_0+integral_0^t V_r dr, with deterministic X_0 and |V_0|<=R_0.
Let V be an existing nonexplosive cadlag pure-jump semimartingale with
no continuous martingale part and zero drift under symmetric truncation.
Until an actual stop tau<=T, its predictable increment-even jump density
satisfies the full scalar bounds

    lambda |w|^(-1-sigma)<=K_r(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2.

Retain every triggering jump in stopped identities. The coefficient
may depend on the complete predictable history. Assume the available
velocity-slab estimate

    E integral_0^tau 1_(|V_r|<=2epsilon)dr
                         <=C_slab epsilon^kappa, 0<epsilon<=1. (WRT1.1)

VS3 supplies a structural kappa>0; SVB can improve it above order one.
Put `eta_s=integral_0^(s wedge tau) delta_(X_r)dr`.

Choose p satisfying

    1<p<=2,      p>sigma,      p<1+sigma.                 (WRT1.2)

Then, for |Delta|<=1,

    E sup_(s<=T)||tau_Delta eta_s-eta_s||_TV
                   <=C |Delta|^(kappa/(p*kappa+p+sigma)). (WRT1.3)

The constant depends on p, the structural kernel bounds, T, R_0 and
the slab constant, but not on an imposed spatial range or coefficient
regularity. A permissible explicit choice at every order is
`p=1+sigma/2`. For sigma>1 one may also take p=2. For sigma<1, WRT5
below improves the exponent to `kappa/(kappa+1+sigma)`.

## WRT2. A spatial moment with no first-velocity-moment assumption

For R>=2(R_0+1), split actual velocity increments at R/4. The expected
number of larger increments before T wedge tau is at most C T R^(-sigma).
The compensated smaller-increment martingale has bracket at most
C T R^(2-sigma). Symmetry makes its compensating drift zero. On the
event with no larger jump, leaving the velocity ball of radius R forces
that martingale to move by at least R/2. Doob's inequality gives

    P(sup_(r<=T wedge tau)|V_r|>R)<=C T R^(-sigma).        (WRT2.1)

The large jumps are counted without assigning them a first moment;
they are finite in number at this fixed threshold. The retained exit
jump is included in this estimate. Hence, for every 0<q<sigma,

    E sup_(r<=T wedge tau)|V_r|^q <=C_(T,R_0,q),
    E sup_(r<=T)|X_(r wedge tau)-X_0|^q <=C_(T,R_0,q).    (WRT2.2)

The second inequality follows from the pathwise bound
`sup|X-X_0|<=T sup|V|`. This argument works also for q<1; it does not
use the false concave-Jensen inequality for the time integral of |V|.

## WRT3. Weighted Lp estimate for the translated martingale current

Use RTO's smooth cutoff chi_epsilon and
`H_epsilon(v)=chi_epsilon(v)/v`. Then

    ||H_epsilon||infinity<=C epsilon^(-1),
    Lip(H_epsilon)<=C epsilon^(-2),
    |L_K H_epsilon|<=C epsilon^(-1-sigma).

For p>sigma, the p-jump rate satisfies

    Gamma_p(H_epsilon)
      :=integral |H_epsilon(v+w)-H_epsilon(v)|^p K_r(w)dw
      <=C integral min(epsilon^(-2p)|w|^p,epsilon^(-p))
                                                |w|^(-1-sigma)dw
      <=C_p epsilon^(-p-sigma).                         (WRT3.1)

Let M be the stopped martingale part of H_epsilon(V). It has no
continuous martingale component. For Delta in (0,1], define as in RTO

    N_s(z)=integral_0^(s wedge tau) 1_(z-Delta<X_r<=z)dM_r.

For 1<p<=2, the pure-jump martingale maximal inequality gives

    E sup_(s<=T)|N_s(z)|^p
       <=C_p E sum_(r<=T wedge tau)
             1_(z-Delta<X_r<=z)|Delta M_r|^p
       =C_p E integral_0^tau 1_(z-Delta<X_r<=z)
                                   Gamma_p(H_epsilon)(r)dr. (WRT3.2)

For clarity, this follows from the usual martingale maximal/BDG bound
by `E[N]_T^(p/2)` and the inequality
`(sum_j a_j^2)^(p/2)<=sum_j |a_j|^p` for p<=2. Localization followed
by (WRT3.1) justifies the finite p moment and passage to the full stopped
martingale. There is no bound on its total variation when sigma>=1.

By p<1+sigma choose a>1 with `q=a(p-1)<sigma`, and set

    rho(z)=(1+|z-X_0|)^(-a).

This weight is integrable. Multiply WRT3.2 by rho(z)^(-(p-1)) and use
Tonelli. On `X_r<=z<X_r+Delta`, since Delta<=1,

    integral_(X_r)^(X_r+Delta) (1+|z-X_0|)^q dz
                       <=C_q Delta (1+|X_r-X_0|)^q.

WRT2.2 therefore proves

    E integral_R sup_s |N_s(z)|^p rho(z)^(-(p-1))dz
                             <=C Delta epsilon^(-p-sigma). (WRT3.3)

Weighted Holder in z, followed by Jensen in probability, gives

    E integral_R sup_s |N_s(z)|dz
      <=(integral rho)^(1-1/p)
        [E integral sup_s |N_s(z)|^p rho(z)^(-(p-1))dz]^(1/p)
      <=C Delta^(1/p) epsilon^(-1-sigma/p).                (WRT3.4)

The simple universal choice `p=1+sigma/2`, `a=3/2` has
`q=3sigma/4<sigma`, so all requirements are compatible at every order.

RTO's parameter-dependent stochastic-integral construction supplies a
jointly measurable N. It can also be obtained by finite spatial windows
and simple predictable integrands, followed by local L2 convergence;
the weighted p estimate controls the global L1 limit. Stochastic Fubini
against a compactly supported smooth test remains exactly RTO3.3.

## WRT4. Translation identity and optimization

Let `eta_s^epsilon=integral_0^(s wedge tau)
chi_epsilon(V_r)delta_(X_r)dr`. The product rule for
`A_Delta phi(X)H_epsilon(V)`, where
`A_Delta phi(x)=integral_0^Delta phi(x+u)du`, is unchanged from RTO.
The endpoint terms cost `C Delta epsilon^(-1)||phi||infinity`;
the drift costs `C T Delta epsilon^(-1-sigma)||phi||infinity`.
Neither bound needs a spatial range. Its martingale current is the L1
density controlled by WRT3.4. Thus

    E sup_(s<=T)||tau_Delta eta_s-eta_s||_TV
      <=C[epsilon^kappa+Delta epsilon^(-1-sigma)
                            +Delta^(1/p)epsilon^(-1-sigma/p)]. (WRT4.1)

Here the omitted slow-velocity occupation is paid by WRT1.1. Choose
`epsilon=Delta^(1/(p*kappa+p+sigma))`. The first and third terms have
the exponent in WRT1.3. The second has a strictly larger exponent,
by the positive difference `(p-1)(kappa+1)/(p*kappa+p+sigma)`.
This proves the claim. Negative Delta is handled by reversing the strip.
At Delta=0 the assertion is immediate.

The occupation is Lipschitz in its upper time limit in TV, so the
supremum can be taken over rational times. The countable determining
class and L1-current argument from RTO give the TV identity without an
uncountable stochastic-test exchange.

## WRT5. The finite-variation improvement for sigma<1

For 0<sigma<1 the actual stopped velocity path has finite variation
almost surely: the small-increment first moment is finite, large jumps
are finite in number, and symmetry eliminates the continuous finite-
variation drift. Hence H_epsilon(V) has finite variation. Its expected
total variation is bounded by its absolute jump compensator:

    E TV(H_epsilon(V))
      <=C T integral min(epsilon^(-2)|w|,epsilon^(-1))
                                             |w|^(-1-sigma)dw
      <=C T epsilon^(-1-sigma).                          (WRT5.1)

As in WOC2, integration by parts shows that eta_s^epsilon has a BV
spatial density with derivative measure norm at most
`2||H_epsilon||infinity+TV(H_epsilon(V))`, uniformly in s. Each actual
path has compact spatial range on a finite interval, so the BV-density
argument is pathwise; no deterministic spatial radius is needed.

Consequently

    E sup_s||tau_Delta eta_s-eta_s||_TV
                  <=C[epsilon^kappa+|Delta|epsilon^(-1-sigma)].

Taking `epsilon=|Delta|^(1/(kappa+1+sigma))` gives

    E sup_s||tau_Delta eta_s-eta_s||_TV
                    <=C |Delta|^(kappa/(kappa+1+sigma)).   (WRT5.2)

This extends the WOC finite-variation mechanism to the full actual
predictable kernel class, using VS's slab exponent in place of the
stronger additive stable-density exponent. It does not assert that
the general-class slab exponent equals sigma.

## WRT6. Consequences and unchanged clock limitation

For FKC's existing autonomous velocity reference, use WRT1.3 (or WRT5.2
below order one) in place of its localized FKC1 bound. Every subsequent
coordinate/time-change and random-interval comparison is unchanged.
Thus FKC's inverse-clock and expected RANDOM spatial-occupation TV
comparisons hold with the larger exponent

    kappa/(p*kappa+p+sigma),

or `kappa/(kappa+1+sigma)` for sigma<1. No extra reference regularity,
common physical-filtration claim, or raw process existence is added.

RTO's spatial-density and random-small-spatial-set consequences likewise
hold without an imposed spatial stop, with the improved exponent.
These remain time-INTEGRATED spatial occupations. Their joint clock-space
measure is supported on the path graph and need not have any corresponding
translation continuity. An arbitrary time selector, a same-record LCO
comparison and the target Holder estimate remain outside the theorem.
