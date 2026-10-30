# Independent audit of the renormalized low-order angular flux

Date: 2026-10-30. Auditor: /root/fixed_cutoff.
Reviewed source: scalar_renormalized_angular_adjoint_all_orders.md,
git blob03a7b6bf2967a41c6b9ab457accb72270e640022.
Verdict: NO_GAP_FOUND for the stated finite positive angular measure
and 0<sigma<=1. The stronger finite-measure premise is retained.

The file was read in full. Its angular equation is the one in NAE,
but the signed renormalized primitive and its dyadic argument were
reconstructed independently here.

## Exact flux normalization and limiting identification

For an even row, the paired generator equals the integral over positive
marks of the full second difference. The identity

    D_w phi(v)=integral_(-w)^w (w-|z|)phi''(v+z)dz

therefore gives exactly the displayed j_R, with no missing factor two.
Its radial derivative is minus the truncated positive mark tail.
Subtracting a smooth reference average removes a constant in y, so
it disappears against phi'' and leaves the generator unchanged.

The differences converge to those of P_v as R tends to infinity.
For sigma<1, integrating the tail bound gives a uniform
|r-s|^(1-sigma) modulus. At sigma=1, only an integrated logarithmic
bound is asserted, correctly allowing atoms of F. When v is far from
the two fixed integration intervals, the logarithmic ratio is bounded
directly; when v is bounded, both logarithmic singularities have
uniform finite Lebesgue integrals. This gives a bound uniform in v
on each compact y interval. Finite total mass of F then pays the
dominated-convergence step in the local L^1 norm.

On the other side the omitted generator tail is uniformly
O(R^(-sigma)) for compact bounded phi. The resulting identity
H''=L_a^*F is for the full original generator, with no unrecorded
Bessel or large-mark source. The averaged reference avoids the
undefined point evaluation that a logarithmic atom could cause.

## Dyadic signs and angular integration

The compact-head/small-tail proof of negative dyadic means is sound.
On a fixed compact set of departures the positive lower stable bound
forces a negative power or negative logarithm at large y. The absolute
dyadic mean from all remaining departures has a uniform bound of that
same order. A finite F permits the tail mass to be chosen small enough
before the observation radius is sent to infinity. This supplies a
strict negative coefficient; pointwise negative divergence alone would
not have done so.

The absolute dyadic average divided by one further factor of R tends
to zero. At sigma=1 the source uses the averaged bound rather than
a false pointwise logarithmic bound at y=v.

The angular distribution equation makes J=H'+y^2F/p locally BV,
then H locally BV. Right limits at zero are finite even though H has
no positive sign. Integrating on (0,y] gives exactly

    H(y)=H_0+j_0 y-c_beta y I(y)+d_beta M_2(y).

At an atom y>0 its jump is (-c_beta+d_beta)y^2F{y}
=-y^2F{y}/p, as required. The zero atom is killed by both velocity
weights. Since d_beta>=0, the stated upper inequality for H(y)/y
holds. Averaging it, rather than using any unproved lower sign for H,
bounds I(infinity). The finite positive first-moment measure on the
positive half-line then pays M_2(y)/y->0.

The pointwise limit of H(y)/y must equal its already controlled zero
dyadic average. Thus j_0=c_beta I(infinity), and the integrated formula
forces H(y)>=H_0. This contradicts the negative dyadic means. Every
sign and use of finite mass in this argument is accounted for.

## Scope

RAE proves its standalone finite-F angular exclusion with no angular
density or row smoothness. It does not give the weaker weighted-tail
hypothesis of NAE at low orders. The file correctly credits HDE's
earlier origin-influx exclusion for the corresponding homogeneous
kinetic degree range beta>=3 when sigma<=1, and does not claim a new
kinetic or unrestricted Holder consequence from that repeated range.
