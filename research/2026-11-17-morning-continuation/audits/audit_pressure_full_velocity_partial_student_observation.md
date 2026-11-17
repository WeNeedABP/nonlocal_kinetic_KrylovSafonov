# Audit of full velocity covariance under partial Student observation

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: PCM27 v1, blob 6cc817637fb8b69842e01e71e1bdaba4457a3731
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction.
SCOPE_CHECKED_AND_NOT_CHECKED: Exact Student marginal, all-output covariance
 after coarsening, full-V conditional moments under partial position
 observation, mixed m-by-D pressure tensor and fixed-noise collision
 ledger. No projected natural process, decoder bridge, or target theorem.
VERDICT: NO_GAP_FOUND
```

The complete frozen PCM source and its local hash were read. The reviewer
had previously read the complete MAL, NML, ZAF, ARS and PPC sources and
authored OCL's binary-pressure argument. The Student coarsening mechanism
was proposed by alternative_route and written by root; this reviewer did
not participate in that derivation before receiving the audit task.
This is a written scope review, not formal verification.

## 1. The exact dimension shift in the Student exponent

Extend the orthogonal coordinate projection P to an orthogonal rotation.
Radial invariance of the full Student density allows integration over
the D-m hidden coordinates. For `B=b+D-m`,

    int_(R^(D-m)) (1+|y|^2+|u|^2)^(-B/2)du
       =C (1+|y|^2)^(-(B-D+m)/2)
       =C (1+|y|^2)^(-b/2).

The change of variable u=sqrt(1+|y|^2)w verifies both the exponent
and the finite constant. Since the full distribution is normalized,
the remaining density is exactly the normalized m-dimensional Student
profile. The conditions B>D and b>m are equivalent. This retains the
tail margin b-m, rather than incorrectly retaining B as the marginal
exponent.

## 2. Coarsening preserves the FULL covariance floor at every output

On one enlarged probability space take independent Z_D and set
`Y_full=X+epsilon Z_D`, `Y=P Y_full`. The usual total conditional
covariance identity gives

    Cov(V|Y)=E[Cov(V|Y_full)|Y]
                         +Cov(E[V|Y_full]|Y).

Both matrices are positive semidefinite, and the first is at least the
same kappa Id_D when the full-output floor holds. This is a coarsening
of an observation; no physical process or ground profile is projected.

The source's stronger every-output wording is justified here. Write all
posterior moments canonically as positive-kernel integrals. The partial
output density is the integral of the full output density over the hidden
coordinates. The same Fubini identity holds for the first and second
velocity-moment numerators. The finite actual second moment and bounded
partial kernel make those integrals finite at every partial output; the
partial density is strictly positive. Conditional Jensen controls the
integrated square of the full-output mean. Thus the covariance identity
has the declared pointwise versions, rather than combining unrelated
almost-everywhere representatives.

MAL can be applied with full Student exponent B without requiring a
moment of order B. Its proof uses bounded relative translation estimates
on killed small segments and the actual finite second moment; it does
not impose B-plus-moment integrability on the parent law. Applying it
separately to each original color is legitimate by birth measurability
and homogeneity. Hence PCM3 follows with all stated mass and smoothness
uniformities.

## 3. The conditional moment threshold uses the observed dimension

For a normalized original color, projected compact birth and PX'=PV give
`<PX_t><=C(1+sup|V|)`. The Student upper numerator comparison requires
only the joint moment `<PX_t>^b<V_t>^p_*`, bounded by the full path
moment of order b+p_*. The compact-mass lower denominator gives the
epsilon^(-b) factor exactly as in PPC.

Thus the needed strict condition is b+p_*<D+2sigma, while normalizability
requires b>m. Nothing changes b into B in this calculation, since the
actual observation being conditioned on is the marginal m-dimensional
one. Conditional Lyapunov gives the displayed third-moment width loss.
Full V, rather than only PV, can appear in the numerator because its
norm is already controlled by the same full path supremum.

## 4. Reconstructing the mixed pressure tensor and collision

At a fixed partial output, regression is on all of V. The normal equations
are `E_y e=0` and `E_y[eV]=0`. Frozen physical transport differentiates
the output through PX'=PV and contributes

    2 E[e (PV) dot grad_y(a+b_V dot V)].

The intercept term vanishes by P E_y[eV]=0. Subtracting the conditional
mean in both velocity factors removes all remaining cross terms by the
same normal equations. The remaining tensor is exactly

    H=E_y[e (P A) tensor A],

with m output rows and D feature columns. It is P times the full
residual second-moment tensor, so the full binary third-moment bound
also bounds H. The spatial score projection gives an m-row derivative
matrix in the SAME full-D covariance metric. Their Cauchy contraction
therefore yields PCM7 with the stated dimensions and powers.

Velocity jumps do not change the position observation. The full natural
directional sector applies to b_V itself, giving the immutable collision
`2E[e b_V dot L_Q V]-J<=2C_L R-J/2`. Hidden coordinates produce no
additional spatial term; they remain in the feature, the law, and J.
Fixed-width cutoff removal is justified by the actual full moments and
covariance floor. This proves PCM8 at its declared fixed-noise scope.

## 5. Estimator comparisons and unresolved interfaces

At the same observation, affine functions of PV form a subclass of
affine functions of V, so allowing full V decreases risk. At the same
full-V feature, coefficients measurable with respect to P Y_full form
a subclass of coefficients measurable with respect to Y_full, so
coarsening position observation increases risk. Both comparisons use
one joint law and the exact marginal coupling of Section 1.

At genuine product birth, full V is independent of the spatial/color
pair and observation, so the slope vanishes. A decoder depending only
on PX is an admissible intercept; one depending on hidden coordinates
is not automatically available. The source retains this exact native
decoder/face restriction and makes no target-level claim.

No gap was found in the exponent matching, pointwise covariance
coarsening, observed/ambient moment separation, mixed-dimension
transport, or complete collision ledger. The covariance result is
stronger than PPC1 and does not invalidate PPC's direct proof.

## Frozen sources

- MAL26 v2: `339fb2fb8f461747a991a78c011f0af2b1660066`.
- NML v2: `4e3c82f3e99140dcb5623cce6f500514d923e758`.
- PPC27 v1: `ceb96e2862ca84afb144935e06228a8e17aaa501`.
- ZAF26 v2: `d2c5c15fb8a85feff665ae64adb598835bb55ad9`.
- ARS26 v2: `1d6a1b228045c2575974a15936762c43e79e1c7d`.
