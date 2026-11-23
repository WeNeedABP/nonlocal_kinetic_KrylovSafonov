# Two separated atoms suppress the covariance clock; rare packets do not

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **TAS37**.
Status: proved covariance-risk estimate and an auxiliary prior obstruction;
independent audit requested. The obstruction is not an actual native-law
counterexample, and the two-atom estimate is not a general current bound.

## 1. Exact observer and the question being tested

Use the full fixed-intensity, own-time-capped RTO35 observer,
`b892602da21bb595d11a16dc13a3cc885e57455c`, with the scalar covariance
geometry of GSC37, `ce1767a307c609feac6bdcec4697eb7304b337fa`, and
CFC35, `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`. The exact entire-tail
scaling is written in SSM37,
`d2dddc5e529af0267f4aaac800c416ae138533e2`, with independent audit
`f9227de59664ad8371db6fdfc7e765b7766e9244`.

At current age h=T-t the physical velocity precision is

    L_t^T Gamma_t^(-1)L_t=kappa_t^2 I_d,
    kappa_t=h^(-1/sigma)sqrt(g), beta_s=sigma/2.           (T1)

The normalized positive random scalar g has a fixed law independent
of h. CFC gives every fixed positive and negative moment of g. No
uncapped observer or deterministic replacement covariance is used.

For a prior and a scalar field xi in [0,1], let J_Gamma be the
Gaussian quadratic Bayes risk

    J_Gamma=int p(y) Var(xi|y,Gamma)dy,
    p=K_Gamma*mu.

The relative inverse-age coefficient in the elementary Gaussian risk
bound is proportional to

    E[g^beta_s J_Gamma]/E[J_Gamma].                      (T2)

This note proves that T2 tends to zero for a specific fixed separated
two-atom prior, and proves that small risk, global color balance and
compact phase support alone do not imply such a conclusion.

## 2. Exact two-atom Gaussian risk

Put equal prior mass on two phases with the SAME current position
and velocity separation Delta v!=0. Give them field values 0 and 1.
In free coordinates their displacement is L_t Delta v. Gaussian
whitening reduces the sufficient statistic to a one-dimensional
normal experiment whose squared separation is

    s=|Delta v|^2 kappa_t^2=rho^2 g,
    rho=|Delta v| h^(-1/sigma).

The directions orthogonal to the whitened separation have identical
normal distributions under both labels and integrate out. Writing
Z for a standard one-dimensional normal variable, direct calculation
with means plus/minus sqrt(s)/2 gives

    J_Gamma=phi(s),
    phi(s)=(1/4)exp(-s/8) E[sech(sqrt(s) Z/2)].          (T3)

In particular phi(0)=1/4. For constants c,C>0 independent of s,

    c exp(-s/8)/(1+sqrt(s))
       <=phi(s)<=C exp(-s/8)/(1+sqrt(s)).                (T4)

For sqrt(s)<=1 this follows from continuity and positivity. For larger
sqrt(s), restrict the Gaussian integral to |Z|<=1/sqrt(s) for the
lower bound; for the upper bound substitute u=sqrt(s)Z/2 and use
the integrability of sech(u). Also
`0<=1/4-phi(s)<=C min(s,1)`, by `1-exp(-s/8)<=s/8` and
`1-sech(x)<=C x^2`.

## 3. A quantitative small-g event for the CAPPED observer

Choose two disjoint normalized-time intervals strictly inside (0,1),
separated by a fixed positive distance. On both intervals retain a
fixed variance-mark band [b_*,2b_*], where b_*>0 is smaller than every
own-time cap on those intervals. The two retained counts are
independent Poisson variables with fixed positive means.

If each count is at least n, the normalized phase covariance obeys

    Sigma>=c n I_(2d), hence g<=C/n.                    (T5)

Indeed, each retained mark contributes at least b_* times the rank-d
quadratic form |v-u x|^2. For any u in the first interval and u' in
the second, the sum |v-u x|^2+|v-u' x|^2 bounds
c(|x|^2+|v|^2) below uniformly. Pairing n marks from the two bands
proves T5; every omitted mark is positive semidefinite and remains
in the actual covariance.

For a Poisson variable of fixed mean lambda>0,
`P(N>=n)>=exp(-lambda)lambda^n/n!`. Thus T5 proves, for small delta,

    P(g<=delta)>=exp[-C delta^(-1)log(C/delta)].          (T6)

The constants depend on the fixed cap, intensity and dimensions.
In particular ess inf g=0. This estimate does not remove any
physical or observer receiving mark; it uses a positive-probability
retained event inside the full observer.

## 4. Vanishing relative clock for the separated two-atom prior

Let D_rho=E phi(rho^2 g)>0. Splitting the numerator of T2 at g=delta
gives

    E[g^beta_s phi(rho^2 g)]
      <=delta^beta_s D_rho
                      +(1/4)exp(-rho^2 delta/8) E g^beta_s. (T7)

The event g<=delta/4, T4 and T6 give

    D_rho>= c (1+rho sqrt(delta))^(-1)
       exp[-rho^2 delta/32-C delta^(-1)log(C/delta)].     (T8)

For large rho choose
`delta=M sqrt(log rho)/rho`, with a sufficiently large fixed M.
The negative difference of the rho^2 delta exponents in T7--T8
then dominates the Poisson cost in T8. The second term in T7,
divided by D_rho, is at most a polynomial in rho times
exp(-c rho sqrt(log rho)). Therefore

    E[g^beta_s J_Gamma]/E[J_Gamma]
       <=C [sqrt(log rho)/rho]^beta_s, rho>=rho_0.        (T9)

All constants are structural for this fixed observer. The coefficient
tends to zero as h decreases for the fixed velocity separation.
For this prior it improves the inverse-age factor to an integrable
quantity of order at most
`h^(-1/2)(1+|log h|)^(sigma/4)` up to fixed separation constants.

This last statement concerns the covariance-weighted risk at each
age. It is not a derivative inequality for an actual two-atom kinetic
process. Such a process would immediately cease to be a two-atom law
under the stipulated elliptic jumps. Nor does T9 automatically extend
to time-dependent phase pairs on a kinetic cancellation ridge.

## 5. A globally balanced rare-packet obstruction on compact phase sets

The following priors use the SAME full RTO covariance law. They show
why T9 cannot be inferred only from small total risk and color balance.
At age h_n=exp(-n), choose all current positions equal to zero and
all velocities on one fixed unit direction. The four velocity locations
and masses are

    -1, +1:                  mass (1-epsilon_n)/2 each,
    -h_n^(1/sigma)d_n,
    +h_n^(1/sigma)d_n:        mass epsilon_n/2 each,
    epsilon_n=1/n, d_n=1/n.

Assign xi=0 to the two negative locations and xi=1 to the positive
locations. All four phases are distinct, every prior has exactly
balanced colors, and every phase remains in one fixed compact set.
There are no two different hard field values at the same phase.

After the exact current-velocity whitening, this is the scalar normal
experiment with locations -M_n,+M_n,-d_n,+d_n, precision g, where
`M_n=h_n^(-1/sigma)=exp(n/sigma)`. Let J_n(g) be its risk. For every
fixed g>0 and d_n<=M_n/4,

    0<=J_n(g)-epsilon_n phi(4d_n^2 g)
                                      <=C exp(-c M_n^2 g). (T10)

For the lower bound, dropping the nonnegative outer-population loss
before minimizing leaves exactly the packet's optimal risk. For
the upper bound, use the packet's Bayes decision on the scalar output
interval [-M_n/2,M_n/2], and use the correct pure outer label on each
exterior half-line. The additional loss is bounded by the probability
that an outer normal enters the central interval or a packet normal
exits it; the displayed Gaussian tail bounds those probabilities.

For p=0 and p=beta_s, all fixed positive and negative moments of g
and `exp(-x)<=C_k x^(-k)` imply

    E[g^p exp(-c M_n^2 g)]<=C_(p,k) M_n^(-2k).

The final bound following T4 also gives
`E[g^p phi(4d_n^2 g)]=(1/4)E g^p+O(d_n^2)`.
Consequently

    E J_n=(epsilon_n/4)(1+o(1)) ->0,
    E[g^beta_s J_n]/E[J_n] -> E g^beta_s >0.             (T11)

Thus the full relative inverse-age coefficient stays bounded away
from zero. The small risk is carried by a small unresolved packet,
not by large-covariance realizations of a uniformly separated pair.
Neither global balance nor compact phase support rules this out.

## 6. Static height budgets do not by themselves exclude the packet

This section is only an algebraic calibration of the obstruction;
it does NOT construct native PDE cap fields or an admitted history.
Give each packet location its own cap height L_n=C_0 n and opposite
cap H_n=n^3, and give the outer locations their own height zero and
opposite height H_n. Then the original affine cap contrast at packet
points is L_n/(2H_n) or 1-L_n/(2H_n). Their gap tends to one, so the
conclusion T11 is unchanged. The own entrance-tag height mean and
the gray-height mean are both

    epsilon_n L_n=C_0,

while L_n/H_n tends to zero. The packet separation is
`2exp(-n/sigma)/n`; choosing C_0 large also accommodates a fixed
source-pair logarithmic lower height cost of order minus the logarithm
of that separation. The displayed values can therefore satisfy those
static numerical budgets without suppressing T11.

This does not verify any actual source inequality, material evolution,
receiving cap field, all-time action ledger, or positive-age terminal
concentration statement. In particular these atomic priors are not
claimed to be the positive-age law of an admitted elliptic process.
The actual-history/native assumptions are precisely where further
control of such rare ambiguity has to enter.

The useful positive result is T9 for a declared separated prior.
The useful obstruction is narrower than a theorem counterexample:
annealed small risk alone does not force a vanishing relative clock,
even for balanced colors, compact phase support and the literal capped
RTO observer. A successful generalization needs quantitative control
of unresolved opposite-color packets on the observation scale, using
the actual native law and its receiving/action constraints.
