# Audit of bounded full-increment curvature rigidity

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate read in full: `notes/challenge_bounded_full_increment_curvature_rigidity.md`,
exact Git blob **2f29eb2ea46a39aad421848336542c2231ced53c**.
Outcome: **NO_GAP_FOUND for the global exact functional theorem
and its explicitly conditional dual application.** No near-null,
changing-carrier, or killed-box conclusion is certified.

The theorem and proof are self-contained. The exact GST/RDI current
definitions used in its application were also read completely.

## 1. Regularity bootstrap

At a centre/increment where delta^2 U is nonzero, R1 makes both
the corresponding delta^2 V and the multiplier nonzero. The ratio
of the continuous second differences therefore gives a continuous
multiplier bounded away from zero on one small ball. Dividing the
reflection identity at those centres and averaging gives R3 with
the displayed coefficient `c=int rho/a` and a constant containing
only centre values. The reflected V integral is a convolution with
a smooth compactly supported kernel. The other reflected integral
is C4 locally in the receiving variable because U is C4 and its
integrable coefficient is compactly supported. Global boundedness
of derivatives of U is not needed for this local differentiation.
Thus V is C4 globally as claimed.

## 2. One-dimensional rigidity

On a component of `{V''!=0}`, both the second- and fourth-order
Taylor coefficients of the FULL increment identity are exact.
The ratio a=U''/V'' is C2 and differentiation gives

    a'' V''+2a' V'''=0,
    (a'(V'')^2)'=0.

A component equal to the entire real line would make bounded V
strictly convex or concave, which is impossible. At a finite
component endpoint, V'' vanishes and its local C1 bound makes
`1/(V'')^2` nonintegrable. Hence the integration constant must vanish
because a is bounded. This gives one interval with a constant A.

For F=U-A V, its local affine representation and the original full
reflection family extend the affine identity to every real point:
two interval centres generate every sufficiently small translation.
Boundedness eliminates the slope. The proof correctly uses full
increments at this step; the differential equation alone would
not establish the result.

## 3. Higher dimensions and exceptional centres

At a point with nonzero Hessian of V, the nonzero quadratic directions
form an open dense set of the sphere. The one-dimensional argument
along every such line has the SAME slope a(x0), determined by the
second derivative at its common centre. Continuity then extends the
affine relation from the dense union of those lines to the full space.

For the almost-everywhere version, Fubini and continuity in increments
give all increments at almost every centre. Approximating a missing
centre by good centres and taking one bounded-multiplier subsequence
gives a single limiting scalar valid for every fixed increment, hence
the full continuous identity. The stated rational-increment convention
is a valid measurable way to fill the multiplier afterward.

## 4. Dual rewrite and limits of the conclusion

The exact full-current algebra is

    c=delta^2(Bbar-Abar)+(1-2r)delta^2 Abar.

Thus c=tau*chi*(1-2r)delta^2 W is precisely
`delta^2 U=-(1-2r)delta^2 V` for
`U=Bbar-Abar`, `V=Abar-tau*chi*W`. The multiplier bound is one
regardless of tau. At each finite classical stage V is bounded and
continuous and U has the required C4 receiving regularity at fixed
positive observer ages. These hypotheses are correctly distinguished
from a bound uniform in the native stage.

The cosine/sine example correctly shows that a proper source box is
insufficient. Likewise a small weighted L1 residual under a changing
source carrier does not supply the exact global centre identity.
The candidate explicitly retains both limitations and all degenerate
cases; none is resolved merely by this rigidity theorem.
