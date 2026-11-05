# Bounded spread entropy and pressure for actual conditional-clock laws

Date: 2026-10-25. Authors: `/root` (synthesis proposal), `/root/rank_spread`
(conditional-law and killing verification).
Status: complete auxiliary/conditional candidate, author checked; separate
review requested. The signed transport estimate remains open.

Dependencies: BCS1--5 in `bounded_convex_spread_entropy_20261025b.md`;
TTC/LTB in `tail_transport_coupling_20261025b.md` and
`linear_tail_baseline_bridge_20261025b.md`.

## CCS1. Actual law, own-path killing, and conditional measures

Work in d=1. Fix the actual LTB approximant with parameter a>0 and a
deterministic measurable own-state kernel K(t,x,v,w). Use the same rule
in every coordinate, iid initial states of bounded velocity, independent
of the common subordinator clock. Kill each coordinate at its own first
actual velocity increment of magnitude greater than one. Each killed
coordinate is sent to its own cemetery state; this is not common killing
at the first death in the whole ensemble.

Conditional on the common clock S, coordinates, including their cemetery
states, remain iid. Let mu_t^S(dx,dv) denote the conditional surviving
subprobability law. It is adapted to the clock up to time t; future clock
increments are independent and do not alter this conditional law. Let

    f_delta^S(t,x,dv)=integral rho_delta(x-y)mu_t^S(dy,dv),
    m=int f_delta^S, pi=f_delta^S/m, b=int v dpi,
    S_v=int |v-b|^2 dpi.

Here rho_delta is a positive Gaussian spatial probability kernel and the
posterior definitions are used where m>0. Write S_v=0 at m=0. The symbol
S denotes the common clock, while S_v denotes posterior velocity variance.
Total surviving mass is at most one, pathwise in the clock.

The marginal killed velocity second moment is bounded uniformly in a:

    E integral v^2 dmu_t^S<=R_0^2+C t.             (CCS1.1)

Indeed the full marginal kernel Ktilde^a has the uniform upper stable bound
from LTB2. Its retained increment-even part has bounded quadratic-variation
rate, while large-jump killing subtracts the nonnegative term v^2 Q(v).
No large-jump velocity moment or physical-boundary killing is inserted.

## CCS2. The conditional pressure identity has an actual coupled-pair proof

Take two coordinates of the same LTB ensemble and stop their pair at the
first death of either coordinate. Before that time put D=X_1-X_2 and
A=V_1-V_2. Let phi_delta=rho_delta*rho_delta and let Theta_delta be a
bounded primitive with Theta_delta'=phi_delta. Use the pair test

    F(D,A)=Theta_delta(D) A,

with value zero at the pair cemetery state. Its transport derivative is
phi_delta(D)A^2.

At a common clock event q, the two increments w_1,w_2 are independent
conditional on q and the pre-jump states, and each has a symmetric law.
Each survival event |w_i|<=1 is even in its own mark. Consequently

    E[(w_1-w_2)1_(|w_1|<=1,|w_2|<=1)|q,state]=0.   (CCS2.1)

Thus the retained simultaneous jump has zero linear contribution to F.
The only collision contribution is -Q_pair F, where

    Q_pair=integral P(|w_1|>1 or |w_2|>1|q,state)nu(dq)
             <=Q_1+Q_2<=C.                        (CCS2.2)

The bound uses the marginal stable upper bounds, not an independence
assumption after integrating over q. Endpoint and killing terms are
bounded by CCS1.1 and Cauchy--Schwarz. Velocity localization followed by
the retained second-moment bound justifies the linear test. Dynkin gives

    E integral_0^T phi_delta(X_1-X_2)|V_1-V_2|^2
                                     1_(both alive)dt<=C(T,R_0). (CCS2.3)

Conditional iid of the surviving subprobability laws identifies

    integral m(t,x)^2 S_v(t,x)dx
       =(1/2) E[phi_delta(X_1-X_2)|V_1-V_2|^2
                              1_(both alive)|clock].          (CCS2.4)

Together with the single-coordinate second moment, this proves

    E integral_0^T integral (m+m^2)S_v dxdt<=C(T,R_0), (CCS2.5)

uniformly in a and delta. This is an expectation of the conditional-law
pressure. Replacing it by a product under an arbitrarily commonly stopped
ensemble would not be justified; own-path killing and conditional iid are
essential to the identification CCS2.4.

## CCS3. Bounded convex entropy at arbitrary inverse exponent beta

Choose any beta>0 and N large enough for TTC4/LTB5 at exponent beta.
Fix 0<kappa<sigma and 0<e<1. For the centered N-sample velocity radius R
define the BCS kernels

    H_e(R)=integral_e^1 z^(beta+kappa-1)(z^2+R^2)^(-beta/2)dz,
    G_e(R)=integral_e^1 z^(beta+kappa-1)(z^2+R^2)^(-(beta+sigma)/2)dz,
    Phi_e(f)=m E_(pi^N)H_e(R),
    D_e(f)=m E_(pi^N)G_e(R).

All BCS1--2 algebra remains valid for arbitrary beta>0: Phi_e is convex,
degree-one homogeneous, and bounded by m/kappa. Its endpoints therefore
remain bounded after expectation over the common clock. D_e is convex and
increases as e decreases. Near R=0,

    G_0(R) is comparable to R^(-(sigma-kappa)).      (CCS3.1)

The restriction beta<1 in old BCS belonged to its independent-coordinate
collision lemma, not these mixture or convexity statements. LTB supplies
the replacement collision mechanism.

## CCS4. Full common-event collision and the finite-mass killing repair

First ignore killing during one event of size q. Spatial positions do not
jump, so at each smoothed spatial point x the mass m is unchanged. The
post-event conditional velocity law is the pushforward of the pre-event
law by independent marks. Accordingly its N-fold product is exactly the
simultaneous Gaussian-mark update of N iid pre-event posterior samples.
When spatial convolution is used, also sample the N latent original
positions independently from the posterior mixture at x. The resulting
frozen maps may differ between samples, but TTC/LTB's pointwise bound is
uniform over all such maps. Thus the common-clock compensator gives

    (expected entropy rate)_full collision
       <=-c_beta N^(sigma/2) E integral D_e(f_delta^S)dx. (CCS4.1)

This is a derivative of the expectation over the clock of a nonlinear
conditional-law entropy. It is not the old single-coordinate derivative
of an unconditional product law.

For killing, a finite common event changes m by a finite amount, so the
infinitesimal normalization derivative from BCS3 cannot simply be reused.
Instead use the following uniform total-variation Lipschitz bound:

    |Phi_e(f)-Phi_e(g)|
       <=(2N-1)/kappa ||f-g||_TV                    (CCS4.2)

for finite nonnegative measures f,g. To verify it at m>0, differentiate
m^(1-N) integral H_e df^N along a signed perturbation. The mass derivative
has magnitude at most (N-1)||df||_TV/kappa, and the N numerator derivatives
have total magnitude at most N||df||_TV/kappa. Integrate along the segment
between f and g. Continuity at the zero measure follows from Phi_e<=m/kappa.

The killed event output is a submeasure of the full event output. Their
total-variation difference is exactly the lost mass. Its compensator,
integrated over clock sizes, is at most C m because each coordinate's
large-increment killing rate is structurally bounded. Therefore

    (expected entropy rate)_(collision+killing)
       <=-c_beta N^(sigma/2)E integral D_e dx+C E integral m dx. (CCS4.3)

At fixed e the kernels are smooth bounded velocity tests. The small-q
expected update is O(q m) by the centered second-difference estimate,
while the large-q rate is finite. Killing adds the integrable lost-mass
term. These facts justify the clock compensation calculation in the actual
baseline/interlacing construction. At positive spatial smoothing the
physical transport term is integrable by BCS5 and CCS1.1. One may localize
space and velocity, use the bounded entropy, and remove the cutoffs with
the displayed moment and rate bounds; no raw measurable process limit is
needed.

## CCS5. Exact conditional route to projected density

Let T_(e,delta)^S(t) be the physical transport derivative of
integral Phi_e(f_delta^S(t,x,dv))dx. Its fixed-positive-smoothing formula is
the BCS5 formula applied to the conditional law. Set

    q_density=1+(sigma-kappa)/(sigma-kappa+2)>1.

The BCS4 pointwise algebra gives, for every conditional law,

    m^q_density<=C[D_0(f_delta^S)+m^2 S_v+m].        (CCS5.1)

If the following additional, unproved estimate holds uniformly over the
actual approximants, starts, time offsets, and bounded horizons in the
occupation bridge,

    E integral_0^T T_(e,delta)^S(t)dt<=C
                 uniformly in a,e,delta,           (CCS5.2)

then bounded entropy endpoints, CCS4.3, monotone convergence e->0, and
CCS2.5 imply

    E integral_0^T integral (m_delta^S)^q_density dxdt<=C. (CCS5.3)

For the unconditional killed marginal m_delta=E m_delta^S, Jensen yields

    integral_0^T integral m_delta^q_density dxdt<=C. (CCS5.4)

This gives a uniform projected occupation power for the actual LTB killed
approximants after delta->0. Uniform restart versions and the bounded
large-jump renewal would recover their stopped full marginal occupation.
LTB supplies actual construction, essential-source absolute continuity,
and classical-test consistency for a prospective PDE comparison argument.
The signed transport hypothesis CCS5.2 remains unproved, so no unconditional
occupation or Holder conclusion is claimed.

## CCS6. What changed, and what did not

The conditional-clock law makes the new arbitrary-beta simultaneous
collision mechanism compatible with a convex bounded local entropy and
with the actual pressure budget. The conditional iid and finite-event
killing issues have been accounted for explicitly. High beta changes the
sample size and available spread tests, but the bounded-mixture density
exponent still depends only on sigma-kappa; it does not improve merely
by increasing beta. The physical signed transport or zero-smoothing
weighted Fisher estimate remains the decisive unpaid term.
