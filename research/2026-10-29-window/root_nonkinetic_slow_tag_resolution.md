# Actual nonkinetic segregation can have arbitrarily slow noisy-label resolution

Date: 2026-10-29. Author: `/root`.
Status: new quantitative diagnostic, author reconstructed;
independent review requested. The kinetic Holder target is unresolved.

Input read in full for this argument: the section ``A nonkinetic
warning about arbitrary martingale laws'', of
`../2026-10-28/manuscripts/all_order_kinetic_compactness.tex`, Git
blob `de4537743958d9bcd5c4b2971a7469c1bfc03243`, from its finite-shell
construction through its first-reset actual-law realization. The
argument below adds finite-time path-law constraints to that same
diagonal construction. It does not replace its unquantified
two-scale convergence by a guessed numerical rate.

## NQR1. Statement

Fix 0<sigma<2 and 0<lambda<Lambda. Write H for Haar probability
on the circle R/(2pi Z), and fix J=[1,2]. Let omega(r)>0 tend to
zero as r decreases to zero. There are one Borel increment-even
stable coefficient khat in [lambda,Lambda] and two actual
conservative pure-jump martingale laws Q_0,Q_1, each initially H,
such that their time-state occupations have disjoint H-null
carriers A_0,A_1, but their binary Gaussian-observation risk

    R(r)=integral_J E Var(I | t, V_t+r G modulo 2pi) dt

for the fair mixture of these laws satisfies

    R(r_j)>=j omega(r_j)

along a sequence r_j decreasing to zero. Here G is an independent
standard Gaussian and time is observed exactly. In particular no
bound R(r)<=C omega(r) with finite C holds for this fixed example.

One may instead make ONE example for which, for EVERY theta>0,

    R(r) is not O([1+log(1/r)]^(-theta)) as r decreases to zero.

Nevertheless R(r)->0, because its tag is readable from the exact
state for almost every positive time. The result is deliberately
nonkinetic. It proves no slow-rate necessity for every shell
construction and gives no kinetic spatial tag or classical field.

## NQR2. Finite shells and a positive common component

Use the inherited notation

    a_*=(lambda+Lambda)/2,   e_*=(Lambda-lambda)/2,
    k_N(v,w)=a_*+e_* sum_(j<=N) cos(n_j v)1_(1/n_j<=|w|<2/n_j).

Choose all n_j odd positive integers and n_(j+1)>2n_j. Let Q_N^0
be its unique H-start finite-shell law, and let Q_N^1 be its
translation by pi, whose coefficient is k_N(v-pi,w). These two
finite laws have different coefficients; no common-coefficient
assertion is made at this finite stage.

To see their common endpoint component explicitly, split k_N into
the translation-invariant reference

    a_ref,N(w)=a_*-e_* sum_(j<=N)1_(1/n_j<=|w|<2/n_j)

and the nonnegative finite part

    e_* sum_(j<=N)[1+cos(n_jv)]1_(1/n_j<=|w|<2/n_j).

The reference remains in [lambda,a_*]. Construct the finite part
by independent proposals of total constant rate

    R_N=2e_* sum_(j<=N) integral_(1/n_j<=|w|<2/n_j)
                                            |w|^(-1-sigma)dw.

On the event of no proposal before t, the H-start reference law
is still H, with event probability exp(-R_N t). Therefore BOTH
finite laws satisfy

    law_(Q_N^i)(V_t)>=exp(-R_N t)H,   0<=t<=2.

The same lower bound survives every independent wrapped Gaussian
convolution. For equal branch weights, the joint tagged densities
p_i consequently satisfy p_i>=exp(-2R_N)/2 with respect to H.
Since xy/(x+y) is increasing in each positive argument,

    R_N^obs(r):=integral_J p_0 p_1/(p_0+p_1) dH dt
                    >=c_N:=exp(-2R_N)/4,   EVERY r>0.       (NQR2.1)

This elementary bound may be extremely small; only positivity is
needed. It avoids any unproved uniform elliptic endpoint estimate.

## NQR3. Adding a far shell preserves fixed coarse path observations

Fix an old finite list. Add a new odd frequency n and let n tend
to infinity through odd integers. On every smooth circle test phi,

    ||(L_new,n-L_old)phi||inf
                       <=C ||phi''||inf n^(sigma-2)->0.     (NQR3.1)

All these processes have the same stable upper characteristic
bounds. In the circle embedding, drift and quadratic jump rate
are bounded uniformly, which gives compact containment, Aldous
tightness and absence of deterministic-time jumps in a limit.
The old smooth-test generator is continuous. Hence every limit
of the H-start path laws solves the old martingale problem.

That old problem is well posed: its translation-invariant small-
jump law has a unique Levy realization and the remaining bounded
continuous jump kernel is a finite interlacing perturbation.
Thus the new H-start path laws converge to the old H-start law
on every fixed finite horizon. The translated laws do so as well.
The same argument applies with the fixed finite Haar-reset flag
retained, because the added shell is disjoint from its marks.

For each fixed r>0, this path convergence implies convergence of
R_new,n^obs(r) to R_old^obs(r). Indeed wrapped Gaussian densities
are bounded continuous functions of the state. Their tagged
time-space densities converge pointwise for almost every t and
in L1 on the compact observation space. The map
(p0,p1) -> p0 p1/(p0+p1), extended by zero at the origin, is
1-Lipschitz in the sum norm. This proves the risk convergence
without an unproved continuity statement at zero blur.

Consequently any FINITE list of positive-blur risk constraints
can be imposed at the next shell, together with all the inherited
finite stationary moment constraints. No quantitative upper bound
on the required new frequency is asserted.

## NQR4. The diagonal choice keeps both singularity and slow resolution

Retain the inherited stationary constraints with positive errors
epsilon_N for which sum_N N sum_(j>=N)epsilon_j<infinity. They
give invariant probabilities mu_N converging to mu and, with
psi_j(v)=-cos(n_jv),

    mu[(N^(-1) sum_(j<=N)psi_j-m)^2]<=C/N,
    H[(N^(-1) sum_(j<=N)psi_j)^2]=1/(2N),

where the inherited microscopic bias m is strictly positive.
The two-scale lemma remains valid along odd frequencies, since
its proof applies to every sequence of integers tending to infinity.

After choosing the Nth frequency and hence the positive c_N in
(NQR2.1), choose

    0<r_N<min(r_(N-1)/2,1/N),
    omega(r_N)<=c_N/(4N).

At every later step M>N impose in addition

    |R_M^obs(r_N)-R_(M-1)^obs(r_N)|
                            <=c_N 2^(-(M-N+2)).          (NQR4.1)

Only finitely many new requirements occur at each step. NQR3 and
the inherited stationary two-scale limit allow all of them by
choosing the next odd frequency sufficiently large. Summing the
errors gives, in every subsequential H-start path limit,

    R(r_N)>=c_N-sum_(M>N)c_N 2^(-(M-N+2))
            >=3c_N/4>=3N omega(r_N).                     (NQR4.2)

To defeat ALL logarithmic powers in one construction, instead
choose r_N so small that

    [1+log(1/r_N)]^(-1/N)<=c_N/(4N).

For every fixed theta>0 and all N>1/theta, its logarithmic
theta-power is no larger than the left side. The same estimate
then gives an unbounded ratio for that theta. One may impose this
and the prescribed-omega condition simultaneously if desired.

## NQR5. Actual common-generator laws with readable tags

The inherited moment estimates and Borel--Cantelli give

    A_+= {lim_k 2^(-k) sum_(j<=2^k)psi_j=m},
    mu(A_+)=1,       H(A_+)=0.

Because every n_j is odd, translation by pi changes EVERY psi_j
to -psi_j. The translated probability mu_pi is therefore carried
by the disjoint H-null set A_- defined with limit -m. This removes
any need to select a translate after the coarse-risk constraints.

The continuous smooth-test generator limit k_infinity exists by
the summable tail in (NQR3.1). Run the inherited stationary marked
finite laws P_N, initially mu_N times a fair flag, with the fixed
Haar-reset channel J from the manuscript. Let S_N be the first
reset, and retain both the stationary path and its shifted future
W_N(a)=V_N(S_N+a). By finite-stage interlacing and the strong
Markov property, W_N has EXACTLY the H-start law Q_N^0. The reset
times are exponential with a fixed rate. Uniform future stable
characteristics give tightness of the shifted laws as well.

Take a joint subsequential limit of (stationary path, flag, S_N,
shifted future) on every compact horizon, then diagonally. The
stationary limit has marginal mu, so its paths spend zero time
outside A_+. Under a Skorokhod representation, S_N->S and the
stationary paths converge at all continuity times. For almost
every age a>0, S+a is such a continuity time, hence
W(a)=V(S+a). This equality only almost everywhere in age suffices
to transfer the zero bad-time occupation. The shifted limit has
initial H because each W_N(0) does, and its martingale identities
pass by the uniform smooth-test generator convergence. Thus it is
an actual H-start law Q_0 carried by A_+ in positive-time occupation.
Its positive-blur risks are the limits already constrained in NQR4.
Apply the same construction by translation to obtain Q_1 on A_-.

Finally set

    khat(v,w)=1_(A_+)(v) k_infinity(v,w)
                 +1_(A_+^c)(v) k_infinity(v-pi,w).

Each law spends almost every time in its own carrier, so replacing
its coefficient by khat changes none of its generator integrals.
Both laws now solve ONE common Borel increment-even stable generator
with the same H initial law and the original bounds. This gluing
occurs after the continuous-generator path limit, exactly as in
the inherited construction. No convergence through the glued Borel
coefficient is claimed.

For the fair mixture define I by the branch. Then I=1_(A_-)(V_t)
for dt times law almost every positive time. Bounded continuous
approximation on the joint (time,state) law proves R(r)->0 as
r decreases to zero, consistently with the arbitrarily slow lower
subsequences above.

## NQR6. Exact research implication and limitation

The inherited same-source segregation mechanism admits no
quantitative noisy-label modulus on its own: even a bound by any
fixed negative logarithmic power can fail in an actual common-
generator example. Thus its singularity assertion cannot be
silently substituted for OLU's quantitative spatial classifier or
NBM's sharp-family phase trace.

This is NOT a theorem that every nonkinetic segregating law has
slow resolution, nor that a faster shell construction is impossible.
The finite approximants of the two branches use different kernels;
only the limiting laws share the glued one. No common smooth
classical nearbinary field, vanishing original energy, or kinetic
spatial occupation tag is supplied. The exact target therefore
remains open. A genuine counterexample or a positive communication
proof must still address those additional interfaces.
