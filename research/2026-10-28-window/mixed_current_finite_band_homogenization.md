# Finite-band current homogenization and its quantitative obstruction

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: auxiliary calculation, author reconstructed. This is a genuine
change of an existing actual law, with its cost kept explicit. It does
not replace the original prior without payment and does not close the
unrestricted target.

Inputs: SFC1–SFC3 in
`standard_unrevealed_future_copy_balance_20261027a.md` (blob
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`); NBM1–NBM4 in
`near_binary_uniform_microscopic_copy_budget_20261027a.md` (blob
`fb6d9edbeccc4dc30efbe578a274903e74ef5add`); FMC1–FMC3 in
`finite_scale_mixed_current_reduction_20261027a.md` (blob
`4ac0802eb21c33818c6fdd9ceff8503a959f1e82`). These precise arguments were
read, including the distinction between a finite current test and its
actual generator.

## FBH1. An actual finite-band change with bounded density

Let an existing conservative kinetic law P on [0,T] have full even
velocity multiplier `A+k(t,Z_(t-),w)`, where

    0<A<=lambda_*,       0<lambda_*<=k<=Lambda_*,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

The additive A is the amplitude of the standard reflected copied noise.
There is no continuous velocity martingale or symmetric-truncation drift.
All coefficients below may be predictable; no Markov uniqueness is used.
Fix `0<r<R<infinity` and `E={r<=|w|<=R}`. Write

    k^E=lambda_* on E,       k^E=k off E,
    ell=(A+lambda_*)/(A+k) on E,
    kappa_E=(Lambda_*-lambda_*)nu(E),
    L_E=exp(T kappa_E).

If N is the original jump measure, set

    D_t=exp(int_0^t int_E (k-lambda_*)nu(dw)ds)
                     product_(s<=t, Delta V_s in E) ell(s,Delta V_s).

The annular count has a bounded finite intensity. Thus this expression
is the finite-channel stochastic exponential, a nonnegative local
martingale with jumps multiplied by ell. Every multiplier is in one
fixed positive interval contained in (0,1], and

    0<D_t<=L_E,       E_P[D_t|F_0]=1.                    (FBH1.1)

For the expectation statement, stop at bounded counts, use the compensated
jump product rule, and remove the stopping by the displayed deterministic
bound. The law `dQ_E=D_T dP` is equivalent to P, has the same joint
initial law, and has full multiplier `A+k^E`. This follows directly by
applying the product rule to D times each compensated finite-channel
test martingale. The small-jump compensator is unchanged. The drift
correction on E is zero because `k^E-k` is even and E is symmetric.
Consequently this change preserves the kinetic transport and all other
stated characteristic conventions. It is an actual law, rather than
an independently selected solution of a new martingale problem.

## FBH2. Color information and the changed source

Assume a family of classical [0,1]-valued colors F_alpha on P obeys the
NBM sharp equal-time modulus with exponent alpha and prefactor
`exp(C_0 alpha)`, and an immutable initial binary tag I obeys

    sup_(t<=T) E_P|F_alpha(t,Z_t)-I|<=D alpha,
    A_alpha:=E_P int_0^T Gamma_(A+k)F_alpha dt<=C alpha,
    G_alpha:=E_P int_0^T |g_alpha|dt<=C alpha,
    (partial_t+v.grad_x+L_(A+k))F_alpha=g_alpha.

For each fixed E the same functions and tag under Q_E satisfy

    sup_t E_QE|F_alpha-I|<=L_E D alpha,
    E_QE int Gamma_(A+k^E)F_alpha dt<=L_E A_alpha.       (FBH2.1)

The new live source must not be left equal to g_alpha. It is

    g_alpha^E=g_alpha+L_(k^E-k)F_alpha.

Evenness removes the annular compensation term. Cauchy–Schwarz in the
finite removed channel, followed by Cauchy–Schwarz in time and expectation,
gives

    E_QE int_0^T |g_alpha^E|dt
       <=L_E G_alpha+sqrt(T kappa_E L_E A_alpha).       (FBH2.2)

This is generally only O_E(sqrt(alpha)); it still tends to zero for the
fixed E, so the source and full-original-energy terms in SFC's finite
rectangle tend to zero. The unchanged sharp modulus and (FBH2.1) also
allow the frozen NBM microscopic positive-current bound on this actual
changed law. No infinite-rate coefficient replacement occurs.

## FBH3. An explicit mixed positive-current certificate

Let T_E(t,h) be the residual passive current for k^E, computed using the
ACTUAL Q_E prior and its old copied posterior. Fix H>0, write
`epsilon=exp(-S)<H`, and put

    gamma=sigma/(2d+3sigma+2).

The proof of NBM3–NBM4 keeps the near-binary constant linearly: its risk
bound is `C(1+D')/s` when the near-binary constant is D'. With
`D'=L_E D`, it gives

    limsup_(alpha->0) int_0^T int_0^epsilon [T_E(t,h)]_+ dhdt
                  <=C T(1+L_E D) S^(-gamma).           (FBH3.1)

This bound is uniform over the original family for the already fixed E;
its dependence on E is displayed. The additional alpha-dependent NBM
term tends to zero with E fixed.

At a positive horizon, decompose the residual multiplier as

    k^E=lambda_*+(k-lambda_*)1_(E^c).

The full constant-multiplier passive current is nonpositive: conditional
coefficient–color covariance is zero, leaving exactly minus the posterior
square-increment dissipation. FMC2's centered second-difference estimate
therefore gives

    [T_E(t,h)]_+
       <=C [r^(2-sigma) h^(-2/sigma)+R^(-sigma)].       (FBH3.2)

Integrating h rather than using its worst endpoint improves the small-mark
remainder to

    int_epsilon^H h^(-2/sigma)dh
       <=[sigma/(2-sigma)]epsilon^(-(2-sigma)/sigma).

Combining the two ranges proves

    limsup_(alpha->0) int_0^T int_0^H [T_E(t,h)]_+ dhdt
       <=C T [(1+L_E D)S^(-gamma)
                   +(r exp(S/sigma))^(2-sigma)+H R^(-sigma)].       (FBH3.3)

All constants except the displayed L_E are structural, with dependence
on fixed H,C_0 and the original family bounds. This proves a concrete
finite-band homogenization bound on a correctly changed actual law.

## FBH4. Why the available certificate cannot be driven to zero

Consider the genuinely variable case `Lambda_*>lambda_*`, fixed T>0,
and D>0. Let R>=2r, as is necessary eventually if the large-mark remainder
is to vanish while r decreases. Then

    log L_E=T kappa_E>=c T r^(-sigma).

If the small-mark term in (FBH3.3) is at most zeta, then

    r^(-sigma)>=exp(S) zeta^(-sigma/(2-sigma)).          (FBH4.1)

If simultaneously `L_E D S^(-gamma)<=zeta`, then

    c T exp(S) zeta^(-sigma/(2-sigma))
                   <=gamma log S+log(zeta/D).          (FBH4.2)

For S bounded below by the fixed NBM threshold, (FBH4.2) has no solution
once zeta is sufficiently small: exp(S) dominates log S uniformly on
that half-line, while its positive prefactor tends to infinity and
log(zeta/D) tends to minus infinity. Hence this particular sufficient
bound cannot be made arbitrarily small by choosing S,r,R.

This is a failure of the AVAILABLE quantitative certificate. It is not
a lower bound on the actual near-binary defect after tilting, not a
lower bound on the actual mixed current, and not a theorem that every
finite-band homogenization strategy fails. Improving the likelihood
transfer using color/dynamics, or obtaining a much stronger microscopic
trace, could change the conclusion. The exact target remains unresolved.

## Next executable obligation

Replace the worst-case factor L_E in the near-binary microscopic trace
by a bound that uses the actual original color energy and remains
compatible with `r exp(S/sigma)->0`. Equivalence alone supplies (FBH1.1),
and the full-energy estimate alone supplies (FBH2.2); neither currently
provides that improvement. A proposed replacement should be tested
against the genuine short-time mixed-current construction in
`mixed_current_covariance_obstruction.md`.
