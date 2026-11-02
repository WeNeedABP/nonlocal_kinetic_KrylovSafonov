# A commuting observation can create binary-information heat loss

Date: 2026-11-02. Author: /root/signed_current.
Status: exact channel counterexample. It blocks a proposed payment,
not the target theorem or a source-sensitive actual-law estimate.

## OBL1. The proposed implication is false

Let C(n,b) be the finite binary information in RHM5. For a common
translation observation Q and a common vertical heat channel T, it is
NOT generally true that

    C(Qn,Qb)-C(QTn,QTb)<=C(n,b)-C(Tn,Tb),           (OBL1)

even if Q and T commute. Data processing contracts each entropy value,
not the difference of two such values. The same warning applies to
the infinitesimal mixing Fisher K(n,b).

## OBL2. An explicit example with bounded positive cohort ratio

Work in one position and one velocity dimension. Fix distinct positive
numbers c1,c2. On the two-point graph v=x, put

    n=delta_(-1,-1)+delta_(1,1),
    b=c1 delta_(-1,-1)+c2 delta_(1,1).

Thus min(c1,c2)n<=b<=max(c1,c2)n; neither cohort introduces a new
support point. First apply the SAME fixed rational velocity
observation p_R to both measures. Denote the resulting pair n_R,b_R.
At each of the two spatial atoms the pair has the constant ratio c_i.
Consequently every subsequent common vertical heat operation preserves
its binary information exactly:

    C(n_R,b_R)-C(T n_R,T b_R)=0.                    (OBL2)

This statement is about finite positive measures and uses only their
Radon--Nikodym derivatives with respect to their sum; no spatial
density or separate infinite entropy is involved.

Now apply a spatial Gaussian Q of ANY positive variance. Write

    a(x)=gamma_S(x+1),       c(x)=gamma_S(x-1),
    p_-(v)=p_R(v+1),         p_+(v)=p_R(v-1).

The observed pair consists of smooth positive densities

    N=a p_-+c p_+,
    B=c1 a p_-+c2 c p_+.

Its ratio has derivative

 partial_v(B/N)
   =a c(c1-c2)(p_-' p_+-p_- p_+')/N^2.             (OBL3)

The two rational translates have different logarithmic derivatives
on a set of positive measure. Since a,c are everywhere positive and
c1!=c2, OBL3 does not vanish almost everywhere. Therefore

    K_v(N,B)=integral NB/(N+B)
                    |partial_v log N-partial_v log B|^2>0.     (OBL4)

It is finite by the rational score bound in RHM9. The exact heat
derivative of C now gives, for every sufficiently small positive
vertical heat time t,

    C(N,B)-C(G_t^v N,G_t^v B)>0.                    (OBL5)

One can also obtain strictness for every t>0 from the strict Jensen
criterion for the positive heat kernel. Equations OBL2 and OBL5
contradict OBL1. All the spatial and velocity convolution operators
commute in this example. Taking c1=epsilon and c2=2epsilon makes
the added cohort arbitrarily small while retaining the example.

## OBL3. Consequence for the actual current route

The same mechanism is visible for any whole ordinary graph: before
spatial observation, two graph-supported cohorts have fixed velocity
conditionals at each position, so native vertical heat loses no binary
label information. A spatial observation hides position; velocity can
then carry some of that hidden label information, and subsequent
vertical heat can lose it.

For a common original deterministic phase row, splitting off a
constant stable channel is legitimate in an UNSMOOTHED binary entropy
balance. Convexity also bounds that channel's integrated Gaussian
heat loss by its native entropy dissipation. What fails is the next
proposed step: this unsmoothed dissipation or heat loss need not bound
the one AFTER a commuting spatial or future Gram observation.

The bounded-current-velocity-clock estimate RHM11 remains valid. It
uses a direct score estimate at the observed pair and does not use
the false contraction OBL1. An actual source-conditioned comparison
could still be stronger, but it needs an argument beyond common-row
Markov contraction and commutation of the observation channels.

This static graph pair is not a lower-active kinetic counterexample,
and it is not asserted to realize the complete logarithmic source
chronology. Its role is to disprove the algebraic channel implication
that the proposed native-dissipation payment would require.
