# Independent audit of the continuous-source-clock reset calibration

Date: 2026-11-02. Auditor: /root/physical_response.
Verdict: NO_GAP_FOUND in the explicitly non-kinetic calibration scope.

Audited entropy_continuous_source_clock_reset_calibration.md (RSC),
frozen Git blob 600fa819f4c54cce8825b56c1d4bda6e5d2df69a, in full.
The model has Brownian diffusion and atomic resets. It is not a law
in the original pure-jump stable kinetic class and is not a target
counterexample.

## Reconstruction

1. The stationary density m(x)=sqrt(2lambda) exp(-sqrt(2lambda)|x|)/2
   has the stated distributional derivative jump. Thus
   m''/2=lambda m-lambda delta_0. Brownian local time uses the usual
   occupation-density normalization. Its mean rate is m(0), so
   C=sqrt(2lambda)L^0 has exactly the reset postsource measure.
   Actual source and inverse-local-time samples start their common
   Markov future from zero. Their strict-future pairings therefore
   identify the reversed continuous clock as the predictable
   compensator of the actual reversed reset count. The calculation
   uses the real source chronology, not only equal expected masses.

2. Conditioning on the last reset age r gives exponential density
   lambda exp(-lambda r), current Brownian density p_r, and pre-reset
   mean tag lambda. Hence the stationary tag density is

     lambda(lambda+c) integral_0^infinity exp(-(lambda+c)r)p_r dr,

   exactly RSC2. The Gaussian resolvent gives A_h=sqrt(lambda(lambda+c))
   and decay b_h-a. For the tag beginning at time zero, the pre-reset
   expectation is lambda(1-exp(-c(t-r))), giving both terms and the
   sign in RSC4. The no-reset branch contributes zero to this actual
   tag. Its buffered source germ is the continuous posterior value
   at x=0, of order h^(-1/2), not the actual post-reset tag mean.

3. The stationary recent density is lambda b_h exp(-b_h|x|)/2.
   Integration of log a_h therefore gives

     integral a_h log a_h m=lambda log A_h-lambda(b_h-a)/b_h.

   The entropy difference from this expression is uniformly bounded.
   Rescaling y=b_h x yields the fixed Laplace probability weight and
   coefficient one half in the normalized entropy. The finite-horizon
   posterior deficit is nonnegative, has m-integral lambda exp(-t/h),
   and is bounded pointwise by the stationary posterior. Its entropy
   difference is consequently bounded by that mass times log(1+A_h).
   This pays both the total entropy asymptotic and the full state-measure
   limit on buffered strips.

4. In the actual reverse entropy identity, the source term after
   multiplication by h is lambda log(1+A_h); the death term is
   integral a_h log(1+a_h)m. Their difference tends to lambda.
   The correction integral of log(1+1/a_h) against the recent density
   vanishes by the same Laplace rescaling and the integrable bound
   log 2+|y|. The stationary entropy faces cancel. For the actual
   finite-horizon tag all source/death corrections and both entropy
   face differences are exponentially small on a buffered strip.
   This proves h E R_all(I)->lambda |I| and hence a zero logarithmically
   normalized remainder, while the normalized ordinary entropy is
   one half of the genuine source phase measure.

## Meaning and restriction

The example rules out a proof that uses only actual common-source clock
continuity, finite clock/count moments and the abstract reverse entropy
identity to force full logarithmic payment. It preserves these actual
objects and still leaves half of the normalized source entropy as ordinary
entropy concentration. The Brownian term, atomic reset and absence of a
kinetic whole graph are explicit violations of the target hypotheses.
None of the stable kinetic conclusions is contradicted by this calibration.
