# Whole review of the kinetic Monge--Ampere energy and cofactor source weight

Reviewer: `/root/kinetic_abp`. Date: 2026-10-25.

Frozen sources reviewed completely:

- `kinetic_monge_ampere_energy_20261025.md`,
  `da13a5ee9f4bd7cc2cab16952c9ecfd2f5903129` (KME1--6).
- `kinetic_cofactor_source_20261025.md`,
  `4ea05f159d032638613d20d020bc1cc7db9f05d2` (KCS1--4).

The sole post-review source refinement replaced “bounded measurable output
region” by “bounded Borel output region” in KCS1. The resulting frozen KCS
blob is `a08f5252686bfbaab58c3ea6a53fb3ca23aa8cf8`; that refinement was
verified and is also covered by this verdict. It implements exactly the
measurability convention recorded below and changes no formula or proof.

**Verdict: NO_GAP_FOUND in the exact smooth auxiliary claims**, with the
projection-measurability convention below. The entire two-file argument was
reconstructed, including first and second variations, all displayed kinetic
and cofactor identities, source changes of variables, and boundary terms.
The author and reviewer share research context; the author disclosed the
intended source direction and the normal-cone limitation, and these were
independently checked.

This is not a positive estimate for the collision term, a nonsmooth
contact-map extension, a projected maximum estimate, or a target theorem.
The KJS contact identities used as input were inspected directly in their
stated smooth-contact scope; this review does not extend their scope.

## KME1--2: variational identities and positivity

Writing `N_theta=A^{-1}+theta D^2F` makes
`J_theta=det(A)det(N_theta)` and
`C_theta=det(A)cof(N_theta)`. Hence

\[
 \partial_\theta J_\theta=C_\theta:D^2F,
 \qquad \delta J_\theta[\phi]
     =\theta C_\theta:D^2\phi.
\]

The symmetric Hessian cofactor is divergence-free. Two integrations by
parts therefore move `D^2` from the variation to `F`, producing
`J_theta+theta partial_theta J_theta`; integration in `theta` gives `J_1`.
The boundary term is exactly
`theta(F C_theta grad phi-phi C_theta grad F) dot n`, with the sign in
KME1.4. It vanishes under the stated compact support or simultaneous zero
Dirichlet conditions, not under arbitrary boundary values.

Differentiating the first variation gives
`delta^2 E=-integral grad phi dot C_1 grad phi`. Under semiconvexity,
`N_1>=0`, and its cofactor is positive semidefinite, including singular
matrices. Thus the stated concavity is valid. The lower energy estimate
uses
`I+theta A^(1/2)H A^(1/2)>=(1-theta)I`, whose determinant is at least
`(1-theta)^n`. The upper estimate follows from concavity along `rF` and
the tangent at zero. It is an integrated inequality and makes no
pointwise bound on the Jacobian.

## KME3--4: kinetic evolution and relative energy

For the linear kinetic drift,

\[
 TH=D^2(TF)-B^TH-HB,
\]

while `A'=BA+AB^T`. Multiplication gives the exact commutator expression
in KME3.1. Its determinant variation vanishes even at singular matrices,
either by the polynomial cofactor identity or by continuity from invertible
ones. This leaves `T J_theta=theta C_theta:D^2S`.

The divergence of the proposed flux is

\[
 \int_0^1\theta\{F C_\theta:D^2S
                       -S C_\theta:D^2F\}\,d\theta,
\]

because its mixed gradient terms cancel by symmetry. Adding the remaining
`S` terms gives `S J_1`, reproducing KME3.3--4. Integrating on a fixed
domain yields exactly the boundary flux `Fflux-b e`. The moving-domain
statement also checks: Reynolds' term cancels the kinetic flux, while
zero boundary values along a material boundary give `S=0`, killing both
cofactor boundary factors. Zero data on a fixed boundary alone do not
give that conclusion.

The shear-coordinate alternative has unit Jacobian and transforms the
matrix to `A_0`, providing a separate check of the full-space evolution.
The relative-energy definition for `c+U` is finite and equals `E_A(U)`.
The stated integral of `det(I+theta A D^2U)-1` is zero for compactly
supported smooth `U` by the null-Lagrangian Hessian-minor expansion.
The source correctly retains the boundary qualification on finite domains.

## KME5--6: what the contact source change does and does not say

At a genuine smooth KJS contact, stationarity reconstructs the input
point uniquely and the sheared penalty cancels transport exactly. Thus
`S=(L_K f)(Phi)+h(Phi)` is the appropriate equality. The full Jacobian
area formula and injectivity give the stated projected-source `L^1`
bound when contact velocities lie in `B_R`.

The collision integral is still the original nondivergence collision
integral on a contact image; no symmetry or sign was introduced in the
review. Likewise, a convex-gradient shock has a filled-in normal cone
whose interior points need not be actual maximizing input contacts.
The warning about this singular part is mathematically necessary.
Nothing in KME1--5 establishes the missing contact-source inequality
there, and the source does not claim that it does.

## KCS1: the projected cofactor identity

In two dimensions, for the stated quarter-turn `R`,
`(Ra)^T cof(N)(Ra)=a^T N a`. Since `D Phi=A N` and `a=A e_x`,
`partial_a Y=a^T N a`. This proves `b^T C b=Delta partial_a Y>=0`.
The direction is `A e_x`, not `A^{-1}e_x`.

In coordinates `z=u a+r b`, the area factor is `|a|^2` and
`Y_u=partial_a Y`. The normalization in `b_hat` cancels that factor,
leaving `Delta integral g(Y)Y_u du dr`. Monotonicity on each line gives
the one-dimensional substitution bound. The range of
`r=b dot z/|a|^2` has diameter at most `diam(E)/|a|`, and
`Delta/|a|<=epsilon_v` for the kinetic matrix, proving KCS1.2--3.

**Measurability precision:** the displayed set-theoretic projection of
an arbitrary Lebesgue-measurable set need not itself be Lebesgue
measurable. The first inequality is understood for Borel `E` (which
includes the intended smooth-region setting), or with the projection's
outer measure; alternatively one can use the measurable set of
nonzero Fubini slices. The diameter bound and all subsequent conclusions
are unchanged. This is a scope convention, not a missing analytic bound.

## KCS2: the positive quadratic Jacobian moment

Expansion of the two-dimensional determinant gives its linear Hessian
term and `Delta det(D^2F)`. Twice integrating the linear term against
`(e dot z)^2/2` gives `(e^T A e) integral F`. For `e=e_x`, direct
integration first in velocity and then in position gives

\[
 \int\frac{x^2}{2}\det D^2F
      =-\frac12\int F_v^2.
\]

Rotation and homogeneity give the displayed general `R e` formula.
Semiconvexity and `F>=0` imply

\[
 \int((R e)\cdot DF)^2
 \le (R e)^T A^{-1}(R e)\int F
 =\frac{e^T A e}{\Delta}\int F,
\]

which proves the factor-one-half lower bound. Compact support justifies
every integration against the quadratic weight.

## KCS3--4: rotation and residual terms

Testing `TJ=div(C grad S)` against the time-dependent quadratic gives
exactly the derivative term with `e'+B^T e` and the source term
`integral S e^T C e`. The constant background is handled using the
compact support of `J-1`.

For `b=R A_t e_x`, direct matrix multiplication gives

\[
 b=(-\tau\epsilon_v,\epsilon_x+\tau^2\epsilon_v),\qquad
 b'+B^Tb=(-\epsilon_v,\tau\epsilon_v)
                  =-\Delta A_t^{-1}e_x.
\]

The numerator and denominator in KCS3.3 are respectively
`Delta epsilon_v` and `Delta(epsilon_x+tau^2 epsilon_v)`. Positivity
of the quadratic form `Q_e`, polarization, and KCS2.2 give

\[
 |\text{rotation term}|
 \le2\sqrt{Q_bQ_d}
 \le2\sqrt{2(d^T A d)/(b^T A b)}\,Q_b,
\]

with exactly the factor in KCS3.4. The integral of the coefficient is
an inverse-hyperbolic-sine expression and can grow logarithmically in
the stated degenerating ratio. The kinetic scaling relation controls
that coefficient on its specified time window. It does not control
the unsigned collision contribution or the singular contact/cofactor
mass, both of which remain correctly listed as unresolved.
