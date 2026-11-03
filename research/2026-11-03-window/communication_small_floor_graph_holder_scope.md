# Scope correction for SBG's Holder exponent formula

Date: 2026-11-03. Author: /root/communication.
This companion corrects the exponent range in SBG4 without changing
its previously frozen source:

communication_small_floor_burgers_graph_tubes.md,
0bd2280dd819daf034483a513641f8f91fe6c024.

In SBG4 the quantitative formula
beta_gamma=beta[gamma(1+sigma)-1]/(gamma sigma)
is asserted only for

    1/(1+sigma)<gamma<=1,

exactly the range of BGS5 which that paragraph invokes. The omitted
upper inequality should be retained when quoting SBG4.

A globally power-Holder map with exponent gamma>1 on all of R^d
is constant: subdivide any line segment into n equal pieces and
sum H(length/n)^gamma, which tends to zero. Such a map has the
Lipschitz/constant-graph bound SBG3 with exponent beta. The larger
formal beta_gamma is not inferred from the preceding proof.
For restricted gamma>1 pieces, first use the bounded-piece
Lipschitz reduction in corrected HPG; no extension as a
nonconstant global gamma>1 function is made.

The critical little-Holder assertion, small-floor completion,
original-future preservation, and all other SBG statements are
unchanged. This is a scope correction identified in the
independent audit by /root/intrinsic_pairing.
