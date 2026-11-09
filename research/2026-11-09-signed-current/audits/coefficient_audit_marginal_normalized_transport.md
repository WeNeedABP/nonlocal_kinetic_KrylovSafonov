# Independent audit of the marginal-normalized transport interface

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.
Source: `../notes/marginal_normalized_entropy_full_transport_interface.md`.
Frozen source blob: `846e7fbb8352994709658b15d6c10bb46e2e766e`.
Verdict: **NO_GAP_FOUND in the stated exact transport and fine-face
scope, with its explicit moment/integration hypotheses**.

The common-reference Hessian was supplied by this reviewer and is now
written independently in CMN. This audit's separate reconstruction
concerns the full mixed operator, the normalized binary entropy, and
the physical spatial-marginal derivative. It is not a blind independent
discovery of the shared Hessian, and it supplies no closing inequality.

## 1. Coordinates and conditional density

The independent coarse velocity noise does not enter the PHYSICAL
observed position. Conditional on that position, the remaining velocity
prior is therefore convolved with the same `r_H`, even if the additional
phase copy has correlated coordinates. This proves MNT2.

The qualification about Galilean coordinates is necessary: the marginal
of `y=x-sv` would generally contain the coarse velocity noise. The
source keeps the physical-x marginal in every assertion using MNT2.
The bound on the normalized Hessian weight is an upper bound only;
the source does not infer the missing lower bound.

## 2. Mixed operator and binary formula

For a common constant coefficient operator `S:D^2`, differentiating
the normalized tensor functional gives minus the joint Hessian
contraction. For the mixed operator `-2beta partial_x partial_v`,
the two off-diagonal entries of `S` are `-beta`. Substitution into
the CMN Hessian gives precisely the factor `2beta` and every term
in MNT6. The spatial marginal lift has zero mixed derivative, so it
is a legitimate third common-flow component for this calculation.
The matrix direction is indefinite, and the source retains that fact.

The scalar entropy specialization gives MNT7. Its direct boundary
check is also valid: the remaining marginal-score term is proportional
to `int r^p partial_v log r dv`, which equals
`p^(-1)int partial_v(r^p)dv` under the stated legal boundary limit.
This is an integrated identity, not pointwise cancellation.

For the binary entropy, expand the two color relative scores as

    ell+grad u/u,       ell-grad u/(1-u).

Subtracting total from colored entropy dissipations gives the three
coefficients `C_p`, `2B_p`, and `-H_p` in MNT10. Substituting the
mixed covariance then gives MNT11, including both cross terms with
the relative density score. The sign and factors match the scalar
common-diffusion convention. The Shannon limit retains the
`u_x u_v/[u(1-u)]` product and does not make transport favorable.

## 3. Physical marginal evolution

Under the stated legal first-moment and boundary assumptions,
integration of MNT12 in velocity kills both velocity derivatives and
the full outer receiving action. Thus

    partial_s m+partial_x J=0,
    (partial_s+v partial_x)m=v m_x-J_x.

The latter is generally nonzero. It is a different operation from the
constant mixed covariance acting on the lift of `m`.

For the normalized binary functional, differentiation with respect
to its common marginal gives

    F_m=(1-p)(P/m)^p H_p(u).

Multiplying by the displayed physical material derivative of `m`
proves MNT14. Integrating the phase transport does not eliminate this
term. The source explicitly requires a legal first moment or a
separate localization/approximation argument, and does not import
one into the unrestricted `sigma<=1` setting.

## 4. Fine face and unresolved terms

For bounded Student tensor labels, the repaired common-background
polarization satisfies the CMN pointwise bound by a constant times
`P^p m^(1-p)u(1-u)`. MNT2 yields MNT15 uniformly in the extra copy
scale. This does remove the earlier spatial density inflation in that
fine-face estimate. The signed derivative of the polarization and the
unweighted-current matching are separate matters, as stated.

The same-exponent Student reference alternative preserves density
comparability under common convolution, but its spatial score is not
zero. The note does not identify that reference with the fatter Student
transport flux and does not discard its spatial-score contribution.

The audited result is therefore an exact interface: the improved
potential fine face is valid, the full mixed current remains signed,
and a physically normalized base risk has the additional marginal
transport term. No target theorem follows without a new estimate
for those retained terms.
