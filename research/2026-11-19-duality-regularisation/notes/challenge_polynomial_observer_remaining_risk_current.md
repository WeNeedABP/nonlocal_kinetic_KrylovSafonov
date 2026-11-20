# A polynomial observation kernel gives a linear remaining-risk Stein current

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary posterior estimate and exact same-bridge ledger. The global physical chronology and spatial fine face remain unpaid.

This continues `challenge_binary_remaining_risk_stein_current.md`, blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`, independently audited in `../audits/duality_audit_remaining_risk_stein_current.md`, blob `53400614f997e02077345d2c1865ba01c995e95c`. ICE and FPL are credited there. The complete inherited unrevealed-Cauchy note `research/legacy-root/notes/2026-10-27a/unrevealed_cauchy_posterior_budget_20261027a.md`, blob `a78c153208a8d2f24b7ae332b53c95142bdf8033`, was also read: it already uses bounded logarithmic likelihood gradients for a remaining-risk current, but for a frozen one-dimensional Cauchy observation and a different jump-current identity. The present statement is about the ACTUAL Stein bridge innovation and its decreasing Gaussian observation, with an additional fixed polynomial convolution.

## Q1. Uniform component posterior mean

Let W have an even density f(w/sqrt(v))g_v(w), normalized, with fixed positive upper and lower bounds on f. Let L:R^d->R^D be linear. Fix ell>0 and a Student kernel

    K_ell(y)=c_(D,m) ell^(-D)(1+|y|^2/ell^2)^(-m/2),
    m>D.

Let K=K_ell*G_S for ANY nonnegative Gaussian covariance S, including zero. Observe O=z+LW+N_K from any deterministic component center z. There is a structural constant such that

    sup_(z,o) |E[W|O=o,z]|^2
          <=C v log(1+v ||L||^2/ell^2).                 (Q1)

The density f and the center may vary arbitrarily with incoming history. The constants do not depend on that history, its center, S, ell, or v.

Write lambda=||L||sqrt(v)/ell. The Student kernel, and therefore its convolution K, obey

    K(y-h)/K(y)<=C(1+|h|/ell)^m,
    K(y-h)/K(y)>=C^(-1)(1+|h|/ell)^(-m),
    |grad log K|<=C/ell.                                (Q2)

The inequalities survive Gaussian convolution by integrating their pointwise translated versions against the same Gaussian.

For lambda<=1, evenness gives the posterior numerator

    (1/2)int w f(w/sqrt(v))g_v(w)
                            [K(o-z-Lw)-K(o-z+Lw)]dw.

The last bound of Q2 bounds its norm by
C K(o-z) v||L||/ell, using the Gaussian moment of |W|^2 exp(C||L||||W||/ell). The denominator is at least cK(o-z): restrict |W|<=sqrt(v) and use the lower ratio in Q2 and the lower tilt bound. Hence the squared posterior mean is at most C v lambda^2, which is bounded by C v log(1+lambda^2).

For lambda>=1, the same denominator restriction gives

    p_O(o)>=c K(o-z)(1+lambda)^(-m).

The upper ratio and Gaussian tails then give, for t>=0,

    P(|W|>t sqrt(v)|O=o)
                <=min(1,C(1+lambda)^(2m)exp(-c t^2)).    (Q3)

A harmless larger constant absorbs the Gaussian polynomial tail. Integrating this bound yields E[|W|^2|O=o]<=C v[1+log(1+lambda)], bounded by the right side of Q1 when lambda>=1. The case L=0 has zero posterior mean by evenness. This completes Q1.

## Q2. Exact binary carrier

Use the actual mixture, immutable bit, densities p_i, posterior beta, current Kcur, and risks R,R_2 from B1–B2 of the companion note. At fraction s the component variance satisfies v=Q_j s comparable to q s. The observation now has kernel K_ell*G_(S(s)); the Student convolution is independent and unrevealed.

For EVERY observed point, Q1 gives

    |m_i(o)|^2<=C q s log(1+q s kappa),
    kappa=||L||^2/ell^2,
    Kcur=p beta(1-beta)(m_1-m_0).                        (Q4)

Consequently

    |Kcur|<=C sqrt(q s log(1+q s kappa)) p beta(1-beta),
    int |Kcur|^2/[p beta(1-beta)]
                     <=C q s log(1+q s kappa) R,
    int |Kcur|^2/p <=C q s log(1+q s kappa) R_2.          (Q5)

These bounds have NO log(M/R). The pointwise estimate precedes mixing the arbitrary incoming histories, so no conditional sub-Gaussian assertion about their mixture is required. There is no inverse rare-population mass and no density assumption on the incoming phase distribution.

## Q3. The unchanged anti-heat identities

Keep the Student kernel fixed throughout a single fraction interval and take

    S(s)=S_*+theta q(1-s)LL^T,  S_*>=0, theta>0.

The common fixed convolution commutes with the actual dilation current and with the Gaussian derivative. Therefore B10–B11 of the companion note are still EXACTLY valid, now for these observed densities:

    Cbin'=(1/(2s))int Kcur dot L^T grad beta/[beta(1-beta)]
                            +(theta q/2)F_L.            (Q6)

The Brier identity is unchanged as well. Young and Q5 give

    (theta q/4)F_L
       <=Cbin'+(C/theta)[log(1+q s kappa)/s] R(s),

    (theta q/2)int p|L^T grad beta|^2
       <=-R'+(C/theta)[log(1+q s kappa)/s] R_2(s).       (Q7)

The Student kernel has bounded relative derivatives at each fixed ell, so it also permits S_*=0 without a hidden singular density at the endpoints. Standard positive entropy regularization and finite fraction intervals give the identities; Q7 and the integrable small-s coefficient pass to s=0. The actual endpoint entropies remain part of the ledger.

## Q4. All fractions and all stable clock sizes

For a stable clock nu(dq)=c_nu q^(-1-alpha)dq, alpha=sigma/2, the elementary full integral is

    int_0^infinity nu(dq) int_0^1
                          log(1+kappa q s) ds/s
       =c_nu pi/[alpha^2 sin(pi alpha)] kappa^alpha.    (Q8)

Indeed int_0^infinity q^(-1-alpha)log(1+tq)dq
=pi t^alpha/[alpha sin(pi alpha)], by integration by parts, and int_0^1 s^(alpha-1)ds=1/alpha. Every mark size and every fraction are included. No terminal-fraction cutoff is used.

If a single honest bound R(q,s)<=R_* holds on the actual conditioned families, Q8 pays the full error by C kappa^alpha R_*. More generally Q7 retains the actual q,s-dependent risk under its exact weight, and no supremum bound is required to state that ledger. It is NOT legitimate to replace those risks by the risk of a different observation or a rare-cohort normalization.

For projected position L=r_physical I and a Student width ell comparable to r_physical^(1+1/sigma), kappa^alpha is of order 1/r_physical. Thus a dyadic physical-lag band would cost C R_* if its risk comparison were supplied. This removes the extra risk logarithm from the Gaussian-only companion. It does not remove the critical physical-lag measure itself.

## Q5. The exact remaining observer and chronology obligations

The fixed Student convolution is passive in Q6 because its width and orientation are fixed during this ONE bridge fraction. Varying ell with physical time, terminal lag, or operational time adds its genuine convolution derivative. In particular, choosing ell=r_physical^(1+1/sigma) in a two-parameter physical rectangle is not a free substitution. The covariance Hc in `challenge_projected_two_clock_entropy_rectangle.md` pays a Gaussian characteristic derivative; it does not automatically pay a moving Student scale.

A possible use is to hold ell fixed on one physical-lag band and retain its boundary terms before comparing neighboring bands. One must also compare the current projected observation to the actual spatial classifier channel before importing a spatial-risk bound. Current-atom and future-clock conditioning cannot be exchanged with a terminal posterior without its likelihood bookkeeping.

The coefficient in Q7 is favorable when the full remaining risk is small, but the anti-heat entropy edge has its exact positive sign. Neither Q7 nor Q8 supplies a positive physical fine-face estimate by itself. The original spatial-overlap and unrestricted Hölder target remain open.
