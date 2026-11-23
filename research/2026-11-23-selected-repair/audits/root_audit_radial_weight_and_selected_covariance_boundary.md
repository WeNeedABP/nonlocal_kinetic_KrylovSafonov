# Root audit of the radial weight and selected raw covariance boundary

Date: 23 November 2026 UTC. Auditor: `/root`.
Verdict: **PASS for the stated auxiliary identities and budgets**.
The complete physical-current representation is not supplied by them.

## Exact notes read

* RWT37, `notes/challenge_radial_age_weight_telescope_and_native_projection_gate.md`,
  blob `f65c238529eac0e12565286fa2a857c7060e03e5`.
* SCG37 version 2, `notes/challenge_selected_raw_gaussian_covariance_boundary.md`,
  blob `5440ddc725174715f9e91f891ca74f6356a6e9a2`.

The KHG and HOC selected-gain premises were independently checked
in root audit `49862a489bc5e4fa561a80753da877da69617e29`.
The AWC amplitude identity and native source ledger were read in
this run. SCG v1 is preserved and is not the audited source.

## RWT

Direct radial integration gives the normalization
c_nu|S^(d-1)|[1/(2-sigma)+1/sigma]. The two masses are sigma/2
and 1-sigma/2. The logarithmic derivative has no interface atom
because the weight is continuous at |w|=tau^(1/sigma).

The two logarithmic radial densities cross at
log|w|=log(tau)/sigma-(log b)/2. Their CDF difference there is
1-b^(-(1-sigma/2)), verifying the exact total variation convention
and both limiting signs. The change of variables r=b tau in W7
and W9 gives exactly their two edges and their opposite interior
weight differences. Keeping only a favorable edge from the other
identity would be invalid; the note does not do so.

The covariance prediction potential for a bounded label is between
zero and its source second moment and decreases under Gaussian
garbling. For the genuine |d_i|mu-conditioned potential its second
moment is bounded by b_row^2 int|d_i|dmu. Since eta_tau<=tau,
W14--W15 follow with the stated factor two from J's convention.
This is a finite native-curvature budget, but it uses a different
conditioning measure from the physical unweighted coefficient.
The missing division/projection issue in section 7 is essential
and correctly retained.

## SCG version 2

The posterior resampling coupling has both marginals mu. The
actual threshold rule r in Q partial(e)_+ makes
(r-r')(e-e')>=0 even at zero ties. The upper bound
Cov_C(r,e)<=Q int|e|dmu follows from those exact marginals.

For fixed bounded labels and prior, differentiating the Gaussian
product perspective yields one cross-gradient, with coefficient
one for the actual covariance convention partial_s K=(C:D^2 K)/2.
The finite-stage lambda bound and bounded cap curvature make the
labels bounded at this stage. Thus the compact-amplitude identity
is justified without the unjustified arbitrary-L1 extension from v1.

Both covariance endpoints lie in [0,Q int|e|dmu], so the absolute
SIGNED boundary difference is at most Q int|e|dmu, rather than
twice that value. KHG pays its mark integral with its one actual
gain. No bound on the absolute cross-gradient integral follows.

The height projection keeps lambda(z) inside its label. Its adverse
covariance is bounded by Q int lambda|d|dmu, and the full-mark
integral is at most Q int lambda J_i dmu. For A itself the signed
endpoint covariance may have either sign, so the doubled bound
in the note is correct. The posterior-smoothed row identity is an
instantaneous identity only; source feasibility is not inferred.

The four-label example checks numerically by exact arithmetic:
the two resolved-cluster covariances average to 9.09, while the
fully unresolved covariance is 5.45. Thus nonnegative conditional
covariance does not imply amplitude monotonicity. SCG uses only
the signed derivative and endpoint bound, consistently with this.

## Scope

These results identify finite auxiliary quantities with honest
budgets. Replacing the frozen averaged raw test by the changing
test of each auxiliary covariance introduces new derivatives;
using pre-average raw tests changes the selector; taking absolute
amplitude derivatives loses the boundary payment. The notes keep
all three restrictions and leave the physical representation open.
