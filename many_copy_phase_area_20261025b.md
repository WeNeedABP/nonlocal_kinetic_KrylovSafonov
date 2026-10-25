# Many-copy phase area: inverse powers with no free-transport term

Date: 2026-10-25. Author: `/root/direct_regularization`. Status: complete auxiliary candidate, self-checked; separate review requested. This combines the transport-invariant area in TAI with the majority-block argument in MLS/MFS. It is not a projected occupation or Holder theorem.

## MPA1. Configuration and exact jump polynomial

Work in one position and one velocity dimension. For N>=3 phase points, write their centered coordinates as X_i=x_i-xbar and V_i=v_i-vbar, and put

    A=sum_i X_i^2,  B=sum_i V_i^2,  C=sum_i X_i V_i,
    Delta=A B-C^2>=0,
    R_epsilon=(epsilon^2+Delta)^(1/2), epsilon>0.

The free-transport vector field T=sum_i v_i partial_(x_i) satisfies

    T A=2C,  T B=0,  T C=B,  T Delta=0.             (MPA1.1)

Thus both log R_epsilon and every power of R_epsilon have exactly zero free-transport derivative. The regularization does not break this invariance.

Let l_N^2=1-1/N. A jump w in physical velocity block i changes the centered V vector by P e_i w, where P removes the average. Direct expansion gives

    Delta_i(w)=Delta+2 k_i w+h_i^2 w^2,
    k_i=A V_i-C X_i,
    h_i^2=A l_N^2-X_i^2>=0.                         (MPA1.2)

The following identities and inequality are crucial:

    sum_i k_i^2=A Delta,
    sum_i X_i^2=A,
    k_i^2<=h_i^2 Delta.                             (MPA1.3)

For the last inequality when A>0, project the centered subspace orthogonally to the vector X. Then h_i^2=A|Q_X P e_i|^2, k_i=A< Q_X V,Q_X P e_i>, and Delta=A|Q_X V|^2. Cauchy–Schwarz proves it. When A=0 all these quantities vanish. In particular h_i=0 implies k_i=0 and that block makes no change in Delta.

No particle ordering is used, and Delta is unchanged by any permutation of the entire fixed block.

## MPA2. The pointwise logarithmic and inverse-power theorems

Fix 0<sigma<2 and 0<lambda<=Lambda. Let every coordinate-jump generator have an even kernel

    lambda |w|^(-1-sigma)<=K_i(w)<=Lambda |w|^(-1-sigma).

The kernels may depend arbitrarily on the whole current configuration, time, or predictable history. Only one physical velocity block jumps at a time. There are structural N_0 and c>0 such that, for N>=N_0, every configuration and epsilon>0,

    (T+sum_i L_i)log R_epsilon
      >=c lambda N A^(sigma/2) R_epsilon^(-sigma).   (MPA2.1)

For every fixed p in (0,1), after increasing N_0 and changing c depending also on p,

    (T+sum_i L_i)[-R_epsilon^(-p)]
      >=c lambda N A^(sigma/2) R_epsilon^(-p-sigma). (MPA2.2)

The right side is zero at A=0. All constants are independent of epsilon and of the configuration.

### Proof: many blocks have two simultaneous favorable bounds

Assume A>0. For h_i>0 define

    c_i=k_i/(h_i R_epsilon),  t=h_i |w|/R_epsilon.

Then |c_i|<=1 by MPA1.3. The centered logarithmic difference is exactly

    (1/2)log[1+2(1-2c_i^2)t^2+t^4].                 (MPA2.3)

For the negative inverse power, after factoring R_epsilon^(-p), it is

    D_p(c_i,t)=2-(1+t^2+2c_i t)^(-p/2)
                 -(1+t^2-2c_i t)^(-p/2).           (MPA2.4)

First discard the at most four indices with X_i^2>A l_N^2/2. Every remaining index has

    A/4<=h_i^2<=A.

For either test choose a small fixed c_*>0 for which its centered difference is nonnegative at all t and uniformly positive on 1<=t<=2 whenever |c_i|<=c_* (the next paragraph verifies this). Among the remaining indices, discard those with

    k_i^2>(c_*^2/4) A R_epsilon^2.

By sum k_i^2=A Delta<=A R_epsilon^2 there are at most 4/c_*^2 such indices. Every non-discarded block then has |c_i|<=c_* and h_i>=sqrt(A)/2. Thus the number of discarded blocks is at most M=ceil(4+4/c_*^2), independently of N.

For the logarithm choose c_*=1/2. Formula MPA2.3 is nonnegative everywhere and at least (log 3)/2 on 1<=t<=2. For the inverse power let q=p/2. At c=0,

    D_p(0,t)=2[1-(1+t^2)^(-q)]>=a_p min(t^2,1),
    a_p=min(q 2^(-q),2(1-2^(-q)))>0.

For |c|<=1/2, differentiating the sum of the two inverse powers twice in c gives

    0<=partial_cc(2-D_p(c,t))
      <=B_p t^2(1+t^2)^(-q-2),
    B_p=8q(q+1)2^(q+2).

Its first c derivative vanishes at zero. Taylor's formula therefore proves D_p(c,t)>=(a_p/2)min(t^2,1) for

    c_*^2=min(1/4,a_p/B_p).

This supplies the required good-block sign and annulus lower bound for both tests.

### Proof: the finitely many unfavorable blocks are uniformly integrable

For the logarithm, MPA2.3 is bounded below by log|1-t^2|. Its negative part is O(t^2) near zero, logarithmically integrable near t=1, and zero for t>=sqrt(2). For the inverse power, the negative part of D_p is O_p(t^2) on 0<=t<=1/2, bounded by 2|1-t|^(-p) on 1/2<=t<=3, and zero for t>=3. The middle singularity is integrable because p<1. The weighted integrals against t^(-1-sigma)dt are therefore finite uniformly in |c|<=1; the zero endpoint uses sigma<2.

By evenness and the substitution t=h_i |w|/R_epsilon, each good block contributes at least

    c_good lambda h_i^sigma R_epsilon^(-sigma)

for the logarithm and the same expression multiplied by R_epsilon^(-p) for the negative inverse power. Each unfavorable block contributes at least the corresponding

    -C_bad Lambda h_i^sigma R_epsilon^(-sigma).

The zero h_i blocks contribute zero. Using h_i>=sqrt(A)/2 on good blocks and h_i<=sqrt(A) everywhere gives the lower coefficient

    c_good lambda 2^(-sigma)(N-M)-C_bad Lambda M.

Choose N large enough that this is at least a fixed positive structural multiple of lambda N. Free transport contributes zero by MPA1.1. This proves MPA2.1–2.2, including every full stable order in the target.

All integrals converge for epsilon>0: near zero the centered tests are smooth and quadratic; at infinity logarithmic growth and bounded inverse powers are integrable. The singular majorants above establish uniformity as epsilon tends to zero.

## MPA3. Positive-time inverse-area bound while spatial span stays nonzero

Consider an existing nonexplosive joint kinetic process of these N fixed blocks, with no continuous velocity martingale part, zero drift under symmetric compensation, no simultaneous nonzero velocity jumps, and the full bounds above. No independence of the blocks is needed for this assertion. Fix 0<a<b<infinity and stop at

    tau=inf{t>=0:A_t notin(a^2,b^2)}.

Initial configurations or laws are supported on a^2<A_0<b^2. Let killed tests have value zero after tau. Then for every t>0,

    E[1_(t<tau) Delta_t^(-p/2)]
                     <=C a^(-p) t^(-p/sigma).       (MPA3.1)

The constant depends only on the structural kernel parameters, p and the chosen structural N, not on the initial Delta or b. The upper span bound b is used in the bounded-test justification and can subsequently be enlarged by stopping localization where appropriate.

Indeed F_epsilon=R_epsilon^(-p) is bounded. On A<b^2 its generator is bounded in absolute value by a constant depending on b and epsilon, by the same centered-integral estimates. Its free-transport derivative is zero. Killing upon the continuous spatial-span exit only adds a nonpositive jump to this positive test. Dynkin therefore gives, in the sense of time distributions,

    y_epsilon'<=-c lambda N a^sigma
                   E[1_(t<tau)F_epsilon^(1+sigma/p)]
                <=-c lambda N a^sigma
                                   y_epsilon^(1+sigma/p),
    y_epsilon=E[1_(t<tau)F_epsilon].                 (MPA3.2)

The last step is Jensen on a subprobability measure: its mass is at most one. Any downward jumps caused by killing preserve the scalar comparison. Solving that comparison yields

    y_epsilon(t)<=[c lambda N a^sigma (sigma/p)t]^(-p/sigma).

Monotone convergence as epsilon decreases proves MPA3.1. Ordinary additional bounded stopping/localization can be used in Dynkin; no endpoint velocity moment is needed for the bounded F_epsilon tests.

Since Delta/A is the squared residual velocity norm after least-squares fitting a single affine slope to the centered positions, MPA3.1 also gives

    E[1_(t<tau)(Delta_t/A_t)^(-p/2)]
                     <=C (b/a)^p t^(-p/sigma).      (MPA3.3)

The expectation is unnormalized; it is not a bound after dividing by a potentially small survival probability.

## MPA4. Relation to prior results and exact limitations

TAI used one triple's oriented area and positive-power barriers. MPA uses the squared area of the centered N-point configuration, allowing a finite-bad-block argument and inverse powers p<1. Unlike a generic kinetic radius, this area is exactly invariant under free transport. It controls near-collinearity only with the displayed spatial-span factor; omitting that factor is false at A=0.

These estimates concern fixed blocks and do not control entry or replacement of particles selected by current spatial ranks. They also do not imply absolute continuity of the spatial marginal: a broad velocity population in a very narrow spatial packet has small A and small Delta in the same proportion, so the collision source in MPA2.1 need not diverge. No arbitrary-set occupation or target Holder conclusion is claimed.

The next meaningful interface is whether this transport-invariant inverse-area budget can control a spatially selected population's replacement term, or can combine with an independently paid expansion/crossing budget. That obligation remains open.

