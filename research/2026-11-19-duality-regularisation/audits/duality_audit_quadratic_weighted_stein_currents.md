# Independent audit: arbitrary-observer quadratic Stein currents

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Candidate: `../notes/challenge_quadratic_weighted_stein_currents.md`, frozen blob `3ae3d26ac5e716c49ea0f886889981985a5e7a92`.

**Verdict: NO_GAP_FOUND in W3–W10, including the squared-feature carrier and the full-fraction integration.** The entire candidate was read; this audit certifies its requested covariance/current/source core, not a completed physical rectangle or a new fine-face identification.

## 1. Complete inputs and normalization

The full EWB source `research/2026-10-30-second-window/root_endpoint_weighted_bridge_flux.md`, blob `816b4fbec12fe4f69799c8a035574a5f46948465`, was fetched and read completely. The full WIC source `clock_terminal_weighted_increment_current.md`, blob `f42941a059ff41fe78c6843cff2ccc7011efd449`, was likewise read. They supply the actual stationary Markov bridge, the exact current, and the variance identity. The bounded-Gaussian comparison and elliptic Dirichlet form give the uniform logarithmic Sobolev and spectral-gap constants used below.

In normalized stationary coordinates the generator has the factor one half, so variance differentiates as `-V'(t)=int |grad P_t b|_tau^2 p`. In fraction/velocity coordinates, `C_s=Q tau`, `grad_w h_s=(Q s)^(-1/2)grad_z P_(-log s)b`. Consequently `int_0^1 int p_s |grad_w h_s|_(C_s)^2 ds=Var_p(b)`, exactly as in W10. There is no missing Q or fraction factor.

## 2. Arbitrary-channel covariance bounds

Set `f=h-Eh`, `F=E[W|O]`, and `Z=E[|W|^2|O]`. Gaussian comparison gives an exponential moment of `|W|^2/v`. Conditional Jensen gives exponential moments for both `|F|^2/v` and `Z/v`, without any regularity or likelihood-ratio condition on O.

The entropy variational inequality applied to the nonnegative densities f² and `E[f²|O]` gives all three estimates W5. Conditional Jensen contracts homogeneous entropy. The bounded-comparison proof of the Gaussian logarithmic Sobolev inequality is valid because its variational integrand `x log(x/c)-x+c` is nonnegative. It yields `Ent(f²)<=C v E|grad f|²` without differentiating the tilt.

For W3, expand the conditional covariance as `E[W f|O]-F E[f|O]`, use conditional Cauchy-Schwarz, and integrate W5. For W4, the exact identity is

    Cov(W,h²|O)=E[(W-F)(h-E[h|O])(h+E[h|O])|O].

Its last factor has conditional square at most `4 E[h²|O]`. The quotient in W4 is therefore bounded by `4 E[|W-F|²(h-E[h|O])²|O]`. Expanding with f gives exactly the four terms displayed in W7, each bounded by W5 and the logarithmic Sobolev inequality. The denominator is the actual squared-feature mass; it is not replaced by the unweighted observation mass. On its zero set h=0 conditionally and the covariance is zero. Form-domain approximation and Fatou justify the stated extension.

## 3. Full fractions, mixtures and source

At fraction s, `v=Q s` is comparable to q s. Dividing W3 or W4 by `q s²` gives a constant multiple of

    Var(P_(-log s)b)/s
           +int |grad_z P_(-log s)b|² p /s.

The substitution `t=-log s`, the spectral gap and the exact variance derivative integrate these two terms over the WHOLE fraction interval to `C Var(b)`. No endpoint fraction has been dropped, and no observer derivative is claimed to vanish merely because the covariance estimate holds for every observer.

For the squared-feature current, conditional Cauchy-Schwarz gives

    |(p h C grad h)^O|²/(p^O E[h²|O])
                     <=(p |C grad h|²)^O.

Since `C<=C_struct q I`, division by q and fraction integration are paid by the same unweighted Dirichlet variance. The actual positive source is `p |grad h|_C²`, and its integrated mass is exactly Var(b). These statements retain their own population carrier. Convex quadratic perspectives then pass through arbitrary incoming-history mixtures, with no rare-cohort normalization.

## 4. Scope and useful checks

The reverse debit `a Phi(b/a)=b-a-a log(b/a)` is the Bregman divergence of x log x with arguments a,b; on [0,1] its second derivative is at least one. Hence `(b-a)²<=2 a Phi(b/a)` has the stated orientation. Also `(sqrt(b)-sqrt(a))²<=a Phi(b/a)`, which is the useful square-root version for the companion target-indexed construction. Neither inequality supplies forward endpoint Doob entropy.

A squared-martingale population has a genuine positive source; W8–W10 do not declare it conservative. The across-history current, the physical target-domain passage and the native fine face remain separate obligations exactly as the candidate states. Within this scope the arbitrary-observer lemma and its correct-carrier bridge budgets are valid.
