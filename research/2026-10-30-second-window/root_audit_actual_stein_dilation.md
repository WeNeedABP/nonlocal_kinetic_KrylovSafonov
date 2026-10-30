# Independent root audit of the positive Stein dilation and its actual-law realization

Date: 2026-10-30. Reviewer: `/root`.
CANDIDATE_VERSION:
- clock_bounded_stein_dilation_kernel.md — Git blob `793d9e87978f113b1b146d3c265e72f5d867919b`.
- bridge_actual_stein_dilation_realization.md — Git blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete source reads and independent
reconstruction of the secant matrix, its Gaussian bound, smooth stationary
construction, joint-parameter limit, and actual-atom endpoint attachment.
The root independently derived the secant formula before the author's
completed source. This is mathematical review, not formal verification.

VERDICT: NO_GAP_FOUND in the exact representation and attachment scopes.
SCOPE_CHECKED_AND_NOT_CHECKED: Every normalized even bounded Gaussian tilt
has a structural bounded symmetric positive Stein kernel; the resulting
dilation is realizable as a continuous uniformly elliptic martingale with
that exact endpoint, with a measurable choice sufficient for all atoms of
ONE GIVEN law. The existing physical law is preserved. No spatial density,
chronological incoming-current bound, or exact-target solution is certified.

## 1. The pointwise positive matrix really exists in all dimensions

For independent centered Y,Y' with density r, the covariance identity
E[Y phi(Y)]=(1/2)E[(Y-Y')(phi(Y)-phi(Y'))] gives the vector Stein identity
by integrating along their secant. The change to (z,D) has unit Jacobian;
its trace integral is E|Y|^2. Thus div M_r=-zr, with no derivative of r.

For Gaussian endpoints, conditional D given z has covariance I/v_t and
mean (2t-1)z/v_t. The exact Gaussian density ratio has exponent
-t(1-t)|z|^2/v_t; replacing v_t by its bound gives SDK7. Integrating
near both t endpoints bounds the radial contribution by a constant and
the tangential contribution by C/(1+|z|^2). Hence M_g<=C_d g I. The
latter decay explains why the retained epsilon g I term is essential.
Splitting p=epsilon g+(1-epsilon)r gives both the exact vector divergence
and the claimed uniform positive lower bound after division by p.

The secant product is dominated by a Gaussian product times |D|^2.
OU regularization therefore converges in matrix L1, and division by
p>=a g gives tau_n->tau in L1(g). The explicit conditional Gaussian
formula in SDR2 also verifies global bounded derivatives at every fixed
regularization: differentiated exponentials are absorbed with half their
Gaussian decay; the remaining (1+|z|^2) factor is paid by the t integral.
This justifies the smooth stochastic-flow and semigroup steps used later.

## 2. Smooth stationary construction and the exact Borel passage

At each smooth level the diffusion coefficient and its derivatives are
bounded, its square root is globally Lipschitz, and the OU drift is linear.
Nonexplosion follows from the quadratic Lyapunov identity. Its exact
divergence-form generator is symmetric under p_n. Bounded derivatives of
the smooth semigroup and Gaussian tails justify integration by parts and
differentiation under that invariant density. The symmetry interpolation
then proves reversibility; no nonsmooth uniqueness is assumed.

The fixed parameter marginal pi and stationary Gaussian domination make
the joint laws tight. A SINGLE joint subsequence retains parameter and path.
Their one-time marginals converge in total variation to pi(df)p_f(z)dz.
For coefficient identification, the replacement tau_n->tau is paid in
L1(pi g); bounded continuous approximation of tau on the Polish product
is paid uniformly by the SAME one-time domination for both approximants
and limit. Retaining parameter in past tests gives the exact conditional
martingale problem after disintegration, on one common parameter full set.
This does not select separate subsequences for each row or appeal to a
missing generic kinetic/elliptic Krylov estimate.

The stationary reversible limit need not be asserted uniquely Markov for
the required conclusion. Its conditional martingale problem and path
reversibility are the statements actually used.

## 3. The entrance at zero and the operational covariance

Ito for Y_u=sqrt(u)Z_logu cancels the OU drift on every positive compact
fraction interval. The covariance is tau(Y_u/sqrt(u))du. Stationary
Gaussian domination gives E|Y_u|^2<=Cu, and Doob on [a,u] gives a bound
independent of a. Letting a decrease and then using dyadic u proves a
continuous almost-sure and L2 entrance at zero. Thus this is an actual
martingale, not only a solution of a forward density equation.

The physical scaling sqrt(Q) and operational length q give covariance
(Q/q)tau. The exact first divergence is -(v-v_pre)p/(qu), with no
remainder. The reverse regression has the correct time order:
E[Y_v|Y_u]=(v/u)Y_u for v<u, while forward conditional means are
martingale means. No Gaussian conditional-law assertion is needed.

## 4. Every actual endpoint is covered, and the original law stays fixed

The finite weighted parameter measure E sum min(q_j,1)delta_fj covers
every atom because every atom weight is positive. The common clock
compensator gives its finite total mass. More importantly, the SLC
endpoint/Palm identity gives its JOINT endpoint measure exactly as
pi(df)p_f(y)dy. Therefore the exceptional sets of both parameter
construction and endpoint disintegration are encountered at no original
atom, almost surely. Parameter almost-everywhere existence alone would
not have established this second statement.

Bridge sampling conditional on the full original path depends only on
its frozen parameter and original jump endpoint. Revealing the sampled
bridge progressively, while withholding original future coordinates,
therefore gives the calibrated martingale law at the current atom by SLC.
Completed auxiliary bridges reveal no additional original-future
information beyond the retained endpoint and past. This is an extension
of the given path law, not a new weak limit of physical kinetic laws.

For infinite concatenation, finite sums of the progressively revealed
bridge martingales have bracket bounded by C times the selected clock
length. Conditional on the clock, the omitted total small-clock size
vanishes; L2 and Doob therefore give uniform convergence of those sums.
Their bracket measures converge to the displayed bounded density on all
filled intervals, whose complement has zero operational Lebesgue measure.
This rules out an extra singular quadratic variation on the clock range.
The maximal exponential bound also directly gives continuity of the
small bridge excursions. Original physical positions and endpoints
remain exactly those of the input law.

## Remaining mathematical obligation

The zero-remainder representation removes the non-Gaussian error and the
need to insert a small-current weight merely to pay that error. It does
not make the actual evolving prior Gaussian. An unweighted chronological
argument must still control the signed incoming-velocity posterior and
reach the physical spatial trace. Existing weighted-edge cautions remain
applicable whenever a weight is introduced for a different reason.
