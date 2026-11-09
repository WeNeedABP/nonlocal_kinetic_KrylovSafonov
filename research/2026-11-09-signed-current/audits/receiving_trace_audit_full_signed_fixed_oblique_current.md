# Audit of the complete signed fixed-oblique current obstruction

Date: 2026-11-09 UTC. Auditor: `/root/receiving_trace`.
Verdict: **NO_GAP_FOUND in the frozen instantaneous obstruction**.
This is written mathematical scrutiny, not formal verification or a
counterexample to the unrestricted mathematical target.

## Source, dependencies, and scope

Reviewed the complete source
`notes/full_signed_current_fixed_oblique_student_obstruction.md` (FSC),
blob `1d7fca5502087a1408d5a8aff9be88f4c0a78e99`.
I checked the actual observation normalization against TFV,
`transported_fixed_velocity_observation_and_native_fine_face.md`, blob
`68c81526cb857e6d7cbc8a123e24260e9ea595f0`, and the increment-even
generator and score conventions against SFC, blob
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
I authored TFV; that shared input is disclosed. The explicit FPR field,
scaling limit, full-current domination, and positive Cauchy coefficient
below were reconstructed independently. No numerical experiment is
used as a proof dependency.

## Checks

### 1. The observation limit and physical increment

For `d=sigma=1`, kinetic scaling gives
`g_tau(x,v)=tau^(-3)g_1(x/tau^2,v/tau)`.
In the convolution with `R~r_H`, substitute `eta=(v-R)/tau`.
This gives exactly FSC2, including the Jacobian `tau^2` and the
argument `g_1(zeta-eta,eta)`. The `zeta` marginal is the projection
`x+v` of `g_1`, whose exponent is
`A pi int_0^1 |(1-r)xi| dr=(A pi/2)|xi|`.
Thus the scale is exactly `b=A pi/2`.

Boundedness of `r_H` gives pointwise dominated convergence for each
`(zeta,v)`, and both the approximating density and the product limit
have mass one. Scheffe's lemma gives the asserted full `L^1` convergence.
A fixed spatial source shift `+/-a tau^2` becomes exactly `+/-a` in
`zeta`. A physical velocity mark `w=tau z` changes the observation by
`(zeta,v)->(zeta+z,v+tau z)`, as required in FSC4.

### 2. One actual common folded row

Take `alpha` sufficiently small that `alpha^2 sup phi<alpha` and the
two source fibers remain on their stated sides of `1/2` for every
velocity. Then `H=alpha+alpha^2 phi` on the central source fiber and
`H=alpha-alpha^2 phi` on either outer source fiber. At velocity zero,
`delta_w^2 phi=2w^2` for the stated small marks. The selector therefore
gives `q_0^*` and `q_1^*` in FSC7, with
`q_1^*-q_0^*=Lambda psi(2)>0`.

The same formula defines the common row at all other phase points and
all receiving marks. Its structural bounds remain unchanged. The
field is smooth and bounded even though its folded height need not
be smooth at the fold; the row uses only the well-defined even second
increment. At each source atom the raw curvature is `alpha^2 A_phi(0)`
and the transport term vanishes. The positive height correction is
bounded below by a fixed multiple of `alpha`, giving the stated
`O(alpha)` relative curvature. The large spatial transport in the
transition region is explicitly retained as an unpaid premise.

### 3. Full signed current and all tails

At the three source atoms, the mark row depends on the tag but the
two tag-one atoms have the same row. Hence the conditional covariance
is exactly `u(1-u)(q_1-q_0)`. Combining the split residual current
with its genuine fixed-source square recovers the full coefficient
`bar q-A` in FSC10. No source penalty has been deleted.

After `w=tau z`, the stable measure contributes the factor `tau^(-1)`.
For each fixed `z`, the source rows become the constants in FSC7.
The scaled observed densities and their shifted versions converge to
the positive Cauchy-product limits; bounded posteriors therefore
converge as well.

The uniform paired domination is valid. The rescaled physical
derivative is `tau grad_v` in original coordinates, so SFC's genuine
kernel first and second relative scores give structural bounds after
the coarse convolution and any positive colored mixing. The even
linear term is a second difference, bounded by `C min(z^2,1)`; the
square has the same bound. This majorant is integrable against
`|z|^(-2)dz` over the entire line. Thus FSC11 follows by dominated
convergence without dropping either receiving tail. The separate
fixed-source square is bounded by its fixed rate and vanishes after
multiplication by `tau`.

### 4. Independent sign and coefficient calculation

Writing `s=s_b` and `F=s''/s`, the symmetric pair of translated Cauchy
densities gives

`u_a=1/2+(a^2/8)F+O_(C^2)(a^4)` and
`p_a=s+(a^2/4)s''+O(a^4 s)`.

Relative derivatives of the Cauchy density and its small translates
are uniformly bounded, which justifies these global remainders. In
the paired linear term, `2c_a=Delta q/2+O(a^4)` and
`L_nu u_a=(a^2/8)L_nu F+O(a^4)`. Consequently its leading coefficient
is `Delta q a^2/16 int s L_nu F`. The complete negative square is
`O(a^4)`, since the amplitude and first derivative of `u_a-1/2`
are both `O(a^2)`.

The reference operator has Fourier multiplier `-pi |xi|`, so
`L_nu s_b=pi partial_b s_b`. Its translation symmetry, used only for
this reference operator, gives

`int s_b L_nu(s_b''/s_b)=int pi (partial_b s_b)(s_b''/s_b)`.

The integrand becomes
`(2/b^3)(y^2-1)(3y^2-1)/(1+y^2)^4` after `y=zeta/b`.
Its integral is `pi/(2b^3)`, with a positive sign. The rational decay
also justifies the reference integration by parts. Hence the exact
leading coefficient is

`C(a)=Delta q pi a^2/(32 b^3)+O(a^4)>0`.

This establishes a positive complete phase-integrated instantaneous
current of order `1/tau`, uniformly for sufficiently small `alpha`.

## Retained limitations

The affine relation between the frozen values of `U` and the immutable
bit multiplies the frozen passive quadratic current by
`(1-2alpha)^2`. It does not include, or eliminate, the separate
live-field drift and cross terms in a full time-dependent native
ledger. The source prior and the field change with the observation
age. Therefore the result does not establish divergent signed
time-integrated current for one fixed law, does not satisfy CPB's
small temporal transport/source budget, and does not refute TFV's
fine-face theorem or the original target. It does rule out the stated
instantaneous replacement by the relative frozen curvature and
transport values at the source atoms.
