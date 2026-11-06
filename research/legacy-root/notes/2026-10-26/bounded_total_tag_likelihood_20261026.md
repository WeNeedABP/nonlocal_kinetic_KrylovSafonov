# Bounded total tag count: overlapping reset streams retain sharp moments

Date: 2026-10-26. Author: /root/independent_route, from a supermartingale
calculation communicated by /root and independently checked here.
Status: complete auxiliary candidate, author checked; separate audit requested.
This addendum leaves the frozen sequential proof RLM unchanged.

## RTC1. Actual marked construction

Use the original marked law P, bounded horizon T, common stop tau, and
likelihood convention of RLM1 in sharp_single_reset_likelihood_20261026.md.
There may now be several predictable nonnegative added densities
j_1,...,j_m active at the same time. Let

    j=sum_a j_a,  J=int j dw<=J0<infinity,  r=j/K<=M.    (RTC1.1)

A jump is tagged with the same compatible criterion theta<=r/(1+r).
Given that tag, a second auxiliary mark can assign its type with
probabilities j_a/j. Under Q the untagged original intensity is K;
the type-a tagged intensity is j_a. Under P a tag remains an auxiliary
label of an original physical jump.

Let N_t be the TOTAL number of tags of all types by time t wedge tau.
Assume

    N_t<=N                                                     (RTC1.2)

pathwise, enforced by setting all added densities to zero once N tags
have occurred. N is a deterministic integer for the comparison being
considered. Neither an expected-count bound alone nor a bound on the
number of streams replaces (RTC1.2).

There is no nonoverlap or sequential-activation assumption. Bounds on
the rates and ratios are for the **aggregate** j. If the original law
has several independent physical coordinates, take their jump spaces
as a disjoint union; the ratio bound is taken on that union.

The full stopped likelihood is still

    R_t=exp{int log(1+r) dN_original_marked-int J ds}.

The bounded-rate, bounded-ratio localization in RLM1 constructs Q and
proves the preliminary crude moments. All original residual jumps
remain active. Stopping retains the stopping jump and any tag at it.

## RTC2. Total-count moment theorem

For every 1<q<=2,

    E_P R_T^q<= (1+M)^[(q-1)N].                         (RTC2.1)

In particular,

    E_P R_T^2=E_Q R_T<=(1+M)^N=:A.                      (RTC2.2)

Proof. Put beta=q-1 in (0,1], c=1+M, and define

    F_t=R_t^beta c^[beta(N-N_t)].

Before the common stop, an untagged jump multiplies F by (1+r)^beta;
a tagged jump multiplies it by [(1+r)/c]^beta.
The continuous likelihood factor gives drift -beta J F.
Consequently its Q-drift divided by F_- is exactly

    int K[(1+r)^beta-1]dw-beta J
      +int j{[(1+r)/c]^beta-1}dw.                       (RTC2.3)

The first line is nonpositive by concavity,
(1+r)^beta-1<=beta r and int Kr=J.
The second is nonpositive because 1+r<=c.
Thus F is a nonnegative local Q-supermartingale, hence a
supermartingale after localization and Fatou. Since N_T<=N,

    R_T^beta<=F_T,   E_QF_T<=F_0=c^(beta N).

The identity E_P R_T^(1+beta)=E_Q R_T^beta proves (RTC2.1).
If a tag occurs at stopping, both its likelihood factor and the
decrement of N-N_t occur in this same jump calculation. No tag is lost.

## RTC3. Deterministic caps depending on the current count

A useful sharper variant assumes that whenever exactly k-1 tags have
occurred, the current aggregate ratio obeys r<=M_k, for k=1,...,N.
Set

    A=product_(k=1)^N (1+M_k),
    F_t=R_t^beta product_(k=N_t+1)^N (1+M_k)^beta.

At a tag, the current factor 1+M_(N_(t-)+1) is removed.
The same calculation therefore gives

    E_P R_T^q<=A^(q-1),       1<q<=2.                   (RTC3.1)

This allows overlapping named streams. Only the deterministic
aggregate ratio bound at each total-count level matters.
The sequential RLM4 theorem is consequently one way, but not the
only way, to obtain a product estimate.

## RTC4. Bounded gaps, original energy, and retained records

Every consequence of RLM4--RLM7 depending only on the likelihood
moment and the maximal number of tags remains valid with A from
RTC2 or RTC3. In particular, for 0<=G<=1 and E_PG<=delta,

    E_QG<=min(1,sqrt(A delta)).                         (RTC4.1)

For a normalized PDE gap with original drift bounded by eta, initial
gap at most epsilon, and delta=epsilon+eta T,

    E_Q int Gamma_(K+j)(f)
      <=(1+2N) min(1,sqrt(4A delta/3))+2eta T.           (RTC4.2)

Here N can be replaced in the square-identity counting step by the
maximum number of tags affecting that physical coordinate.
The fourth-moment maximal-gap estimate and actual square identity
are exactly RLM5; no disjointness of active streams enters them.

The actual likelihood subrecord cap also holds:

    Q(sup_t R_t>A/epsilon_cap)<=epsilon_cap,

and, on B={sup_t R_t<=A/epsilon_cap},

    E_Q[1_B H]<=(A/epsilon_cap)E_PH                    (RTC4.3)

for every nonnegative path quantity H. The true Q-submartingale
property of R follows directly from the conditional expectation
identity given in the repaired RLM6.

These statements do not automatically provide a simple incoming law
at an arbitrarily selected tag. For a specified observation type,
use its actual density j_observation in the compensator. Under P
its tag intensity is K j_observation/(K+j)<=j_observation.
This domination suffices for the upper receiving-energy comparison;
the unconditioned Q intensity of that type is exactly j_observation.

## RTC5. A fixed-window logarithmic-scale consequence

Suppose a separately constructed controlled comparison has deterministic

    N_l<=C_N/l,      M_l<=C_M l^(-p),       0<l<l0,     (RTC5.1)

including every maintenance and observation tag. Then

    log A_l<=N_l log(1+M_l)
                 <=C l^(-1)(1+log(1/l)).              (RTC5.2)

Let delta tend to zero, write L=log(1/delta), and choose

    l=L^(-a),       0<a<1.

Then log A_l=O(L^a log L)=o(L), and

    sqrt(A_l delta)=exp[-L/2+o(L)].

Multiplication by any fixed power of 1/l or by N_l still tends to zero.
Thus the endpoint and actual-energy errors in RTC4 vanish even for
overlapping maintenance/observation streams, provided their aggregate
bounds and deterministic total count obey (RTC5.1).

This is a conditional quantitative corollary. It supplies neither the
construction nor the positive success probability nor the same-record
spatial comparison. Those inputs must be proved for the controlled
law being used, with its actual exits and full residual noise.

