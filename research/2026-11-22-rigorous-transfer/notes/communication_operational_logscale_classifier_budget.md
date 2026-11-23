# A logarithmic observation budget for the entire operational base

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **OLC35**.
Status: **proved corollary of TAR35 and the exact native modulus;
independent audit requested**.

TAR35 controls original, unscaled heights averaged over one common
true-exit velocity ball on the ENTIRE operational occupation. This
produces a common scalar classifier of the literal calendar time and
position, with an integrated logarithmic observation-error budget.
Paused calendar-time atoms are included. The argument does not replace
the original field by a noisy observation or identify any projected
coefficient row.

## 1. Exact inputs and order of limits

Use TAR35,
`communication_full_exit_height_operational_receivers.md`, exact blob
`2f43706812ae8805c856dad27914eac436af7321`. Its two actual finite
operational spacetime measures are m_0,m_1, with masses M_0,M_1,
terminal own-height budgets K_0,K_1, and a common true-exit receiving
probability density psi_U on a fixed bounded velocity ball U. On their
fixed compact spacetime base Q,

    int m_i(dt,dx) int psi_U(u) F_i(t,x,u) du <= C_R K_i.       (OL1)

This is the original receiving F_i, including its full tail. At the
fixed native exponent alpha>0 and classical stage j,

    alpha F_i = i+(1-2i) W_j+B_i+E_j,
    B_i >= -c_0 alpha,        E_j >= 0.                       (OL2)

The exact native W has the MAP29 asynchronous modulus used in TAR35,
while |W_j-W|<=delta_j on the fixed receiving box. Consequently, for
all z=(t,x), z'=(s,y) in Q and each common u in U,

    |W_j(t,x,u)-W_j(s,y,u)|
        <= (1+C_s alpha) D_R(z,z')^alpha+2 delta_j,          (OL3)

where D_R is TAR's explicit continuous base distance. For Euclidean
|z-z'|<=1, there is a fixed C_D>=1 such that

    D_R(z,z') <= C_D |z-z'|^kappa,
    kappa=1/(1+sigma).                                      (OL4)

Indeed the time exponent 1/sigma is larger than kappa, and every
term in TAR's D_R has the indicated upper bound on a fixed box.
Constants below may depend on this fixed box and U, the fixed tuple,
and the chosen observation noise, but not on alpha, j, the physical
mesh, or the auxiliary observation length.

At fixed alpha take the classical and finite-law errors small enough
that delta_j<=alpha and all TAR budgets hold with their displayed
finite-stage error. Ultimately remove those errors first, before
letting alpha tend to zero. No diagonal derivative bound is used.

## 2. A single classifier on the actual spacetime base

Define

    Theta_j(t,x)=int psi_U(u) W_j(t,x,u) du,
    theta_j=clip_[0,1](Theta_j),
    e_0=theta_j,        e_1=1-theta_j.                        (OL5)

Averaging OL2 and using the lower bound on B_i gives pointwise

    e_i(t,x) <= alpha int psi_U(u) F_i(t,x,u) du+c_0 alpha.

For i=0 this follows from Theta_j<=alpha mean_U F_0+c_0 alpha;
for i=1 use 1-Theta_j<=alpha mean_U F_1+c_0 alpha. Clipping cannot
increase either own error. Hence

    E_own := int e_0 dm_0+int e_1 dm_1
        <= alpha [C_R(K_0+K_1)+c_0(M_0+M_1)].               (OL6)

The original fields may be unbounded outside the fixed receiver box;
only the complete original receiver average in OL1 is used here.

Averaging OL3 and applying the 1-Lipschitz clipping operation shows
that theta_j has the same modulus. With

    C_m=C_s+log C_D,

we may bound it on Euclidean distances r<=1 by

    |theta_j(z)-theta_j(z')|
        <= exp(C_m alpha) r^(kappa alpha)+2 delta_j.         (OL7)

Here 1+C_s alpha<=exp(C_s alpha); take C_s nonnegative as in MAP29.

## 3. Separation of the good classifier levels

Set b=kappa/16, take alpha<=1/16, and let 1<=zeta<=1/alpha.
The two closed good sets in Q are

    E_0(zeta)={theta_j<=b alpha zeta},
    E_1(zeta)={theta_j>=1-b alpha zeta}.                     (OL8)

For points in these opposite sets, OL7 gives, whenever their
Euclidean distance r is at most one,

    1-2b alpha zeta-2delta_j
        <=exp(C_m alpha)r^(kappa alpha).

Since 2b alpha zeta+2delta_j<=1/4 and
-log(1-s)<=2s for 0<=s<=1/2,

    log(1/r) <= C_m/kappa+(4b/kappa)zeta
                                    +4delta_j/(kappa alpha)
               <= (C_m+4)/kappa+zeta/4.

Thus, including the case r>1, there is a fixed c_*>0 such that

    dist(E_0(zeta),E_1(zeta)) >= c_* exp(-zeta/4).            (OL9)

If one of the sets is empty, the following classification estimate
is still valid by using the other label whenever its set is nonempty;
its missing class has already been counted as an own-error outlier.
If both are empty use either constant classifier.

## 4. Actual observation and its Bayes error

Let Z be an independent random vector in R^(1+d) with
E|Z|^beta<infinity for some beta>0. Observe the actual spacetime base
through

    Y_epsilon=(t,x)+epsilon Z.                               (OL10)

No PDE is evaluated at Y_epsilon. In particular the noise need not
stay in Q. For the finite labeled measures m_0,m_1 define the
unnormalized Bayes classification error

    Risk(epsilon)=inf_phi sum_(i=0,1)
       int m_i(dz) P(phi(z+epsilon Z)!=i),                   (OL11)

where phi ranges over Borel {0,1}-valued rules. If the convolved
measures have densities, this equals the integral of their pointwise
minimum; the decision-rule definition does not require densities or
normalizing m_0,m_1 to probability measures.

Use the nearest-good-set decision rule for OL8, with deterministic
tie breaking. For a point in its own E_i(zeta), an error requires
|epsilon Z| at least half the separation in OL9. With

    epsilon=exp(-zeta),

Markov's inequality gives

    Risk(exp(-zeta))
       <=m_0{e_0>b alpha zeta}+m_1{e_1>b alpha zeta}
          +C (M_0+M_1) exp(-3 beta zeta/4).                 (OL12)

This construction applies to the exact pooled operational measures,
including their calendar-time atoms. It only reads the actual base
point before adding the declared independent observation noise.

## 5. Integrated logarithmic budget

Integrating OL12 and applying the layer-cake identity yields

    int_1^(1/alpha) Risk(exp(-zeta)) d zeta
       <= E_own/(b alpha)+C(M_0+M_1)
       <= (C_R/b)(K_0+K_1)+C'(M_0+M_1).                    (OL13)

For example, for every L>=1 with 2L<=1/alpha, some observation scale
zeta in [L,2L] satisfies

    Risk(exp(-zeta))
       <= [(C_R/b)(K_0+K_1)+C'(M_0+M_1)]/L.                (OL14)

If Z is a standard Gaussian, Bayes error is nondecreasing with its
noise amplitude: a larger Gaussian observation is a smaller one
followed by independent additional Gaussian noise, and randomized
postprocessing cannot improve the optimal classification error.
Therefore one may choose the particular scale exp(-2L) in OL14.

For NHC's uniformly bounded terminal-height and natural-clock
budgets, the right side of OL13 is structural at the declared fixed
radii. The same conclusion applies to CHK's identified common family
and to DAH's drift-augmented laws, since their true terminal-height
and full receiving premises are unchanged.

## 6. Scope and remaining obligation

This is the standard logarithmic level-separation argument applied to
TAR's new ENTIRE operational base. Its content beyond the earlier
ordinary-physical-time classifiers is that the full unscaled receiving
height controls the paused auxiliary occupation and its literal
calendar atoms as well.

OL13 pays classification uncertainty after a spacetime observation.
It does not pay the difference between the original field and its
observation posterior, identify a receiver-conditioned coefficient,
prove a spatial density, or give a lower common component. The
positive communication or exact entropy-current comparison remains
unresolved.
