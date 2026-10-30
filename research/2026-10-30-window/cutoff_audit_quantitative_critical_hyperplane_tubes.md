# Independent audit of the quantitative exact-critical hyperplane tube bound

Date: 2026-10-30. Auditor: /root/fixed_cutoff.
Reviewed source: root_quantitative_critical_hyperplane_tubes.md,
git blob a15310896cf7bc4c89125095f8cec0cc35b46ea9.
Verdict: NO_GAP_FOUND, with the exact additional geometric hypotheses
and inherited compensated-integrability input retained.

The author supplied the first-success proposal before the file was
written. This audit independently reconstructs the full saved proof;
the auditor did not write QCG. The local-reference trial input SHP was
formalized by this auditor and separately audited by /root/scalar_defect
at 11169960ee326f45097f1dff5d8167f3aad8ee2a, audit
d3c20fbad635dd19e220edddb4f70904443b73f1.

## 1. Exact actual-law and carrier scope

The law retains its full predictable increment-even stable component,
zero symmetric-truncation velocity drift and absence of a continuous
velocity martingale. Extra uncompensated resets have total predictable
rate at most one fixed Q. The proof uses original-law count and maximal
estimates; it neither tilts the path law nor conditions on absence of
resets as though the conditional process kept its compensator.

The reference normal is selected from a countable dense sequence in the
compact partial carrier E, inside the open ball about the past ballistic
center. This is a measurable past selection. If there is no reference,
the successful path's strict terminal inclusion in that open ball itself
excludes X_t in E. Otherwise the terminal point and reference are within
2hR, so the combined modulus is exactly B times the normal oscillation
plus the center oscillation. No absolute center bound or normal extension
is used. The extension from a bounded nonclosed carrier to its closure
only needs the stated fixed radius adjustment.

## 2. Critical scales and finite trials

For gamma=1/(1+sigma), R=A h^(1/sigma), direct calculation gives

    H(2hR)^gamma/R = H(2A)^gamma/A.

This is independent of h and can be made at most 1/8 by one fixed A.
The trial intensity q=hR^(-sigma)=A^(-sigma) is fixed. The structural
small-q condition is therefore compatible with the modulus condition.
The initial scale h_0 depends only on the listed data and is independent
of both epsilon and the subsequently optimized annulus ratio.

On each annulus the original desired-count estimate is c q, the
multiple-large-count error is C q^2 eta^(-2sigma), and the smaller-mark
martingale error is C q eta^(2-sigma)/delta^2. The choice of eta before
the structural upper bound on q preserves a positive conditional trial
probability. The added-reset error is at most Qh_j, bounded by the one
fixed h_0 choice. The midpoint window lies inside every annulus with
theta<=1/4, so the lower probability p_*=c_2 q is uniform in theta.

After a successful annulus, the remaining interval has length theta h_j.
The original stable maximal estimate and the probability of any reset
give conditional future-bad probability at most

    [C delta^(-sigma)q + Qh_0] theta.

On the complement, the terminal hyperplane residual is greater than
R_j/2. Thus a tube of width epsilon is excluded whenever R_j>=4epsilon.
This statement includes the no-reference case described above.

## 3. First-success summation and optimization

The first-success event F_j consists of A_j and failures of earlier
annuli. All these events are measurable by the endpoint of annulus j.
Consequently

    P(G_epsilon intersect F_j) <= D theta P(F_j).

The F_j are disjoint. Their sum is at most one, so the entire return
error is D theta; there is no factor equal to the number of trials.
The complement of their union is the no-success event. Successive
conditional lower bounds give probability at most (1-p_*)^N. No
independence of trials or of their future errors is used.

With L=log(R_0/(4epsilon)) and u=log(1/theta), the exact last retained
index condition is j<=sigma L/u. Therefore

    N=floor(sigma L/u)+1 >= sigma L/u

is correct, including equality at the smallest retained radius. The
bound becomes exp(-p_* sigma L/u)+D exp(-u). For sufficiently small
epsilon, u=sqrt(p_* sigma L) is allowed and gives the displayed
stretched-log rate. The remaining widths are paid by the trivial
probability bound after changing a data-dependent constant.

The argument uses only finitely many trials and a finite conditional
estimate after each success. In particular it does not import a rate of
martingale convergence from qualitative terminal graph exclusion.

## 4. Conditional covariance and projected integrability

Read in full for this interface:

    projected_weighted_compensated_integrability_20261027a.md,
    git blob 1d762b3b0f152ea96e8d4ef8a0125599f144223c.

PWI's stated measure-valued compensated-integrability theorem remains
an inherited sourced theorem. Its construction uses the complete actual
stopped occupation, including the true endpoint, before restricting the
estimate to an observation strip. QCG preserves that order and does not
postulate a new normal trace for a spatially restricted current.

On the low-determinant set, the assumed unit normal and conditional mean
center obey conditional second-moment bound kappa^(1/d). Conditional
Chebyshev thus pays the mass outside the epsilon tube by
T kappa^(1/d)epsilon^(-2). The remaining stopped observation is a
submeasure of the full-law terminal tube event. Integrating the latter
over deterministic physical time is legitimate even with arbitrary
Borel time dependence of the geometric fields.

The choice epsilon=kappa^(1/(4d)) gives the remainder
T kappa^(1/(2d)), which is smaller than the stretched-log term for small
kappa. The resulting covariance tail is therefore as stated.

For pre-exit velocities in B_B, PWI4a gives

    det A >= exp(-(d+1)B^2) det C_v.

PWI1.3 then bounds the complementary covariance region by
C D_0 kappa^(-1/(d+1)) |A_set|^(1/(d+1)). Splitting at
kappa=|A_set|^(1/2) leaves a positive power of |A_set| in this term;
it is dominated by the slower stretched-log covariance tail. This proves
the claimed projected uniform-integrability modulus under the uniform
critical normal/center selection premise.

## 5. Exact conclusion and unresolved premise

QCG establishes a uniform quantitative tube estimate at the pure critical
spatial exponent, for every actual law in its stated class. Its proper
geometric covariance consequence is also valid with the inherited PWI
input. The constants may depend on the fixed critical modulus, radius,
positive observation age and finite reset-rate bound.

It does not construct regular normal choices from a merely measurable
conditional covariance, prove a critical power tube rate, supply a
uniform estimate as the reset bound tends to infinity, or resolve the
repository's unrestricted Holder problem. The distinction between a
full conservative law and its stopped observation is maintained.
