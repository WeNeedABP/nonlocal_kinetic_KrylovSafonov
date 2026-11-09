# Actual birth information loss without observing the source clock

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`; reconstructed
concurrently by `/root` before freezing.
Abbreviation: UBG.
Status: **proved auxiliary physical-source dissipation theorem;
independent audit requested.** The receiving posterior is the genuine
NEW birth posterior, never an unchosen receiving value of the old one.

Inputs: HPI `4b634b0f797637932076ec6346b7230dd28641f6`; USC
`b8de7278c1b68c9e941566a057b08c3393d7d9bd`; FPR
`7c1ff7b4ed5a69584c75f81e158f04698308def3`. The exact interlacing
representation, rather than uniqueness of a martingale problem,
is essential.

## 1. Statement for the ordinary physical incoming law

Use USC's UNCHANGED common physical family Q with deterministic
genuine source h(t,w)=f(t)g_t(w), and its specifically constructed
residual common family R. The source kernel G_t is velocity
convolution by g_t and retains x. On strict prefixes int f is finite;
the terminal clock may be infinite. Let

    mu_t^i(A)=P_Q(I=i,Z_t in A),    mu_t=mu_t^0+mu_t^1,
    b_t=dmu_t^1/dmu_t,
    r(mu_t)=int b_t(1-b_t)dmu_t.                       (UBG1)

This is the ordinary physical law, with NO source clock or source
bin observed. For a common probability kernel G define

    D_G(mu)=r(mu G)-r(mu)>=0,
    beta_(mu G)=d(mu^1 G)/d(mu G).                     (UBG2)

Then for every strict prefix [0,T], and also at the actual terminal
L by nonnegative limits,

    int_0^T f(t) D_(G_t)(mu_t)dt
            <=r(mu_T)-r(mu_0),                        (UBG3)

    int_0^L f(t) int mu_t(dz)G_t(z,dz')
                      [b_t(z)-beta_(mu_t G_t)(z')]^2 dt
            <=r(mu_L)-r(mu_0)
            <=C[D_alpha(T_*)+e(T_*)].                 (UBG4)

HPI12 identifies UBG3 and UBG4. No physical phase density is used.
This pays the actual common-source BIRTH Bayes gap under the same
ordinary prior, without any source-clock observation and without
an error proportional to the full source clock.

The same statement applies to FSA's added-source physical law with
its old common family as residual, because HPI has identified its
specific interlacing representation. No negative perturbation is
then needed.

## 2. Two elementary common-measure estimates

For a finite tagged measure pair xi=(xi^0,xi^1), its risk has the
variational expression

    r(xi)=inf_(0<=a<=1) sum_(i=0,1) int (i-a(z))^2 xi^i(dz).
                                                               (UBG5)

Consequently r is concave in the pair. With ||.||_var denoting total
variation NORM (so the distance between two probabilities is at
most 2), set ||xi-zeta||_var=sum_i||xi^i-zeta^i||_var. Since all
candidate losses in UBG5 lie in [0,1],

    |r(xi)-r(zeta)|<=||xi-zeta||_var,
    |D_G(xi)-D_G(zeta)|<=2||xi-zeta||_var.              (UBG6)

The second estimate uses contraction of total variation under G.
For a probability tagged pair, 0<=D_G<=1/4.

For s<u, put F_(s,u)=int_s^u f. Exact interlacing gives a common
kernel decomposition

    Q_(s,u)=exp(-F_(s,u)) R_(s,u)
                      +(1-exp(-F_(s,u))) K_(s,u),      (UBG7)

where K is the conditional kernel given at least one added-source
event. At F=0 the second term is absent. Thus for ANY tagged initial
pair xi of total mass one,

    ||xi R_(s,u)-xi Q_(s,u)||_var
                   <=2(1-exp(-F_(s,u)))<=2F_(s,u).     (UBG8)

This is a comparison of full actual channels on a finite interval,
not a smoothness estimate for a spatial decoder.

## 3. The one-source lower bound and the vanishing partition error

Fix s<t and start from the ORDINARY incoming pair mu_s. Condition
the interlacing clock only on [s,t]. Every resulting sequence of
residual R kernels and source G kernels is common to both tags;
its risk at t is therefore at least r(mu_s). Concavity in UBG5
says that hiding this clock can only increase that risk.

Retain the extra nonnegative loss only on paths with exactly ONE
source event, at u. Their ordered-time density is exp(-F_(s,t))f(u)du.
The incoming source law on that event is mu_s R_(s,u). The R segment
before the event has not decreased risk, the source gains exactly
D_(G_u)(mu_s R_(s,u)), and the following R segment also cannot
decrease risk. Hence

    r(mu_t)-r(mu_s)
      >=exp(-F_(s,t)) int_s^t f(u)
                          D_(G_u)(mu_s R_(s,u))du.     (UBG9)

All other source histories retain their baseline r(mu_s); they
have not been discarded as signed errors. Here mu_t=mu_s Q_(s,t)
uses the common physical Markov family.

Also mu_u=mu_s Q_(s,u). Equations UBG6 and UBG8 give

    |D_(G_u)(mu_s R_(s,u))-D_(G_u)(mu_u)|
                                                <=4F_(s,u).      (UBG10)

Since int_s^t f(u)F_(s,u)du=F_(s,t)^2/2, and D_G<=1/4,
removing the factor exp(-F_(s,t)) in UBG9 costs at most another
F_(s,t)^2/4. Therefore the convenient uniform bound is

    int_s^t f(u)D_(G_u)(mu_u)du
          <=r(mu_t)-r(mu_s)+3F_(s,t)^2.                (UBG11)

No continuity of t -> mu_t in total variation or of t -> D_G is
assumed. All estimates use the exact finite-interval channels.

Partition [0,T] deterministically so that the largest integrated
source clock F_j on an interval tends to zero. Such partitions
exist because f is integrable on this strict prefix. Sum UBG11:

    int_0^T f(u)D_(G_u)(mu_u)du
       <=r(mu_T)-r(mu_0)+3sum_j F_j^2,
    sum_j F_j^2<=(max_j F_j)int_0^T f ->0.             (UBG12)

This proves UBG3. As T increases to L, the left side is nonnegative
and increasing. The common phase family gives r(mu_T)<=r(mu_L)
by HPI3, while the terminal native predictor pays r(mu_L). This
proves UBG4 even when the number of genuine source events is
infinite. No terminal likelihood estimate is involved.

## 4. What is now paid when the clock is hidden

The proof did not assume independence of I and C after conditioning
on a phase. That would be false in general. To state the exact gain,
let mu_t^C be HPI's conditional pair given the PAST source clock;
its expectation is mu_t. Define the nonnegative hiding deficits

    H_in(t)=r(mu_t)-E r(mu_t^C),
    H_birth(t)=r(mu_t G_t)-E r(mu_t^C G_t).             (UBG13)

Concavity ensures their signs, and elementary subtraction gives

    H_birth(t)-H_in(t)
         =D_(G_t)(mu_t)-E D_(G_t)(mu_t^C).             (UBG14)

Both terms on the right are nonnegative before subtraction. UBG3
pays the first. HPI's conditional-clock telescope pays the second
by at most r(mu_T)-r(mu_0), since E r_C(T)<=r(mu_T). Consequently

    int_0^T f(t)|H_birth(t)-H_in(t)|dt
                  <=2[r(mu_T)-r(mu_0)]<=C D_tilde.     (UBG15)

The terminal version again follows by nonnegative limits. Thus the
source-induced CHANGE in the clock-hiding deficit is paid in absolute
integral, as well as the ordinary true birth gap. This is stronger
than merely observing that H_in(t)<=r(mu_t) is small at each time.
Neither int f H_in nor int f H_birth individually is asserted finite;
their common small baseline may still meet an infinite source clock.

## 5. Receiving scope and multiple deterministic channels

The receiving score in UBG4 is beta_(mu_t G_t), the posterior of
the genuine birth measure. It is NOT b_t(z') on that measure.
Therefore UBG does not supply the additional receiving refit
int mu_t G_t (beta_(mu_t G_t)-b_t)^2, nor does it select b_t on a
mu_t-null receiving set. The ordinary same-posterior jump Dirichlet
formula left open in HPI18 remains separate.

If the source is a finite or countable collection of deterministic
channels f_j(t)G_(j,t) with total rate f=sum_j f_j finite on each
strict prefix, the same proof conditions on the event's channel
type as well. On exactly-one-event paths replace the right side
of UBG9 by sum_j f_j D_(G_j). The TV comparison still uses the TOTAL
clock F, so the same partition error gives

    int_0^T sum_j f_j(t)D_(G_(j,t))(mu_t)dt
                         <=r(mu_T)-r(mu_0).           (UBG16)

The type is hidden in the final ordinary law. Countable sums pass
by nonnegativity, or by the ordinary marked Poisson construction
with finite total prefix rate. Every channel must be a common
probability kernel with deterministic rate and the stated exact
interlacing representation. State-dependent clocks or hidden-history
marks are not covered by this assertion merely because their total
compensator happens to be bounded.

UBG is a genuine source information payment on the original common
physical law. Same-time spatial communication and the copied-row
covariance/ordinary receiving trace still require additional work.
