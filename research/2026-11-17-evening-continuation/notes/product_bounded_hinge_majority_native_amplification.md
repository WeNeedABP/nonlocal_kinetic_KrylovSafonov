# Bounded-hinge majority amplification with the original fine support gap

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **BMA28**, version 2.
Status: exact native product-law, source, and face construction. The Gaussian clock/source closure remains open. This is not the earlier majority of a merely near-bit raw label: the exact zero supports furnished by BSH are essential.

## 1. The input and the declared common-bit product law

Use the fixed common row on which BSH28's bounded shifted hinge conclusions have been established: OHR's declared outward row, or a separately proved compatible SFR variant. This note does not import those conclusions for an arbitrary original comparison row or the older CPB row. Write

    A_i(t)=a_i(t)/delta, i=0,1,
    0<=A_i<=1, A_0 A_1=0, A_0+A_1<=1.                 (BMA1)

Each A_i is a bounded submartingale. At its own true box exit the receiving value is exactly zero, and the stopped feature stays zero. Continue the underlying phase with the declared bounded global row if a phase is needed after this feature stop. No product population is killed at the first coordinate exit.

The original immutable bit I has fixed probabilities pi_i. Put

    epsilon_i=E[1-A_i(0) | I=i].

BSH gives epsilon_i<=C alpha/delta, with any fixed conditional-prior constants retained. No future old-law fidelity is assumed.

Fix k=2m+1. Conditional on ONE original bit I=i, draw k independent complete copies from that original conditional initial law, with independent future noise. Thus the actual augmented law is

    pi_0 Law(copy | I=0)^(tensor k)
      +pi_1 Law(copy | I=1)^(tensor k).                (BMA2)

This is not k independent bits, and no time-varying color normalization is introduced. Within each block the row is the already declared common deterministic row, independent of I. Blocks jump one at a time almost surely; conditional independence of the full paths implies zero cross quadratic covariations.

## 2. Majority is still a bounded disjoint submartingale pair

For z in [0,1]^k define the ordinary multilinear majority polynomial

    M_k(z)=sum_(|S|>=m+1) product_(j in S) z_j
                            product_(j notin S)(1-z_j).

Set

    G_i=M_k(A_i^1,...,A_i^k).                         (BMA3)

Its coordinate derivative is the probability of exactly m successes among the other k-1 Bernoulli coordinates. In particular it lies in [0,1] and does not depend on the current coordinate. The exact one-block jump identity is

    Delta G_i=(partial_j M_k)(other coordinates)
                                      Delta A_i^j.   (BMA4)

The product formula, including any continuous finite-variation submartingale compensators, therefore gives

    b G_i=sum_j (partial_j M_k) b A_i^j>=0.           (BMA5)

No second-order Taylor approximation is used in BMA4. It holds for every full original stable mark, including an actual coordinate exit.

At a given product state, G_i>0 if and only if at least m+1 coordinates have A_i^j>0. Since A_0^j A_1^j=0 for each j, both strict majorities cannot occur. Hence

    G_0 G_1=0, 0<=G_i<=1, G_0+G_1<=1.                (BMA6)

The last inequality also follows by coupling the two Bernoulli choices at each coordinate as disjoint categories with probabilities A_0^j and A_1^j. Their two strict-majority events are disjoint.

## 3. The initial deficit and the full native bracket are amplified

Conditional independence at time zero gives the exact identity

    E[G_i(0) | I=i]=M_k(1-epsilon_i,...,1-epsilon_i).

The probability of at least m+1 failures is bounded by the union over such subsets. Consequently

    E[1-G_i(0) | I=i]
                   <=choose(k,m+1) epsilon_i^(m+1).  (BMA7)

This works even when the one-copy endpoint deficit is deterministic rather than a rare event: the majority polynomial itself supplies the independent Bernoulli trials in the identity.

Define the exact nonnegative reservoir

    J_k=1-G_0^2-G_1^2.                               (BMA8)

By BMA5--6, its semimartingale drift satisfies

    b J_k<=-Gamma(G_0)-Gamma(G_1),                    (BMA9)

with all block marks and the true coordinate exits retained. Any continuous increasing terms have favorable sign. Initially, conditional on I=i,

    J_k(0)<=1-G_i(0)^2<=2[1-G_i(0)].

Thus

    E J_k(t)+E int_0^t [Gamma(G_0)+Gamma(G_1)]ds
       <=E J_k(0)
       <=2 choose(k,m+1) sum_i pi_i epsilon_i^(m+1).  (BMA10)

The same submartingale argument supplies future common-bit fidelity at this amplified order. For instance, on I=i the expected deficit of G_i cannot increase; the other color is at most 1-G_i pointwise.

For fixed k and delta=alpha log L, BMA10 is O_k((log L)^(-(m+1))). This is a genuine improvement of the normalized one-copy squared-hinge source budget.

## 4. The exact fine support gap is unchanged

Observe the full k-block phase with one independent Gaussian noise in each block. At a fixed output, choose a good product set on which, in EVERY block, all possible raw W values have diameter less than

    1-2delta.                                        (BMA11)

The BSH inside-shift can only shrink each endpoint support: A_0>0 implies W<delta, and A_1>0 implies W>1-delta. A stopped feature is zero and creates no new support.

Suppose two good product states had G_0>0 and G_1>0 respectively. Their sets of positive endpoint coordinates both have at least m+1 elements, so they intersect. In an intersecting block the two raw values differ by more than 1-2delta, contradicting BMA11. Therefore one of the two G_i vanishes on the ENTIRE good set.

For

    Q_i=S_product[G_i^2 mu^(k)],
    B_k=min(Q_0,Q_1),

the integrated fine risk is bounded by the bad observation mass. With per-block Gaussian tail bound t_noise this is at most k t_noise. There is no root-of-a-threshold loss in BMA11. Earlier MAG's root geometry arose from testing whether a majority of a soft raw label was merely below a positive threshold. Here exact endpoint supports are available before majority amplification.

At time zero the squared feature error against the original bit is bounded by twice the amplified deficit. Any fixed positive-floor product observation of the two compact conditional original priors therefore has its usual strictly positive coarse overlap, up to the BMA7 error.

## 5. True exits and current bookkeeping

A whole product cohort must NOT be removed when its first block exits: G_i may remain positive because the other blocks can still form a majority. Instead each exited coordinate feature remains zero while the augmented product process and the other coordinates continue. The jump of G_i when a coordinate actually exits is exactly BMA4 and is already included in BMA9--10. This avoids an unpriced product-stop receiver.

A live-current calculation on the product state has k block-axis stable generators, not an isotropic stable generator in kd velocity dimensions. Gaussian leverage clocks sum over those k blocks. If one uses PKC with a degree-p outer power, its explicit clock constant is therefore multiplied by k; the product initial overlap also depends on k. All such dependencies must be retained.

The construction does not make an existing padded source estimate close automatically. For example, a fixed outer-p first-variation bound proportional to epsilon_pad^(p-1) still multiplies BMA10. A polynomial-in-L padding inverse can dominate every fixed power of log L. Taking k large also increases product clocks and changes coarse constants; it cannot be declared free. The unresolved task is to use the actual pivotal factors in BMA4, or another combined current, before an outer-p source supremum loses this amplification.

Provenance: BSH28 v1, blob 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3; MAG28 v1, blob 5fca5f6b5f4b78c983b47342c5efaa8230b522d4. The exact bounded-support majority construction, reservoir, and unchanged fine support argument are derived here.

Version 2 preserves version 1 exactly and clarifies the input row declaration following material_time's audit. No formula, budget, or fine support claim changed.

Fixed research window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
