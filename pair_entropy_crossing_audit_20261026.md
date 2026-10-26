# Separate whole-proof audit of endpoint-color tube entropy freezing

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Candidate read completely: `pair_entropy_crossing_probe_20261026.md`,
frozen blob `6319f99ce6dc295f32bbd574513d864d98516be5`.
The complete reconstruction `crossing_cycle_independent_probe_20261026.md`
was also read. Verdict: **NO_GAP_FOUND** in PET1--5's stated scope.

The reviewer assigned the broader crossing-cycle problem to the
candidate author's parent and had earlier pointed out the elementary
complementary-entropy sign cancellation. The reviewer did not supply
PET4's signed-freezing argument or PET4b's smooth-strip extension. Those
were proposed and reconstructed by the two other samplers, as disclosed
in their files. This report is a further complete check, not a claim of
independent discovery of the entire research direction.

## Reconstruction

For `z_i=f(t_star-r,X_i,V_i)`, original marginal test identities give
`dz_i=dM_i+b_i dr`, with `|b_i|<=eta`. The full outgoing square identities
bound the expected martingale brackets by `C_E delta`, even when the
two original coordinates have simultaneous jumps. The separate optional
gap bound at EVERY bounded stopping time is a necessary additional
input and is explicitly assumed in PET1; it follows from the original
nonnegative gap comparison, with retained exits.

For a fixed receiver u, the field `f(t_star-r,x,u)` has finite variation
on each individual compact classical region. Moving the oriented tube
and using the PDE gives the boundary terms
`(u-V_1)F(f_1^u,z)-(u-V_0)F(f_0^u,z)` and the interior term
`-integral F_c(f,z)(L_K f+h)dx`. This verifies the sign in PET2.1.
At a source jump the tube endpoints and fixed-receiver field do not
jump. The only nonlinear jump correction is the two-color Taylor
remainder, bounded by
`C l ||D_z^2 F|| (|Delta z_0|^2+|Delta z_1|^2)`.
This controls simultaneous-jump cross terms without setting them to
zero. The predictable linear color integrals have zero expectation,
and their finite-variation drift costs `O(l eta T)`.

The positive freezing estimate uses
`G(c,z)=F(c,z)-F(c,0,1)`. Its crucial uniform bound is
`|G(c,z)|<=C_F(z_0+1-z_1)`. Applying the ENTIRE exact tube identity to
G controls its signed collision integral through boundary actions,
primitive endpoints, source/drift terms, and Taylor corrections.
Every listed cost is bounded by `C_F delta`; no estimate of
`integral |G_c L_K f|` is used. Original optional gap bounds control
the retained terminal primitive as well as deterministic-time boundary
actions. This verifies PET4.2 with constants independent of l and of
the individual classical derivatives of f.

For a random continuous adapted BV weight, its total variation process
A is adapted and continuous. The inverse levels of A are stopping
times. The Stieltjes change of variables, the nonnegative stopped gap,
and the optional gap estimate give
`E integral g dA<=2 W_1 delta`. On levels not reached by T the integral
has zero contribution; replacing their integrand by the nonnegative
stopped value only increases the bound. Countably many jumps of g have
zero A mass because A is continuous. Thus the adaptive-weight extension
does not follow merely from a deterministic-time estimate, but does
follow from the exact stronger assumption made in the candidate.

For the smooth strip, differentiate
`chi((X_1-X_0)/l) B_G`. On the derivative's support, tube length is at
most `2l`, and `|B_G|<=2l C_F g`. The extra factor `Y'/l` therefore
costs at most `C_F R g`, whose expected time integral is `O(delta)`.
There is no hidden count of strip reentries or derivative growth with
l. The new success weight remains between zero and one and equals one
on the original LCO strip. Consequently its record mass is at least
the original `c l`, and each nonnegative receiving deficit stays at
most delta. This is a smooth record in its own right; the text correctly
does not claim free replacement of an arbitrary hard-strip signed flux.

Finally, the ideal signal identity is the fundamental theorem of
calculus:
`F(1,0,1)-F(0,0,1)=integral_0^1 F_c(c,0,1)dc`.
It proves exactly the pointwise no-cancellation assertion for the
admitted local class. Convexity supplies the usual nonnegative
Bregman remainder at each collision base, but an oriented tube can
reverse its sign, and the remaining `L_K eta(f)` term is not paid.
The quadratic complementary example is consistent with this algebra.

## Quantitative scope

For fixed geometry the freezing error is bounded by
`C delta ||F||_C2`. Dividing by smooth-record mass `m_l>=c l` gives
`C(delta/l)||F||_C2`. Thus the derivative-growth condition stated in
the separate reconstruction is valid. The result is an actual-law
signed-flux reduction to scalar entropy. It supplies neither an
unsigned collision trace nor an upper bound on the retained scalar
flux, and it does not rule out other crossing cycles or resolve the
unrestricted Holder target.
