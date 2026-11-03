# A small broad-source cohort has a finite clock and transfers the full copied current

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.

This keeps a FIXED broad genuine source and the original ordinary
population, with a small added recent-source component. Its broad
arrival and true age-death clocks remain of order one. Its own
information current approaches the original current at FIXED copy
amplitude, uniformly down to zero copy horizon. The negative age-death
source is essential: it converges weakly to the same POSTarrival
population and cannot be discarded as a small boundary.

## BCM1. Original law, a general bounded genuine source, and the mixture

Retain an actual conservative kinetic law with X'=V, pure-jump velocity,
zero symmetric-truncation drift, no continuous velocity martingale,
increment-even stable upper row of order 0<sigma<2, bounded initial
velocity, and immutable initial binary I. Keep all actual history/row
marks when the row is history dependent.

Let N be a genuine finite source count with deterministic compensator
nu dt, nu>0 FIXED. Its actual conditional increment law Gamma_s may
depend predictably on the incoming history, but is supported in
|w|<=B for one fixed B. The source is part of the unchanged original
row. It need not be even: both a fixed even broad ball channel and
RSC's fixed completed reset channel are allowed. No residual row is
declared even after removing such a source.

Let q_eta(t) be the normalized linear-age phase population with weight

    Z_eta(t)=exp(-t/eta)
          +(nu eta)^(-1)sum_(source s<=t)exp(-(t-s)/eta).

For 0<eta<=1/2 define the mixture

    mu_mix,eta(t)=(1-eta)mu(t)+eta q_eta(t),
    W_mix,eta(t)=1-eta+eta Z_eta(t).                (BCM1)

The same formula applies to each immutable color. Its total mass is
one and its color masses equal the original pi_i at every time.
It is a positive population on the SAME actual paths, not a changed
physical law or a claim that W_mix is a path martingale.

At every physical time,

    mu_mix,eta >=(1-eta)mu,
    ||mu_mix,eta-mu||_(total variation norm)<=2eta. (BCM2)

This holds also for joint phase/color/history observables and after
any common observation. Pathwise,

    sup_(t<=T) W_mix,eta(t)<=1+N(T)/nu.             (BCM3)

There is no inverse-age factor in BCM3. The source rate, source radius
and original row stay fixed while eta tends to zero.

## BCM2. Exact source and true POST/death chronology

Let A(dt,dz) denote the normalized actual POSTarrival measure:

    int F dA=(1/nu)E sum_(source s<=T) F(s,X_s,V_s_POST,I).

Its time marginal is dt, and it is the predictable source PREhistory
law followed by its actual mark law. Write D_eta(dt,dz)=dt q_eta(t,dz).
The mixture's full PHASE source is exactly

    Q_eta=A-D_eta.                                 (BCM4)

To check it, the product rule for W_mix f(X,V,I) uses W_mix,PRE times
the full original physical generator, plus

    -(Z_eta f)dt+(1/nu)f_POST dN_source.

The receiving source test is the true simultaneous age/velocity
POSTvalue. No velocity projection is substituted. Therefore

    |Q_eta|([0,T]xphase)<=2T,                       (BCM5)

and its instantaneous total-variation rate is at most two. The source
clock does not grow like eta^(-1). The cohort mass is eta, so its death
rate eta^(-1) gives the finite death measure D_eta of mass T.

In spatial projection X and I do not jump at the source. Thus A_X=dt mu_X,
and the exact affine reaction is

    Q_eta^X=mu_X-q_eta^X=(mu_X-mu_mix,eta^X)/eta.    (BCM6)

The coefficient 1/eta in BCM6 is real; it is not omitted. The full
phase source (BCM4), however, must be used for phase/chart boundaries.

For bounded C2 velocity entropy tests with bounded stable generator,
the source CDF/time-clock variation is consequently bounded by a
constant times dt uniformly in eta. Also, for any bounded velocity
readout H, its position-CDF difference between mix and ordinary is
at most 2eta ||H||_infinity, uniformly in t and in the CDF threshold.
These are finite-clock/close-CDF ingredients, not an asserted transition
map between two different MC charts.

## BCM3. Uniform local flux existence and actual original-U source fidelity

Choose max(0,sigma-1)<beta<sigma/2 and put q=1+beta. From BCM3,
the finite second moment of N(T), and the original 2beta velocity
maximal moment,

    E sup_(t<=T) W_mix,eta(t)(1+|V_t|^beta)<=C,      (BCM7)

uniformly in eta. The constants retain fixed nu,B,T and the initial
bound. The same-PREhistory source decomposition and the conditional
original upper-row increment bound give

    sup_(eta<=1/2,t<=T) int |v|^beta q_eta(t,dxdv)<=C.

Indeed the incoming velocity, the bounded true source mark, and the
postsource increment have uniformly bounded beta moments; average
the actual exponential lags. The seed is an ordinary-law term.

Thus both terms of BCM4 have uniformly finite beta-moment variation.
The weighted LVM proof applied to BCM2's exact product rule gives

 E int_0^T W_mix,eta |V_t^j|^q 1_(|V_t^j|>=1)
                               1_E(X_t^j)dt<=C |E|,          (BCM8)

with C independent of eta. All source tests use their true POSTstates.
After the same independent copy, CST/LVM's local first-flux and signed
output-cutoff passages therefore hold uniformly in eta for each fixed
finite amplitude A and upper copy horizon H. No full first velocity
moment is inserted when sigma<=1.

There is also an exact original-profile fidelity ledger for BOTH
source signs. Let U_t be the original square-integrable martingale,
Y_t=U_t-I, and Delta_2=E|Y_T|^2. Conditional Doob/Jensen at genuine
source stops and LAF's time-integrated age estimate give

    int |Y_POST|^2 dA
        <=nu^(-1) E[N(T)|Y_T|^2],

    int |Y|^2 dD_eta
        <=min(eta,T)Delta_2
                       +nu^(-1)E[N(T)|Y_T|^2].     (BCM9)

The terminal count correlation is retained. Any bounded-terminal or
fourth-error estimate used to make it small must be supplied by the
actual profile application; no independence is asserted. In particular
there is no eta^(-1) fidelity loss from either finite phase source.
A bounded accumulated forcing can be restored against their actual
finite masses. BCM9 does not give either source sign permission to
be deleted.

## BCM4. A full-copy observation estimate for bounded, possibly non-even marks

Use CST/EWR's exact reflected kinetic copy, of fixed amplitude A>0
and spatial width ell_tau=C A^(1/sigma)tau^(1+1/sigma).
Its unit spatial density has integrable first and second derivatives.
For one genuine source lag u, the focal Dynkin comparison from CST
applies separately to ordinary and true POSTsource futures. Averaging
the bounded mark, without assuming its mean vanishes, yields the
colored joint L1 bound

 ||q_cohort(s,t)*g_ell-mu_t*g_ell||_1
       <=C[B u/ell+u^(1+sigma)/ell^sigma].          (BCM10)

The first term uses ||g_ell(. - uW)-g_ell||_1<=C u|W|/ell;
the second is the original even full-row focal estimate, uniform
in the true incoming and POSTvelocity. This remains valid for the
predictable Gamma_s: the two futures share its PREhistory, and the
bound is uniform in every admitted mark. Initial velocity cancels
from the focal comparison.

Exponential age averaging and the exact seed give

 D_age(tau):=sup_t sum_i||q_eta^i*kappa_tau-mu_t^i*kappa_tau||_1
   <=min(2,C[B eta A^(-1/sigma)tau^(-1-1/sigma)
                 +eta^(1+sigma)A^(-1)tau^(-1-sigma)]).

Integrating the minimum, as in ACT, proves

 int_0^H D_age(tau)dtau
    <=C A^(-1/(1+sigma))
                  [B^(sigma/(1+sigma))eta^(sigma/(1+sigma))+eta].
                                                               (BCM11)

For centered fixed marks one may instead use CST's quadratic mark
term, replacing B^(sigma/(1+sigma)) by
b2^(sigma/(2(1+sigma))); the integrated power of eta is the same.

The mix's colored L1 difference is exactly eta times the age difference:

    D_mix(tau)<=eta D_age(tau)<=2eta.               (BCM12)

## BCM5. All four faces and the true copied-current comparison

The spatial affine reaction BCM6 and the SAME compatible copy give
the exact quadratic-perspective ledger

    D E_mix=W_mix-current-(E_mix-E)/eta-R_mix/eta,
    D E=W_original,      D=partial_t-partial_tau,
    R_mix=int p(B_mix-b)^2>=0.

Here W_mix-current is the genuine mixture observed-velocity current,
including actual copy regression velocity. BCM8 pays its cutoff
realization. The old-density refit satisfies R_mix<=2D_mix, and
|E_mix-E|<=D_mix. Hence, on [0,T] times [tau0,H] with EWR's weight,

 |W_(mix,w)-W_(original,w)|
  <=2eta(H+2T)
     +C T A^(-1/(1+sigma))
                  [B^(sigma/(1+sigma))eta^(sigma/(1+sigma))+eta].
                                                               (BCM13)

The initial physical face is actually zero; the other three faces
are bounded by BCM12, including the LOWER-copy face. The reaction
is (3T/eta)int D_mix, and BCM11--12 give its displayed decay.
No copy face or negative refitting term was discarded.

Consequently at FIXED broad source and FIXED A,H,T,

    sup_(0<tau0<H)|W_(mix,w)-W_(original,w)|->0     (BCM14)

as eta->0. No original binary-risk premise, tiny source marks,
large-copy limit, or relation eta<<tau0 is required. A mere
O(eta) total-variation perturbation would give only an O(1)
reaction bound; BCM10--11's actual cohort geometry supplies the
strict positive power in BCM13.

## BCM6. The true negative source cancels the broad arrival in the weak limit

For EACH FIXED original law, as eta->0,

    D_eta=dt q_eta(t)  converges weakly to A
            on physical time, full phase, and immutable color. (BCM15)

Test against a bounded continuous compactly supported F(t,x,v,i).
The seeded term has integrated mass at most eta. A source at s<T
contributes

    (1/nu)int_0^(T-s)eta^(-1)exp(-u/eta)
                                  F(s+u,X_(s+u),V_(s+u),I)du.

By the actual POST right continuity this converges to
F(s,X_s,V_s_POST,I)/nu. Its absolute value is bounded by
||F||_infinity/nu. The expected actual source count is nu T,
so dominated convergence over the actual source-event measure
proves BCM15. It uses no replacement of the actual future and
does not condition a future event inside a compensator.

Thus Q_eta=A-D_eta converges weakly to zero. This is NOT a
total-variation assertion. For example, under the hypothetical
wholegraph premise V_t=b(t,X_t) at dt dP-almost every point, every
D_eta is supported on that Borel graph because q_eta is a positive
weighting of the original law. If Gamma_s has a density, A gives
that graph zero mass: a source changes V by a diffuse increment
at the same (t,X). In that premise the two measures are mutually
singular and |Q_eta| has mass exactly 2T, despite BCM15.
This is a conditional scope test, not a construction of such a
wholegraph law for the target class.

## BCM7. What remains for a chart or FCW use

The construction supplies an ordinary-dominated, O(eta)-close phase
population, uniform local flux, a uniformly finite broad birth/death
clock, exact source fidelity, and fine-copy uniform own-current
transfer. It does not identify FCW's short first-event-selected GSL
chart with this population's own chart or with the original chart.

In particular the ordinary-ordinary and ordinary-cohort pressure
terms remain in the mixture's chart. A sum of small cohort work
estimates does not automatically control those terms. The broad
arrival clock may have fixed positive mass, but its matching true
age-death clock has the same mass and the weak limit BCM15. Any
positive connector argument must retain that death and its actual
POSTphase. Neither its finite clock nor its small cohort TIME mass
makes that negative boundary negligible.

The next precise task is a same-chart current/boundary comparison
that uses these finite-clock bounds and prices both source signs.
The unrestricted Holder conclusion and a favorable upper copied-
current sign remain open.

Supporting exact sources:

- CST, `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`.
- ACT, `alternative_all_copy_amplitude_current_transfer.md`,
  `dc70630b071c3c154155394825f2eadabf8fd336`.
- LAF, `alternative_linear_age_original_profile_fidelity.md`,
  `b97bed3a45f1e921baa195ee582024fc0d9a3177`.
- RSC, `alternative_reset_source_spatial_current_cancellation.md`,
  `b3e36907824075263398e3104cde262d2a70e309`, for bounded non-even
  genuine constant-rate resets and their correct full-row convention.
