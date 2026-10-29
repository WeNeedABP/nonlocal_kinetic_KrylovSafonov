# Independent audit of the Cauchy all-profile coupling obstructions

Date: 2026-10-29. Auditor: `/root`.

Sources read in full:

- `coupling_all_profile_cauchy_obstruction.md`, Git blob
  `34e0af28bd36562ed5fc662799e431d71dc8cc28` (ACO1--6).
- `coupling_universal_row_cauchy_obstruction.md`, Git blob
  `c383fc3e4cc808379198b3e4709172b8da8f2571` (URO1--4).
- `../2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`,
  Git blob `c90a4e628e453fbfe728aac2cb78397a47fe6cf8` (SLP).

Verdict: **NO_GAP_FOUND in ACO and URO with their explicit scopes**.
The proofs obstruct universal smooth homogeneous difference costs
at sufficiently high Cauchy contrast. They do not refute the exact
Holder target or every coupling method for a single operator.

## 1. Explicit potential, regularity, and cusp

The normalization I_1=-pi|D| and C=I_1/pi is correct. The positive
Poisson extension of |x|^(-b) is
sec(pi b/2) Re(a+i x)^(-b): its boundary value is correct on both
half axes, and the right-half-plane harmonic extension gives the
Poisson convolution. Its derivative estimates follow directly from
the complex power. In particular P(a,x)<=C|x|^(-b) for x!=0.

The potential integral has integrable t^(-2b) tails and, at x=0,
integrable t^(-b) behavior because 1/2<b<1. Changing t to r t proves
the degree -(2b-1) kinetic homogeneity. The uniform integral bound
for |x+epsilon t|^(-b) proves continuity at the nonzero velocity
axis, including approaches from the side where the ballistic
center has a small positive-time zero.

I independently checked the only delicate derivative estimates.
Near that zero t0=|x|, the Poisson scale is comparable with x^2.
Integrating t|P_a| over |t-t0|<=|x|/2 costs
C|x|(x^2)^(-b)=C|x|^(-(2b-1)); integrating t|P_ax| costs
C|x|(x^2)^(-b-1)=C|x|^(-2b-1). Off this interval the displayed
power bounds are integrable. Integrating the exact time derivative
therefore gives

    U_x(x,epsilon)=-epsilon |x|^(-b)+O(1+|x|^(-q)),
    q=2b-1<b.

Since q<1, integration in x gives the odd cusp with remainder
O(|x|^(1-q)), strictly smaller than its leading |x|^(1-b) term.
Twice differentiating u(z)=|z|^(-q)U(|z|^(-2),sign z) gives exactly
the three decaying bounds in ACO3.4. Thus M0, M1 and M2 are finite,
and u is positive with matching c0|z|^(-q) tails.

For fixed t, C_v P(t^2/2,x+vt)=t P_a, which proves the integrand's
kinetic time-derivative identity. Local C1_x/C2_v convergence and
bounded velocity tails justify passing the generator through the
truncated potential integrals at x!=0. The exact source is
(v partial_x+C_v)U=-|x|^(-b). No equation on the cusped axis is used.

## 2. Safe-floor obstruction

The two elementary centered-increment bounds
|q_u|<=min(2M0,M2 h^2/2) give respectively
sup |q_u|/|h|<=sqrt(M0 M2) and
integral |q_u|/h^2<=4sqrt(M0 M2). The selected two-destination rate
at sigma=1 is 2lambda/|d| at each destination; its contribution is
4lambda q_U/|d|. The favorable reflection measure is bounded by
2lambda |h|^(-2). These facts give the stated combined constant
12lambda sqrt(M0 M2), even when the selected target approaches
the departure point. No finite-rate process limit is needed.

Scaling x by kappa=pi(Lambda-lambda) gives the negative potential
source with precisely that dominant factor. Replacing the safe
positive-part residual by the constant unmatched residual only
decreases a candidate's generator. This is a legitimate lower test
of the safe criterion; it is not an assertion about one globally
realized original kernel.

## 3. Arbitrary joint unequal-row perturbation

URO's use of coordinate compensation retains zero drift because
each prescribed coordinate marginal is even. On the region where
both coordinate marks are at most r, Taylor's theorem and
Cauchy--Schwarz give the cross contribution
2M2 sqrt(Lambda lambda) r^(-q-1) and the second-coordinate square
contribution M2 lambda r^(-q-1). On |h2|>r, the bounded function and
second marginal tail give 4M0 lambda r^(-q-1). On the remaining
region, first-derivative differences cost 2M1, and Cauchy--Schwarz
using mass <=2Lambda/r and second moment <=2lambda r gives
4M1 sqrt(Lambda lambda) r^(-q-1), plus the second M2 lambda term.
The three regions partition all joint marks, including axis marks.
These estimates prove absolute convergence of the perturbation,
not merely a formal cancellation of divergent integrals.

Thus the exact constants C1=2M2+4M1 and C2=2M2+4M0 check. The
dominant generator with kappa=pi Lambda has source
-pi Lambda r^(-q-1), so the displayed finite contrast threshold is
sufficient uniformly over every joint coupling of those two rows.

## 4. Comparison direction and limits of the conclusion

The convex function -log(t)/q turns a strictly negative generator
on U into a strictly positive generator on B=-log(U)/q, including
the compensated joint-jump formula. Both B and a candidate Phi
have the same logarithmic homogeneity. Their difference is bounded
and continuous on the compact projective circle and attains a
maximum. At each glued axial point its leading odd cusp dominates
the candidate's C1 spatial increment, so that point cannot be an
extremum. At an interior maximum the transport derivative and
first velocity derivative vanish, and all jump increments of
B-Phi are nonpositive. This reverses neither the convex inequality
nor the safe-residual comparison and yields the contradiction.

SLP's power-to-log implication then gives the corresponding
obstruction for its positive smooth homogeneous power costs.
Changing angular shape, amplitude, curvature, or even the joint
Levy transport of the unequal rows cannot repair that universal
criterion at every contrast. A successful general proof must use
information outside this two-point difference-only requirement.
The obstruction supplies no admissible classical solution failing
the repository's Holder estimate.
