# Root review of SDE32

Date: 19 November 2026 UTC. Reviewer: `/root`.
Source: `../notes/native_smoothed_envelope_all_order_dini_entropy.md`,
Git blob `1a0d1f018dca1e6deb955d016ff10a3530c8b92e`.
Verdict: **NO_GAP_FOUND in the conditional actual-law entropy statement.**

The complete SDE32 and SCM32 sources were read, as was the exact EAD
source `c768eb6483a15983af4500de266b21f73296f129`. The requirement of
a legitimate actual smoothed-envelope source law is retained; this
audit does not replace it with a formal generator.

The L2 reverse triangle inequality transfers the metric square-root
Lipschitz estimate from U to its average V. Integration by parts in
the compatible translation direction `(-(t-T_*)e,e)` gives the
physical velocity Hessian. Its metric squared length is A_Q(t), so
the zero-mass second derivative of the mollifier yields exactly the
bound `C A_Q(1+sqrt(V)/eta)`. Applying the metric estimate on the
two actual velocity segments gives SDE5 without an original Hessian.

For sigma<kappa<2, the full regularizer source retains both radial
denominators `1/(kappa-sigma)` and `1/sigma`. The critical squared
residual has small-mark power 2(2-kappa)>0 against dr/r; its exact
capped integral is the displayed logarithm divided by 2-kappa.
Large marks have finite full stable mass and are included. The
remaining height dependence is log(1+V), paid by Jensen on the
same stopped source law and its Bihari mean-height bound.

Continuing by the midpoint at the literal exit preserves the
kinetic path and all upper-tail moments. Disintegrating its actual
marked flux conditional on phase produces the same forward equation,
an even elliptic effective multiplier, and the requisite squared
residual bound by conditional Jensen. EAD is applied to this actual
flux, not to a newly asserted Markov realization. A constant Hilbert
summand m and that residual satisfy its precise hypotheses.

The conclusion is phase-time LlogL, not a terminal density at every
time. The smoothing birth cost eta^2, metric and eta logarithms,
physical time normalization, and source/contact-image distinction
are all retained. The separate unweighted square-action threshold
sigma<4/3 is not confused with the all-order critical Dini result.
