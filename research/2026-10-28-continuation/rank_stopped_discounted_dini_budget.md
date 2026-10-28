# Conditional Dini budgets at stopping times before the sharp-profile limit

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: proved finite-alpha refinement of SCL3; audit requested.
This retains the actual supermartingale and conditional receiver budget.
It does not assert a new limiting conditional law or a receiver trace.

## SDD1. Actual filtered setup and the optional conditional cost

Use the finite-alpha sharp-failure setup of SCL1--SCL3, with a>0,
p=1+sigma, the common deterministic receiver field m_a(t,x), and
delta_0=m_a, delta_1=1-m_a. Let two tagged processes, with tags fixed
to zero and one, be carried on one filtered probability space such that
the individual live-defect processes S^i remain nonnegative
supermartingales and their compensated receiver identities remain
valid in this filtration. Independent tagged copies with their joint
filtration meet this condition. An arbitrary noncoadapted path coupling
is NOT asserted to meet it.

Let tau<=T be a stopping time in this common filtration. The conditional
receiver estimate SCL3.2, applied in that filtration, gives

    E[int_tau^T W(V^i_t) delta_i(t,X^i_t)dt | F_tau]
                                                      <= C S^i_tau. (SDD1.1)

All discount factors have been absorbed into C, depending on the fixed
T and the extracted finite channel. Define

    B_tau=(S^0_tau+S^1_tau)/a.

Choose regular conditional future path laws given F_tau. For a fixed
history their weighted tagged spatial occupations are finite measures
nu_i^tau(dt,dx) on (tau,T) x R^d, with total combined mass at most 2T.
Every same-time subcoupling gamma of these two conditional measures
satisfies

    int F_a(log_+(1/|x-y|)) dgamma <= C(T+B_tau),           (SDD1.2)
    F_a(L)=(1-exp(-aL/p))/a.

Proof: integrate SCL1.2 against gamma and pay its two marginal receiver
defects by (SDD1.1). This argument is pointwise in the conditioned
history and applies to every subcoupling; it needs no measurable
selection of an optimal coupling. Conditioning makes tau a fixed time
parameter, so all subsequent couplings still preserve physical time.

## SDD2. Discounted simultaneous dyadic impurity

For any fixed grid shift theta use LDB2's dyadic impurity E_n^tau(theta)
for these conditional measures. The same finite bottom-up matching
constructs gamma_N with

    gamma_N(Q x Q)=min(mu_0^tau(t,Q),mu_1^tau(t,Q))

at every level n<=N. Set c=log(2)/p. For a pair with D common levels,
LDB2.3 implies D<=C_d+L/log(2), where L=log_+(1/|x-y|).
The elementary decreasing-function estimate gives

    sum_(n=0)^(D-1) exp(-acn)
       <=1+int_0^D exp(-acu)du
       <=C_d+(p/log(2)) F_a(L).                            (SDD2.1)

The last inequality splits the integration interval into length C_d
and length L/log(2), and bounds the first part by C_d. On the diagonal
use the corresponding infinite geometric series; (SDD2.1) still holds
since F_a(infinity)=1/a.

Integrating (SDD2.1) against gamma_N, using (SDD1.2), and then increasing
N proves, uniformly in theta,

    sum_(n>=0) exp(-a n log(2)/p) E_n^tau(theta)
                                               <= C(T+B_tau). (SDD2.2)

In particular, for each fixed K<infinity, the UNDISCOUNTED impurity sum
over n<=K/a is at most C_K(T+B_tau). The constants do not depend on a
in the bounded alpha range of SCL1.

## SDD3. A conditional near-Dini estimate down to exponential scales

Under the conditional finite prior, observe the original spatial state
with independent noise X+hG, where E log(2+|G|_1)<infinity. Let R_tau(h)
be its unnormalized binary Bayes risk, with physical time observed.
The random-grid proof of LDB3/LDN gives

    int_0^1 h^(a/(2p)) R_tau(h) dh/h
                  <= C [T(1+E log(2+|G|_1))+B_tau].        (SDD3.1)

Indeed, on h in (4^(-(n+1)),4^(-n)], h^(a/(2p)) is at most
exp(-a n log(2)/p). This pays the majority-error part by (SDD2.2).
The grid-boundary part is bounded by its unweighted sum, which LDN1
pays with the logarithmic noise moment.

Consequently, for each fixed K>0,

    int_(exp(-K/a))^1 R_tau(h) dh/h
         <= exp(K/(2p)) C[T(1+E log(2+|G|_1))+B_tau].       (SDD3.2)

The same proof allows DDD1's dependent displacements with a conditional
integrable logarithmic envelope in place of the noise. Thus there is
an ACTUAL conditional, stopping-time, truncated Dini budget on every
history for which B_tau is bounded. This is stronger than retaining
only its unconditional first moment, but it remains a finite-alpha
statement. It does not pass through disintegration under weak limits
without retaining the conditional measures or an adequate compactness
argument.

## SDD4. Good live-budget histories and their exit probability

The sum S^0+S^1 is a nonnegative supermartingale. For L>0, the conditional
maximal inequality after tau gives

    P(sup_(tau<=t<=T) (S^0_t+S^1_t)/a >= L | F_tau)
                                                        <= B_tau/L. (SDD4.1)

In particular on {B_tau<=R}, the conditional chance of leaving the
live-budget level L is at most R/L, and (SDD3.1)--(SDD3.2) have constants
bounded by C(T+R), apart from the stated noise/envelope moment. If
E(S^0_0+S^1_0)<=C_0 a, optional sampling and Markov's inequality give

    P(B_tau>R)<=C_0/R.                                    (SDD4.2)

Thus sufficiently large fixed R leaves a positive-probability good
event uniformly in a. Restricting the law to any positive event in
F_tau preserves its subsequent martingale identities; conditioning on
future nonexit would not have that property and is not performed here.

## SDD5. Exact distinction from a spatial excessive potential

S^i controls the actual LIVE phase defect |b_a(t,X^i_t,V^i_t)-i|.
Its receiver estimate controls delta_i(t,X^i_t) integrated against
dt W(V^i_t), conditionally after any permitted stopping time. The
spatial separating potentials LSPT are built from those occupation
measures. Neither construction identifies their pointwise value along
a path with S^i/a, nor proves that such values form a supermartingale.

Consequently (SDD4.1) is a live-defect-level exit bound. It is not a
bound for exiting a spatial-potential core at a selected jump receiver
or at a pair-crossing time. Forcing an actual encounter would require
an additional estimate comparing those selected receivers or singular
time traces with the conditional occupations paid in (SDD1.1). No such
comparison is proved here. The unrestricted Holder target remains open.

Dependencies: SCL1.2 and SCL3.1--SCL3.2 in
`../2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md`;
LDB2 finite hierarchy; LDN1 logarithmic-noise boundary estimate;
DDD1 for the optional dependent-map variant.
