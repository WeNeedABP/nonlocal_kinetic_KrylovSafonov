# Independent audit of the explicit local adjoint density

Date: 2026-10-29. Auditor: `/root/receiver_trace`.

Audited frozen source:
`coupling_local_adjoint_non_l2_stationary_density.md`, Git blob
`e0634a8be2224f59bc04179863bde509efe1697f`.

Verdict: **NO_GAP_FOUND in ASN1--ASN13 and the stated local, sigma-finite
scope.** This audit does not turn sigma=2 into an admissible nonlocal order
and does not assert existence of a finite probability law. The latter is
handled separately in `trace_local_finite_law_non_l2.md`.

## Independently reconstructed calculations

Writing delta=gamma/3 and z=v/x^(1/3), the stationary equation on x>0 is

    g''+(z^2 phi'+gamma z phi)/3=0.

For P=1+r+b r^2+c r^3 and G=P^(-delta), direct differentiation gives

    G''=delta P^(-delta-2)[(delta+1)(P')^2-P P''].

The constant coefficient of the bracket vanishes at b=(delta+1)/2.
Its successive coefficients agree with the source:

    (delta+1)(2delta+1)-6c,
    (4delta+2)b^2+6delta c,
    (12delta+4)bc,
    (9delta+3)c^2.

At the displayed c all four are positive. In particular, the normalization
at zero includes the factor delta:
G'''(0)=delta[(delta+1)(2delta+1)-6c], and multiplication by 3/gamma
indeed gives the stated phi(0-). There is no missing factor in ASN5.

The two first-order integration formulas for phi have opposite signs on
the positive and negative half-lines, exactly as in ASN4 and ASN9. On the
positive cubic core, integrating -6k t^(gamma-1) gives phi=18k/gamma.
On the power tail, direct integration gives

    phi(z)=[18k L^gamma/gamma
             -gamma(gamma+1) A_+/L^3] z^(-gamma)
            +gamma(gamma+1) A_+ z^(-gamma-3).

Substituting k and A_+ yields ASN12. Both derivative terms in C_+'(L)
are positive because 2<gamma<3; its two endpoint limits are opposite
infinities. Thus the matching parameter exists uniquely. Positivity on
the core follows from concavity and positive endpoints; positivity on
the tail follows after C_+=C_->0. The reconstructed a=g/phi has the four
finite strictly positive limits displayed in the source and is bounded
above and below on the remaining compact angular pieces.

## Distributional interfaces

At the cubic-to-power interface, g and g' match, so g'' has no point mass;
phi itself matches. At zero g'' is continuous and vanishes; a jump in phi
is annihilated by z^2 in the angular equation. Thus the angular equation
does hold distributionally, not only almost everywhere.

The negative-tail integral gives, more precisely,

    phi(-r)=C_- r^(-gamma)
              -gamma(gamma+1) A_- r^(-gamma-3)
              +O(r^(-gamma-4)).

Together with the exact positive-tail expression, this gives the same
spatial trace C_- |v|^(-gamma) from both x sides for each v!=0, with an
O(|x|) error locally away from v=0. Hence there is no spatial hyperplane
source away from the phase origin. The distribution remaining at the
origin is homogeneous of degree -(gamma+2). Point-supported derivatives
have degrees -4-3m-n. Since gamma-2 lies strictly between zero and one,
none matches; the point-supported defect is therefore zero.

The profile is integrable, its first moment is integrable, and integrating
the angular equation gives (gamma-2) integral z phi(z) dz=0. This checks
the zero-current normalization independently. The change of variables
in the spatial marginal gives exponent (1-gamma)/3, and the L2 threshold
gamma>=5/2 is correct. The gamma=11/4 constants were also checked
symbolically by substitution.

## Scope

This certifies the explicit stationary distributional density and its
finite ellipticity contrast. It neither supplies a smooth initial law
nor a binary immutable label. In particular, its non-L2 marginal does
not contradict the exact Holder target.
