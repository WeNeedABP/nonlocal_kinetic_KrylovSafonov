# Independent audit of the projected Frostman carrier estimate

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Verdict: **PASS at the stated mixed-carrier and translation-invariant scopes**.

Source read in full:

- `../notes/projected_frostman_carrier_sobolev_gain.md`, PFC v1,
  Git blob `ba06a4035d101a41c7e505ab23560468d30d0d8a`.

## 1. Directional finite-frequency energy

The Gaussian majorant of the interval [-R,R] gives the positive
kernel C R exp[-c R^2|e.(v-v')|^2] on L2(r). The scalar slab bound
controls its Schur norm by C C_F R^(1-beta) for R>=1. The central
slab and each dyadic exterior slab are summable; scales larger than
one use total mass one. For R<1, the bound C R is stronger than
C R^(1-beta). This proves PFC2 for complex coefficients without
assuming a velocity density.

The dependence on direction is uniform. Crucially, after the Schur
estimate the reference measure on the right is the SAME r_s for
every xi. Spatial Plancherel can therefore integrate the full
frequency block without any N^d counting factor.

## 2. The physical age calculation

The change eta=|xi|h on b<=h<=2b gives exactly the factor
N^(-beta)b^(1-beta) in PFC7. The time-dependent Frostman constant
is included inside E_beta, before any Cauchy--Schwarz operation.
Minkowski over all physical marks is legal because

    int min((Nb|w|)^2,1)|w|^(-d-sigma)dw=C(Nb)^sigma.

The remaining age integral contributes b^(1/2). Thus the complete
block factor is

    N^(sigma-beta/2)b^(sigma+1-beta/2)
                         exp[-c N^sigma b^(sigma+1)].

At the kinetic age N^(-sigma/(sigma+1)) its exponent is precisely
-beta/[2(sigma+1)]. The dyadic small-age exponent is positive for
all 0<beta<=1 and sigma>0; the other tail is exponentially summable.
The physical triangular time region is enlarged only under a
nonnegative integral. Low frequencies use the finite source mass
and the full compensated multiplier. The annular cutoff passage
has a common integrable mark bound and the claimed distributional
identification.

## 3. Actual nonlinear application

For the specified translation-independent velocity path family,
integration in the initial spatial translation proves
mu_s<=B dx r_s directly. This step would fail for a general
x-dependent velocity selection; PFC explicitly excludes that use.
The probability normalization of r_s gives int u_s^2<=B M_0.
PTC's conditional scalar concentration, with
0<beta<min(1,sigma), supplies the integrable time factor
1+s^(-beta/sigma). No concentration estimate at the initial instant
is required.

The projected Duhamel identity follows from the bounded oscillatory
kinetic test and has paired generator bounded by C|h xi|^sigma.
It is therefore an identity for the actual law rather than an
infinite-activity parameter derivative. Evenness and the bounds
survive conditional expectation of a predictable row at the current
phase. The full reference contribution satisfies PFC15 by
Cauchy--Schwarz in r_0, spatial Plancherel, and integration of the
kinetic exponential. No velocity density or moment is used.

## 4. Scope retained

The mixed norm already implies an L2 spatial marginal. The result
adds positive spatial Sobolev regularity when this premise is
provided by an actual symmetry or an independent argument. It does
not establish the premise for native x-dependent rows or singular
spatial anchors. The original-even PTC input is not silently
applied to the natural ground-transformed row. No native nonlinear
Krylov or capacity comparison follows without an additional step.

No correction is required at the stated scope.

