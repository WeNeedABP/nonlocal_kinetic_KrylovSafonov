# Independent audit of SXF35 v2

20 November 2026. Auditor: `/root/original_law`.

Candidate:
`../notes/alternative_supergaussian_full_tail_exponential_source_v2.md`,
exact Git blob `f497665753936711a9668db0f2a35b945e270f72`.
The complete v1 `88d645f6966129d9a67eb34799b6825590334ef9` was read
and reconstructed. The exact v2 diff and revised passages were then
read and the v2 hash checked. The original v1 bytes remain preserved.

## Verdict

**NO_GAP_FOUND in the stated full-tail pointwise/source theorem for
1<sigma<2 and its declared frozen-loss consequences.** The exact
kinetic observer/auxiliary-age calculation remains an unresolved
additional obligation, as the candidate states.

## Reconstructed scalar and full-tail argument

For `s=theta Delta H>=-a`, minimizing
`exp(t-s)-1+s` gives the interior minimizer s=t when `t>=-a` and
the boundary minimizer s=-a otherwise. This gives exactly S3.
Its derivative is `exp(t+a)` below the joining point and one above it;
the two branches agree through first order. The inequalities
`F_a>=-1-a` and `F_a>=identity` have the stated directions. Even at
a=0, the paired Taylor remainder is quadratic near zero.

The product identity has the correct sign: after subtracting
`-theta g K Delta H`, the remaining jump increment is exactly
`gK[R exp(-theta Delta H)-1+theta Delta H]`. The original even row
cancels the linear velocity compensation at its own source. No
unpaired divergent tail of log K is inserted.

For `Phi=(1+|y|^2)^(p/2)`, pairing the inner marks gives the negative
bound `C r_y^(p-2)|w|^2`, and the outer marks cost at most 2A.
The resulting two terms are `C[r_y^(p-sigma)+A r_y^(-sigma)]`.
For small y, splitting at a multiple of `1+|y|+A^(1/p)` gives the
claimed `A^(1-sigma/p)` scale for both the negative integral and the
proposed positive score.

For large y, the cone and annulus at radius `A/|grad Phi|` have
paired integrand at least 2A after choosing the structural large-y
constant. The positive lower term is therefore
`c A^(1-sigma)|grad Phi|^sigma`. The ratios of the two negative
terms to it are respectively bounded by
`C(A/|y|^p)^(sigma-1)` and `C(A/|y|^p)^sigma`.
This verifies both absorption and the genuine restriction sigma>1.
All full receiving marks occur in the calculation.

## Transverse case and source scaling

In S12 write `b=(1+|xi|^2)^(1/2)` and `R=b+|y|`.
The large-|y| case is the same cone estimate. In the remaining case,
the Hessian failure gives

    |grad_y Phi|^sigma A^(1-sigma)
       <=C R^((p-2)sigma/2) A^(1-sigma/2).

The weighted Young exponents for comparison with
`b^(p-sigma)+A^(1-sigma/p)` add to one, and are nonnegative because
p>=2>sigma. The v2 radius-failure proof correctly uses BOTH bounds
`q<=CA/R` and `q<=CR^(p-1)`, split at `R=A^(1/p)`. This supplies
the previously abbreviated subcase without an extra assumption.

Changing variables by the observer width gives precisely `e^(-sigma)`
in S14. From `G H<=A_src`, multiplication by `-theta gK` gives
the lower source contribution `-theta A_src gK`. The exact material
derivative `g D K` remains. The statement does not mistake a
velocity-only kernel calculation for a full kinetic clock.

## Weighted risk bounds and retained logarithmic loss

For the actual weighted loss mass E, the height tail is bounded by
`min(E,M exp(-s))`. Its layer-cake integral gives S16 for every
positive power. The super-Gaussian noise has an exponential tail in
`(1+|N|)^p`; integrating that tail with the same actual nonnegative
loss gives S17. For `p=sigma/(sigma-1)`, both negative exponents are
`1-sigma/p=2-sigma`, as in S18.

The positive coefficient is really `A^(1-sigma)`. Truncating heights
at L costs a genuine `C M exp(-L)` noise-polynomial tail, while the
remaining coefficient is only `(1+L)^(1-sigma)`. The proposed clock
scaling therefore converts the apparent sublinear logarithmic source
loss into the linear logarithmic expression S21. No favorable fixed
ellipticity constant or sublinear kinetic Osgood clock is inferred.

For the comparison transform, the interior implicit-minimizer
calculation gives second derivative `1-f'^2/(f f'')` at log R=0.
For `f=exp[-theta(1+H)^q]`, write
`b=theta q(1+H)^(q-1)`. Then `f''/f=b^2-b'`, with b'>0, so the
second derivative is negative when the declared globally convex
interior minimizing branch is valid. The v2 conditions correctly
exclude the boundary H=0 and merely local convexity without global
minimality.

## Scope retained

The original nonnegative height and every original receiver are
essential to the constrained scalar minimization. The weak law
application still needs its actual chain/product rule and source
domain. A full phase observer keeps its transverse term, condition
number dependence, and exact material derivative. None of the
integrated statements exchanges ordinary and receiving traces,
asserts a mixture logarithmic-Hessian bound, or completes the missing
physical/auxiliary kinetic current. This audit establishes no target
regularity theorem.
