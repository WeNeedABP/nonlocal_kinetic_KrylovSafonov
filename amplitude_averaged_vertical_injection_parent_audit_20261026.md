# Parent reconstruction of amplitude-averaged vertical injection

Date: 2026-10-26. Reviewer: `/root`.
Frozen source read completely: `amplitude_averaged_vertical_injection_20261026.md`,
blob `700c1ccc00840737c4e2656852ab6e8de2bd6772`.
Verdict: **NO_GAP_FOUND for AVI1--5 in their specified auxiliary scope**.

This report preserves the parent's independent reconstruction completed
at the observed clock 14:17:35Z. A second reviewer subsequently wrote a
separate report at the initially shared filename; both reconstructions
are retained. The reviewer discussed the injection problem with the
author and identified the small-q failure of a direct coarse matrix
bracket. The author supplied the log-amplitude repair. This is not blind
review, formal verification or expert certification. FPV, TCG and GSC
inputs were read and the relevant scaling and integrability reconstructed.

The order `q E_v <= (q/A)C` bounds the true covariance-injection loss by
the multiplicative loss. Integrating over log amplitude cancels overlap
of two shifted intervals. The remaining length is at most
`min(log(1+y),log(a_1/a_0))`. Its O(y) small-y behavior is obtained after
averaging, without a pointwise Gaussian Fisher assertion.

The q substitution gives `A_h^(-alpha)y^(-1-alpha)dy`; joint marginal
self-similarity gives dh/h. Using one realized C_1 under this nonnegative
h integral requires only marginal scaling and a fixed prior. Bounding
C_1 between mI and MI reduces to
`H_h=diag(h^(2+1/alpha),h^(1/alpha))`. For b>=a, setting
`R=(b/a)^alpha` gives `a H_(Rh)>=b H_h`, so the monotone diagonal family
has the logarithmic telescope `alpha B log(b/a)`.

The resulting y integrand is bounded by
`C y^(-alpha)(1+log(M/m))` near zero and by
`C y^(-1-alpha)(1+log y+log(M/m))` near infinity. Both integrate for
every `0<alpha<1`. Two separated stable-clock intervals give all
negative moments of m and A; M has small positive moments. These prove
the weighted log-condition-number integrability by Cauchy--Schwarz,
without assuming independence of A, m and M.

On the fixed latent L2 space, Gaussian garbling orders the quadratic
forms `0<=K_C-K_D<=I`. For the positive contraction T=K_C-K_D, the
spectral inequality `T^2<=T` proves AVI4. Constants are fixed by both
predictors, so the difference acts identically on centered labels.

Cauchy--Schwarz over q, h, amplitude and copied future clock bounds the
specified AVI5.1 expression. The first factor is
`H log(a_1/a_0)` times disclosure energy; the second is AVI1. The label
and prior in the predictor remain fixed across q, while J_q is allowed
to vary. Cauchy--Schwarz over physical time then gives AVI5.3. A fixed-prior
quadratic disclosure remainder is `inner(J,KJ)<=E J^2`, so it has the
stated Gamma cost as well.

The claim is a bound for the specified correction. It does not identify
that expression with all terms of an unproved global colored entropy
identity. Copied-clock seams, physical transport, changing current priors
and the coefficient/color Hessian term still need exact matching. No
spatial upper comparison or full-target conclusion follows here.
