# Audit of the exact sharp-birth and capped-normalization diagnostics

Date: 19 November 2026 UTC. Reviewer: `/root`.

Candidates, read completely:

- SBB32, `../notes/alternative_sharp_birth_curvature_and_shear_budget.md`,
  frozen blob `f5401f8c96399cd869676458e39f58be575f96b9`.
- CSN32, `../notes/native_capped_spatial_normalization_scope.md`,
  frozen blob `71ab5032da3760c8e38dc3ebf9a1896ca3e4feef`.

**Verdict: NO_GAP_FOUND in the elementary classical birth result and
the explicitly scoped normalization diagnosis.** Neither gives the
missing history estimate or a no-go theorem for all normalizations.

## SBB: exact original actions, signs and full marks

At an exact sharp pair, the two opposite-anchor modulus inequalities
give `a0>=-delta^2 Phi` and `a1<=delta^2 Phi` at EVERY mark. Thus the
adverse sign sum Y is bounded by twice the absolute barrier second
difference. Simultaneously shifting both velocities leaves their
relative point unchanged and gives the additional exact inequality
`a0-a1>=0`. This is a shared global sharpness statement, not two
independent one-anchor bounds.

Writing X for the favorable sign sum, ellipticity directly gives
`2 D_L>=lambda int X-Lambda int Y`. Adding the adverse sign sum proves
the full absolute-curvature bound SBB4. The common-shift deficit bound
SBB5 follows by the same signed split. Different original sender rows
are allowed; no exchange symmetry is introduced.

At a classical maximum in both spatial variables their gradients
equal the relative-barrier gradient. The research-time equation then
gives `partial_t gap=-S+D_L+e1-e0`. An interior maximum yields equality
with zero; the INITIAL boundary of an available future interval yields
the upper inequality. A terminal boundary would reverse the relevant
one-sided comparison and is explicitly excluded. Combining this with
SBB4 gives the displayed O(alpha) plus positive-shear bound. In the
ordinary unit MAP geometry the shear is already O(alpha); in the
anisotropic geometry this cannot be assumed.

For a pure spatial pair, the lower-room function is exactly
`(1+|w|^8)^(alpha/8)-1`. Its inner bound is C alpha |w|^8, and its
outer bound is C alpha log(2+|w|)(1+|w|)^alpha. Both full stable
integrals are finite in the stated fixed subcritical alpha range.

For a nonsharp pair, the additive 2D in each opposite-anchor comparison
is real. It has infinite stable mass at zero and cannot be integrated
using only a mean bound on D. The fixed-stage smooth split gives
`C alpha+C D rho^(-sigma)+C C_j rho^(2-sigma)`; optimizing at the
square-root scale gives the stated C_j-dependent defect. The free-flight
boundary identity has the correct signs, but free flights are not
silently substituted for actual source laws. Thus no full history
claim follows from this birth calculation.

## CSN: what the particular cap loses

A bounded spatial denominator no longer carries FAN's A-dependent
penalty at far same-velocity pairs. Bounded fields can retain order-one
far oscillations, while the permitted unbounded native growth class
can even make the quotient infinite. An unbounded isotropic floor
restores finiteness but does not restore that particular A-dependent
comparison. These are diagnoses of the proposed gauges and the existing
FAN proof, not universal impossibility statements.

A restriction on the spatial separation permits a boundary maximizer.
With outward ballistic shear there is no guaranteed positive future
strip inside that restriction. The derivative of a smooth patch across
a shell of width r has its stated discrepancy-over-r cost. The current
Holder envelope alone does not make that cost small after division by
alpha. The text correctly distinguishes failure of this supplied upper
bound from a lower bound on every possible patch or actual occupation.

The stated next requirement is concrete: a genuine source-preserving
patch with its ACTUAL entrance and integrated shell/receiving debit
o(T), while retaining the original receiving mass and small-gap
conditions. Such a lemma is not supplied by the existence of a formal
cap. The already proved VSG/PAF positive results are not altered.
