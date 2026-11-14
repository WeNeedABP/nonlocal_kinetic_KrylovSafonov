# A slow terminal velocity ground preserves matching-scale posterior spread

Date: 2026-11-14 UTC. Author: /root/independent_route, from an extension
proposed by /root/repo_setup.
Abbreviation: **SGP**, version 1.
Status: proved auxiliary candidate; independent audit requested.
The actual original-even law is unchanged. The ground is a terminal
weight, not a substituted process or a transferred native error bound.

## 1. Statement and the distinction between the two moment regimes

Let the actual conservative kinetic law satisfy SPV1, with an arbitrary
initial probability law. Fix

    0<m<sigma,       0<delta<sigma-m,
    g_m(v)=<v>^(-m),
    k_delta(z)=c_(d,delta)<z>^(-d-delta).

The observation kernel is a Student probability kernel; its tail is
strictly heavier than the original stable tail after the ground-ratio
cost m. It need not be the exact sigma-stable density.

Take deterministic 0<h<=min(t,1), c>=c_0>0, and a free observation
horizon 0<=tau<=C_*h. Write

    rho=h^(1/sigma),       ell=c h rho,
    Y_tau=X_t+tau V_t+ell Z_delta,                       (SGP1)

where Z_delta has density k_delta and is independent of the actual
path. Define the finite ground-weighted joint measure by

    p_g(y)dy pi_y^g(dv)
       =E[g_m(V_t) 1_(V_t in dv)
                  ell^(-d)k_delta((y-X_t-tau V_t)/ell)]dy. (SGP2)

The density p_g is strictly positive and smooth. Let beta be the
conditional PTC exponent used in SPV, and fix

    0<theta<1-m/sigma,       b=beta theta,
    zeta=b sigma/(b+sigma)>0.                            (SGP3)

Then uniformly in y, tau in the stated interval, and c>=c_0,

    sup_(|e|=1,a in R)
       pi_y^g{|e.v-a|<epsilon rho}
                         <=C epsilon^zeta,   0<epsilon<=1. (SGP4)

The constants depend on the displayed fixed parameters and the original
stable tuple, but not on an upper bound for c, the initial law, or y.
Conditioning or mixing selected histories from F_(t-h) is allowed.

This posterior statement holds for every 0<sigma<2 and 0<m<sigma.
A separate finite-second-moment application is available when

    1<sigma<2,       1<m<sigma.                          (SGP5)

Under SGP5, g_m(v)|v| is bounded and 2-m<sigma. Bounded initial
velocities, or a finite initial moment of order 2-m, therefore give
finite ground-weighted second moments at every finite time. These
extra moment assumptions are not used to prove SGP4.

## 2. A product-kernel estimate with all original marks

For 0<rho<=1, |b_0|<=B, and a frozen even multiplier 0<=q<=Lambda,
consider the joint increment (v,M)->(v+rho r,M+b_0 r). If

    K_z(v,M)=g_m(v)k_delta(z-M),

then the full original symmetric stable action in r satisfies

    |L_(q;rho,b_0)K_z(v,M)|<=C K_z(v,M).                  (SGP6)

The same estimate holds with K_z replaced by chi(M)K_z for any fixed
bounded C2 function chi with bounded first two derivatives; the right
side remains C_chi K_z.

For |r|<=1, differentiate only the smooth positive factors. Relative
derivatives of g_m and k_delta are bounded, and their bounded-translation
ratios are uniform. The paired second increment is consequently at
most C_B |r|^2 K_z, which is integrable for sigma<2.

For |r|>1 use the elementary ground-ratio bound

    g_m(v+rho r)/g_m(v)<=C<r>^m.

The required incoming integral is therefore bounded by

    C g_m(v) integral_(|r|>1)
        k_delta(z-M-b_0 r)|r|^(-d-(sigma-m))dr.           (SGP7)

It is at most C_B K_z, uniformly also as b_0 tends to zero. To verify
this, put p=sigma-m>delta. For b_0 nonzero, change variable u=b_0 r.
On |u|<=1, bounded shifts of k_delta pay the integral of
|b_0|^p |u|^(-d-p) over |u|>|b_0|. On |u|>1, the resulting tail is
bounded by C_B |u|^(-d-p). Its convolution with k_delta is bounded
by C_B k_delta, since p>delta: split at half the distance of z-M,
using finite tail mass in the first part and the integrability of
k_delta in the second. The case b_0=0 is immediate. The sending
term has finite outer rate. This proves SGP6 and the cutoff version.

The cutoff estimate is not inferred from a moment of the observation
noise. It uses its exact positive polynomial tail in the incoming
integral SGP7.

## 3. The actual short history and a relative weighted bad-event bound

Set a=u h, 0<u<=1, and s=t-a. On [s,t] define

    M_r=ell^(-1)[X_r-X_s-(r-s)V_s
                              +(t+tau-r)(V_r-V_s)].     (SGP8)

Its transport terms cancel. Normalize PHYSICAL velocity marks by
w=rho r. The jump of M then has coefficient

    b_r=(t+tau-r)/(c h),       |b_r|<=(1+C_*)/c_0,

while the jump of V is rho r. The mark measure contributes
rho^(-sigma)=h^(-1). Original evenness again removes the symmetric
change-of-truncation drift. SGP6 thus gives the actual conditional
relative generator bounds C h^(-1)K_z and C_chi h^(-1)K_z.

Conditional Dynkin and Gronwall yield

    e^(-Cu)g_m(V_s)k_delta(z)
       <=E[g_m(V_t)k_delta(z-M_t)|F_s]
       <=e^(Cu)g_m(V_s)k_delta(z).                       (SGP9)

Choose a fixed smooth 0<=chi<=1, chi(0)=0, with chi=1 on |M|>=1.
The cutoff estimate, initially zero, gives

    E[g_m(V_t)k_delta(z-M_t)1_(|M_t|>=1)|F_s]
                              <=C u e^(Cu)g_m(V_s)k_delta(z). (SGP10)

All tests are bounded at fixed z, their full generators have the
displayed relative bounds, and the physical interval has length uh.
Localization and removal of positive symmetric cutoffs are therefore
legitimate without an initial velocity moment. In particular no lower
bound on the instantaneous coefficient b_r is required.

Both the spatial-only observation tau=0 and the focal one tau=h use
this safe O(u) clock. The stronger O(u^(1+sigma)) clock of unweighted
SPV is NOT asserted after insertion of the velocity ground.

## 4. The good weighted slab and posterior normalization

The stable upper maximal estimate gives, conditionally at s,

    E[<V_t-V_s>^p|F_s]<=C_p,
                    0<p<sigma,

uniformly since t-s<=1. This follows by integrating the conditional
tail bound min(1,C(t-s)R^(-sigma)); no initial moment is involved.
Peetre's inequality gives

    g_m(V_t)/g_m(V_s)<=C<V_t-V_s>^m.

For the theta in SGP3, the exponent p=m/(1-theta) is below sigma.
Holder's inequality therefore implies, for every velocity slab A,

    E[g_m(V_t)1_A|F_s]
             <=C g_m(V_s)P(A|F_s)^theta.                (SGP11)

Take A={|e.V_t-a_0|<epsilon rho}. Conditional PTC, whenever
epsilon u^(-1/sigma)<=1, bounds its right side by

    C g_m(V_s) epsilon^b u^(-b/sigma).

At a fixed output y, let

    z=(y-X_s-(a+tau)V_s)/ell.

On |M_t|<1 the ratio k_delta(z-M_t)/k_delta(z) is bounded, so SGP11
pays the weighted good-slab density. SGP10 pays its entire complement.
The denominator is bounded below by SGP9. After integration over the
incoming history, the posterior slab probability is bounded by

    C[epsilon^b u^(-b/sigma)+u].                         (SGP12)

Taking u=epsilon^[b sigma/(b+sigma)] proves SGP4 and satisfies the
PTC radius condition. As in SPV, the bad event is common to all slabs;
an output-dependent slab center is fixed numerically before the
conditional PTC bound is applied. Countable open-slab approximation
gives a simultaneous measurable version.

## 5. Pair energies, finite weighted pressure, and free horizons

Every pointwise consequence SPV17--20 now holds with pi_y replaced
by pi_y^g and delta_kappa replaced by zeta. In particular, for
0<alpha<zeta,

    sup_e integral integral
      [min{1,|e.(v-v')|/rho}]^(-alpha) pi_y^g(dv)pi_y^g(dv')
                              <=1+C alpha/(zeta-alpha). (SGP13)

There is a uniform positive lower bound for

    inf_(|e|=1,a_0) integral
        min{1,|e.v-a_0|^2/rho^2}pi_y^g(dv).             (SGP14)

Thus, whenever its covariance matrix is finite,

    Gamma_y^g>=c rho^2 I.                               (SGP15)

All these assertions can be integrated against any nonnegative output
weight, including every finite power p_g^gamma and the bounded original
coefficient weights used in BSD. The positive finite blur makes p_g
bounded with finite mass, so all its finite powers gamma>=1 are
integrable. Additional terminal tilts bounded above and below are
allowed; arbitrary future-selected submeasures are not.

Under SGP5 and the stated initial moment hypothesis,

    E[g_m(V_t)|V_t|^2]
                 <=C E<V_t>^(2-m)<infinity.             (SGP16)

Consequently the weighted raw mass, momentum, and second-moment
fields at fixed positive blur are well defined, and SGP15 applies
to their posterior covariance. The proof is uniform throughout
0<=tau<=C_*h with ell FIXED at c h^(1+1/sigma). This is the version
suited to a fixed-physical-time free-horizon tensor: varying tau
does not covertly differentiate the observation scale.

The covariance lower bound has the exact h^(2/sigma) factor. Any
compensated-integrability use must retain the associated inverse
scale costs and its actual boundary terms; SGP supplies neither
their absorption nor an unblurred density bound.

## 6. Native scope and exact dependencies

The native NGB ground decays with exponent d+sigma. That exponent
does not satisfy m<sigma, so this proof does NOT apply to it. Nor
does a bound for the slow terminal weight automatically transfer
NGB's linear near-bit fidelity, full-curvature work, or source law.
Those native estimates must be proved separately for any proposed
use of g_m. No law has been changed in this note.

Dependencies: SPV v1,
`a65d5e874a3511d4ceb96be96a482a99716c3874`, audited in
`4493f306430e4c8eee89d913cd1e836adc030c7d`; conditional PTC,
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`; and the conditional
stable upper maximal bound reconstructed in RLO2,
`26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`.

Repo_setup proposed the slow ground and heavier observation tail,
and the normalization by the fixed physical rho. The product-kernel
estimate, weighted Holder step, uniform free-horizon formulation,
and the separated moment scope are reconstructed above.
