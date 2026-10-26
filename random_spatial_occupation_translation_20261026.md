# Expected translation regularity of actual random spatial occupations

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

A spatial cumulative martingale estimate extends WOC's finite-variation
argument to every 0<sigma<2. With the repository's velocity-slab bound,
it applies to actual stopped scalar full-class paths, even with adapted
measurable coefficients. It controls RANDOM occupation measures after
integrating physical time. It does not control their joint clock-space
measures or occupations restricted by an arbitrary time selector.

Complete sources read: WOC frozen `66457ce963eabdf3dc7edf3a3b1ccd8a8001a0f7`,
VS1--5 in `velocity_slab.md`, and SVB1--3 in
`sublinear_velocity_barrier_20261025.md`, frozen
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`.

## RTO1. Actual-law hypotheses and statement

Let X'=V (the opposite sign gives the same estimates), and let V be an
existing cadlag pure-jump semimartingale with zero symmetric-truncation
drift and no continuous martingale part. Up to an actual stop tau<=T,
its predictable increment-even compensator satisfies

    lambda |w|^(-1-sigma)<=K_r(w)<=Lambda |w|^(-1-sigma).

Assume |X_r|<=R_x for r<=tau, with X continuous, and assume the available
velocity-slab budget

    E integral_0^tau 1_(|V_r|<=2epsilon)dr
                               <=C_slab epsilon^kappa,
    0<epsilon<=1,    kappa>0.                       (RTO1.1)

VS3 supplies such a structural kappa for the full class with bounded
initial velocity; SVB supplies its improved exponent above sigma=1.
All exit-triggering velocity jumps are retained in the stopped formula.
No existence assertion for a raw rough martingale problem is added.

For eta_s=integral_0^(s wedge tau) delta_(X_r)dr, put

    theta=kappa/(2kappa+2+sigma)>0.

Then for |Delta|<=1,

    E sup_(s<=T)||tau_Delta eta_s-eta_s||_TV
                                <=C |Delta|^theta. (RTO1.2)

The constant depends on the displayed bounds, T, R_x and C_slab, but
not on coefficient continuity. The total variation norm is for finite
signed spatial measures.

## RTO2. Smooth inverse velocity and its actual semimartingale

Use the same smooth cutoff chi_epsilon as WOC and
H_epsilon(v)=chi_epsilon(v)/v. Its sup norm, first derivative and second
derivative are bounded by C epsilon^(-1), C epsilon^(-2), and
C epsilon^(-3), respectively. Increment evenness and a split at |w|=
epsilon give uniformly in the actual source

    |L_K H_epsilon|<=C epsilon^(-1-sigma),
    Gamma_K(H_epsilon)<=C epsilon^(-2-sigma).       (RTO2.1)

The first estimate uses symmetric SECOND differences, so it is valid
also for sigma>=1. The second uses the squared first difference.
Stopped Ito gives

    H_epsilon(V_(s wedge tau))
      =H_epsilon(V_0)+integral_0^(s wedge tau)L_K H_epsilon dr+M_s,

with M a square-integrable martingale satisfying

    d<M>_r=1_(r<=tau)Gamma_K(H_epsilon)(r,V_(r-))dr. (RTO2.2)

Bounded H_epsilon and (RTO2.1) justify the stopped identity. Neither
the variation of M nor that of V is asserted finite.

## RTO3. The translated martingale current has an L1 density

Fix Delta>0; negative shifts are identical after reversing the strip.
For each spatial z define the square-integrable martingale

    N_s^Delta(z)=integral_0^(s wedge tau)
                             1_(z-Delta<X_r<=z) dM_r.

Its predictable integrand uses continuous X. Doob's L2 inequality,
Tonelli, and integral 1_(z-Delta<X<=z)dz=Delta give

    E integral_R sup_(s<=T)|N_s^Delta(z)|^2 dz
       <=4 Delta E integral_0^tau Gamma_K(H_epsilon)dr
       <=C Delta T epsilon^(-2-sigma).            (RTO3.1)

It vanishes outside [-R_x,R_x+Delta]. Cauchy--Schwarz in z and then in
probability therefore yields

    E integral_R sup_(s<=T)|N_s^Delta(z)|dz
          <=C sqrt((1+R_x)Delta T) epsilon^(-1-sigma/2). (RTO3.2)

A jointly measurable version can be obtained by the usual L2 stochastic
integral construction for parameter-dependent predictable integrands.
Alternatively, construct the field first for simple spatial intervals
and pass in L2(dz dP); RTO3.1 gives the limiting maximal estimate. Thus
the translated martingale current is an L1 spatial density almost surely.

For a bounded smooth compactly supported test phi, put

    A_Delta phi(x)=integral_0^Delta phi(x+u)du.

Stochastic Fubini gives exactly

    integral_0^(s wedge tau) A_Delta phi(X_r)dM_r
                   =integral_R phi(z)N_s^Delta(z)dz. (RTO3.3)

The bounded-support and L2 estimates above justify Fubini. A countable
determining class of tests and the L1 version extend this identity to
the total-variation norm needed below.

## RTO4. Occupation translation and optimization

Let eta_s^epsilon=integral_0^(s wedge tau)
chi_epsilon(V_r)delta_(X_r)dr. Apply the product rule to
A_Delta phi(X)H_epsilon(V). Since X is continuous finite variation,
there is no cross variation, and its transport term is

    integral [phi(x+Delta)-phi(x)]d eta_s^epsilon(x).

The two endpoint terms have total magnitude at most
C Delta epsilon^(-1)||phi||_infinity. The drift term is at most
C T Delta epsilon^(-1-sigma)||phi||_infinity. The martingale term is
RTO3.3. Taking the total-variation supremum and then the time supremum,
RTO3.2 gives

    E sup_(s<=T)||tau_Delta eta_s^epsilon-eta_s^epsilon||_TV
      <=C[Delta epsilon^(-1-sigma)
                      +Delta^(1/2)epsilon^(-1-sigma/2)].

The omitted nonnegative occupation has expected mass at most
C_slab epsilon^kappa. Hence

    E sup_(s<=T)||tau_Delta eta_s-eta_s||_TV
      <=C[epsilon^kappa+Delta epsilon^(-1-sigma)
                      +Delta^(1/2)epsilon^(-1-sigma/2)]. (RTO4.1)

Choose epsilon=Delta^(1/(2kappa+2+sigma)). The first and third terms
are Delta^theta. The second has the strictly larger exponent
(2kappa+1)/(2kappa+2+sigma), so is no larger for Delta<=1.
This proves RTO1.2.

The supremum over s may be taken over a countable dense set, since the
raw occupation is Lipschitz in its upper time limit in total variation.
Thus no uncountable-test measurability is hidden in the conclusion.

## RTO5. Random density consequence and its clock limitation

For a standard compactly supported spatial mollifier rho_delta,
RTO1.2 implies

    E sup_(s<=T)||eta_s-rho_delta*eta_s||_TV<=C delta^theta.

Along a deterministic subsequence this converges almost surely,
uniformly in s. Consequently every eta_s has a spatial density almost
surely. Moreover the expected maximal mass in any spatial Borel set
of Lebesgue measure at most m obeys

    E sup_(s<=T) sup_(|A|<=m) eta_s(A)
                              <=C m^(theta/(1+theta)).     (RTO5.1)

Indeed eta_s(A)<=||eta_s-rho_delta*eta_s||_TV+
T||rho||_infinity m/delta; optimize delta. This remains valid for a
random spatial set selected after seeing the path, through the supremum.
Measurability of this maximal mass follows, for example, from the
decreasing rearrangement of the density; equivalently use countable
finite unions of rational intervals and a decreasing slack in m.

The set must be SPATIAL and time-independent. The joint measure
integral_0^tau delta_(r,X_r)dr is supported on a path graph and is
singular in time-space. An arbitrary time selector, such as the moving
near-meeting strip in LCO, is not covered by RTO1.2. Differentiating a
time-dependent selector would add a new current. No joint-clock
uniform integrability or SAME-record translation estimate is inferred.

## RTO6. Additive paths without a fixed spatial stop

For the additive stable process, stop when |V| first exceeds R, where
R>=2(1+|v_*|). Before that stop the spatial range over [0,S] has length
at most 2SR. The stable upper bound and a large/small-jump maximal
estimate give P(stop<=S)<=C S R^(-sigma). The discarded occupation
therefore has expected mass at most C S^2 R^(-sigma).

Using the exact stable velocity density for the low-velocity term gives
the un-stopped bound, for d=|Delta|<=1,

    E sup_(s<=S)||tau_Delta eta_s-eta_s||_TV
      <=C_S[low_sigma(epsilon)+d epsilon^(-1-sigma)
            +sqrt(Rd)epsilon^(-1-sigma/2)+R^(-sigma)],      (RTO6.1)

where low_sigma(epsilon) is epsilon for sigma>1, epsilon log(e/epsilon)
for sigma=1, and epsilon^sigma for sigma<1. Constants may now depend on
a fixed bound for |v_*|. For sigma>1 choose

    theta_*=1/(4+sigma+1/sigma),
    epsilon=d^theta_*,    R=C_(v_*) d^(-theta_*/sigma).

This gives C_S d^theta_*. For sigma=1, epsilon=d^(1/6), R=C_(v_*)d^(-1/6)
gives C_S d^(1/6)log(e/d), and hence any smaller positive power.
For sigma<1 the stronger WOC exponent sigma/(1+2sigma) is available.

## RTO7. All-order scalar-amplitude weak clock comparison

Apply RTO6 to the common additive paths in WOC4--5. Its proof of the
inverse-clock and random-interval comparisons uses only a supremum of
signed occupation primitives, which RTO6 supplies for every bounded
measurable test. Thus for ANY Borel a(x) in fixed positive bounds and
K(x,w)=a(x)^sigma c|w|^(-1-sigma), the actual spatial occupation laws
from (x_0,v_*) and (x_1,v_*) satisfy, for every finite INTERVAL I subset [0,T],

    ||integral_I Law(X_t^1)dt-integral_I Law(X_t^0)dt||_TV
                         <=C_T omega_sigma(|x_1-x_0|),    (RTO7.1)

where omega_sigma is the power in WOC for sigma<1, d^(1/6)log(e/d) at
sigma=1, and d^theta_* for sigma>1. This requires no variation norm of
a or of the bounded spatial test. The initial common velocity is in a
fixed bounded set.

The general full-class statement is RTO1.2 for stopped random spatial
occupations. The comparison between TWO initial states in RTO7.1 still
uses the special scalar position-only time change. Neither statement
resolves FCE's general coefficient/color Hessian term or the target.
