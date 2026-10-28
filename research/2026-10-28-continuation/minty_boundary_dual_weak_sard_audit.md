# Independent audit of the full dual-Airy weak-Sard countertest

Date: 2026-10-28. Auditor: /root/minty_boundary.
Source: entropy_compatibility_dual_weak_sard_countertest.md,
Git blob e810b741b1c82de684fdd9c3f306c914c06f399e.
Outcome: NO GAP FOUND in EWS1--5 and its stated geometric scope.

The complete source was read. The Liu--Maly primary PDF was opened
independently and Theorem 1 on page 4 inspected directly:
https://www2.karlin.mff.cuni.cz/kma-preprints/2015-pap/2015-499.pdf
It does give the simultaneously required strict convexity, W2,p for a
chosen p<2, rank-one-a.e. Hessian, and a gradient Holder exponent chosen
above 1/2. Thus alpha=3/4 and p=3/2 are legitimate inputs, not an
assumption inferred from mere C1 regularity.

1. On an interior compact ball the gradient image has positive area by
injectivity and invariance of domain. Holder continuity bounds the
image of every small ball by a ball of radius C r^alpha, proving the
stated Frostman exponent 2alpha. Layer cake gives finite I1 energy.
Polar Fourier integration then gives square-integrable one-dimensional
projection transforms for almost every direction; Fourier inversion
identifies an L2 density for each such projected finite measure.

2. The angular inverse-gap integral is exactly
lambda |n_y|^(2+q)|n_t|^(-q). It is integrable over rotations for q<1,
and the exceptional axis alignments have zero rotation measure even
when integrated against the Hessian trace. Thus one may choose the
same rotation for the projection property, the ordinary Airy algebra,
and the q=1/2 inverse-gap integral. MDI then supplies F in W1,5/2 on
compact dual subdomains with the stipulated physical localization.
No uniform every-threshold estimate is inferred.

3. For a Borel subset A of the compact physical ball, P maps G^{-1}(A)
injectively onto grad U(A). This follows from strict convexity and C1
regularity at the original points, independent of the extension outside
the paid region. The Lipschitz area formula and MAR's alternatives
DP=Id on E and detDP=0 on R give precisely
mu(A)=Leb(E intersect G^{-1}(A)). This direction of the area formula
uses a Lipschitz map and does not presume Lusin N for grad U.

4. The partial map L=(P1,s2) has Jacobian one on E. On almost every
fixed-s2 line, its first component is monotone; two derivative-one
points cannot have the same value, since that would make the intervening
interval constant. Removing null exceptional sets therefore makes L
injective on E, and its area formula gives the exact unit-density
pushforward onto Z. MDI yields grad F=0 there, while conjugacy gives
F(L(s))=G2(s). Hence the critical pushforward is exactly the nonzero
L2 spatial projection of mu. Restriction to one compact active-chart
piece preserves nonzero mass and L2 domination if needed.

5. Since W=U+y²/2 is C1 and strictly convex in the physical interior,
its gradient is a homeomorphism onto its open image. A short physical
horizontal line through every point of K therefore maps to a continuous
nonconstant arc in one F-level set. Its component has positive H1
measure, at least the distance between two distinct arc points. Thus
the example violates the weak, not merely relaxed, critical-pushforward
condition. The argument is local; if a compactly supported global test
function is desired, select a positive-area compact chart piece and
multiply F by a cutoff equal to one on a neighborhood of that piece.
Shorter level arcs stay in that neighborhood and preserve the failure.

The countertest retains full convex rank-one Airy and MDI compatibility,
but it does not provide finite positive physical hinge divergences or
an actual stable law. Those omissions are explicit and essential.
