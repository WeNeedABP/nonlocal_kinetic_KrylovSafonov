# Independent audit of exact scale stationarity and scalar mass current

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: SSM37,
`../notes/potential_exact_scale_stationarity_and_mass_current.md`,
complete frozen Git blob **d2dddc5e529af0267f4aaac800c416ae138533e2**.

**Verdict: NO_GAP_FOUND in the full-observer scaling, finite-cutoff mass
monotonicity, and the declared scalar current identities.** This is a
written independent reconstruction, not formal verification. It supplies
no sign for the kernel current weighted by an observer-dependent decision.

## 1. Sources and entire-tail scaling

I read the complete candidate. Its exact USP source was independently
reviewed in `challenge_audit_universal_score_superpotential.md`, blob
`b8c49ba7be0d5e64522b74b7d201182e1478298c`; the explicit TPD formula
was reread for that review. The full GSC, CFC and RTO sources were read
in this window. The present check reconstructs the scaling directly.

Under u=t+h v and a=h^(2/sigma)b, the Poisson intensity transforms by
h times h^(-1), giving exactly the original normalized intensity. The
own-time cap becomes h^(2/sigma)min(b,A_cap(1-v)^(2/sigma)). The shear
and kinetic dilation send L_(t+h v)h^(1/sigma) to (-v,I). This proves
S3 for the WHOLE future point field, and therefore for all its later
tails simultaneously. No independent resampling of correlated future
covariances occurs.

The normalized inverse/regression parameters in S4 follow from that
same covariance identity at each later tail. In particular the factor
h^(-1/sigma) in kappa_u and h^(-1) in A_u are correct.

## 2. Student homogeneity and the necessary shear

The explicit TPD barrier is dimensionless under
(rho,ell,z)->(h^(1/sigma)rho,h ell,h^(1/sigma)z), proving S5.
For e=R_t^(-1)D_h E one has

    e_v=h^(1/sigma)V,
    e_x=h^(1+1/sigma)X-t h^(1/sigma)V.

Substituting these into Pi_u cancels the absolute t and leaves precisely
h^(1/sigma)[Atilde_v X+(1+Atilde_v v)V]. The projected clock changes
by a factor h. Thus every dyadic barrier transforms as in S7.
Finally kappa_u^sigma du is invariant, proving S8 with cutoff
delta=epsilon/h. Omitting the shear would invalidate this calculation.

The zero-cutoff limit is a monotone limit of nonnegative integrals. USP's
single uniform-source majorant at a fixed t gives finiteness simultaneously
for all E outside one common null event at that t. No statement about a
sample-path supremum over all starting times follows or is used.

## 3. Mass law, monotonicity, and cutoff removal

The Gaussian density Jacobian cancels the determinant from the variable
change, while det R_t=1. Therefore the complete mass has the normalized
representation S9. Its law depends only on epsilon/h, not on h itself.
The positive zero-cutoff mean uses only USP's first moment and Jensen;
EAM's stronger exponential-moment theorem is unnecessary here.

For one fixed normalized future point field, increasing delta removes
only a nonnegative terminal piece of the potential. The current Gaussian
covariance remains the same. Thus the mass increases, proving S11.
At fixed epsilon, delta increases with t, so the averaged mass has a
nonnegative distributional derivative. At zero cutoff its mean is
constant and that derivative is zero.

On the deleted interval (T-epsilon,T), u-t>=h/2 when epsilon<=h/2.
USP's late bound gives the integral of
h^(-delta_0)(T-u)^(-1+delta_0) times a fixed finite covariance moment.
Its value is C(epsilon/h)^delta_0. The exponential weight is gamma-
Lipschitz on nonnegative potentials, so S13 follows even though the
Gaussian and the potential difference are correlated. Their means
converge uniformly on every positive-age compact band.

The derivative measures are nonnegative. On a smaller compact interval
their total mass is bounded by the difference of the endpoint means on
a slightly larger interval, which tends to zero. This supports the
claimed distributional mass-current convergence and does not assert
pointwise convergence of time derivatives.

## 4. The total current and its restricted centering use

For each fixed source z, q(z,w) is held fixed while integrating over
the output. Every translated integrable kernel has the same mass, so
the full paired physical generator integrates to zero. This is why S14
is independent of z and of the actual source coefficient, despite its
possible rough source dependence.

The remaining explicit weight-time variation plus the NEGATIVE boundary
addition current is exactly the total averaged mass derivative. USP's
boundary-mark invariance is needed to keep w fixed in that addition.
This proves S15 at the regularized stage; its scalar distributional
passage is justified by the bounded masses and the displayed cutoff
convergence. It is not a replacement for a full unintegrated age-zero
entropy identity.

A source-only multiplier independent of the observer factors from this
scalar expectation whenever the complete pairing is legitimate. A
bounded such multiplier on a fixed age band also passes the vanishing
positive cutoff-current measures. An old decision or a posterior
depending on N does not factor in this way. Likewise zero total mass
does not mean zero pairing with a nonconstant output loss. The candidate
explicitly preserves both restrictions.

This theorem verifies the stationarity premise in the separate narrow
normalized-kernel mass diagnostic, but it does not turn that diagnostic
into a counterexample to the actual native current. The remaining
decision-weighted mixed and covariance terms are unchanged obligations.
