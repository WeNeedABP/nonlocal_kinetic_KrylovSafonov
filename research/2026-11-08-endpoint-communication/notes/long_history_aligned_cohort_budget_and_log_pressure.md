# Long aligned source histories retain the raw budget and logarithmic pressure

Date: 2026-11-09. Author: `/root/cohort_decoder`. Abbreviation: LHP.
Status: auxiliary positive estimates; independent audit requested.
The original target remains unresolved. No positive-age preservation
of a birth convolution is asserted.

CAP supplies a positive source-age family whose spatial reaction
vanishes in D=partial_t-partial_tau. This note pays its genuinely
long physical history using AHB, and bounds the POSITIVE normalized
full-phase source contribution by its finite deterministic clock.
Thus neither an unspecified long-horizon constant nor an inverse-age
refit cost is needed for these two interfaces.

## 1. Exact law, source, and conditional range envelope

Use the ONE all-horizon TSC law Q supplied by AHB, with its SAME
ancient sharp field U_alpha, initial tagged law, and bounds
lambda/2 <= k^Q <= Lambda+lambda/2. It is not identified with the
original MRP martingale law P. Write

    e_I=1-2I,  Y=I+e_I U_alpha=Y_0+N-A,
    C_t=int |delta_w^2 U_alpha(t,X_t,V_t)|nu(dw),
    dA_t>=c_0 C_t dt,  c_0=lambda/4,
    D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma).

The actual A is continuous and increasing. N is a true square-
integrable martingale on each finite horizon. AHB gives
EA_T <= C D_alpha(T), and the original clipped phase error
e_t=|clip U_alpha(t,X_t,V_t)-I| satisfies
sup_(t<=T)E e_t <= C D_alpha(T).

Fix 0<beta<min(1,sigma), and alpha<=beta/8. Choose one even
probability density Gamma with

    Gamma(w)<=C_Gamma nu(w),
    m_beta:=int |w|^beta Gamma(w)dw<infinity.             (LHP1)

A compact even bump is allowed. So is the positive stable-tail
density C ell^(-d)(1+|w|^2/ell^2)^(-(d+sigma)/2), with ONE
fixed ell>0. Choose a constant rate kappa>0 so kappa Gamma lies
below a fixed fraction of the TSC lower floor, and mark this
genuine source of Q. The full actual physical law is unchanged.

For T>=1 define

    R_T(x,v)=C_*[(2+T)^(1/sigma)
                      +(1+|x|)^(1/(1+sigma))+|v|],
    Xi_T(x,v)=C alpha[1+log R_T(x,v)]R_T(x,v)^alpha.       (LHP2)

Take C_*>=2 and the other constant large enough for the fixed
anchor geometry. The same gauge calculation as AHB2--3, now
conditioned on ANY actual posthistory at a stopping time s<=T,
gives

    E[ sup_(s<=r<=T) dist(U_alpha(r,Z_r),[0,1])
                                               |F_s]
       <= Xi_T(Z_s).                                  (LHP3)

Here and below a source time uses the true POSTstate and posthistory.
Indeed, if M_* is the future maximum of |V_r-V_s|, the future
anchor gauge is at most C[R_T(Z_s)+M_*]. The actual conditional
stable maximal estimate gives
E[(M_*/R_T)^beta|F_s]<=C. Applying the sharp range estimate and
alpha<=beta/8 proves LHP3 by exactly the logarithmic-moment
calculation in AHB3. No Markov property is used.

The ordinary TSC law and the same initial moments also give

    sup_(s<=T) E Xi_T(Z_s) <= C D_alpha(T),
    int Gamma(w)Xi_T(x,v+w)dw <= C_(Gamma,beta)Xi_T(x,v).
                                                               (LHP4)

For the second bound, write R_T(x,v+w)<=C R_T(x,v)(1+|w|)
and integrate the logarithmic alpha power using m_beta. The
constant is fixed with Gamma; it has no hidden T or alpha
dependence. The first bound is AHB3's normalized beta-moment
argument with the current state included in the global path gauge.

## 2. True POSTsource curvature is paid linearly in D_alpha(T)

The conditional Doob--Meyer identity and LHP3 imply, for s<=t<=T,

    E[A_T-A_s|F_s] <= Y_s+Xi_T(Z_s),
    E[e_t|F_s] <= Y_s+Xi_T(Z_s).                      (LHP5)

For the second inequality use e_t<=Y_t+dist(U_alpha(t,Z_t),[0,1]).
The first right side is nonnegative because it bounds a positive
conditional expectation; it need not be replaced by |Y_s|.

At a true source receiver, source evenness gives the exact useful
upper bound

    int Gamma(w)Y(s,x,v+w)dw
       =Y(s,x,v)+(e_I/2)int Gamma(w)delta_w^2 U_alpha dw
       <=Y(s,x,v)+(C_Gamma/2)C(s,x,v).                (LHP6)

First condition LHP5 at each TRUE source posthistory. Only after
this step apply predictable compensation and LHP6--4. This gives

    kappa^(-1) E sum_(source s<=T)(A_T-A_s)
       <= C_(Gamma,beta)(T+C_Gamma)D_alpha(T),         (LHP7)

and, for each t<=T,

    kappa^(-1) E sum_(source s<=t)e_t
       <= C_(Gamma,beta)(t+C_Gamma)D_alpha(T).         (LHP8)

In LHP8 the terminal e_t is inside the actual source sum until
the POSTconditional step is performed. It has not been factored
from a future count. In LHP7 the clock A is continuous, so its
postbirth increment is exactly A_T-A_s. A source that has a large
velocity jump still retains that actual receiver and actual future.
The law is conservative; there are no unrecorded exit faces.

The ordinary mean EY_s is bounded above by C D_alpha(T), and
E int C_s ds <=c_0^(-1)E A_T. These are the two ordinary terms
used after compensation. The constant in LHP7--8 depends on the
FIXED source law and structural data, not on T or alpha.

## 3. The CAP weight has an explicit long-horizon field budget

Use a fixed nonnegative C1 f with int f<=1-theta, theta>0, and
the exact CAP weight

    W_(t,tau)=b(t,tau)+kappa^(-1)
                      sum_(source s<=t)f(tau+t-s),
    b(t,tau)=1-int_tau^(tau+t)f(r)dr >=theta.

Since 0<=b<=1 and f>=0, stochastic Fubini and LHP7 give

    E int_0^T W_(t,tau)dA_t
      <= C[1+(T+C_Gamma)||f||_infinity]D_alpha(T).      (LHP9)

In fact the same bound holds for EVERY deterministic selection
tau=tau(t)>=0: replace each f(tau(t)+t-s) by ||f||_infinity
before the positive Fubini step. Thus a later diagonal use does
not infer an integrated bound from separate pointwise constants.
The same right side, multiplied by c_0^(-1), pays
E int W C_t dt. Also, by LHP8,

    sup_(t<=T,tau>=0) E[W_(t,tau)e_t]
      <= C[1+(T+C_Gamma)||f||_infinity]D_alpha(T).      (LHP10)

These are linear-in-D estimates. The weaker Cauchy--Schwarz bound
from AHB's A_T^2 estimate is unnecessary here. The improvement
uses the actual conditional range envelope and the TRUE source
receiving calculation, not independence of the count and A_T.

For a fixed nonnegative smooth compact phi with int phi=1, set

    f_L(r)=a_0 L^(-1)phi(r/L),
    0<a_0<=1-theta,  L>=1,  T=c_T L.                 (LHP11)

Then LHP9--10 are O(D_alpha(c_T L)), with constants independent
of L. The CAP tagged population variation is simultaneously

    sum_i ||rho_(t,tau)^i-mu_t^i||_TV
       <= a_0||phi||_2/(sqrt(kappa L)).              (LHP12)

Consequently a genuinely long history can have order-one cohort
mass, vanishing population discrepancy, and a vanishing raw field
budget whenever alpha log(2+L)->0. The age mass is exactly
a_0 int_(tau/L)^((tau+t)/L)phi; choosing a late block whose scaled
integration interval contains a fixed part of phi makes that mass
bounded below. This is an actual earlier source history beginning
at physical time zero. No backward extension through the prescribed
native anchor law is invented.

## 4. Stable-tail source marks still permit the CAP current realization

CAP was initially stated for compact source marks. For the stable-tail
choice in LHP1, its positive population identities and count variance
are unchanged. The one extra analytic issue is the genuine spatial
flux. Here is the needed extension, retaining its actual source.

Choose beta also greater than max(0,sigma-1), still less than
min(1,sigma), so q=1+beta satisfies max(1,sigma)<q<min(2,1+sigma).
The true source event disintegration and conditional stable moment
bound give, for every fixed finite T,

    E[N_Gamma(t)(1+|V_t|^beta)]
       <= C kappa t[1+T^(beta/sigma)+m_beta],         (LHP13)

with the fixed initial velocity moment included. At a source s,
the receiving beta moment is bounded by that of V_(s-), plus
m_beta; the actual future adds C(t-s)^(beta/sigma). Compensation
then proves LHP13. It uses beta<1 only for the elementary sum bound.

Repeat LVM1's product with F(X_t)psi_beta(V_t), now multiplied by
W_(t,tau). The terminal term is integrable by LHP13. The ordinary
generator of psi_beta is bounded. The continuous derivative of W
is bounded in absolute value by

    |f(tau+t)|+kappa^(-1)||f'||_infinity N_Gamma(t).

Its product with psi_beta is integrable by LHP13. At a source,
the product term uses f(tau)/kappa times the TRUE POSTvalue of
psi_beta. Its receiving expectation is finite by m_beta and the
ordinary beta moment. These are every new term in that product.
Thus the same localization and nonnegative left side give

    E int_0^T W_(t,tau)|V_t^j|^q
                    1_(|V_t^j|>=1)1_E(X_t^j)dt
       <=C_(T,f,Gamma)|E|,                           (LHP14)

for each coordinate j. The constant is uniform in tau over a
fixed copy interval; it may depend on the displayed fixed f norms.
It is not asserted uniform in a later long-history limit.

LVM3's positive convolution and observed-copy moment argument then
give the same observation-local q moment and vanishing spatial
output boundary. The copy contribution uses E W=1. Therefore CAP's
genuine signed spatial-current realization and four-face identity
extend to this fixed stable-tail source for EVERY 0<sigma<2.
Remove the spatial output cutoff at each fixed f,L and positive
copy floor before taking any parameter limits. Uniform constants
in LHP12 and in the information faces do not require uniformity
of the auxiliary output-cutoff rate.

## 5. The full-phase source has a finite positive logarithmic cost

Use the additive even Gamma and the joint phase copy. Let p be
the ordinary copied phase population, g=C_Gamma p its copied
source birth population, and rho the CAP copied phase population.
Let their posteriors be b_p,b_g,b_rho, and put

    R_(p,rho)=int p(b_rho-b_p)^2,
    R_(g,rho)=int g(b_rho-b_g)^2,
    r_rho=pi_1-E(rho).

CBA proves Delta_Gamma=E(p)-E(g)>=0 by exact convolution
commutation and the Markov conditional-expectation square.
CAP's full-phase source f(tau)(g-p) therefore contributes

    S_f=f(tau)[-Delta_Gamma
                          +R_(p,rho)-R_(g,rho)]       (LHP15)

to D E(rho). Both refits are retained with their actual measures.
The ordinary floor rho_i>=theta p_i, BEFORE and AFTER copying,
gives the exact inequality

    theta[r(p)+R_(p,rho)]
       =theta E_p[(I-b_rho)^2]
       <=E_rho[(I-b_rho)^2]=r_rho.                  (LHP16)

It follows that the POSITIVE source contribution obeys

    S_f/r_rho <= f(tau)/theta,                      (LHP17)

wherever the nonzero tag masses and positive copy make r_rho>0.
This is a copied relative-population calculation; it does not
substitute physical decoder error for a copied refit.

Let T_rho denote the genuine joint-phase residual current of the
weighted original even rows. The complete phase equation is

    D E(rho)=T_rho+S_f.

Along t=t0-tau, therefore,

    d/dtau log r_rho(t0-tau,tau)
       =T_rho/r_rho+S_f/r_rho.

At two positive copy endpoints this gives the useful lower bound

    int_(tau0)^H T_rho/r_rho d tau
       >=log[r_rho(t0-H,H)/r_rho(t0-tau0,tau0)]
                         -theta^(-1)int_(tau0)^H f(tau)d tau
       >=log[r_coarse/r_fine]-(1-theta)/theta.       (LHP18)

The physical endpoints are their actual different times. Integrating
in t0 retains those two endpoint strips. On a rectangle, the exact
unnormalized equation is instead

    int w T_rho=B_w(E(rho))-int w S_f,

with all FOUR CAP faces. At a late physical block its initial face
is not zero. LHP18 does not discard that face or claim a same-time
comparison.

Thus a divergent coarse-to-fine logarithmic pressure, once its two
actual risk faces are supplied, persists for this aligned cohort:
the entire favorable-direction source allowance is at most the
finite number (1-theta)/theta per diagonal. A source clock merely
bounded in unnormalized variation would not by itself imply LHP17;
the ordinary floor and the commuting Markov birth are both used.

## 6. Scale ledger and the remaining propagation question

Under the kinetic dilation t=L t', v=L^(1/sigma)v',
x=L^(1+1/sigma)x', the long kernel in LHP11 becomes
f'(r)=a_0 phi(r). Its physical source becomes

    kappa'=kappa L,
    Gamma'_L(w')=L^(d/sigma)Gamma(L^(1/sigma)w').     (LHP19)

For a fixed stable-tail source width ell, its new width is
ell'=ell L^(-1/sigma). The CAP current comparison, written in
these rescaled variables with a fixed rectangle weight parameter
a'>0, is

    |W'_(f_L,w)-W'_w|
       <=4a_0||phi||_2/(a' sqrt(kappa L)).           (LHP20)

This follows either directly from CAP with kappa', or by retaining
ALL physical faces with a=a'/L and dividing the physical integrated
current by L. Omitting this current normalization would give the
wrong power of L. The full-phase source clock and LHP18 remain
finite in these rescaled variables.

At literal birth, convolution by Gamma'_L gives the vertical relative
scores of CBR2 at width ell'. The normalized birth curvature bound
therefore has integral at most

    C log(1+H/(ell')^sigma)
       =C log(1+HL/ell^sigma)                         (LHP21)

over a fixed rescaled copy interval. This is an age-ZERO statement.
It follows directly by letting vertical derivatives fall on Gamma
before applying the positive joint copy; a product prior in X and
V is not required for that derivative argument.

The actual CAP population at fine copy contains macroscopic rescaled
physical ages whenever it contains order-one cohort mass at coarse
copy. CAP15 proves this explicitly. LHP9 pays its raw-field action,
and LHP18 pays its positive normalized source contribution, but
neither proves that its positive-age phase posterior retains the
birth scores behind LHP21. The required new estimate is a bound
for the SAME normalized positive-age residual current, or a signed
propagation identity that transfers LHP21 while retaining the true
old-history and terminal faces. That is the precise remaining
mathematical obligation after the long history is paid.

## 7. An explicit compatible L(alpha) and a nontrivial pressure test

For ANY fixed p>0, the choice L=alpha^(-p) is legal. The established
quantities have the simultaneous sizes

    D_alpha(3L)=O_p(alpha log(1/alpha)),
    population/current comparison=O_(Gamma,p)(alpha^(p/2)),
    positive normalized phase-source clock <=(1-theta)/theta,
    normalized birth-curvature integral <=C_0+C_1 p log(1/alpha).
                                                               (LHP22)

The constants C_0,C_1 in the last line retain the FIXED birth
width ell, structural rows and copy amplitude; they do not depend
on p,L or alpha. Constants of the raw budget in LHP9 are likewise
uniform in L. Thus this simultaneous choice does not hide a growing
T constant in the field budget or a factor exp(kappa L) in a count
tilt. CAP uses its compensated linear count variance throughout.

There is also a genuine coarse-to-fine pressure lower bound on a
LATE block; it does not reuse the original anchor-time face. Work
in the rescaled variables on diagonals t'+tau'=t0', t0' in [2,3],
with coarse tau'=1. The actual TSC stable beta-moment estimate,
and its true source conditional version used in LHP13, imply
uniform beta-moment tightness of the two CAP tagged phase laws
at rescaled physical times t' in [0,3]. The initial anchor moments
are scaled down, and the fixed source beta moment is divided by
L^(beta/sigma). A fixed compact K therefore carries at least
one quarter of each balanced tag's mass, uniformly in L and alpha.

At coarse tau'=1, the positive joint copy density has a positive
minimum on K translated into one fixed output ball. Both copied
color densities have the corresponding positive lower bound there.
Consequently

    r_rho'(t0'-1,1)>=c_*>0,       2<=t0'<=3,          (LHP23)

with a structural constant after the fixed moment compact is
chosen. This is copy-created overlap, not actual physical overlap.

For each fixed alpha,L, choose a positive fine tau0' sufficiently
small. The continuous bounded decoder clip U_alpha, the exact
positive-copy approximate identity, and the total-variation
continuity of the CAP deterministic weights in tau imply

    int_2^3 r_rho'(t0'-tau0',tau0')dt0'
       <= C D_alpha(3L),                             (LHP24)

after enlarging the fixed constant. To justify the time shift,
integrate over the shifted physical interval and use LHP10 on
the whole interval; the copy-decoder difference tends to zero
by dominated convergence against the fixed finite-source count.
This is a native-dependent choice of fine copy, not a claimed
polynomial modulus for the posterior. No small-age comparison
is being imposed on tau0'.

Integrate LHP18 in t0' over [2,3], use LHP23, and apply Jensen
to the fine-face logarithm. The exact result is

    int_2^3 int_(tau0')^1
           T_rho'(t0'-tau',tau')/r_rho'(t0'-tau',tau')d tau'dt0'
       >= log(1/D_alpha(3L))-C-(1-theta)/theta.       (LHP25)

Thus L=alpha^(-p) still forces a lower bound
log(1/alpha)-log log(1/alpha)-C_p for this SAME actual weighted
population. The coarse endpoint strip is physical time [1,2]
and the fine strip is [2-tau0',3-tau0']; both have been retained.

The already established positive-current estimate LHP21 is only
for the birth prior. It cannot be substituted into LHP25. A
specific sufficient new propagation estimate would be

    int_2^3 int_(tau0')^1 (T_rho')_+/r_rho'
                              <=C_0+C_1 log L,       (LHP26)

for the ACTUAL aligned population, uniformly in alpha and the
positive fine copy floor, with C_0,C_1 independent of L. If LHP26
were proved, choosing a fixed p<1/(2C_1) in LHP22 would contradict
LHP25. This is a concrete sufficient estimate with a quantified
margin; it is not currently established by the birth estimate.

## 8. Many true events supply coverage, but not LHP26

The source count has deterministic intensity kappa. Its conditional
no-event probability on a deterministic interval of length delta
is exp(-kappa delta); equivalently its count law is the constant-rate
Poisson law. For L>=2 and any fixed M>0 choose

    delta_L=(M+3)kappa^(-1)log L.

Partition [0,3L] into full intervals of that length. A union bound
gives

    P(some full interval has no genuine source)
       <=(3L/delta_L+1)exp(-kappa delta_L)
       <=C_(kappa,M)L^(-M-2).                        (LHP27)

On the complement, every time after the first full interval lies
within 2delta_L of an actual source (with the last incomplete
interval included). These are original physical events and their
actual posthistories. There is no all-block law conditioning or
likelihood factor in LHP27.

After scaling, this coverage age is O(log L/L), tending to zero.
It does NOT imply that the most recent broad receiver retains its
velocity convolution through the intervening actual feedback.
Moreover, the chosen fine copy in LHP24 may be much smaller than
any power of log L/L. Thus RSC's short-age-versus-copy Taylor
condition cannot be inferred from this many-event coverage.

One concrete way to attack LHP26 is to disintegrate by the last
genuine source and prove a SIGNED propagation budget through each
actual source-to-current segment, retaining the no-later-source
flag, the old population, and both last-source boundary terms.
LHP27 pays failure of finite-scale coverage; LHP9 pays raw action
on those histories. The missing estimate is their normalized
posterior-current propagation below the physical segment age.
Neither probability estimate alone prices it.

## Exact source ledger

- AHB, `../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
- TSC, `../../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
  `1e1aabb824239c92006303a1ae982093520012d7`.
- CAP, `copy_aligned_positive_age_kernel_clock_and_transfer.md`,
  `8d7628339d889c1fb8b759d78be4474338b9de7e`.
- CBA, `commuting_velocity_source_copy_debit_and_log_age_balance.md`,
  `433611e7f5e6f5e249fb05c0f00d851a6d5d6f1a`.
- LVM, `../../2026-11-02-evening/trace_actual_local_velocity_moments.md`,
  `40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878` (complete version
  including its LVM6 and provenance reconciliation).
- CBR, `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.

Only the inherited AHB law has the field budget used in Sections 1--3.
The source current algebra in Section 5 applies more generally, but
does not move that field budget onto an original-row ballistic fan.
