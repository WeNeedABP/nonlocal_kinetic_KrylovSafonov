# Independent audit: injective Minty maps and finite exceptional perimeter

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: `minty_injective_finite_perimeter_reduction.md`, Git blob
`caa5f189576b905af2a77e13a8e6618ef0261024`.
Verdict: **NO GAP in the conditional implication**, including localization.
No finite-perimeter premise is established from actual stable sources.

Let Omega be an open physical patch on which U is C1, convex, and W2,1.
Set F(z)=z+grad U(z) and S=F(Omega). Strong monotonicity makes F injective,
and its continuity and invariance of domain make S open. The resolvent
G restricted to S is its Lipschitz inverse, so G:S->Omega is a homeomorphism.
These facts give the exact localization needed for the boundary push.

If mu_j=div L_j is locally finite on S, and phi belongs to C_c-infinity(Omega),
then phi composed with G is Lipschitz with compact support in S: its support
is contained in the compact set F(supp phi). The compact set remains inside
S because supp phi is compactly contained in Omega. Extend the distributional
integration by parts to this Lipschitz test using the standard normal-current
approximation. Then

    integral phi(G(s)) dmu_j(s)
      =-integral L_j(s).DG(s)^T grad phi(G(s)) ds
      =-integral B_j(z).grad phi(z) dz=0.

The last equality uses MAR's exact forward current identity and the original
mass or momentum conservation. No cutoff derivative at the edge of the
physical or parameter patch occurs: the pulled-back test already has compact
support in its corresponding interior. Preimages of physical compact sets
are compact, so the pushed measure is locally finite as well.

Hence G_#mu_j=0. A homeomorphism has a Borel inverse; testing Borel subsets
inside compact exhaustions gives mu_j=0. EMT's exact identities imply both
distributional derivatives of 1_E vanish. Therefore 1_E is almost everywhere
constant on every connected component of S. If R has positive area there,
the constant must be zero, exactly as claimed by the source.

There is also an automatic check of that last nondegeneracy in the stated
open-patch setting. For any nonempty open component S0 of S, G(S0) is open
and nonempty. The injective Lipschitz area formula gives

    |G(S0)|=integral_{S0} det DG(s) ds>0,

using an exhaustion if either side is infinite. Thus the ordinary region
R={det DG>0} has positive area on S0. Consequently local finite perimeter
on a nonempty component forces |E intersect S0|=0 without an additional
ordinary-region assumption in this setting.

EWS/EGS have C1 strictly convex rank-one W2,p potentials and a positive-area
exceptional set on an interior Minty patch. Applied to their connected patch,
the contrapositive shows E is not locally of finite perimeter everywhere
there. This is a geometric obstruction to a generic perimeter theorem, not
a counterexample to a theorem that also uses the unpaid actual positive
hinge-source identities. The actual-law whole-graph and occupation-AC
assumptions remain separate from the original LSP spatial label.
