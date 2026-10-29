# Independent audit of full inverse hinge-source integrability

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: ihl_full_source_integrability.md, Git blob 14ea4b2d88d885e915ec82e6d31729ec9973d379.
Result: NO GAP FOUND in the stated quantitative corollary.

I reconstructed the hinge integral directly. In dimension one the
factor 1/2 cancels the two even half-lines, giving the upper bound
Lambda times integral_g^R (w-g)w^(-1-sigma)dw. For sigma>1 its
infinite-radius value is g^(1-sigma)/(sigma(sigma-1)); for sigma=1
the finite-radius integral is log(R/g)-1+g/R; for sigma<1 it is at
most R^(1-sigma)/(1-sigma). The zero contribution for g>=R is kept.
Dividing by g^2 gives exactly the three claimed powers of |T_y|.
The logarithm is absorbed by any strictly positive power margin,
which explains the strict epsilon<q/2 at sigma=1. At sigma>1 the
claimed improvement above L1 requires q>sigma-1 and is correctly
conditional. The actual finite source identity supplies only L1
when that inequality is unavailable.

The threshold-averaging paragraph is also correct: for a fixed
interval of length 2M, the integral of |b-c|^(-q) in c is uniformly
bounded for 0<q<1, independently of b. Fubini gives almost-every-c
superquadratic inverse tangential regularity even without a stable
law. PTC's every-threshold and conditional structural statements are
stronger. None of these estimates enlarges the restricted test class
in IHL3.2. No boundary lift or graph exclusion is inferred.
