# The logarithmic threshold for coherent kinetic path observation

Date: 2026-10-30. Author: /root. Status: written auxiliary proof, independent audit requested.

This note gives an exact positive/negative threshold for one concrete observation protocol. It is not a counterexample to the original Holder target and does not assert that a Borel spatial label is stable under this observation.

Put sigma=2s in (0,2). Initial position and velocity may be included among the retained initial information J.

## 1. A general observation-radius theorem

Let P be any existing conservative kinetic law with X'=V, zero continuous velocity martingale, zero symmetric-truncation drift, and predictable increment-even multiplier lambda<=k_t(w)<=Lambda against |w|^(-d-sigma)dw. Let P0 be the scalar law of multiplier a0>0 with the same initial information.

Let r:(0,T]->(0,infinity) be nondecreasing, locally absolutely continuous, and satisfy

    |t r'(t)/r(t)|<=L,          Q_r(T)=int_0^T r(t)^(-sigma)dt<infinity.

Attach an independent standard Brownian motion and observe

    Y_t=X_t+sqrt(t) r(t) B_t,       Y_0=X0.             (CLO1)

Then the two laws of (J,Y) under P and P0 are equivalent and

    KL(Pobs||P0obs)+KL(P0obs||Pobs)
             <= C_(d,sigma,lambda,Lambda,a0,L) Q_r(T). (CLO2)

If r(t)=o(t^zeta) for some zeta>0, the observation also has initial right derivative V0 almost surely.

### Proof

Repeat CBP's actual-law scalarization, now on |w|>r(t). The active total rate and both likelihood entropies are bounded by C Q_r(T). The active point process has finite count on the whole horizon. Evenness pays the annular compensation; since r is bounded above and the active rate is integrable, its finite annular first moment is time integrable.

Under the changed law the active marks have deterministic scalar compensator. Add independent scalar small marks on the complementary deterministic region. Their union is exactly the scalar proxy under that changed law, with unchanged initial information. The actual/proxy difference D_t is the time integral of the difference M of the two small compensated martingales.

Since r is nondecreasing,

    E|M_t|^2<=C t r(t)^(2-sigma),
    E|D_t|^2<=C t^3 r(t)^(2-sigma).

Put g(t)=sqrt(t)r(t). Then |g'/g|<=(L+1/2)/t, and the shift F=D/g satisfies

    E int_0^T |F'|^2dt<=C(1+L^2) int_0^T r(t)^(-sigma)dt.

The same estimate holds in both directions of the finite-rate likelihood. The almost-sure finite derivative energy gives a finite zero-age trace. Also

    E|F_t|^2<=C t^2 r(t)^(-sigma)
                      <=C t Q_r(t)->0,

because Q_r(t)>=t r(t)^(-sigma). The trace is therefore zero. The conditional deterministic Brownian shift is genuinely in H0^1. CBP's exact augmented entropy chain rule, followed by data processing, proves (CLO2).

The noise divided by t is r(t) B_t/sqrt(t). The elementary dyadic Brownian bound makes this tend to zero if r(t)=o(t^zeta) for a positive zeta. Cadlag V then supplies the unchanged initial derivative.

## 2. The positive critical logarithmic result

Write ell(t)=log(e/t), and restrict to a sufficiently small T>0. For b>1/sigma set

    r(t)=epsilon t^(1/sigma)ell(t)^b.

For ell(T)>=b sigma, r is nondecreasing and

    0<=t r'(t)/r(t)=1/sigma-b/ell(t)<=1/sigma.

Consequently the observed path is

    Y_t=X_t+epsilon t^(1/2+1/sigma)ell(t)^b B_t,        (CLO3)

whose Gaussian standard deviation at age t is
epsilon t^(1+1/sigma)ell(t)^b. The whole-path comparison obeys

    KL(Pobs||P0obs)+KL(P0obs||Pobs)
      <= C epsilon^(-sigma)
               ell(T)^(1-b sigma)/(b sigma-1).        (CLO4)

This tends to zero as the birth horizon T tends to zero, with the fixed observation protocol. The initial position and right velocity derivative are preserved.

At the next logarithmic level one may take

    r(t)=epsilon t^(1/sigma)ell(t)^(1/sigma)
                                      [log ell(t)]^c,   c>1/sigma,

on a sufficiently small horizon. The same proof gives a constant times

    epsilon^(-sigma)[log ell(T)]^(1-c sigma)/(c sigma-1).

No sharp claim about this iterated-log threshold is made below.

## 3. Sharpness of the first logarithmic power for this observation

Already in d=1 with X0=V0=0, take TWO free additive symmetric sigma-stable velocity laws with distinct constant multipliers a and a0. Use the same protocol (CLO3), with any fixed epsilon>0 and any real b<=1/sigma, on an arbitrary sufficiently small positive horizon.

**The two observed continuous-path laws are mutually singular.** Thus (CLO4)'s strict first-logarithm threshold cannot be enlarged to b=1/sigma by a different proof of equivalence for this same observation protocol.

This statement concerns an observation comparison between two perfectly admissible scalar laws. Each scalar equation belongs to the inherited regular proper class. It is not a target counterexample.

## 4. Independent data extracted from the observed path

Put H*=1+1/sigma and beta=H*-1/2=1/2+1/sigma>1. Choose t_n=5^(-n) with n large enough that 4t_n lies inside the horizon, and set u_j=j for j=1,2,3,4. The intervals [t_n,4t_n] are pairwise disjoint.

For each n choose coefficients c_(n,j), with c_(n,4)=1, such that

    sum_j c_(n,j)=0,
    sum_j c_(n,j)u_j=0,
    sum_j c_(n,j)g(t_n u_j)=0,                       (CLO5)

where g(t)=epsilon t^beta ell(t)^b.

These coefficients exist and stay bounded for large n. Divide the third row by epsilon t_n^beta ell(t_n)^b. Its entries tend to u_j^beta. The 3-by-3 matrix for j=1,2,3 tends to the matrix of 1,u,u^beta at three distinct positive points. Strict convexity of u^beta makes its determinant nonzero. Thus c_n tends to a fixed finite vector c_*.

Define the observable

    Z_n=t_n^(-H*) sum_(j=1)^4 c_(n,j)Y_(t_n u_j).

The first two cancellations remove X_(t_n) and V_(t_n) from the kinetic integral, and the third removes B_(t_n). Therefore Z_n uses ONLY the stable and Brownian increments in [t_n,4t_n]. The sequence is independent under either multiplier.

Writing X_t=int_0^t(t-u)dL_u, the stable component of Z_n has characteristic exponent

    a c_sigma A_n |xi|^sigma,
    A_n=int_1^4 |sum_j c_(n,j)(u_j-u)_+|^sigma du.

The last interval u in (3,4) contributes int_3^4(4-u)^sigma du, so A_n is bounded below uniformly. It also stays bounded above and converges to A_*>0.

The Brownian component is independent Gaussian with variance

    epsilon^2 ell(t_n)^(2b) D_n,
    D_n=int_1^4 [sum_(u_j>=u) c_(n,j)
                         u_j^beta(ell(t_n u_j)/ell(t_n))^b]^2du.

Again the interval (3,4) supplies a positive uniform lower bound, while bounded coefficients give an upper bound. D_n tends to D_*>0. After dividing Z_n by A_n^(1/sigma), each observable has the distribution

    S_a + M_n G,                                     (CLO6)

where S_a is one fixed symmetric stable law with characteristic function exp(-a c_sigma|xi|^sigma), G is standard Gaussian, and

    M_n=epsilon ell(t_n)^b sqrt(D_n)/A_n^(1/sigma)
                  is asymptotic to a positive constant times n^b.

All S/G pairs are independent across n. The identical deterministic A_n,D_n are used under a and a0.

## 5. Distinguishing the independent observations

If b<=0, M_n tends to a finite limit. At any fixed nonzero frequency, the two cosine expectations tend to distinct limits,

    exp(-a c_sigma |xi|^sigma-M_infinity^2 xi^2/2),
    exp(-a0 c_sigma |xi|^sigma-M_infinity^2 xi^2/2).

Thus the squared Hellinger separation of the one-coordinate laws is bounded below by a positive constant. One may obtain this directly from Cauchy--Schwarz applied to the bounded cosine test and the difference of square-root densities.

Suppose 0<b<=1/sigma and, without loss of generality, a>a0. Choose a small fixed delta>0 so that

    a(1+delta)^(-sigma)>a0(1-delta)^(-sigma).

Take a fixed K so large that K delta^2/2>sigma+1, and set

    R_n=M_n sqrt(K log M_n)

for all sufficiently large n. The symmetric stable tail satisfies

    P(|S_a|>R) ~ a C_sigma R^(-sigma).               (CLO7)

An elementary proof of this tail relation is given in section 6. The Gaussian tail at delta R_n/M_n is o(R_n^(-sigma)) by the chosen K. Splitting according to that Gaussian event therefore places

    p_n=P_a(|S_a+M_n G|>R_n),
    q_n=P_a0(|S_a0+M_n G|>R_n)

between the corresponding stable tails at (1+delta)R_n and (1-delta)R_n, up to negligible error. In particular p_n and q_n are each comparable to R_n^(-sigma), and their ratio stays separated above one. Hence the Bernoulli tail-event Hellinger deficit is at least

    (1/2)(sqrt(p_n)-sqrt(q_n))^2
                              >=c R_n^(-sigma).

Discarding information can only increase Hellinger affinity, so the full-coordinate deficit is at least this large. Since

    R_n^(-sigma) is comparable to
                   n^(-b sigma)(log n)^(-sigma/2),

the sum diverges for b sigma<1 and also at b sigma=1, because sigma/2<1.

For independent coordinates their affinities multiply. A divergent sum of deficits makes the affinities of the first N coordinates tend to zero. This implies mutual singularity of the infinite-coordinate laws: likelihood-ratio tests have summed error bounded by their affinity; choose a subsequence with summable errors and take the liminf of the accepted tests. Borel--Cantelli gives a measurable set of probability one for one law and zero for the other. Since these independent coordinates are measurable functions of the observed continuous path, the path laws themselves are mutually singular.

## 6. Elementary stable-tail check used above

The one-dimensional symmetric stable law S_a is the unit-time sum of its Levy jumps with intensity a|w|^(-1-sigma)dw, with the consistent normalization absorbed in C_sigma. Fix small eta,delta>0 and split at eta R. Large jumps form a compound Poisson process with mean O((eta R)^(-sigma)); the probability of two or more is O(R^(-2sigma)) for fixed eta. The independent compensated small part has variance O((eta R)^(2-sigma)), so

    P(|small part|>delta R)
                      <= C eta^(2-sigma)delta^(-2)R^(-sigma).

With no large jump this is the only possible tail contribution. With exactly one large jump, independence makes the probability of an additional small-part error O(R^(-2sigma)), for fixed eta,delta. The one-large-jump probability beyond (1+delta)R and (1-delta)R has leading coefficient a C_sigma(1+delta)^(-sigma) and a C_sigma(1-delta)^(-sigma), respectively. Thus lower and upper bounds squeeze the normalized tail after first R tends to infinity, then eta tends to zero, and finally delta tends to zero. This proves (CLO7). No regularity of a nonconstant controlled kernel is being asserted by this additive calculation.

## 7. Scope for the actual source problem

The positive comparison covers every existing predictable controlled law, conditionally on birth history, and preserves the initial derivative. The negative result is a fully specified additive-law obstruction at the exact first-logarithm threshold for the SAME observation protocol.

Neither theorem turns a raw physical-time Borel label into a label of Y. The phase birth trace and the unblurred recent-cohort entropy remain separate obligations. The new comparison may be used only with an actual event measurable from this noisy path, or with a separately proved stability property.

Dependencies: CBP's finite-rate actual-law/proxy construction and conditional deterministic Brownian shift, independently reconstructed in geometry_audit_coherent_birth_path_entropy.md. Sections 1--6 supply the new general-radius estimate and exact observation-threshold construction.


## 8. The observation threshold survives finite large-jump suppression

The negative assertion also holds for the two additive laws with their jumps truncated at any fixed R>0. On a finite horizon each truncated scalar law is the full scalar law conditioned on no mark larger than R. The resulting observed law is absolutely continuous with respect to its own full observed law, with bounded density at most the reciprocal of that positive no-jump probability. The disjoint measurable carriers proved in sections 3--5 therefore remain disjoint for the two truncated observed laws. These examples have bounded jumps, compact initial data and finite exponential velocity moments; those facts alone do not remove this coherent observation obstruction.

The positive comparison in section 1 likewise holds if both the actual and scalar reference have the same truncated support |w|<=R, the stable bounds hold there, and r(T)<R. Scalarize only r(t)<|w|<=R and retain the independent scalar proxy on |w|<=r(t). Every rate and shift-energy estimate is unchanged or smaller. This extension changes no raw source/label conclusion.
