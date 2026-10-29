# Independent audit of predictable stable drift-tilt cost

Date: 2026-10-28. Auditor: /root/lph_audit.
Source: `coupling_predictable_drift_tilt_cost.md`, Git blob
`60b965cc4fa62348f4778f5dc182101fb2b7a194`.
Verdict: **NO GAP FOUND**. The conclusion is confined to the displayed
bounded relative small-jump tilts; it is not a general coupling
impossibility result.

## DTA1. Construction and the actual sign of the changed drift

For 1<sigma<2, the stable bounds give

    c lambda r^(2-sigma) I <= M_r <= C Lambda r^(2-sigma) I.

For eta=M_r^-1 b and f(w)=eta.w on |w|<=r,

    ||f||_infinity <= C |b| r^(sigma-1),
    integral w f(w) K(w)dw = M_r eta=b,
    integral f^2 K=b^T M_r^-1 b.

Taking r=c0(1+|b|)^(-1/(sigma-1)), with c0<=1 sufficiently small,
therefore ensures |f|<=1/2 and gives the claimed upper cost exponent
sigma/(sigma-1). The choices are predictable when b and K are
predictable; invertibility and measurability of M_r cause no issue.

The compensator change and drift sign can be checked directly on the
same canonical paths. Under the original law the small-jump part is

    integral_(|w|<=1) w [N(dt,dw)-K_t(w)dw dt].

The likelihood stochastic exponential of integral f(N-K dt dw) makes
the new compensator K'=(1+f)K. Rewriting the same path expression as

    integral_(|w|<=1) w [N-K' dt dw]
      +integral_(|w|<=1) w(K'-K)dw dt

produces drift +b. Large jumps are unchanged because f is supported
in the unit ball. The tilted law is thus not claimed to remain
increment-even or to be a spatial translate of an original rough row.

For infinite activity the likelihood is the compensated stochastic
exponential; separately uncompensated integrals of its linear small
jump term need not exist. Its square-integrable martingale integral is
well defined because integral f^2 K is finite. A deterministic
integrable upper bound for this predictable budget gives a true
uniformly integrable exponential on bounded horizons, for example by
localization and its second-moment bound when the upper bound is given
per time, or the usual exponential entropy criterion for a deterministic
total-budget bound. The source explicitly assumes this payment.

For |f|<=1/2, both displayed relative-entropy integrands and the
Hellinger integrand (sqrt(1+f)-1)^2 are comparable to f^2 with absolute
constants. Relative entropies use the appropriate expectation under
the corresponding law; the asserted predictable cost scale is valid
pointwise before taking those expectations.

## DTA2. The lower bound is sharp in its stated control class

For any such tilt with finite E, the vector drift integral is absolutely
convergent by Cauchy--Schwarz and the local second moment. Splitting at
0<r<=1 gives

    |b|<=C E^(1/2) r^(1-sigma/2)
             +C integral_r^1 u^(-sigma)du
         <=C E^(1/2)r^(1-sigma/2)+C r^(1-sigma).

The first term uses the full E as an upper bound on its inner-ball
part. The second uses only |f|<=1/2 and the stable upper bound. With
r=E^-1/sigma when E>=1, both terms have exponent (sigma-1)/sigma.
For E<1, the whole-unit-ball Cauchy--Schwarz estimate gives
|b|<=C E^(1/2). Hence sufficiently large b requires
E>=c|b|^(sigma/(sigma-1)), matching the construction's power.

This is a predictable pointwise estimate and needs no regularity in
the departure variables. Its proof does not extend automatically to
unbounded relative tilts, changes involving arbitrary large increments,
or other coupling mechanisms. The source makes that restriction clear.

## DTA3. Terminal bridge diagnostic

For a prescribed magnitude |b(t)| comparable to
(T-t)^(1/sigma-1) near T, the sharp cost lower bound gives

    E(t)>=c (T-t)^-1.

Thus this specific terminal correction cannot have finite integrated
entropy budget within the stated tilt class. The divergence is
logarithmic. It neither proves that all successful couplings require
this drift at all late times nor turns infinite entropy by itself into
a proof of path-law singularity.

The final warning about different rough rows is also correctly scoped:
stable upper and lower bounds alone do not control their small-jump
Hellinger discrepancy, which can have infinite integral. Changing a
drift does not supply the common Markov continuation needed in the
actual receiver/Fourier proof. No unrestricted Holder estimate or
universal coupling obstruction follows from DTC.
