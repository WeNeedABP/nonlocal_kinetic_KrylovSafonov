# Audit of the deterministic scaled Gaussian current criterion

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/root_deterministic_scaled_gaussian_current_criterion.md`,
exact **332f359e6954bc7e5f8a635f168da36dcbecfbbf** (DGI37).
Verdict: **NO_GAP_FOUND in the exact observer geometry and explicitly
conditional complete-current implication**. Premise D4 is UNPROVED.

The complete source was read. I independently integrated and inverted
the kinetic covariance, checked the Gaussian derivative normalization,
and rebuilt the parameter order. I authored UPF37 and audited PJB/GFI;
that contribution to the endpoint and interpolation ancestry is disclosed.

## 1. Exact covariance, direction, and calendar derivative

With n=2/sigma, the xx, xv, and vv covariance entries are
pA tau^(n+2)/(n+2), pA tau^(n+1)/(n+1), and pA tau^n/n.
They give the stated D_tau G_sigma D_tau factorization. The
two-by-two determinant is exactly 1/[n(n+2)(n+1)^2].

Moreover D_tau^(-1)L_t=tau^(-1/sigma)(I,I)^T, and direct
inversion gives (1,1)G_sigma^(-1)(1,1)^T=2(n+1). This proves
both the exact isotropic directional inverse metric and K_sigma
in D2, without discarding the kinetic cross covariance.

The integral's lower boundary is the only t dependence inside
the fixed terminal chart, so Gamma' is precisely D1. A covariance
increment 2sLL^T has heat generator L L^T:Hess and entropy
derivative V_L. Hence an increment ds LL^T has derivative V_L/2.
This verifies the factor one-half and sign in D3. There is no
Poisson mark, cap atom, or additional finite-copy term in this
alternative observer.

## 2. Conditional reserve and error arithmetic

Using beta=sigma/2, the D4 reserve is

    C_res K_sigma^(beta-1) p A^(1-beta)tau^(2/sigma-1).

Condition D5 makes this at least pA tau^(2/sigma-1), twice
the adverse coefficient in D3. The residual error is exactly
C_err K_sigma^beta A^(-beta)p^(1-beta)/tau. Since beta<1,
it tends to zero as p decreases after A is fixed.

This computation requires the COMPLETE physical/material premise
D4 with its constants uniform in the covariance scale A. A
passive frozen-leading bound or a quadratic Bregman calibration
does not provide it. The source correctly retains all means,
caps, source rows, receiving tails, and original height sources
inside that unproved premise.

## 3. Native endpoints and a legal finite-age law

At saturated two-atom births, the covariance divided by p lies
in a fixed positive compact matrix band once A is fixed. The
exact Gaussian affinity argument gives a positive coarse gap,
possibly exponentially small in 1/A but independent of later p.
UPF's literal bad-base split and rescaled own Gaussian noise
apply with the deterministic normalized covariance. The fine
floor and positive age therefore have the stated constants and
O(H log H) logarithmic age after A,c are fixed.

The order A, H, fine age, p, classical stage is valid for this
conditional argument. The condition p log H<=1 is imposed when
p is chosen, and native own births can then be made small at
the final stage, including their k-dependent saturation error.

On the closed positive-age band the deterministic covariance is
uniformly positive. At fixed p,k and stage, a positive colored
mass band plus compact active-source support bounds the colored
Gaussian backprojections on the relevant source compact sets.
For example a_i has a Gaussian lower bound from its positive
mass on that support, while K(y-z) times a_i(y)^(p-1) retains
a strictly decaying Gaussian factor of order p. Polynomial mark
derivatives remain integrable. The global base test is bounded
and its source tails are treated by the corrected RFL tightness
argument. Trial regularization, if used to define the selector
outside the positive band, is removed only on the actual band.
No previously optimized weighted-base or random-observer law
is reused.

## 4. Floor and parameter cautions

A constant terminal-chart covariance floor contributes no
calendar derivative. It decreases kappa, so for sigma<2 it
increases kappa^(sigma-2), while decreasing the error kappa^sigma.
The source keeps the need for D4 at that actual covariance and
does not use D2 as an equality after adding the floor. Its stated
smallness condition preserves the native fine observation scale.

An intrinsic posterior floor has its own exp(-L0) endpoint
error. If the putative reserve constant depends on L0, one
cannot choose A, then H, and silently force that earlier error
below a newly selected scale. This potential circularity is
explicit in the source. A fixed small absolute endpoint error
could suffice for an absolute-clock contradiction, but its
relation to the actual coarse gap still must be checked.

The deterministic observer makes the remaining Fisher comparison
more direct. It does not prove that weighted nonlinear comparison
or the full rough-row allocation. No correction requested in the
stated conditional scope.
