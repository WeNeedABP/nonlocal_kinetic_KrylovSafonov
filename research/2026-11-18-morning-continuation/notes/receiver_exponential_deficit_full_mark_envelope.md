# Exact full-mark envelope for an exponential of the native deficit

18 November 2026. Claim XDE29 v2. A full live-label physical current on the actual continued population; its Gaussian estimate involves the observed log amplitude. The remaining shrinking-observer cost is quantified below.

## 1. One bounded deficit and the continued population

On the fixed classical strip use BSH28's bounded stopped coordinate (or the fixed-rate SBR28 row of NST29). Fix an outer cap `0<r0<1/4`. For each candidate color i let `d_i=r0-(r0-g_i)_+` before the true box exit and `d_i=r0` afterwards. Thus `0<=d_i<=r0` is a bounded supermartingale on the original filtration. Its decomposition is `d_i=d_i(0)+M_i-K_i` with K_i continuous increasing, the original full velocity marks supply the martingale jumps, and there is no continuous martingale. Its conditional own-color anchor mean is at most `C_H alpha+o_j(1)`. All paths and the underlying kinetic phase continue after their true box exit.

For any N>0 give this channel weight

    u_i=exp(-N d_i),       m_i=N d_i=-log u_i.

The nonzero value `exp(-N r0)` at and after the true box exit is part of the population. This is a new observable; it is not the zero-receiver hinge power. A strictly positive regular physical Gaussian, stable or other kernel G observes the current free phase; its smooth first variations are assumed wherever the log-kernel current is used. For specificity take

    Q_i(Y)=E_prob[G(Y-Z)u_i],
    E=int Q_0 Q_1/(Q_0+Q_1),
    beta_i=partial_(Q_i)[Q_0 Q_1/(Q_0+Q_1)] in [0,1],
    d omega=sum_i beta_i G u_i dmu dY,     int d omega=E.

Here mu is the whole actual phase/history population. The deterministic original bit is used for the coarse anchor bound and is not reselected later. In the current, the two u_i are actual field features on that common population.

## 2. Exact paired minimization

For a mark w let `G_+,G_-` be the actual observation kernels at the two possible receiving phases and write `l_+=log(G_+/G)`, `l_-=log(G_-/G)`. At a chosen sender define

    x=-N(d_i(receiver +)-d_i(sender)),   y=-N(d_i(receiver -)-d_i(sender)).

Because every deficit is nonnegative, x,y<=m_i, including at true exits. Reversing the mark exchanges the two entries; the row q is even in the increment. The product and exponential chain rules give, after division by the sender Gu_i and with the ordinary paired measure `(1/2)nu(dw)`, the complete lower integrand

    q [exp(l_+ + x)+exp(l_- + y)-2-x-y].                  (1)

The additional `N Gu_i dK_i` is favorable. To see (1) before pairing, the compensated exponential remainder is `u_i(exp(x)-1-x)`, the phase kernel jump is `G_+-G`, and the product has the true jump cross term. Their sum divided by Gu_i is `exp(l_++x)-1-x`, together with the standard phase first-order compensation. The latter vanishes under the even pairing. For stopped features the same formula uses their actual receiver at the exiting mark and zero later increments of d_i. The increasing hinge corner term is contained in K_i. These calculations hold by finite-annulus truncation of the compensated integrals and localization; for fixed N, j and positive floor the smooth exponential is Lipschitz on the actual bounded deficit interval and its compensated remainders are integrable by the stopped bracket. The displayed lower bounds below are integrable on the paired marks. No separate principal values of first differences are used.

Let `phi(t)=exp(-t)-1+t` for t>=0. Scalar minimization over `x<=m` gives
`inf [exp(l+x)-1-x] = l+phi((-l-m)_+)`: the unrestricted minimizer is `x=-l`, and when unavailable the minimum is at m. Therefore (1) is at least

    q [ l_+ + l_- + phi((-l_+-m_i)_+)+phi((-l_--m_i)_+) ].         (2)

This is the exact universal envelope over the two indicated cap constraints. It keeps the complete physical row at all marks. It needs only the bounded-deficit supermartingale drift and its genuine jump law. In particular a general assertion about controlling an unweighted first difference by paired raw curvature is unnecessary here.

A relative physical lower bound follows whenever the negative part of the paired log-kernel curvature has a uniform integrable bound. For example, take a product-scaled Student density or a smooth stretched-exponential density

    G(z) = const (det S)^(-1) exp[-(1+|S^(-1)z|^2)^(beta/2)],
    0<beta<min(1,sigma),

with positive definite scaling S and mark shift Lw. Let `kappa=||S^(-1)L||_op`. The Hessian of `(1+|z|^2)^(beta/2)` is bounded, and this function is globally beta-Hölder (compose the 1-Lipschitz function sqrt(1+|z|^2) with the beta power). Hence `|l_++l_-|<=C min((kappa|w|)^2,(kappa|w|)^beta)`. For a Student logarithm, use the bounded Hessian and the two-sided polynomial translation bound to replace the second mask by `C log(e+kappa|w|)`. Integration gives on either such observer

    J_physical >= -C q_hi kappa^sigma E,                 (3)

for the entire live-label current at frozen kernel in a free kinetic chart. The analogous relative consequence holds for the SKR28 stable kernel in its stated directions: the second derivative of log G is bounded by C kappa squared and its two-sided translation bound controls the outer logarithm. Equation (3) makes no claim that the covariance derivative of a shrinking stretched-exponential observer is uniformly bounded relative to E.

## 3. Gaussian bound at every amplitude

For a Gaussian with covariance Gamma let

    A=L^T Gamma^(-1)L,  kappa^2=tr A,
    a=L^T Gamma^(-1)(Y-z),  b=w^T A w,  xi=a.w.

Then `l_+=-b/2+xi`, `l_-=-b/2-xi` in one orientation. The exact envelope (2) is

    q[-b+phi((b/2-xi-m)_+)+phi((b/2+xi-m)_+)].         (4)

In particular its zero-damping expression is `q phi((|xi|-m)_+)`, nonnegative for every sender. Put n_m=1+m. If `4 n_m<=|xi|<=5 n_m`, this expression is at least `q(|xi|-m-1)>=3q n_m`. Formula (4) is at least the zero-damping expression minus qb since phi is nondecreasing. In addition, positivity of the original exponentials and x,y<=m give (1) >= `-2q n_m` unconditionally. For all marks and senders these imply

    (1) >= c q_lo n_m 1_{4n_m<=|xi|<=5n_m} - C q_hi min(b,n_m).

Projection of the isotropic stable increment measure onto a/|a| gives
`int 1_{4n_m<=|a.w|<=5n_m} nu(dw)=c_(d,sigma)|a|^sigma n_m^(-sigma)` when a is nonzero. The term is zero if a=0. Also `int min(b,n_m)nu<=C kappa^sigma n_m^(1-sigma/2)` by polar integration. Thus the full physical current satisfies, with all constants independent of N, alpha and Gamma,

    J >= c int (1+m_i)^(1-sigma) |a|^sigma d omega
          - C kappa^sigma int (1+m_i)^(1-sigma/2) d omega.           (5)

Here and below an expression containing i inside d omega means its corresponding sum over the two channels. Integrability at fixed floor and N follows from the bounded deficits and the Gaussian moment. Formula (5) uses the entire observed score population. The increasing term from K_i was not needed.

For `0<c_0<1/2`, the *joint* exponential bound

    int exp[m_i + c_0 |a|^2/kappa^2] d omega <= C_(c_0,d)

follows by cancellation of u_i, beta_i<=1, and the Gaussian moment. This gives in particular `int (1+m_i)^(1-sigma/2)d omega <= E[1+log(2/E)]^(1-sigma/2)`. The log-amplitude factor has not been silently replaced by an absolute constant. The same joint bound controls the upper tail of m_i and the normalized squared score together.

## 4. Actual coarse and fine faces

Fix `A_*>0` and set `N=A_*/alpha` at the fixed-alpha stage. On its original conditional anchor, Jensen gives `E_i u_i(0)>=exp(-C_H A_* -N o_j(1))`. The two anchors are compact and have fixed positive weights, so any fixed positive continuous coarse observer gives a strictly positive coarse harmonic-mean integral after j tends to infinity. The bound is allowed to depend on A_* and the chosen coarse covariance.

At a common fine output, two good unexited source records with opposite feature indices and kinetic distance at most `C exp(-gamma z)`, for fixed gamma in (0,1), obey (after the fixed-alpha error)

    d_0(z_0)+d_1(z_1)
        >= min{r0,[1-(1+C alpha)(C exp(-gamma z))^alpha-o_j(1)]_+}
        >= c alpha z

for large z and small fixed `alpha z`. If a true exit occurred, its own d_i already equals r0. If either cap is inactive the same conclusion holds without using the active raw identities. This is the pathwise OCC28 argument applied to these exact stopped bounded deficits. Thus one of the two features is at most `exp(-c A_* z/2)` on the *whole* good fiber: otherwise there would be a pair of good sources with both deficits below c alpha z/2.

Choose a kinetic observation of velocity width `exp(-z)` and position width at most `C exp(-(1+sigma)z)` at that physical time. For Gaussian or stretched-exponential noise, restricting each block to a standardized radius `exp(epsilon z)` (epsilon small and fixed) gives the previous good-fiber gap with an appropriate gamma. The complement has mass at most `C exp[-c exp(c' z)]`. Since the harmonic mean is bounded by the smaller coordinate, the actual fine entropy therefore satisfies

    E_f <= C exp(-c A_* z)+C exp[-c exp(c' z)].                    (6)

For a genuine stable smoother replace the second term by its actual `C exp(-c' z)` from the positive moment; its exponent cannot be increased just by varying A_*. When free coordinates are sheared, use the stated *physical-time* velocity and position widths in this argument. No hypothesis of monochromatic latent positions is implicit.

## 5. Propagation still required

The relative physical estimate (3) has a tunable fine label rate in (6) but a shrinking-observer derivative as well. For example for the stretched exponential in §2 scaled homothetically with width epsilon(t), direct differentiation of its logarithm costs at most

    C |epsilon'/epsilon| [1+(1+|S^(-1)(Y-z)|^2)^(beta/2)].

After multiplication by the actual first variations and integration, this costs at most `C |epsilon'/epsilon| E[1+log(C/E)]`: Jensen applies because a smaller exponential of the standardized log-tail potential has finite expectation under the base kernel. This is an Osgood-type differential clock with an *accumulating* log-width coefficient. On its own it allows the log inverse entropy to grow as a power of 1/epsilon. It does not contradict the linear-in-z label exponent of (6).

In (5) a Gaussian covariance shrinking along L has negative contribution `-(v/2) int |a|^2 d omega` plus its favorable trace term. Both (1+m) factors and the one joint entropy budget must be respected in any use of this reserve to pay a covariance contraction. A complete compatible clock with a lower face beating (6) has not been proved.

Sources and review scope: BSH28 v1 `7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`, audit `2e0717261d34640a93379c52ba4ab33c4f29ea4a`; SBR28 v1 `9cebeda3f0951d201b2f6ed53ee7a56c8be97306`, audit `84a55a28180ad3febf1032cba2d0e2d95837fa20`; OCC28 v2 `00fbd8098b5e1de5db9ad162782bb52ec5c7c87c`, audit `aed6ba8c3089654dd3cab09d0b24f8ff94c3d25a`. The exact positive-deficit envelope and its full log-amplitude Gaussian integration are derived here. This written lemma does not identify a new unrestricted Hölder theorem.
