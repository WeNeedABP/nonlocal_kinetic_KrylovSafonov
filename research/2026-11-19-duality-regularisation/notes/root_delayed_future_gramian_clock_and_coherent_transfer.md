# Delayed future-Gramian clocks and coherent-feature transfer

Date: 2026-11-19. Author: `/root`.
Status: new auxiliary theorem; independent audit requested. All source testing uses the original marked-past filtration. No unrestricted communication or Hölder theorem is claimed.

## 1. Original process and declared observation

Let `sigma=2a`, `0<a<1`. Keep the actual independent Poisson clock of the original stable-comparable Gaussian-tilt marking, with deterministic intensity

    dt nu(dq),       nu(dq)=c_nu q^(-1-a)dq.

The auxiliary Stein bridges and original physical history are unchanged. Write `D_u=(u I_d,I_d)^T` and, for a fixed lag r>0,

    Gamma_(t,r)=integral_(t,t+r] D_(t+r-s)D_(t+r-s)^T dS_s.
                                                               (D1)

The current mark at t is NOT included in D1. For a fixed Gaussian amplitude b>0 define the future leverage

    ell_(t,r)=||D_r^T (b Gamma_(t,r))^(-1) D_r||.                  (D2)

The clock is scalar, so the matrix inside the norm is a scalar multiple of the identity. The Gramian is positive definite almost surely. We prove all negative-moment bounds actually used below.

This is the future leverage for the full-phase Gaussian observer

    M_r Z_current + Gaussian with heat covariance
             b[q(1-s)D_rD_r^T+Gamma_(t,r)],
    M_r(x,v)=(x+rv,v).

Actual covariance is twice the displayed heat covariance. At current fraction s, the complete Gaussian-history remainder is bounded by the weight

    k_(t,r)(q,s)=min(1,q s ell_(t,r))/s.                         (D3)

Its fraction integral is exactly

    Psi(q ell),       Psi(x)=x for 0<=x<=1,
                              1+log x for x>1.                (D4)

The theorem concerns this positive upper carrier. Constants in the Gaussian current comparison can be absorbed by a fixed structural factor in ell without altering any assertion.

For the profile transfer, assume the actual original resource

    M_t=W(t,X_t,V_t) is a true L2 martingale on [0,H],
    I is its retained initial bit,
    delta=E|clip_[0,1] M_H-I|,
    eta=||dist(M_H,[0,1])||_2.                                (D5)

The native hypotheses give delta<=C_H alpha and eta<=C_H alpha. These are the same resources as PST, blob `3bbea01809952f61915f6758eaa86d7ff5164f93`, and the quantitative Palm classifier, `0962ea5bcd74e03339553d9e16c45013a9ecc175`. The latter source and its full PST input were read completely. Fixed-stage residual drift and true source-box exits are passed in the declared classical-index-first order at fixed alpha, r and b. No conditional-clock martingale claim is made.

## 2. Two separated future intervals control every needed inverse moment

Partition physical t into blocks of length r/8. For a block with left endpoint u, use the two fixed intervals

    J1=[u+r/4,u+3r/8],
    J2=[u+3r/4,u+7r/8].

For EVERY t in [u,u+r/8], both intervals lie strictly after t and before t+r. The normalized slopes `(t+r-s)/r` range in two compact intervals separated by at least 1/4. Consequently there is a numerical c>0 such that, for every phase vector (xi,zeta),

    (xi,zeta)^T Gamma_(t,r)(xi,zeta)
       >=c min(S(J1),S(J2)) [r^2|xi|^2+|zeta|^2].              (D6)

Indeed each interval contributes its clock mass times the infimum of `|r l xi+zeta|^2` over its slope interval. For any two slopes in the separated intervals, the map `(r xi,zeta)->(l1 r xi+zeta,l2 r xi+zeta)` has a uniformly bounded inverse. Summing the two infima therefore controls the displayed norm.

It follows that

    ell_(t,r)<=C b^(-1) r^(-1/a) Y_u,
    Y_u=max[(S(J1)/r^(1/a))^(-1),(S(J2)/r^(1/a))^(-1)].
                                                               (D7)

Every positive moment of Y_u is finite, uniformly in u and r. For completeness, a positive a-stable variable Z with Laplace transform `exp(-kappa lambda^a)` satisfies, for every p>0,

    E Z^(-p)
      =Gamma(p)^(-1) integral_0^infinity
                         lambda^(p-1) exp(-kappa lambda^a)dlambda
      =Gamma(p/a)/(a Gamma(p)) kappa^(-p/a).                    (D8)

The interval clocks have the fixed normalized law with length 1/8, and a union bound or the inequality max(x,y)^p<=x^p+y^p proves the assertion. They are independent of the Poisson marks in the current block.

The global scaling also gives

    ell_(t,r) has law b^(-1) r^(-1/a) ellhat,
    E ellhat^p<infinity for every p>0.                         (D9)

This concerns the clock alone. It does not condition the original native source inequality on that clock.

## 3. Mean and variance of the full delayed clock

For 0<r<=T and H>=T+r set

    A_r=sum_(t_j<=T) Psi(q_j ell_(t_j,r)).                     (D10)

This positive sum uses EVERY actual clock mark. It is finite in L2. More precisely,

    m_r=E A_r = C_1 (T/r) b^(-a),
    Var(A_r)<=C_2 (T/r)[b^(-a)+b^(-2a)],                      (D11)

where the finite positive constants depend only on a and the clock normalization.

For the mean, the inserted current mark is independent of the future Gramian. Campbell's formula and D9 apply. The exact radial integral is

    integral_0^infinity Psi(x) x^(-1-a)dx
         =1/[a^2(1-a)].                                     (D12)

Thus C_1=c_nu E ellhat^a/[a^2(1-a)]. This computation is over the full clock-size range.

Here is a variance proof that does not falsely call A_r a Poisson integral with a deterministic weight. On a current block B with left endpoint u, D7 and monotonicity of Psi bound its contribution A_B by

    B_u=sum_(t_j in B) Psi(C b^(-1)r^(-1/a)Y_u q_j).

Condition on Y_u. It is independent of the current block. For every integer k>=1 the kth Poisson cumulant of B_u is at most

    C_k b^(-a) Y_u^a,

because the block length is at most r/8 and

    integral_0^infinity Psi(x)^k x^(-1-a)dx<infinity.

At zero k>a; at infinity only a logarithmic power remains. In particular, after averaging Y_u,

    E A_B^2<=E B_u^2<=C[b^(-a)+b^(-2a)].                       (D13)

Each actual A_B is a measurable function of the scalar clock on the interval from the left endpoint of B through the right endpoint plus r. Two such block variables are independent whenever their block indices differ by at least nine. Therefore only a uniformly bounded number of covariances per block can be nonzero. Cauchy–Schwarz and D13 bound their absolute values. There are at most `8T/r+1<=9T/r` blocks because r<=T. This proves D11.

The last block may be shorter and may have a larger unused future interval; neither changes the upper bound. Clock observations at deterministic interval endpoints have probability zero, so the choice of open or closed endpoints is immaterial.

## 4. Delaying the weights makes them adapted for the original profile

Place the SAME weight `Psi(q_j ell_(t_j,r))` at physical time `tau_j=t_j+r`. Its entire future-Gramian information is known by tau_j. The resulting positive finite-variation source is adapted in the honest original marked-past filtration and has total mass A_r through H.

Optional postvalue testing of D5 gives

    E sum_(t_j<=T) Psi(q_j ell_(t_j,r)) |M_(t_j+r)-I|
                         <=E[|M_H-I| A_r].                    (D14)

First retain a finite original mark selection. At each delayed stopping time multiply the martingale identity by its known nonnegative weight and by `sgn(M_tau-I)`, then sum. Increasing original mark selections recover the full positive left side. The L2 bounds in D5 and D11 justify the right side and localization. The law itself is never replaced by a truncated law.

Put `chi=|clip M_H-I|` and `D=dist(M_H,[0,1])`. Binary I gives the exact decomposition `|M_H-I|=chi+D`. Since `0<=chi<=1`,

    E[|M_H-I|A_r]
       <=delta m_r+sqrt(delta Var A_r)
                              +eta sqrt(m_r^2+Var A_r).       (D15)

No independence of terminal profile error and clock is required. Combining D11 and D15 with the native delta,eta bounds, for sufficiently small alpha,

    E sum Psi(q_j ell_(t_j,r)) |M_(t_j+r)-I|
       <=C_H {alpha (T/r)b^(-a)
          +sqrt[alpha (T/r)(b^(-a)+b^(-2a))]}.                 (D16)

Thus the full random-future leverage carrier is paid by the original martingale resource. It is stronger input than a bounded exponential-feature source alone.

## 5. Coherent two-feature risk

Use original ZDH fields and a fixed feature parameter vartheta>0,

    g_i=exp[-(vartheta/alpha) F_i],
    0<=g_i<=1,       g_0+g_1<=1+delta_sep<=2,
    F_i=i+(1-2i)W+G_i+E,  G_i>=-c0 alpha, E>=0.

For small alpha, the pointwise inequality proved in N13 of the quoted Palm source is

    g_(1-I)<=4|W-I|+exp[-vartheta/(2alpha)].                   (D17)

At each declared current fraction let `H_i=E[sqrt(g_i(t+r))|operational past,complete clock]`, and observe its squared population through the SAME full-phase Gaussian channel. Denote the homogeneous Brier risk by E_coh and the immutable original-bit Brier risk under that channel and complete clock by R_I.

The binary Bayes decision has error at most twice R_I. Conditional Jensen and the same independent observation noise as in N14 give

    E_coh <= 2(1+delta_sep) R_I
                      +E[g_(1-I)(t+r)|declared averaged history]. (D18)

This is a comparison after integration over the declared observation; the last notation records its history average, not a pointwise outputwise posterior bound. In particular one may always use the coefficient four on R_I. Every inequality is conditional on the clock only for defining the observer and terminal conditional martingale; D14–D16 are applied after averaging back.

Since D4 integrates the upper current-fraction weight, D16–D18 imply the following precise additive coherent-transfer debit over any age range `0<epsilon<R<=T`:

    integral_epsilon^R dr E sum_(t_j<=T) int_0^1
          k_(t_j,r)(q_j,s) [wrong-feature upper bound] ds

      <= C_H T b^(-a)
                 [alpha+exp(-vartheta/(2alpha))] log(R/epsilon)
         +C_H sqrt(alpha T R)[b^(-a)+b^(-2a)]^(1/2).           (D19)

Equivalently, the integrated coherent Brier risk is at most four times the corresponding immutable-bit risk plus the right side of D19. The proof does not replace the actual observer by a spatial-only channel or discard a current remainder.

For one band [h,2h], D19 gives the sharper recorded form

    C_H T b^(-a)[alpha+exp(-vartheta/(2alpha))]
       +C_H sqrt(alpha T h)[b^(-a)+b^(-2a)]^(1/2).             (D20)

At the native polynomial fine scale `epsilon=alpha^K`, for every fixed K,R,b,vartheta, the right side of D19 tends to zero as alpha decreases, after the classical-index limit. This is a WHOLE-AGE transfer; it does not repeat an order-vartheta loss at every logarithmic scale.

## 6. Risk-log costs and scope

If a pure-Gaussian history estimate uses the concave function `Phi(x)=x log(e M0/x)` with a fixed upper population bound M0, the total weight over [epsilon,R] is

    W=C_1 T b^(-a) log(R/epsilon).

Jensen bounds its integrated cost by `W Phi(B/W)` whenever B is a valid integrated risk bound, with the evident normalization of Phi if its argument is a mass rather than a probability. More explicitly, if each risk lies in [0,M0], then

    integral Phi(risk) dmu
          <=B log(e M0 W/B),      B=integral risk dmu.

This records the total carrier rather than treating it as a probability measure. A vanishing additive error in D19 can be inserted with its corresponding concave-modulus cost; it is not automatically free at an arbitrary faster shrinking fine age.

The theorem pays the coherent-feature transfer for this actual random-future Gaussian carrier. It does not estimate the immutable-bit risk itself, sign the across-history current, or pay an amplitude-copy boundary. The increasing-amplitude static example in the companion investigation shows why a bounded Brier potential alone cannot make a genuinely order-N copy bank disappear. The exact unrestricted target remains open.
