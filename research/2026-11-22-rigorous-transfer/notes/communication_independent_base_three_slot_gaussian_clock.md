# A three-slot Gaussian clock with an independently conserved base

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **IBC35**.
Status: **proved auxiliary current theorem; independent audit requested**.

The three observed priors below need not obey P_*=P_0+P_1. This matters
when the base law continues conservatively and only its two colored
subpopulations are killed. The complete even stable current still has a
small-power lower clock and enough Fisher reserve for the actual kinetic
Gaussian covariance. Bounded physical-calendar killing then costs only
2pr times the entropy. The native terminal fine face remains unresolved.

## 1. Exact ancestry, priors, and actual coefficient arrays

This is an extension of GFC28,
`../../2026-11-17-evening-continuation/notes/product_gaussian_finite_mark_binary_power_current.md`,
exact **2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd**, and DFG28,
`../../2026-11-17-evening-continuation/notes/root_defective_gaussian_fisher_bridge_and_kinetic_clock.md`,
exact **6c45f5ef67f64b5b5614a29d4c998a536cff4dde**. Both complete sources
were reread. Their exact finite-translation and covariance calculations
are retained. The new point is that the three priors are independent;
the old binary score identity is replaced in section 4.

The immediate construction motivating this extension is GCP35,
`communication_global_capped_native_pair_and_soft_killing.md`, exact
**37236ccd745edc8334a58a80269949704ba4821a**, audited at
**04ac8f9f3e409dfe538f0b01737dd10fc2b86838**. Its base continues while
the colored populations may have bounded physical-calendar hazards.

Let mu_*,mu_0,mu_1 be finite positive measures on R^n, with any latent
source marks retained. Initially assume all three masses are nonzero.
Let Gamma>0 be the ACTUAL common Gaussian covariance and put

    P_j=mu_j*g_Gamma,       j=*,0,1,
    0<p<=1/4,       a=1-2p>=1/2,
    alpha_* =a,       alpha_0=alpha_1=p,
    R=P_*^a P_0^p P_1^p,       E=int R.              (I1)

In particular no sum identity is assumed. For the weak forward-law
application we will additionally assume mu_0+mu_1<=mu_*. This domination
permits bounded-test regularization; the algebraic current estimates
themselves need only the three positive Gaussian priors.

For a fixed original even mark w, each prior may have its OWN retained
sender row q_j(w)=q_j(-w) in [lambda,Lambda]. Define

    N_j=(q_j(w)mu_j)*g_Gamma,       A_j=N_j/P_j,
    Abar=sum_j alpha_j A_j,
    lambda<=A_j<=Lambda.                             (I2)

The q_j may depend measurably on the source and its latent history.
Neither source derivatives nor equality of the three conditional rows
are required. The same actual observation is used for every array.

For a displacement h=Lw the exact paired physical current is

    J_h=(1/2)int sum_j (alpha_j R/P_j) Delta_h^2 N_j. (I3)

All full-mark assertions below are understood first on even annuli;
section 6 supplies ordinary legal full-stable tests.

## 2. Finite translations and the O(p) coefficient loss

Write b=h^T Gamma^(-1)h, psi(z)=exp(z)-1-z, and

    m(y)=R(y+h)/R(y),
    z_j=log m-log[P_j(y+h)/P_j(y)],
    z_j^- defined in the same way with -h,
    D_j=int R[psi(z_j)+psi(z_j^-)],
    D_h=sum_j alpha_j D_j,
    C_j=int R[z_j+z_j^-].                            (I4)

The weight sum is one, so sum_j alpha_j z_j=0, also for the reverse
shift. Shifting the actual source arrays in I3 gives EXACTLY

    J_h=(1/2)int R sum_j alpha_j A_j
                              [exp(z_j)+exp(z_j^-)-2].              (I5)

Gaussian posterior covariance gives Hess log P_j>=-Gamma^(-1).
The same holds for log R because its weights are nonnegative and sum
to one. Thus, with

    K_h=int R(m-1)log m=-int R Delta_h^2 log R,

one has

    0<=K_h<=b E.                                     (I6)

The exact change of variables in GFC28, which uses the factor m on the
reversed receiver, gives

    D_j=int R[psi(z_j)+m psi(-z_j)],
    C_j=int R(1-m)z_j,
    |C_j|<=eta D_j+(4/eta)K_h,       0<eta<=1.        (I7)

The last line follows from the scalar inequality

    |(m-1)z|<=eta[psi(z)+m psi(-z)]
                                      +(4/eta)(m-1)log m.

For completeness, reduce to m>=1 by (m,z)->(1/m,-z). For log m<=1,
use psi(z)+m psi(-z)>=z^2 and Young's inequality. For log m>1, the
range |z|<=4 log(m)/eta is paid by the last term; outside that range
the appropriate exponential term dominates (m-1)|z|. This is precisely
the scalar argument of GFC28 section 2, with no bounded-ratio premise.

Let Delta=Lambda-lambda. Without any sum relation among the priors,

    |Abar-A_*|=p|A_0+A_1-2A_*|<=2p Delta,
    |Abar-A_i|<=Delta,       i=0,1.                  (I8)

Expanding the exponential in I5 and using the positive lambda reserve,

    J_h >=(lambda/2)D_h
        +(1/2)int R sum_j alpha_j(Abar-A_j)Delta_h^2 log P_j.

The coefficients in the last sum add to zero. Each
Delta_h^2 log P_j+b is nonnegative. Therefore, with W=2a+2<=4,

    J_h >=(lambda/2)D_h-(p Delta/2)T_h,

    T_h=int R[2a(Delta_h^2 log P_*+b)
                       +(Delta_h^2 log P_0+b)+(Delta_h^2 log P_1+b)]
       =W(bE-K_h)-(2a C_*+C_0+C_1).                 (I9)

Since p<=1/4, in particular p<=1/2, one has

    2a D_*+D_0+D_1<=D_h/p.

If Delta>0 take eta=min(1,lambda/(2Delta)) in I7. The D_h error in I9
is at most lambda D_h/4. Using I6 for the remaining terms proves

    J_h >=(lambda/4)D_h-p C_sm b E,
    C_sm=2Delta(1+4/eta).                            (I10)

If Delta=0, the exact identity is J_h=(lambda/2)D_h and C_sm=0.
The numerical constant in I10 is deliberately not optimized.

## 3. Complete incoming gain for large marks

The geometric product R of three positive slots is concave and
homogeneous of degree one. Its tangent at each receiver therefore
dominates its value at the positive source vector N. For either
oriented mark, the full current consequently satisfies

    J_oriented>=int R[prod_j A_j^(alpha_j)-sum_j alpha_j A_j].      (I11)

This step retains the incoming receiver gain. It would be false to
replace the current by its sender loss alone.

Set A=A_*. Then

    prod_j A_j^(alpha_j)
       =A exp[p log(A_0/A)+p log(A_1/A)]
       >=A+p A[log(A_0/A)+log(A_1/A)].

Subtracting the weighted arithmetic mean in I11 yields

    J_h>=-2p c_rate E,
    c_rate=Lambda log(Lambda/lambda)-Lambda+lambda.  (I12)

Indeed each nonnegative scalar deficit
`x-A-A log(x/A)`, for lambda<=x,A<=Lambda, is at most c_rate.
Its maximum occurs at an endpoint pair; the pair A=Lambda,x=lambda
is the larger one because
`(r+1)log r-2r+2>=0` for r=Lambda/lambda>=1.
Thus I12 applies to every large original mark, for arbitrary independent
source rows and without a relation among their priors.

## 4. A replacement for the binary Fisher identity

Write g_j=grad log P_j and g_R=sum_j alpha_j g_j. Define

    V_h=int R sum_j alpha_j[h.(g_j-g_R)]^2.          (I13)

The required finite-translation estimate is

    D_h >=exp(-b/2)V_h/8
               -p[b exp(-b/2)+2(1-exp(-b/2))+4b]E. (I14)

In particular, if b<=1,

    D_h>=exp(-1/2)V_h/8-6p b E.                    (I15)

Here is the replacement for DFG28's binary score identity. Put
s_j=h.g_j and s_R=h.g_R. The defining weighted-mean identity alone gives

    s_*-s_R=-(p/a)[(s_0-s_R)+(s_1-s_R)].

Consequently

    sum_j alpha_j(s_j-s_R)^2
       <=(p/a)[(s_0-s_R)^2+(s_1-s_R)^2]
       <=4p(s_0^2+s_1^2)+8p s_R^2,                 (I16)

where a>=1/2 was used. The extra last term is controlled by the
Gaussian semiconvexity of log R itself:

    int R s_R^2=-int R h^T Hess(log R)h<=b E.        (I17)

No coefficient score appears in this identity. For bounded-test
regularization as in section 6, all score squares and Hessian entries
are integrable by the Gaussian posterior moment identities, and ordinary
cutoff integration by parts proves I17. Its unregularized version follows
by the indicated positive regularization or by localization.

For i=0,1 set

    Q_i=(1/2)int R[P_i(y+h)/P_i(y)+P_i(y-h)/P_i(y)-2].

The same exact changes of variables as in I7 imply

    Q_i=(D_i+C_i)/2<=D_i+2K_h,
    p(Q_0+Q_1)<=D_h+4p bE.                         (I18)

On the other hand Gaussian log-semiconvexity gives

    Q_i>=exp(-b/2)(int R s_i^2)/2
                                      -(1-exp(-b/2))E.             (I19)

By I16--I17,

    p int R(s_0^2+s_1^2)>=V_h/4-2p bE.

Substitute this in the sum of I19 and then use I18. This proves I14.
Finally `2(1-exp(-b/2))<=b` proves I15. In particular the extra base
degree of freedom costs only an O(p) Gaussian leverage term; it does
not destroy the Fisher reserve.

## 5. Full stable marks and the actual kinetic covariance

Let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2, and set

    kappa=||Gamma^(-1/2)L||,
    V_L=int R sum_j alpha_j |L^T(g_j-g_R)|^2.

For kappa>0, integrate I10 and I15 over |w|<=1/kappa. The exact angular
identity and the elementary leverage bound are

    int_(|w|<=1/kappa) V_(Lw)nu(dw)
       =|S^(d-1)| kappa^(sigma-2) V_L/[d(2-sigma)],
    int_(|w|<=1/kappa) b_(Lw)nu(dw)
       <=|S^(d-1)| kappa^sigma/(2-sigma).

Use the complete incoming-gain bound I12 for all remaining marks. Thus

    J_full>=c_* kappa^(sigma-2)V_L-p C_* kappa^sigma E,             (I20)

where valid constants are

    c_*=lambda exp(-1/2)|S^(d-1)|/[32d(2-sigma)],
    C_*=|S^(d-1)|(C_sm+3lambda/2)/(2-sigma)
                                  +2|S^(d-1)|c_rate/sigma.

The zero map is trivial. Every original tail is retained. The negative
bound is integrable at zero by the b factor and at infinity by the
finite stable tail rate.

Now suppose the three actual kinetic phase laws have these bounded even
rows in their weak forward equations. In free coordinates
Z_t=(X_t-t V_t,V_t), let L_t=(-t I_d,I_d)^T. For a fixed horizon T use

    a0=(2-sigma)/sigma,
    Gamma(t,T)=2theta int_t^T (T-u)^a0 L_u L_u^T du. (I21)

It is positive definite for t<T. The exact two-by-two kinetic moment
inverse gives

    kappa^2=(a0+2)theta^(-1)(T-t)^(-2/sigma).        (I22)

The covariance derivative is `-2theta(T-t)^a0 L_t L_t^T`. For ANY
three independent priors, integration by parts for their geometric
product gives the exact covariance contribution

    (dE/dt)_copy=-theta(T-t)^a0 V_(L_t).             (I23)

Indeed `int R sum_j alpha_j (L_t L_t^T):D^2P_j/P_j=V_(L_t)`;
no sum identity among P_j is used in this equality.

Choose theta>0 structurally so that

    c_*(a0+2)^((sigma-2)/2)theta^((2-sigma)/2)>=2theta.

For example the minimum of 1 and
`[(c_*/2)(a0+2)^((sigma-2)/2)]^(2/sigma)` suffices. Combining I20
and I23 yields

    dE/dt >=theta(T-t)^a0 V_(L_t)
                         -p Gamma_* E/(T-t),
    Gamma_*=C_*[(a0+2)/theta]^(sigma/2).              (I24)

The constant Gamma_* is independent of p, all three priors, and their
source-row regularity. The rows may differ for the three populations.

## 6. Legal weak testing, colored hazards, and exact base domination

For the forward-law application assume mu_0+mu_1<=mu_* at every time.
The base solves its conservative forward equation, while the two colors
may have sinks kappa_i with

    0<=kappa_i(dt,dz)<=r mu_i(dt,dz),                (I25)

where the dominating dt is physical calendar time. This includes the
GCP colored-only predictable hazards, even with retained latent marks.
There is no singular exit measure in I25.

For epsilon>0 regularize the TWO colored measures by

    mu_i^epsilon=mu_i+epsilon mu_*,
    P_i^epsilon=P_i+epsilon P_*,       P_* unchanged.               (I26)

Their exact source arrays are `N_i+epsilon N_*`; their observed rows
remain in [lambda,Lambda]. Their sinks remain kappa_i, and still obey
`kappa_i<=r mu_i^epsilon`. The regularized priors satisfy

    epsilon P_*<=P_i^epsilon<=(1+epsilon)P_*.

For fixed p,epsilon the three independent first variations of
`R_epsilon=P_*^a(P_0+epsilon P_*)^p(P_1+epsilon P_*)^p` with respect
to the REGULARIZED slots are therefore bounded. When expressed as
variations of the original three measures, the extra epsilon multiples
of the colored variations enter the base variation and remain bounded.
Their Gaussian backprojections have bounded second derivatives and
bounded sup norms. The full original even stable rows can consequently
be tested with an absolute `C_(p,epsilon)min(kappa^2|w|^2,1)` majorant.

Thus I24 for the regularized triple is an ordinary weak-in-time
inequality for the exact complete forward equations. The base need not
have the same projected conditional row as either colored population.
All estimates above retain the SAME constants after this regularization.

After the common positive observation, I25 gives
`0<=K kappa_i<=r P_i<=r P_i^epsilon`. The exact colored-only sink debit
is therefore at least `-2pr E_epsilon`. There is no base sink. Hence

    dE_epsilon/dt
       >=theta(T-t)^a0 V_(L_t)^epsilon
                      -[p Gamma_* /(T-t)+2pr]E_epsilon.             (I27)

Let epsilon decrease to zero on a time interval bounded away from T.
The entropy decreases pointwise and is dominated by a structural
multiple of P_*. Monotone/dominated convergence gives the integrated
inequality with the Fisher term discarded; local convergence of the
strictly positive Gaussian densities and Fatou retain its nonnegative
limiting term when desired. A zero color is obtained by the same limit.

Equivalently, if gamma=p Gamma_*, the unregularized entropy obeys

    d[E(t,T)/(T-t)^gamma]
                     >=-2pr E(t,T)/(T-t)^gamma dt                 (I28)

after its nonnegative Fisher reserve is discarded. In particular, for
0<=s<t<T,

    E(s,T)<=exp[2pr(t-s)] [(T-s)/(T-t)]^gamma E(t,T).              (I29)

This is the promised conserved-base, bounded-hazard clock. It is valid
for any 0<p<=1/4; choosing p<1/Gamma_* makes gamma<1 if needed for a
separate ordinary time integration.

## 7. Application scope and remaining terminal comparison

The conservative GCP/IPB construction has no phase or height exits.
Its collapsed physical-calendar process has a bounded increment-even
row: a constant positive reference floor plus the constant-row residual
resolvent jump density divided by h. This is exactly the COL35 collapse,
`challenge_collapsed_physical_carrier_and_common_native_feature.md`,
**2fe65b2d223cddbe7a7cf99210bc10fcca835cdc**, audited at
**07a8f1523e9e55e565e4f871706a201cfc99f42e**. Conditional projected rows
for the base and the two hazard-weighted colors may differ; I24--I29
allow that difference. Physical-calendar bounded hazards give I25.

This removes the CURRENT gate named in GCP section 7. It does not remove
the fine-face gate. At fixed alpha, GCP supplies a small but nonzero
unobserved overlap of order at best alpha^p from its first height moment.
The factor `(T-t)^(-p Gamma_*)` in I29 still diverges. Nor does bounded
killing by itself imply that terminal bad mass has spent a fixed earlier
buffer in the killed region. Such residence-time or native sharp-scale
information must be proved for the actual same calendar law.

No original classical Holder estimate, generic phase density, or new
solution class is claimed. The theorem is the exact independent-base
current and bounded-hazard extension, with its terminal obligation intact.
