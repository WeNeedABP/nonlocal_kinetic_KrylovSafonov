# Pivotal bracket amplification does not survive an outer power unchanged

Date: 2026-11-18 UTC. Author: `/root/receiving_exit`.
Identifier: **PAG28**, version 1.
Status: exact finite-state/common-channel method diagnostic.
It is not a kinetic full-stable counterexample and does not show that
the complete signed current is negative. Its object is the positive
quadratic debt that remains after a separate SGS compensation.

## 1. A genuine bounded martingale with disjoint endpoint coordinates

Let I be an immutable balanced bit. Conditional on I=0, an initial
copy is in state C with probability 1-epsilon and state R with
probability epsilon. Conditional on I=1 it is in state H. Define the
SAME two deterministic fields on the finite state space by

    C: (f0,f1)=(1,0),     R: (f0,f1)=(1/2,0),
    H: (f0,f1)=(0,1),
    R0:(f0,f1)=(0,0),     R1:(f0,f1)=(1,0).           (PAG1)

C,H,R0,R1 are absorbing. From R, at rate one, jump to R0 or R1 with
probability 1/2 each. This is one common Markov law, independent of I
after the initial state is chosen. Both f_i are bounded martingales,
0<=f_i<=1, and f0 f1=0 at every state, including every true receiver.

At R, Gamma f0=1/4. Consequently the exact reservoir

    j=1-f0^2-f1^2>=0,       b j=-Gamma f0-Gamma f1

has initial mean 3epsilon/8. All one-copy native bracket and initial
bit-deficit quantities are O(epsilon). No label is reset at a jump.

## 2. Conditional independent majority copies

Take k=2m+1 copies independently conditional on the SAME initial I.
Let M_k be the multilinear probability of a majority of successes, and
put G_i=M_k(f_i^1,...,f_i^k). Since one block jumps at a time and M_k
is affine in each coordinate, G_i is a bounded martingale. The
disjoint endpoint supports imply G0 G1=0 and G0+G1<=1. Thus

    J=1-G0^2-G1^2>=0,       bJ=-Gamma G0-Gamma G1.      (PAG2)

For I=0, failure of the majority requires at least m+1 initial
non-C coordinates. Hence E J(0)<=C_k epsilon^(m+1).
Equivalently, an active source block must initially be rare, and a
pivotal collection of the other 2m blocks requires at least m further
non-C coordinates. This gives

    E int_0^infinity Gamma G0 dt<=C_k epsilon^(m+1).  (PAG3)

The I=1 majority is constant. These are the genuine amplified native
budgets, with no evolving conditional prior normalization.

## 3. One common observation channel isolates the rare tensor cohort

Use a deterministic observation channel which sends C to output A
and sends R,H,R0,R1 to output B. Different states with different
deterministic label values may have the same observation; the channel
is common to both initial colors. Observe all k coordinates.

At the joint output y=B^k, the fixed original mixture has parent mass

    P=(1+epsilon^k)/2.

Conditional on I=0 and this output, every copy started in R. At time
zero G0=1/2 exactly, because all k success parameters are 1/2.
For I=1, G1=1. Therefore the actual squared-majority channels at
time zero are

    Q0=epsilon^k/8,       Q1=1/2.                    (PAG4)

Let d_k=binom(2m,m)/2^(2m), the pivotal derivative at the vector
(1/2,...,1/2). For any fixed block j, the actual source bracket
density at y=B^k is

    S_j=epsilon^k d_k^2/8=d_k^2 Q0.                  (PAG5)

Indeed the block jump changes f0 by +/-1/2, so it changes G0 by
+/-d_k/2; its rate is one. The original I=0 mass of all rare copies
is epsilon^k/2. All factors in PAG5 are actual source factors on
the same law and prior.

For the degree-one binary power

    R_p=P^(1-2p) Q0^p Q1^p,       0<p<=1/2,

the positive first variation in Q0 is
beta0=p P^(1-2p) Q0^(p-1) Q1^p. Its pairing with this single genuine
block bracket is EXACTLY

    beta0 S_j
      =p d_k^2 2^(-1-2p)(1+epsilon^k)^(1-2p)
                                      epsilon^(kp). (PAG6)

The same epsilon exponent occurs for a fixed-reference weighted
power of min(Q0,Q1); its output reference mass at B^k can be any
fixed positive number.

Since kp<m+1 for every 0<p<=1/2, PAG6 cannot be bounded by a
constant times epsilon^(m+1). Thus the full native majority exponent
does not remain outside the outer power merely because the copies
were independent conditional on one immutable bit.

## 4. This is an integrated source obstruction, not only a snapshot

For 0<=t<=1/k, the probability that all k rare copies are still in
R is exp(-kt). On this event the same pivotal derivative d_k and
the same block bracket apply. At output B^k the parent P and Q1 stay
unchanged, and the martingale majority has

    1/4<=E[G0(t)^2 | all copies initially R]<=1/2.

Consequently Q0(t) remains between epsilon^k/8 and epsilon^k/4.
The source bracket has the lower bound from PAG5 times exp(-kt).
Integrating beta0(t) S_j(t) over [0,1/k] therefore gives

    int_0^(1/k) beta0 S_j dt>=c_(p,k) epsilon^(kp).    (PAG7)

Meanwhile the COMPLETE native reservoir/bracket budget is still
O_k(epsilon^(m+1)) by PAG2--3. There are no deterministic population
time atoms and no extra receiving measure.

## 5. Gaussian-channel realization of the scaling

The discrete channel is enough to refute a claim based only on the
native budgets and conditional-copy algebra. Its scaling also
persists for genuine positive Gaussian observation channels.

Assign C a phase near 0, and assign the four distinct states
R,H,R0,R1 distinct phases in a tiny cluster near 1. Choose the common
Gaussian variance so that, on a fixed standardized output interval
around that cluster, the C Gaussian is o(epsilon) times each cluster
Gaussian. Choose the cluster diameter much smaller than the Gaussian
width. Both requirements can hold with all phase locations in a fixed
compact set as epsilon decreases. On the k-fold product output region,

    P is comparable to the product cluster density,
    Q0 is comparable to epsilon^k times that density,
    Q1 is comparable to that density,
    S_j is bounded below by a constant times epsilon^k
                                  times that density.

Gaussian integration over this region has fixed positive mass after
standardization. It therefore gives the same lower exponent
epsilon^(kp), with constants depending on fixed p,k. One common
bounded smooth field can interpolate the finitely many distinct
state values while retaining disjoint f0/f1 supports.

This realizes the observation/source algebra with a genuine Gaussian
and a common phase field. The finite-state transition law is still
not a full-stable kinetic law, and no claim of such a realization is
made.

## 6. What remains possible

PAG6--7 concern the POSITIVE bracket debt after an estimate replaces
a complete live current by a compensated lower bound. In this
particular finite-state example, the observation is unchanged by
R->R0/R1 and the squared-majority expectation increases. Its actual
native convex birth is favorable. Thus the example does NOT refute
a new argument which keeps that birth together with the physical
Gaussian current and exploits their exact sign.

It does rule out the shortcut

    amplified native bracket O(epsilon^(m+1))
        => same exponent for its outer-power first-variation pairing.

A successful use must supply additional actual-current structure,
rather than infer that inequality from pivotal independence alone.
The original bit, common channel, same conditional copies, genuine
receivers, boundedness and exact supermartingale reservoir have all
been retained in the diagnostic.

Provenance: product_current proposed the strengthened BSH majority
package; this note tests its outer-power source interface. BSH28 v1
is `7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`.
Fixed deadline: 2026-11-18 04:39:15 UTC.
