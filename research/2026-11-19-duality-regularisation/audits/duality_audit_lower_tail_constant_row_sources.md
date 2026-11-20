# Independent audit: lower tails and constant-row forecast sources

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/mollification_lower_tail_and_constant_row_sources.md`,
Git blob `7c7daba997c1f990183ee446e49e7ab7639f378b`.

The complete source was read, as were its current B=0 source and
fixed-exponent contact-compactness inputs. The full-phase contact
geometry was independently audited previously in
`duality_audit_actual_velocity_centered_envelopes.md`, blob
`3716c0fcca8d8326c92957cdad03bfb568a040ca`.
The inherited scalar LRS inequality is reconstructed below rather
than relied upon only by name.

Result: **NO_GAP_FOUND in the auxiliary source refinements and their
declared buffered, honestly stopped scope.** No uniform native
communication or contact-position conclusion follows solely from
these source estimates.

## 1. Lower exterior and the complete receiving reserve

The lower row differs from the minimizing row only when the output
paired curvature a is negative, and its exact excess is
`Lambda a_-`. Nonnegativity of the entire output field gives
`a_-<=2U(sender)`. After the generator's factor one half and the
radial tail integral, this is exactly
`Lambda |S^(d-1)| U R^(-sigma)/sigma`.

This is a bound for the changed row on the full exterior, not a
deletion of original far receivers. The original |d| and gap reserves
in (L1) are still present. In particular a bounded cap level is not
needed in this particular tail estimate.

On the core, the upper row's exact excess is `Lambda a_+` and
semiconcavity gives `a_+<=2K|w|^2`. The paired factor again gives
the constant in (L5). Hence (L7) has the stated reserve coefficients
and the explicit rate proportional to `r^(-sigma)`.

The row in (L6) is a literal deterministic symmetric Levy density.
Its kinetic lift has `dY=c dL`, `dV=dL` and `dX=Vdt`, since
`c'=-1`. A common filtration is legitimate for independent drivers
or synchronous drivers, and for other couplings only if each marginal
keeps the declared compensator, as stated in the source.

## 2. Contact curvature, not an output lower Hessian

At a true contact, keep the original x fixed and change the input
velocity to v+w. Its forecast coordinate changes to a+cw. Adding
the two contact inequalities cancels the linear penalty increments
and gives

    d>=-2(Qc^2+B)|w|^2.

Global nonnegativity also gives `d>=-2g(contact)`. These are
precisely (L10), and concern the original input curvature d. They
do not assert semiconvexity of the output infimum.

For completeness, put `G=d-a>=0`. The left side of (L11) is

    (lambda/2-k)d-(lambda/2)G.

If d>=0 it is at most `-(lambda/2)(d+G)`, which is at most
`-(lambda/4)(|d|+|a|+G)` because `|a|=|d-G|<=d+G`.
If d=-D<0, then a=-D-G and the asserted right side is exactly
`(Lambda-lambda/2)D-(lambda/2)G`, which bounds the left side
because k<=Lambda. This proves (L11) on every mark.

The positive source after the paired factor is bounded by
`Lambda min(K|w|^2,g(contact))`. Splitting its radial integral at
`sqrt(g/K)` gives exactly

    Lambda |S^(d-1)|[1/(2-sigma)+1/sigma]
                                 K^(sigma/2)g^(1-sigma/2).

The zero-height and zero-K cases follow directly. Since the contact
height is at most U, this proves (L12)--(L13) with all small and large
marks included and with the lower, intentional gap coefficient.

## 3. Smoothing, source validity, and height scales

Both new generators are constant in the output phase variables.
They commute with the fixed forecast-chart convolution. The right
side of (L13) passes in the correct direction by concavity of
`r^(1-sigma/2)`. Original curvature and gap terms are averaged over
their actual contacts; they are not reinterpreted as curvature at
the output center.

All source statements are restricted to the buffered low strip.
For B=0, the cited compactness result fixes alpha before bounding
the contact radius and before choosing the classical index. That
order is essential. The source does not substitute an alpha-uniform
velocity bound or claim an equation at high plateau contacts.

Honest stopping keeps the postjump endpoint value. Dead records
have nonnegative frozen height, so the live linear source can be
bounded by the complete stopped height in (L8). Gronwall gives the
displayed exponential. For `r=kappa T^(1/sigma)`, its exponent is a
fixed constant, while integrating `Qc^2 r^(2-sigma)` gives exactly
`Q T^(2+2/sigma)` when c=T-t or -t.

For the full lower row, the same Bihari argument as in the audited
actual-velocity envelope gives (L14)--(L15), including both Q and B
powers and the full paid reserve. The cap-independent tail estimate
does not remove the normalized original source or the original
contact validity restriction.

The annular conditional version uses `C-|A|<=4H_M`; after its
Lambda/4 prefactor the full tail integral is exactly the constant
in (L16). Separate legitimate smoothing and label stages may add
their constants but cannot delete the `r^(-sigma)` rate.

Finally, the raw native homogeneity is exact:
`(alpha K)^(sigma/2)(alpha U)^(1-sigma/2)` has precisely one
alpha factor. No cap-sized tail debt or spurious fractional alpha
power is needed for the refined rows.
