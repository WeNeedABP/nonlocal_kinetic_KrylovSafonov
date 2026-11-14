# Independent audit of the projected first-variation Sobolev gain

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Verdict: **PASS as an actual annular first variation and full-row linear map**.

Source read in full:

- `../notes/projected_first_variation_has_spatial_sobolev_gain.md`,
  PFG v1, Git blob `d9c20641f954d9f09db3ab0d8a59f59c09aaf368`.

The proof gives a positive time-integrated spatial gain. It does not
prove a nonlinear occupation estimate for arbitrary variable rows.

## 1. Actual derivative and reference density

For a smooth coefficient perturbation on a fixed finite mark annulus,
the rate change is bounded and has finite activity. The positive
baseline rate permits the actual finite-interlacing/Girsanov
construction for sufficiently small parameter. Its bounded-test
derivative at zero gives the stated signed Duhamel equation. The
constant stable part remains full. The actual density interpretation
is consistent with absolute continuity relative to the baseline path
law and its smooth positive-time kinetic transition density.

The comparison f_s^0<=B r_s is correct even though the upper
comparison is spatially uniform and has infinite spatial mass:
positivity of the translation-invariant forward kernel proves it
directly. Finite mass M_0 is preserved for f_s^0. Thus

    int r_s |a f_s^0/r_s|^2 <= M^2 B M_0

at every fixed mark. No product structure of f_s^0 at positive time
has been assumed.

## 2. Fourier characteristics and directional Plancherel

For the convention exp[-i(xi.x+eta.v)], the constant kinetic
characteristics evaluated at terminal eta=0 sample the source at
eta=h xi and contribute

    exp[-kappa psi(xi)h^(sigma+1)/(sigma+1)].

The adjoint perturbation is tested at its ORIGINAL sender. Original
increment evenness gives the exact multiplier cos(h xi.w)-1; no
receiver symmetry or derivative of a is used.

For any direction e, Cauchy--Schwarz over e-perpendicular fibers
uses the bounded scalar marginal of r_s. One-dimensional Plancherel
then controls the entire eta ray by
C M_r int r_s|c|^2. With eta=|xi|h the Jacobian contributes
|xi|^(-1)<=N^(-1). The direction may vary with xi because the
marginal bound is uniform. The remaining weighted v integral is
independent of the direction, so x-Plancherel legitimately sums the
whole spatial block without an N^d counting loss. This verifies
PFG9--10 in every dimension.

## 3. Dyadic ages and all physical marks

On h in [b,2b], the multiplier is bounded by
C min((Nb|w|)^2,1). Minkowski applies in the joint L2(s,h,xi)
space, and the FULL stable integral equals C(Nb)^sigma. Its
small-mark integrability uses sigma<2; its large tail uses sigma>0.
Thus neither cutoff is hidden in the constant.

The final Cauchy--Schwarz over the length-b age interval contributes
b^(1/2). The change from (t,h) to (s=t-h,h) has unit Jacobian;
enlarging the physical triangular region is legitimate for the
nonnegative squared integrand. The resulting block factor is

    N^(sigma-1/2)b^(sigma+1/2)
                         exp[-c N^sigma b^(sigma+1)].

At b_N=N^(-sigma/(sigma+1)) this is exactly
N^(-1/[2(sigma+1)]). Both tails of the dyadic age sum converge:
the small-age factor has strictly positive exponent sigma+1/2,
and the large-age factor is exponentially decreasing. This proves
PFG6, including its physical-time average.

The strict spatial exponent alpha<1/[2(sigma+1)] is necessary for
the subsequent dyadic square sum with the stated bound. No endpoint
Sobolev claim is made. Low spatial frequencies are controlled by
mass and the exact full mark multiplier, giving O(|xi|^sigma)
and zero total first-variation mass.

## 4. Full-row passage and scope

For bounded even a without annular support, the Fourier formula has
absolute mark domination at every positive age. The uniform bound
and distributional identification therefore define the full-row
linear map with the same gain. This does not assert actual
infinite-activity differentiability in the coefficient parameter.

The proof's decisive input is the weighted mixed norm PFG8--10.
Replacing f_s^0 by an arbitrary actual occupation does not preserve
it. A smooth spatial marginal or a scalar velocity concentration
estimate alone does not justify that replacement. Neither the
nonlinear remainder nor a full perturbation series is controlled.

No correction is required at the source's stated scope.

