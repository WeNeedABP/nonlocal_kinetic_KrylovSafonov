# Fast genuine Gaussian resets: actual random-flight comparison at shrinking observation scales

Date: 2026-10-27. Author: `/root/final_actual_law`.
Status: complete auxiliary candidate; independent reconstruction requested.
The original jump component is kept in the actual law. Its removal occurs
only in a reference random flight coupled to the same reset events.

The high-rate/covariance-q reset experiment and corrected position were
suggested by `/root`; this note supplies a quantitative actual/free coupling.
It strengthens a merely weak Gaussian limit, but does not transfer an exact
measurable spatial label through the changing laws. That remaining issue is
stated in FRF7.

## FRF1. Precise actual-law theorem

Fix 0<sigma<2, d>=1, Lambda<infinity and T>0. For every q>=1 let an actual
conservative law Q_q have X'=V, an original predictable even jump density

    0<=K_t(w)<=Lambda |w|^(-d-sigma),

with zero symmetric-truncation drift and no continuous velocity martingale,
and genuine resets with deterministic receiving compensator

    q gamma_q(u)du dt,   gamma_q=N(0,q Id).

The original control can depend on the entire history and on an initial
binary tag I. The resets form a marked Poisson process relative to that
filtration. FGR supplies such laws from the LSP law for each fixed finite q;
equivalently the deterministic compensator and the exponential counting
martingales establish the stated Poisson property directly. In particular
future reset marks/clocks have their usual joint law independently of the
initial tagged variables. No independence between future original motion
and the future reset clock is assumed.

On the SAME space define the free random flight (Xbar,Vbar): it has the same
initial (X_0,V_0), the same reset times and Gaussian receiving velocities,
and no original K-motion between resets. Choose

    sigma/(1+sigma)<beta<min(1,sigma),
    a=beta(1+1/sigma)-1>0.

Then

    E_Qq sup_(0<=t<=T)|X_t-Xbar_t|^beta
                      <=C(1+qT)q^(-beta(1+1/sigma))
                      <=C_T q^(-a).                         (FRF1.1)

Constants depend only on the displayed structural parameters and beta.
No initial velocity moment is needed for this difference estimate, since
the initial velocities of the two laws agree exactly.

If desired choose beta in the smaller nonempty interval

    2sigma/(sigma+2)<beta<min(1,sigma).

Then a/beta>1/2. Thus every fixed 0<kappa<1/2 is available in the shrinking
Gaussian observation comparison below, for every order0<sigma<2.

## FRF2. Original increments on a deterministic interval

Let M denote the original velocity component: subtract from V-V_0 every
finite reset jump. This is a well-defined cadlag semimartingale on every
finite horizon. Its jump characteristics are exactly the original K,
with zero symmetric drift; no global first moment is asserted when
sigma<=1.

For any bounded stopping time S, any h>0 within the available horizon,
and r>0, the usual split at r/4 gives conditionally

    Q_q(sup_(0<=u<=h)|M_(S+u)-M_S|>r | F_S)
                                      <=min(1,C Lambda h r^(-sigma)).
                                                               (FRF2.1)

The larger original jumps have rate at most C Lambda r^(-sigma); the
smaller compensated original jumps have second-moment rate at most
C Lambda r^(2-sigma). Evenness cancels the finite-annular drift. Doob's
inequality and a union bound prove (FRF2.1). The proof remains valid while
resets occur, since they do not jump M and do not change its upper
characteristic bound.

Consequently, for every 0<beta'<sigma,

    E_Qq[sup_(0<=u<=h)|M_(S+u)-M_S|^(beta') | F_S]
                                          <=C h^(beta'/sigma). (FRF2.2)

This follows by integrating the minimum in (FRF2.1). If S+h>T, stop M
at T; the same upper bound remains true. All conditioning includes the
initial tag and the full actual control history.

## FRF3. Pay a random flight without a false independence assumption

Let S be time0 or a reset time, and let

    L=(next reset time wedge T)-S.

On this flight the velocities agree at S, so their difference is
M_(S+u)-M_S. Define its maximal area error

    A_S=sup_(0<=r<=L)|integral_0^r(M_(S+u)-M_S)du|.

For a realized length L, A_S<=L sup_(u<=L)|M_(S+u)-M_S|.
It is NOT legitimate to condition on L and then apply (FRF2.2) as if
the original future were independent of that length. Instead choose
beta<beta'<min(1,sigma) and put eta=1-beta/beta'>0.

For integers k let l_k=2^k/q. On l_k<L<=2l_k,

    A_S^beta <=(2l_k)^beta
                          sup_(u<=2l_k)|M_(S+u)-M_S|^beta.

The conditional probability of L>l_k is at most exp(-q l_k). Conditional
Holder's inequality and (FRF2.2) therefore give

    E[1_(l_k<L<=2l_k)A_S^beta | F_S]
       <=C l_k^(beta(1+1/sigma)) exp(-eta q l_k).        (FRF3.1)

This estimate uses no independence between the two factors. Summing all
integer k yields

    E[A_S^beta | F_S] <=C q^(-beta(1+1/sigma)).          (FRF3.2)

Indeed the negative-k tail is a geometric series with positive exponent,
while the positive-k tail has the factor exp(-eta 2^k). A terminal capped
flight has the same survival upper bound, so its possible horizon atom
does not change the calculation.

## FRF4. Sum the actual chronological flights

Let 0=S_0<S_1<... be the resets before T. Pathwise,

    sup_(t<=T)|X_t-Xbar_t| <= sum_(S_j<T) A_(S_j).

Since beta<1, taking the beta power costs no factor proportional to the
number of terms. Apply (FRF3.2) at each stopping time and use
E[number of starts before T]=1+qT. This proves (FRF1.1).

For formality, first sum only the first N reset starts, apply the tower
property with the event S_j<T measurable at that stopping time, and then
let N increase by monotone convergence. Nonexplosion of the reset process
and conservativity of the actual path justify the pathwise sum. No
unrecorded small jump or terminal overshoot has been discarded.

The same Gaussian-density translation argument as ZNB5 now implies that,
for independent observation time U uniform on any [t_0,T], t_0<T, and
independent standard G,

    |E Var(I | U,X_U+rG)-E Var(I | U,Xbar_U+rG)|
                                            <=C r^(-beta) q^(-a).
                                                               (FRF4.1)

This follows from the L1 distance between the two tagged Gaussian-smoothed
laws under their actual coupling and the Lipschitz function ab/(a+b).
It keeps physical time and both tags. In particular the difference tends
to zero for r_q=q^(-kappa) whenever 0<kappa<a/beta.

## FRF5. The free reference has a quantitative Gaussian law at positive times

Assume additionally E|V_0|^beta<=M_0. Conditional on the reset clock and
initial variables, write the successive flight lengths on [0,t] as
ell_0,ell_1,...,ell_(N_t), where ell_0=min(S_1,t). Then

    Xbar_t=X_0+V_0 ell_0+sum_(j=1)^(N_t) G_j ell_j,
    G_j iid N(0,q Id).                                    (FRF5.1)

Its conditional Gaussian covariance is Q_t Id, where

    Q_t=q sum_(j=1)^(N_t) ell_j^2.

The no-reset branch has covariance0 and probability exp(-qt); it is
retained in the estimates below. Let A_s be the age since the last reset,
counting time0 as an initial flight start. The exact identity

    q sum_(j=0)^(N_t) ell_j^2=2q integral_0^t A_s ds       (FRF5.2)

includes the initial flight. For u>=s, the memoryless Poisson law gives

    Cov(A_s,A_u)=exp(-q(u-s)) Var(A_s),
    E A_s=(1-exp(-qs))/q,   E A_s^2<=2/q^2.

To check the covariance identity, condition on the clock through s:
the no-future-reset branch contributes exp(-q(u-s)) A_s, while all
remaining terms in E[A_u | clock through s] are deterministic. Therefore

    E|Q_t-2t|^2 <=C(t/q+q^(-2)),    0<=t<=T.             (FRF5.3)

The mean error of (FRF5.2) is at most2/q and its variance at most16t/q.
Removing the initial term q ell_0^2 adds an L2 error at most sqrt(24)/q,
since ell_0 is bounded by an exponential random variable of rate q.
These observations prove (FRF5.3), including the zero-reset event.

Fix t_0>0. On |Q_t-2t|<=t_0, Gaussian L1 distance is Lipschitz in its
scalar covariance, with a constant depending on d,t_0,T. On the complement
use the trivial distance2 and (FRF5.3). The initial shift V_0 ell_0 costs
at most C E min(1,|V_0|ell_0/sqrt(t_0))<=C M_0 q^(-beta), using independence
of the clock from the initial tagged variables. It follows that, uniformly
for t_0<=t<=T, the TAGGED law of (I,Xbar_t) is within L1 distance

    C_(d,t_0,T)(q^(-1/2)+M_0 q^(-beta))                  (FRF5.4)

of the tagged law obtained by adding an independent N(0,2t Id) to X_0.
The comparison refers to densities plus any singular no-reset mass,
equivalently twice total variation of finite tagged measures. It remains
valid after any further independent Gaussian observation, since convolution
contracts this distance. No q-dependent small observation scale enters
the right side of (FRF5.4).

## FRF6. Positive overlap after a shrinking spatial observation

Suppose both initial tag masses are at least p_*>0 and |X_0|<=B almost
surely. For t in [t_0,T] and 0<r<=1, the two unnormalized tagged densities
of X_0+N(0,(2t+r^2)Id) have a fixed positive lower bound on the unit ball.
This follows by bounding all Gaussian centers by B and their variances
between2t_0 and2T+1, then multiplying by the tag mass. Consequently their
binary Bayes risk, and hence the common mass of their tagged measures,
are bounded below by one c_*=c(d,t_0,T,B,p_*)>0.

Combine this fact with (FRF4.1)--(FRF5.4). For every 0<kappa<a/beta,

    E_Qq Var(I | U,X_U+q^(-kappa)G)
       >=c_* -C[q^(-a+kappa beta)+q^(-1/2)+M_0q^(-beta)]. (FRF6.1)

In particular the actual tagged occupations have a uniformly positive
common part AFTER spatial Gaussian convolution at r_q=q^(-kappa), for
all sufficiently large q. The clock U is still observed exactly. With
beta>2sigma/(sigma+2), every fixed kappa<1/2 is allowed. The same conclusion
for Z=X+V/q follows from ZNB5 with its paid actual beta moment.

The theorem uses only the original stable UPPER bound and evenness plus
the actual fresh resets. It allows the original coefficient to read the
tag through its past. The lower bound is not being inferred from an
unproved Markov uniqueness or a density bound for the unsmoothed actual
position law.

## FRF7. The remaining target obligation is still a measurable-label trace

Each fixed-q FGR law preserves LSP's exact relation I=chi(t,X_t), with
the SAME Borel chi. Thus its zero-noise Bayes risk is zero. Formula
(FRF6.1) shows that, if such a law exists, its tag must become invisible
already under a vanishing but mesoscopic spatial perturbation q^(-kappa).
This is consistent with weakly close laws carrying increasingly fine
measurable label codes. It is not a contradiction by itself.

The specific additional estimate which would now contradict (FRF6.1) is

    E_Qq Var(I | U,X_U+q^(-kappa)G) ->0

for one kappa<1/2, uniformly across these changing reset laws. LSP supplies
a zero-noise trace for the original fixed law, not this uniform transfer.
FLO shows why equivalence separately at every q, a fixed partition, and
weak convergence do not justify that step. Reset likelihood bounds are
not uniform as q grows.

Therefore this note pays the actual/free flight and smoothed-mixing side
of the proposed high-reset strategy. It leaves the uniform fixed-partition
information trace as its precise unresolved side. It does not establish
unsmoothed same-clock overlap, projected occupation uniform integrability,
or the unrestricted Holder target.
