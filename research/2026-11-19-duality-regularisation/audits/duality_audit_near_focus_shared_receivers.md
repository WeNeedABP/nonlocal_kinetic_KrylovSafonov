# Independent audit: near-focus full shared-receiver curvature

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/mollification_near_focus_shared_receivers.md`,
Git blob `7b099544c8009623435a8a8e8005d4c33f30dbfc`.

The complete native ZBU32 input was checked at
`research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
blob `13364903477669cc33c67f721b252a011b191c57`. Section 3 of
`../notes/mollification_two_focus_receipt.md` was also checked for the
quoted terminal communication scale.

Result: **NO_GAP_FOUND in the pointwise shared-receiver estimate and
the explicitly conditional source-certificate comparison.** A
positive-mass, positive-duration low-contact coupling is still required
to turn this estimate into a contradiction for the target theorem.

## 1. Exact native gap and limit order

At a common receiving velocity, the native same-time distance is
`|x_0-x_1|^(1/(1+sigma))`. Under (N2) its alpha power is at most
`exp(-alpha L)`. Apply the exact same-point lower bound to the two
fields at `(x_0,u)`, then subtract the sharp modulus for the second
field between `(x_0,u)` and `(x_1,u)`. This gives precisely (N3),
including both the `2delta_j/alpha` approximation error and the
Euclidean barrier error.

The constant cutoff cancels from the spatial difference, while the
nonconstant cutoff is zero at the comparison points in the prescribed
growing source box. Fixing the receiving radius and all other geometric
parameters before the j limit ensures that box condition. The
j-first, alpha-second limit is exactly (N4); a joint limit without
control of `delta_j/alpha` has not been used.

## 2. Whole-ball integration and original receivers

For each sender, the opposite receiver is `2v_i-u`, at its original
position `x_i`. Its globally defined nonnegative height can be
discarded in a lower bound, without using an equation there. The two
sender subtractions cost at most `4H`. Thus (N5) holds for every
`u in B_R` for which the original native comparison applies.

On this full ball, `|u-v_i|<=2R`. Consequently

    sum_i int |delta_w^2 h_i(x_i,v_i)| |w|^(-d-sigma)dw
      >=(2R)^(-d-sigma)
           int_(B_R) sum_i |delta_(u-v_i)^2 h_i(x_i,v_i)|du
      >=gamma |B_1| 2^(-d-sigma) R^(-sigma).

The first inequality uses each sender's own change of variable; it
does not identify the two original jump marks. The possible singular
point `u=v_i` is harmless, and the classical native fields supply the
ordinary small-mark integrability. There is no lost factor involving
the small spatial tolerance: the entire common velocity ball is used.

## 3. Forecast geometry, smoothing, and the coupling premise

The identity `x_i=a_i-cv_i` gives (N7) by the triangle inequality.
It compares positions only. No equality or closeness of hidden
velocities is inferred from the common forecast output. Two separate
mollifier shifts add at most `2eta sqrt(2delta)` to that position
bound.

The guarded values are sufficient: `V_i<=H/4` and
`eta<=sqrt(H)/4` imply
`sqrt(U_i(y-xi_i))<=sqrt(H)/2+2eta<=sqrt(H)` for every sampled
contact. Hence the original sampled heights used in (N5) are at most
H. An unguarded bound on only the averaged envelope would not supply
this pointwise statement.

Integrating (N6) against a coupling of two low contact populations
retains their own curvature marginals. The source explicitly requires
the coupled mass to arise under the same actual forecast history.
The pointwise geometry by itself provides neither that mass nor its
duration. In particular, a common original-position marginal at one
terminal focus is not a positive-time reserve integral.

## 4. Scope of the optimized certificates

For the displayed fractional-penalty source, the two loss expressions
are proportional to `b^(sigma/p)/h` and
`b^(sigma/p-1)/R^p`. Since `0<sigma/p<1`, their maximum is minimized
at their intersection `b=h R^(-p)`, giving the first line of (N8).
On an interval where `|c|` is comparable to T, the spatial tolerance
forces `R<=C ell_x/T`; substitution gives exactly its second line.
This is a statement about the optimized upper-bound certificate,
not a lower bound for actual failed contacts.

The one-focus marking construction has reset intensity proportional
to `T^sigma` over a time interval proportional to T and therefore a
common terminal mass proportional to `T^(1+sigma)`. This uses the
specified consistent conservative forecast family and its literal
kinetic lift, as the cited source requires. The comparison of powers
in (N8) preserves this conditional premise and does not upgrade a
single-time common measure into a time-thickened one.

For the bounded penalty, dividing its linear source `C T b R^(-sigma)`
by a height threshold proportional to b gives `C T R^(-sigma)`, with
the same substitution. The raw native source `A0`, or capped source
`A0/H`, remains present. The new full-ball curvature factor can improve
a future same-history estimate, but these certificates alone do not
close that estimate.
