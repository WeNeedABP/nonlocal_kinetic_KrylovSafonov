# BSG36 — The receiving first moment pays Brier Dini cost, but not Shannon Dini cost

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** exact auxiliary-measure counterexample and scalar moment
criterion; independent audit requested. The measures below have the
common receiving velocity, finite receiver height and logarithmic phase
gap used by CBO36. They are not claimed to arise from an HSP martingale
law or a native classical sharp-failure sequence. This is not a target
counterexample or a signed-current impossibility theorem.

## 1. Exact common-rho receiver measures and phase geometry

Fix any `d>=1` and `0<sigma<2`, a compact velocity ball U, and a bounded
probability density rho supported in U. Take a unit time interval and
constant-in-time source measures. Put

    x_n=exp(-n)e_1,       n>=3,
    p_n=c/[n^2(log n)^2],       sum_(n>=3) p_n=1,
    xi_0=delta_0,
    xi_1=sum_(n>=3) p_n delta_(x_n).                       (BSG1)

Their actual model receiver measures are

    beta_0=dt delta_0(dx) rho(u)du delta_0(dh),
    beta_1=dt sum_n p_n delta_(x_n)(dx)rho(u)du delta_n(dh). (BSG2)

Thus both total masses are one, the unweighted receiving velocity is
exactly the same, and

    Q_0=0,
    Q_1=sum_n n p_n=c sum_n 1/[n(log n)^2]<infinity.        (BSG3)

For clarity one can realize the required phase gap by nonnegative
extended lower-semicontinuous fields:

    H_0(x,u)=0 on {0} times U, and infinity elsewhere;
    H_1(x,u)=n on {x_n} times U, and infinity elsewhere.    (BSG4)

Here U is taken closed. Each finite height sublevel is a finite union
of closed sets; the heights n tend to infinity as x_n tends to zero.
Both fields are therefore lower semicontinuous. The receiving heights
in BSG2 equal their own fields exactly. For any finite opposite-color
pair, the native-type kinetic metric

    d_kin((x,v),(y,w))
        =(|v-w|^8+|x-y|^(8/(1+sigma)))^(1/8)

obeys

    log_+(1/d_kin((0,v),(x_n,w))) <= n/(1+sigma)
                                      <=1+H_0+H_1.       (BSG5)

In particular the equal-velocity spatial logarithmic gap is exactly
`log(1/|x_n|)=n`. These fields only verify the geometric hypotheses;
they are not assigned the additional native PDE or HSP chronology.

## 2. Exact Gaussian observation functionals

Let K be the standard d-dimensional Gaussian density and
`K_e(z)=e^(-d)K(z/e)`. Write

    a_e(y)=K_e(y),
    b_e(y)=sum_n p_n K_e(y-x_n),
    O(e)=integral min(a_e,b_e)dy,
    B(e)=integral a_e b_e/(a_e+b_e)dy,
    S(e)=integral [(a_e+b_e)log(a_e+b_e)
                         -a_e log a_e-b_e log b_e]dy.     (BSG6)

The true masses are retained. As usual `O/2<=B<=O`.
For `T_N=sum_(n>=N)p_n`, elementary integral comparison gives

    T_N asymp 1/[N(log N)^2].                             (BSG7)

All comparison constants below are fixed, independent of e.

### Brier/min overlap has an integrable exact logarithmic-scale order

Put `e=exp(-tau)` with tau large. Use the classifier that assigns
color zero when `|y|<=exp(-tau/2)/2` and color one otherwise. All
color-one atoms with `n<=floor(tau/2)` are at distance at least
`exp(-tau/2)` from zero. A mistake for any of these atoms or the
zero-color atom therefore requires Gaussian noise of size at least
`exp(tau/2)/2`; all remaining color-one mass is at most
`T_(floor(tau/2))`. Since O is the minimum error of a binary classifier,

    O(exp(-tau)) <=T_(floor(tau/2))
                         +2P(|Z|>=exp(tau/2)/2).          (BSG8)

Changing a fixed number of endpoint indices changes no assertion.
This proves an integrable upper bound of order
`1/[tau(log tau)^2]`, including the complete Gaussian tails.

For the matching lower bound, take
`N=ceil(tau+log 2)`, so every atom with n>=N lies in the ball of radius
e/2 about zero. On `|y|<=e/2`, set

    b_tail(y)=sum_(n>=N) p_n K_e(y-x_n).

Gaussian upper and lower bounds on the unit ball give

    c_d e^(-d)<=a_e(y)<=C_d e^(-d),
    c_d T_N e^(-d)<=b_tail(y)<=C_d T_N e^(-d).          (BSG9)

For tau large, `b_tail<=a_e` on this ball. Since `b_e>=b_tail`,
integrating `min(a_e,b_e)>=b_tail` there proves `O>=c_d T_N`.
Together with BSG7--8 and `O/2<=B<=O`,

    B(exp(-tau)) asymp O(exp(-tau))
                         asymp 1/[tau(log tau)^2].         (BSG10)

In particular `integral_0^(e_0) B(e)de/e<infinity` for every e_0>0
small enough. This independently verifies CBO's conclusion for this
model without using that theorem as a black box.

### Shannon has a nonintegrable logarithmic-scale order

The homogeneous Shannon function

    Psi(a,b)=(a+b)log(a+b)-a log a-b log b

is increasing in each argument; for example `partial_b Psi=log(1+a/b)`.
Hence `Psi(a_e,b_e)>=Psi(a_e,b_tail)` on the ball in BSG9. There,

    Psi(a_e,b_tail)>=b_tail log(a_e/b_tail)
                   >=c_d T_N e^(-d)log(c_d/(C_d T_N))

for large tau. Integrating over a ball of volume comparable to e^d gives

    S(exp(-tau))>=c T_N log(1/T_N)
                         >=c/[tau log tau].                (BSG11)

There is also a matching upper bound. Normalize the combined output
mass, which is exactly two. Binary entropy is concave and depends only
on the smaller posterior probability, whose average is O(e)/2.
Jensen therefore gives

    S(e)<=2 h_bin(O(e)/2)<=O(e)log(2 exp(1)/O(e)).           (BSG12)

Using BSG10 proves `S(exp(-tau)) asymp 1/[tau log tau]`.
Consequently

    integral_0^(e_0) S(e)de/e=infinity.                    (BSG13)

The divergence is compatible with all finite receiving first moments
and the explicit same-velocity phase gap in Section 1.

## 3. Every unbounded entropy/error ratio has the same abstract limitation

The example can be adapted to any continuous symmetric concave binary
entropy h on [0,1], with h(0)=h(1)=0 and

    h(p)/p -> infinity as p decreases to zero.              (BSG14)

This includes an entropy whose rare-error factor grows only like
`log log(1/p)`. It is not specific to the Shannon logarithm.

Choose a strictly decreasing sequence T_j tending to zero so fast that

    h(T_j)/T_j >= j^2,
    L_j=1/(j^2 T_j)>=4.

Put `n_0=2`, `n_j=n_0+sum_(k<=j)L_k`, and place mass
`T_j-T_(j+1)` at `exp(-n_j)e_1` with height n_j. Put the remaining
mass `1-T_1` at `exp(-1)e_1` with height one. The zero color is unchanged.
All source geometry from Section 1 still applies, and Tonelli yields

    sum_j (T_j-T_(j+1))n_j
       =n_0 T_1+sum_j L_j T_j
       =n_0 T_1+sum_j 1/j^2<infinity.                      (BSG15)

For `n_(j-1)+1<=tau<=n_j-1`, the unresolved atoms of total mass T_j
lie within `exp(-tau-1)` of zero. The Gaussian-ball argument used in
BSG9 now gives a lower observed entropy of `c h(T_j)`. To see that
its constants are harmless, the rare posterior probability is between
fixed positive multiples of T_j; concavity, h(0)=0 and symmetry give
the corresponding fixed-multiple lower comparison for h. The homogeneous
perspective `(a+b)h(b/(a+b))` is increasing in each mass, by concavity
and its zero endpoint values, so the other color-one atoms can again
be discarded only for this lower bound.

These time-scale intervals are disjoint and have length at least L_j/2.
Thus the logarithmic-scale entropy integral is at least

    c sum_j L_j h(T_j)
       =c sum_j h(T_j)/(j^2 T_j)=infinity.                (BSG16)

CBO's Brier/min-overlap integral remains finite by BSG15. Therefore
finite receiving first moment and the geometric gap alone cannot
uniformly pay any entropy with the unbounded rare-error ratio BSG14.
Additional native dynamical structure could still pay its signed current;
this scalar argument does not rule that out.

## 4. A precise extra moment that would suffice for Shannon

No extra moment is assumed in BRR, RLE or CBO. If, as a separate premise,
the actual receiver measures had

    integral h log(2+h) beta_i<infinity,

then the CBO tail proof would give
`integral_0^infinity O(e_0 exp(-tau))log(2+tau)dtau<infinity`,
provided also
`E[log_+|Z| log(2+log_+|Z|)]<infinity` for the observation noise.
Indeed apply weighted layer cake to the two true height tails and
the true log-noise tail in CBO15.

For total output mass M, the Bernoulli variational inequality

    M h_bin(q)<=a M q+M log(1+exp(-a))

with `q=O/M` and `a=2log(2+tau)` then pays the Shannon integral.
Gaussian and Student noises satisfy the displayed noise premise.
This records the missing moment explicitly rather than imposing it
on the target or silently changing the reservoir.

The immediate research use is consequently to keep the Brier loss in a
`C B/e` signed-current estimate, or to prove an additional genuinely
native cancellation. Merely replacing its scalar loss by a more slowly
diverging entropy does not follow from the new first-moment source.
