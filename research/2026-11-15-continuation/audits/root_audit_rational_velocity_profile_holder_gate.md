# Independent root audit of the shrinking rational-pole Holder gate

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND in RVC version 1**.

Exact reviewed source:
`../notes/alternate_rational_velocity_profiles_with_a_shrinking_pole_have_uniform_holder_control.md`,
Git blob `123209d5fdf22f0654586c8fea0fe97644af707c`.
The source was jointly derived by `/root/independent_route` and
`/root/lag_flux`; this review was performed after reading the complete
frozen proof and independently reconstructing every estimate. A later
generalization discussed after this review is not covered by this
version-1 binding.

## Scope retained

The result concerns real classical profiles with a pole `a` fixed in
physical time, a finite angular Cayley degree `m`, a spatial period at
most one, a spatially constant common limit `A(t)` at both velocity
infinities, and `omega*a^(1+sigma)<=C0`. The physical equation is used
only inside the original cylinder, with the complete increment-even
stable kernel and all receiving velocities. Constants in the fixed
degree theorem may depend on `m`. The growing-degree assertion is
specifically Cauchy, `sigma=1`, `m<=C_*a^(-r)`, `r<1`.

## Independent checks

1. Angular Bernstein gives the relative tail estimate
   `|f-A|<=D min(1,2ma/|v|)`, where `D=||f-A||`, as well as the
   full stable absolute collision bound `C(m/a)^sigma M`. The latter
   is an estimate obtained by splitting an integral, not deletion of
   any marks from the physical operator.

2. The half-shifted angular grid has maximum physical velocity
   `O(ma)`, and its Fejer norm factor is at most two. It therefore
   recovers the entire angular norm of `f_t` from legal interior PDE
   evaluations when `ma` is small. The transport estimate uses that
   `f_x` vanishes at angular infinity and is valid globally in `v`:
   `||v f_x||<=2ma omega M`. The number of spatial modes does not enter.

3. At a fixed exterior velocity in `[1/2,3/4]` or its negative,
   small increments cost `CM(ma+(ma)^2)` by angular differentiation.
   The remaining receiving integral is at most
   `CM int_(|y|<=2) min(1,ma/|y|)dy+CMma`, hence
   `CMma log(e/(ma))`. This uses only the upper bound on the actual
   row, with no receiver regularity or symmetry in the base point.

4. Spatial averaging removes the physical transport term at these
   exterior velocities. A symmetric pair cancels the first angular
   Taylor term in `f_t`; its error is `Cm^2a^2||f_t||`. For fixed
   `m`, the balance assumption makes the resulting error
   `C_m a^(2-sigma) M`, uniformly bounded for every `0<sigma<2`.
   The proof does not impose an equation at velocity infinity.

5. For the growing-degree Cauchy claim, the fixed-order exterior
   Vandermonde weights are uniformly bounded because the normalized
   nodes `(2 arctan(a/v_j)/a)^2` approach distinct positive numbers.
   They are time independent. The residual is
   `C_L(ma)^(2L)||f_t||`; with `||f_t||<=Cm/a(M+H)`, any fixed
   `L` satisfying `2L(1-r)>1+r` bounds this error. Dependence on
   `L,r,C_*` is allowed and no time-piece count is introduced.

6. A nonzero global extremum of `f-A` occurs at `|v|<=2ma`.
   At that extremum every centered difference has the favorable
   sign, and for `|w|>=6ma` its magnitude is at least `D/2`.
   The full lower kernel therefore gives linear damping
   `c lambda (ma)^(-sigma)D`. Spatial periodicity places an extremum
   strictly inside the PDE chart and its spatial derivative is zero.
   The upper Dini derivative, or a.e. Lipschitz derivative, gives
   `D'<=-c(ma)^(-sigma)D+H+|A'|`. The damping rate is constant in
   time for this theorem; that fact is essential.

7. On `t>=1/2` the resulting amplitude is
   `D<=C(ma)^sigma(M+H)`. In the fixed-degree case the global
   interior slope is at most `C_m a^(-1)(M+H)`, yielding ordinary
   Euclidean exponent `sigma/(1+sigma)`. In the growing-degree
   Cauchy case, amplitude is `Ca^(1-r)` and the largest of the
   displayed slopes is `Ca^(-1-r)`, yielding `(1-r)/2`.
   The compact parameter regimes omitted from the small-`ma`
   construction have bounded degree, inverse pole and frequency,
   so the elementary PDE derivative bounds give a uniform Lipschitz
   estimate there.

8. An essentially bounded source is not evaluated at a possibly
   exceptional extremum or interpolation node. For these explicit
   smooth profiles, the upper/lower Pucci expressions are continuous
   and the a.e. inequalities extend to every interior point. This
   justifies all chosen point evaluations under the target's `L^infty`
   source convention.

## Conclusion

RVC version 1 is a valid positive theorem for its stated proper class.
It closes the proposed fixed-degree shrinking-pole architecture and
the stated subcritical Cauchy degree growth, independently of physical
time complexity. It is not a proof of the unrestricted target, and
its complement is not evidence for a counterexample. Moving poles,
spatially varying tail values and faster degree growth are outside
this checked theorem.

## Version 2 addendum: subcritical degree growth for every stable order

The revised source has Git blob
`ac8f709bc8d8a68197713278c791d060859fb3b1`; the exact version 1 is
preserved as `../versions/alternate_rational_velocity_profile_holder_v1.md`.
The added general-order bookkeeping was discussed between the reviewer
and the author, so this addendum is a checked collaborative extension,
not a newly independent derivation of that addition.

For `m<=C_*a^(-r)`, `r<1`, physical-node recovery gives
`||f_t||<=C a^(-sigma)m^max(1,sigma)(M+H)`. Choosing a fixed
extrapolation order with `2L(1-r)>sigma+r*max(1,sigma)` bounds `A'`
exactly as before. The amplitude exponent is `beta=sigma(1-r)`.
The three possible slope growth exponents are
`1+r*sigma`, `1-sigma+r*(sigma+1)`, and
`r*max(sigma+1,2sigma)`. Adding `beta` to their maximum gives
`max(1+sigma,1+r,sigma+r*max(1,sigma))`.
The claimed exponent is therefore the correct positive number

    sigma(1-r)/max(1+sigma,1+r,sigma+r*max(1,sigma)).

All small-parameter and compact-regime arguments, the full receiving
tail and the fixed-in-time pole hypothesis are unchanged. The complete
version-2 claim is checked with the authorship qualification above.
