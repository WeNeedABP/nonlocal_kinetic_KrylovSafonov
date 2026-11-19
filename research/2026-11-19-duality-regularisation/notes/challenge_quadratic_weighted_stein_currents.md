# Quadratic weighted Stein currents under arbitrary observation

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary covariance lemma, correct-carrier bridge budgets, and an exact base-mass Brier identity. No positive physical entropy face or unrestricted spatial-overlap theorem is asserted.

## W1. Antecedents and the distinction from forward entropy

The complete inherited EWB note `research/2026-10-30-second-window/root_endpoint_weighted_bridge_flux.md`, blob `816b4fbec12fe4f69799c8a035574a5f46948465`, already proves the exact endpoint-weighted Stein current and its quadratic energy. In its normalized coordinates,

    -d/dt Var_p(P_t b) = int |grad P_t b|_tau^2 p,
    int_0^1 int p_s |grad h_s|_tau^2 ds = Var_p(b).       (W1)

Its separate weighted-carrier estimate instead pays `int |grad h|^2/h` by the forward entropy of b. Those are different budgets. WIC, blob `f42941a059ff41fe78c6843cff2ccc7011efd449`, retains the extra weighted current in the actual increment-current equation. Both source notes were read completely. The Stein generator is the inherited reversible one

    L=(1/(2p))div(p tau grad)
      =(1/2)tau:D^2-(1/2)z.grad,
    p=f gamma,  0<a<=f<=b<infinity,
    lambda I<=tau<=Lambda I.                            (W2)

The new ingredient below is a covariance estimate uniform over **every observation channel**, including a channel with a very irregular posterior. It pays a squared-feature current in that feature's own carrier by the unweighted Dirichlet energy of its square root. Thus the estimate does not require a uniform conditional covariance bound and does not replace reverse entropy by forward entropy.

## W2. A uniform observation lemma

Let W have a probability density which is bounded above and below by fixed positive multiples of the centered Gaussian of covariance v I, v>0. Let O be ANY Markov observation of W, possibly with additional independent randomness. Write T for conditional expectation given O. For any real h in the weighted Gaussian form domain, put

    V_h=Var(h),  D_h=E|grad_W h|^2.

Then

    E |Cov(W,h|O)|^2 <= C v [V_h+v D_h],                (W3)

and the stronger, correctly weighted squared-feature estimate is

    E { |Cov(W,h^2|O)|^2 / T(h^2) }
                         <= C v [V_h+v D_h].           (W4)

The quotient is zero where T(h^2)=0. A vector covariance is measured in the Euclidean norm. The constants depend only on dimension and the two Gaussian comparison constants; they are independent of O and its likelihood ratios. Truncation gives W4 for unbounded h whenever the right side is finite; bounded h is sufficient for all applications here.

Here are full proofs. Set f=h-Eh, F=T W, and Z=T|W|^2. The random variables

    |W|^2/v,  |F|^2/v,  Z/v

have uniformly bounded exponential moments at some fixed positive exponent. For F and Z this follows by conditional Jensen from the Gaussian comparison for W. The entropy variational inequality therefore gives

    E |W|^2 f^2 <= C v [Ent(f^2)+E f^2],
    E Z T(f^2) <= C v [Ent(T(f^2))+E f^2],
    E |F|^2 T(f^2) <= C v [Ent(T(f^2))+E f^2].          (W5)

Entropy here means `Ent(Y)=E[Y log(Y/EY)]`. Jensen yields `Ent(T(f^2))<=Ent(f^2)`. Bounded comparison with the Gaussian gives the logarithmic Sobolev inequality

    Ent(f^2)<=C v E|grad f|^2.                          (W6)

One can obtain this directly, without differentiating the density: use the variational formula `Ent_p(f^2)=inf_c int [f^2 log(f^2/c)-f^2+c]dp`, bound the nonnegative integrand by its Gaussian multiple, apply the Gaussian logarithmic Sobolev inequality, and compare the gradient integrals back to p. All steps hold for the form closure.

For W3,

    Cov(W,h|O)=T(W f)-F T f.

Conditional Jensen bounds the first squared term by `E|W|^2 f^2`, and the second by `E|F|^2 T(f^2)`. Apply W5-W6.

For W4 let m=T h. Since T(W-F)=0,

    Cov(W,h^2|O)=T[(W-F)(h-m)(h+m)],
    T(h+m)^2=T h^2+3m^2<=4T h^2.

Conditional Cauchy-Schwarz consequently proves

    |Cov(W,h^2|O)|^2/T h^2
                 <=4 T[|W-F|^2(h-T h)^2].             (W7)

Replace h-T h by f-T f and use `(x-y)^2<=2x^2+2y^2`. The expectation on the right is bounded by a fixed multiple of the sum of

    E|W|^2 f^2,
    E Z (T f)^2,
    E|F|^2 T(f^2),
    E|F|^2 (T f)^2.

The second and fourth are bounded by W5 because `(T f)^2<=T(f^2)`. W5-W6 complete W4. In particular, no conditional log-Sobolev inequality was used: that would generally be an unjustified assumption on the observation.

## W3. Full-fraction integration on the actual bridge

Condition on one actual incoming history j and common clock mark q. Its original Gaussian variance Q_j satisfies `c q<=Q_j<=C q`. At fraction s in (0,1), the centered bridge increment W_s has density

    p_(j,s)(w)=(Q_j s)^(-d/2)p_j(w/sqrt(Q_j s)).

For an endpoint weight b_j, set

    H_t=P_t b_j,  h_s(w)=H_(-log s)(w/sqrt(Q_j s)),
    C_(j,s)(w)=Q_j tau_j(w/sqrt(Q_j s)).

Let O_s be ANY observation of W_s, allowed to vary with s. W3-W4, the change of variables t=-log s, W1, and the uniform spectral gap imply

    int_0^1 E|Cov(W_s,h_s|O_s)|^2 ds/(q s^2)
                                               <=C Var_(p_j)(b_j),

    int_0^1 E{|Cov(W_s,h_s^2|O_s)|^2/T_s h_s^2}
                                  ds/(q s^2) <=C Var_(p_j)(b_j). (W8)

Indeed `q s E|grad_w h_s|^2<=C int|grad_z H_t|^2 p_j`, and the remaining variance integral is `int_0^infinity Var(P_t b_j)dt`, paid by the spectral gap. The two estimates are independent of the scale, orientation, and noise level of the observer. Changing the observer during an actual differentiation still creates its own derivative; W8 alone does not erase that derivative.

The observed ordinary weighted current is the conditional pushforward of

    J_s=p_(j,s) C_(j,s) grad_w h_s.

If p^O_s is the base observed density, conditional Jensen and W1 give

    int_0^1 int |J_s^O|^2/p_s^O do ds/q
                                               <=C Var_(p_j)(b_j). (W9)

For a squared population the current is instead a fixed numerical multiple of `p_s h_s C_s grad h_s`. With its OWN observed mass `n_s^O=p_s^O T_s h_s^2`, conditional Cauchy-Schwarz gives

    int |(p_s h_s C_s grad h_s)^O|^2/n_s^O
                         <=int p_s |C_s grad h_s|^2,

so W9 remains valid with that squared current and its own carrier. Its associated quadratic source `p_s |grad h_s|_(C_s)^2` has integrated mass

    int_0^1 int p_s |grad h_s|_(C_s)^2 ds
                                               =Var_(p_j)(b_j). (W10)

All numerical factors in a particular squared-population equation must still be retained. W8-W10 are energy bounds, not a declaration that a squared population is conservative.

These estimates survive an arbitrary finite mixture pi(dj) of actual incoming histories by the convex quadratic perspective. For example, if R_j is a within-component covariance current and n_j its carrier, then

    |int R_j dpi|^2/(int n_j dpi)<=int |R_j|^2/n_j dpi.

No normalized rare-population estimate is inserted.

## W4. Exact base-mass Brier identity and its two distinct currents

For clarity, first use endpoint weights b_(i,j), i=1,...,N, forming a probability vector at every endpoint. Thus `sum_i h_(i,j,s)=1`. Fix a linear map L, a fixed Student convolution K_ell (which may also be omitted), and Gaussian observation covariance

    S(s)=S_*+c_obs q(1-s) L L^T,  c_obs>0.

Observe the same actual current increment through `O=z_j+L W_s+N_(K_ell*G_(S(s)))`. Let n_i be its h_i-weighted observed density, p=sum_i n_i the base observed density, a_i=n_i/p, and

    D_i=(W p_s h_i)^O,   D=sum_i D_i,
    J_i=(p_s C_s grad h_i)^O,  sum_i J_i=0,
    K_i=D_i-a_i D.

The actual weighted Stein equation and the decreasing Gaussian observation give EXACTLY

    partial_s n_i=-(1/(2s))div(L D_i)
                  -(1/2)div(L J_i)
                  -(c_obs q/2)D^2:(L L^T n_i).         (W11)

The coefficient of J_i is one half. It follows by expanding
`(1/2)D^2:(C p h)-div(p C grad h)` using `div(C p)=-w p/s`.

Define

    E(s)=int p sum_i a_i^2,
    H(s)=M-E(s)=int p(1-sum_i a_i^2),
    F_L(s)=int p sum_i |L^T grad a_i|^2.

Quotient differentiation in W11 gives

    E'=(1/s)sum_i int K_i.L^T grad a_i
                   +sum_i int J_i.L^T grad a_i
                   +c_obs q F_L.                     (W12)

The Fisher sign is positive: this is an ANTI-HEAT observation identity. It is not an independently favorable physical diffusion inequality.

The exact decomposition of K_i is

    K_i=p Cov_(j|O)(T_j h_i,T_j W)
                   +int p_j^O Cov_j(W,h_i|O) dpi(j).  (W13)

The second term is paid over all fractions by W8. It is not generally zero for a terminal feature. The first is an across-history current and is not paid by an endpoint variance on a single bridge.

For the fixed Student observer, `challenge_polynomial_observer_remaining_risk_current.md`, blob `7553bcb849a8ea7e2692c7c854558ac8c62280f9`, proves

    sup_(j,O)|T_j W|^2<=C q s log(1+q s kappa),
    kappa=||L||^2/ell^2.

Since `0<=T_j h_i<=1`, the elementary inequality `E|A-EA|<=2(EA)(1-EA)` for A in [0,1] gives

    sum_i int |K_i^(history)|^2/p
                          <=C q s log(1+q s kappa) H(s). (W14)

Young's inequality in W12, followed by W8-W9, therefore yields

    (c_obs q/2)int_0^1 F_L(s)ds
      <= E(1)-E(0)
        +(C/c_obs)int_0^1 log(1+q s kappa) H(s) ds/s
        +(C/c_obs)int sum_i Var_(p_j)(b_(i,j)) dpi(j). (W15)

All endpoints are the actual weighted endpoint traces. W15 can first be proved on compact fraction intervals with positive regularization, then passed by the nonnegative energy bounds. It is uniform in incoming-history mixtures and in small feature masses.

## W5. What reverse capacity pays, and what it does not

For a,b in [0,1], the reverse entropy debit

    d(a|b)=b-a-a log(b/a)=a Phi(b/a)

satisfies

    (b-a)^2<=2 d(a|b).                                (W16)

This is the uniform convexity of x log x on [0,1], with the usual lower semicontinuous endpoint conventions. Hence for a deterministic incoming a_j,

    Var(b_j)<=E(b_j-a_j)^2<=2 E d(a_j|b_j).             (W17)

The native ZDH source `research/2026-11-19-morning-continuation/notes/native_zero_birth_drift_preserving_exponential_history.md`, blob `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, pays the sum of these actual mark debits. Consequently W8-W10 pay a local feature's bridge correction by that capacity. However, its interpolation starts from `E[b_j|incoming history]`, not necessarily from the actual incoming feature a_j. The source/frame difference must not be discarded.

There is a second legitimate payment: for a fixed terminal target tau, use the actual conditional martingale

    M_i^tau(u)=E[b_i(tau)|operational past at u, complete clock].

Its interpolation on each original mark is the corresponding conditional Stein semigroup. The sum of the conditional endpoint variances in W8-W10 is bounded by the total L2 martingale bracket, and hence by

    E|b_i(tau)-I_i|^2,                               (W18)

for any initial-past-measurable comparison I_i. This assertion is about a martingale under the **conditional-clock law**, averaged back over the actual clocks. It does not assert that the original predictable compensator is unchanged after revealing the entire clock. Extra martingale randomness, if present, only makes the full bracket larger than the part assigned to these bridges.

When terminal target is tau=t(u)+r, the transport characteristic `partial_u-b(u)partial_r` keeps tau fixed. On an unweighted finite rectangle the change of variables r to tau has Jacobian one, so integrating W18 over terminal targets charges the actual bracket once for each target. Equivalently, a bound uniform in a fixed lag r costs a factor R upon integration over `0<r<R`. It is NOT repeated with logarithmic measure unless an additional `dr/r` is introduced. No such singular weighting is paid by W18 alone.

For ZDH's two features one can form the simplex

    b=(g_0,g_1,1+delta-g_0-g_1)/(1+delta),
    delta=exp(-kappa_native s_alpha).

Its terminal fidelity to the initial color vertex is O(native_theta*tau)+the stated small native errors, by the original own-birth persistence and `g_0+g_1<=1+delta`. This gives a bounded base carrier for W12. It does NOT make its full three-class Brier risk vanish at the fine spatial face: the residual class can have mass O(native_theta*tau). Only the native 0-1 cross feature has the sharper product separation. A homogeneous two-feature functional, or an exact subtraction of the residual contribution, must retain its own carrier and source. W4 and W9 provide correct-carrier ingredients for a squared square-root-martingale construction, but no final physical rectangle is completed here.

## W6. Exact surviving obligations

The squared-feature covariance estimate W4, its full bridge budget W8, and the corresponding J/source bounds W9-W10 avoid forward-entropy loss and conditional-posterior assumptions. The across-history increment current, the physical entropy faces, any moving Student convolution, and the same-target conditional-clock chronology must still be assembled with their actual signs. A terminal family is not a license to replace the original law or its spatial classifier by fresh priors at each lag.

In particular, neither base-mass Brier impurity nor reverse-entropy capacity alone supplies the positive fine-face estimate needed for the unrestricted theorem. The target remains unresolved.
