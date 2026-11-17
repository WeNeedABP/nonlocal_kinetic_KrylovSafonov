# Independent audit of positive reversible tent mark averaging

Date: 2026-11-17 UTC. Reviewer: `/root/product_current`.
CANDIDATE_VERSION: PTP28 v2,
`notes/material_positive_tent_mark_averaging.md`,
blob `90d3bca5a7a4313cc11a49f1a448e1f6a2eee8b4`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by
another active agent; no numerical or formal-proof certificate.
VERDICT: **NO_GAP_FOUND in the stated positive-feature,
observed-generator and aligned-current scopes.**

## Version and review scope

I read all of v1 and reconstructed the reversible operator, weighted
centroid, boundary layer, Gaussian Taylor estimate, scale sum, factor
norm and exact WFD application. I requested that the WFD application
explicitly retain its integrability premise: a lower log-Hessian bound
alone does not make every displayed weighted integral finite. V2 adds
that premise and names the probability-reference weights for which
WFD proves finite-annulus legality. I checked the revised paragraph and
its source hash. The approximation theorem and constants are unchanged.

The proof below is self-contained for the averaging construction.
Its references to BMA and JOP are provenance rather than unproved
analytic premises of PTP1--24. This audit does not certify a common
scalar auxiliary flow or a target regularity theorem.

## Positive reversible operator on each full shell

The product tents form a partition of unity and reproduce the coordinate
vector exactly. Their reflection relation is exact. Only O(N^d) tents
intersect a shell of radius a when h=a/(K_d N). A tent that is positive
at an interior point has positive stable mass, so deleting zero-mass
tents does not change either precision identity there.

Every retained m_j is positive. The displayed kernel
sum_j phi_j(w)phi_j(u)/m_j is symmetric and nonnegative, and its row
integral is sum_j phi_j(w)=1. Thus S preserves constants and stable
measure, is self-adjoint, and is an L1 contraction. No pointwise lower
bound on m_j is needed. The weighted cell coefficient beta_j stays in
the original interval because it is an average with positive mass.

The reflected-pair representation uses beta_-j=beta_j. Pairing the
representation after forming the local operator is essential: it
does not replace its local transition kernel by one jumping between
opposite tents. The complementary feature equals one on all omitted
small and large marks and on the assigned spherical boundaries, so
the finite family is exactly positive, even and a partition of unity
on the entire mark space.

## Centroid bias, including arbitrarily thin tent intersections

For any retained tent, both its stable centroid and its support lie
within sqrt(d)h of the center. For an interior tent, its unweighted
first moment vanishes. Subtracting the stable density at the center
leaves a numerator bounded by
C rho_nu(center) h^(d+2)/a, while its mass is at least
c rho_nu(center) h^d. This gives h^2/a.

If a boundary tent is active at w, a point of its support meets the
shell boundary and lies within 2sqrt(d)h of w. Thus the exceptional
set is precisely contained in the stated boundary layer. Full dyadic
shells have stable mass comparable to a^(-sigma), and their inner and
outer strips of width O(h) have relative mass O(h/a). This prevents
the boundary bias O(h) from producing an O(h) integrated error.

Linear precision gives
d_S(w)=sum_j phi_j(w)(z_j^nu-z_j).
The preceding estimates prove both PTP12 bounds. Every transition of
S uses two points in one tent, whose separation is at most
2sqrt(d)h, giving the second moment PTP13. Small values of m_j cannot
enlarge these geometric distances or their probability averages.

## Observed Gaussian approximation

Whitening the Gaussian and differentiating its translated paired
difference gives PTP14. The first derivative vanishes at zero mark,
so it is bounded by both C kappa and C kappa^2|w|. The second mark
derivative has the global C kappa^2 bound.

In the first-order Taylor term the expectation is Df(w)d_S(w);
taking the absolute value before this expectation would lose the
needed second-order rate. Averaging the remainder uses PTP13. On the
shell, |w| is comparable to a, and
kappa min(kappa a,1) h^2/a is at most kappa^2 h^2.
This proves PTP15. The segment may leave the shell, but the Gaussian
second-derivative estimate is global, as the source states.

The separate constant bound follows from positivity and stable-measure
preservation of S. Combining the two gives the minimum in PTP16.
All estimates are translation invariant in the original sender Z and
therefore apply before any latent or colored-prior averaging.

## Exact cancellation, full stable tails and complexity

For each sender, self-adjointness gives
int(q-Sq)f=int q(f-Sf).
Only f is approximated; no mark regularity of q is assumed.
The operator-valued integrals are legitimate on a finite shell because
q is bounded and the Gaussian mark action has its stated L1 bounds.

The dyadic sum splits at a=N/kappa. Below that scale the terms are
(kappa/N)^2 a^(2-sigma); above it they are a^(-sigma).
Their geometric sums have the common order kappa^sigma N^(-sigma).
The result is uniform in the finite endpoints by domination by the
corresponding two infinite sums.

The inner discarded interval has observed action
O(kappa^2 r^(2-sigma)), bounded by tau kappa^sigma over the declared
family. The actual outer complement begins at R_*>=R, and its mass is
at most C R^(-sigma)<=C tau kappa^sigma. These are retained signed
residuals, not omitted physical jumps.

The least dyadic J has the claimed logarithmic bound, and each full
shell contributes O(N^d) paired features. Positivity gives
||c(w)||_2<=||c(w)||_1=1, while all M coefficients have magnitude at
most Lambda. Thus the literal Hilbert product bound is Lambda sqrt(M).
No hidden signed Fourier-basis norm occurs.

## Aligned positive-channel current

Each c_l nu is an even Levy measure. Its finite-label channels have
bounded annular support; the constant-label complementary channel may
have infinite small-mark activity. The observed q_N equation is
exactly sum_l A_l N_(i,l), with all numerator arrays formed from the
same original prior and the same fixed latent labels.

On legal finite annuli, WFD applies mark by mark with b_l as its label.
Its physical action and matching auxiliary derivative are linear in
the positive mark measure c_l nu. Summing its paired lower bound uses
sum_l c_l=1 and yields exactly PTP22. Hence this weight clock is
independent of feature count even though the sum of potential values
need not be.

For the full stable measure, the integrated majorant bounds the negative
part of the combined, plus/minus-paired source Bregman integrand. The
source correctly allows its positive part to be infinite and does not
subtract two separately infinite currents. V2 now also explicitly
retains the initial integrability condition for a general W. Its
probability-reference example is covered by WFD's inspected proof.

## Residual and normalization schedule

The actual law stays q; the q_N equation has exactly the difference of
observed generators as its signed source. The estimate is made for each
original colored sender measure before outer averaging. One family of
features is fixed across the declared observation interval, so selecting
a later covariance does not differentiate a newly chosen feature.

Integrating kappa^sigma gives PTP23. With the stated maximal-width
clock, N=ceil(Z^r0) and tau=N^(-sigma) give the displayed residual and
rank powers. At sufficiently large Z these choices lie in the
prescribed tolerance range. RPS's bounded gradient gives PTP24 and the
strict inequality r0 sigma>1+u(1-p/2). Its other source payments remain
separate, as stated. A later rank prefactor or a smaller selected width
is not silently absorbed.

The final limitations are accurate: a finite positive family of aligned
derivatives is still a vector current. The construction supplies neither
a paid integration domain nor a scalar collapse nor physical regularity
of changing labels. No further repair is requested at these bytes.
