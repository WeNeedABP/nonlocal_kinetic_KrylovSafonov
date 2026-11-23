# Independent audit of CSD35

20 November 2026. Auditor: `/root/original_law`.

**Verdict: NO_GAP_FOUND in the declared auxiliary diagnostic.**

Audited complete source:
`../notes/root_canonical_current_spatial_atom_diagnostic.md`, exact blob
`6a18a7a05dd1770eca8fc4bde50017a9e9b53711`.

## Checked identities and concentration

For `Gamma_e=gamma_e(x)+v^2/2`, the normal map has Jacobian inverse
`diag(1/a_e,1)`, so its normal Lebesgue image is exactly
`nu_e=a_e dx dv`. The dual kinetic derivative is `-p_x p_v`; after the
change of variables `p_x=gamma_e'(x)`, `p_v=v`, the reserve and matrix are

    R_e=C+gamma_e'(x)v,
    M_e=diag(R_e,R_e a_e) dx dv.

Thus `partial_xx(M_e)_xx=v a_e'` and
`partial_vv(M_e)_vv=0`, proving the exact current with no unrecorded term.
The declared compact condition on C makes the reserve at least one. The
matrix relative to the occupation is `diag(R_e/a_e,R_e)`, bounded above
uniformly in epsilon because `a_e>=c`, with a genuine uniform lower bound
on its velocity entry.

The singular part of `a_e dx` has total mass two, and its mass on
`[-epsilon,epsilon]` is exactly `sqrt(2)`. The stated Lq lower bound is
correct. To check the less immediate limiting velocity matrix, use

    a_e gamma_e'=(1/2) partial_x (gamma_e')^2.

The bounded local functions `(gamma_e')^2` converge in local L1 to
`(cx+sign x)^2=c^2 x^2+2c|x|+1`. Their distributional derivative is
`2c^2x+2c sign x`; there is no delta term, because the two traces of the
squared expression agree at zero. Consequently

    R_e a_e dx -> c[C+(cx+sign x)v] dx+2C delta_0,

exactly as claimed. The resulting `2v delta_0'` in
`partial_xx M_xx` equals `v partial_x nu`. The constant-C cofactor
contribution has zero double divergence.

## Scope

The construction has extra spatial diffusion in its auxiliary current,
so neither the original velocity-jump theorem nor a local theorem
restricted to velocity diffusion is contradicted. It rigorously excludes
spatial nonconcentration based only on the enlarged positive-current
class, even with domination by the occupation, bounded coefficients, and
a velocity floor.

A separate stronger construction now also retains an exact original
zero-source equation and zero true receiving gap:
`../notes/original_raw_zero_source_canonical_atom_construction.md`, initial
blob `1bcea6e89cf99394b62190af8ac76e575b32312b`. It is not used to justify
this audit. Both examples lack the native complementary sharp-failure
structure, and neither is a counterexample to the target estimate.
