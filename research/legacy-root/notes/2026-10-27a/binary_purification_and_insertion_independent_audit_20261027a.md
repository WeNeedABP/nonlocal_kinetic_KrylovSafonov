# Audit of exact binary purification and the local insertion-power obstruction

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Verdict: NO_GAP_FOUND in the scopes stated below.

Frozen sources reconstructed in full:

- BFP, `binary_full_signed_passive_obstruction_20261027a.md`,
  `843e27d07f9eb010b8ef47adcd67286f12c2b276`;
- PIP, `positive_current_insertion_power_obstruction_20261027a.md`,
  `d189e93d21461f26ee411571a3111332b990d4ec`.

The reviewer previously reconstructed the load-bearing CFS argument and
authored its FNP and APB inputs. The Bernoulli-purification idea was also
considered independently by the reviewer, but the written BFP proof is
the near-local worker's extension of the saved BCP construction. This
is a separate proof check, not independent discovery of every ingredient.

## BPI1. Binary purification preserves the full signed construction

The original stopped color theta lies in [3/32,29/32]. Introducing one
finer bit U with conditional probability theta of color one preserves
the exact conditional mean at each original atom. The two descendants
use identical maps. Consequently both the pre-jump colored law and the
post-jump colored law converge to the original experiment at every old
normalized scale. The passive functional is linear in the attached color
once the pre-posterior is fixed; the pre-posterior also converges through
the same conditional mean. Thus BFP3 gives equality of the limiting
currents, including the final old hidden-H scale.

At the new scale N+2 the earlier digits are resolved, and the map is
additive: ell_N/lambda_(N+2)=r^(-3/(2(1+sigma))) tends to infinity.
The remaining experiment is the binary prior with probabilities
theta,1-theta, colors one and zero, and a common independent jump.
Conditioning on the original observation and that jump gives its
current as minus the squared change of the old posterior. APB's binary
bound is uniform when the log odds stay in a compact interval, as here.
The added charge is the probability-weighted average -E B(theta),
not a sum of unweighted charges over all prefixes.

For each fixed N all descendant probabilities are fixed and positive.
FNP therefore applies with constants independent of the separation r.
Every pair distance is comparable to one hierarchy distance. Its full-q
absolute profile controls the complement of all N+2 horizon windows;
the original FHP bound controls normalized q on each compact horizon
window. Taking r to zero first, then the window radius to infinity,
justifies the complete finite signed limit in BFP5. Every finite-r
integral is absolutely convergent. The new finest-scale loss is O(1),
so the positive sqrt(N) growth survives with genuine deterministic
binary colors at distinct physical states.

## BPI2. The retained-square local insertion-power example

For the latent three-state calculation the sufficient statistic is
S=O_x+O_v with variance one at each state, because the specified
covariance is [[2,-1],[-1,1]]. The rare-state posterior is exactly
logistic(d(S-d)) when d^2=2 log((1-p)/p). The color posterior is
one half plus one half of that rare-state posterior.

Direct expansion of 2Fm-m^2 yields the common-state expression in
PIP2. The two linear terms at the original common observation cancel.
The quadratic terms remain; using B(v)<=A(v) gives the displayed lower
bound involving A(v_+)-3A(v_-). The rare state's entire contribution is
at least -p/4 because its color is one and 2m-m^2 lies in [3/4,1].
Thus the example has retained the favorable negative square exactly.

The lower tail estimate for A(v) follows from S>=d. For its upper bound,
the exponential estimate below d gives

    exp[L(v-2)] Phi(-d(v-1)/sqrt(v)).

The Gaussian exponent is -L/v, with a factor comparable to L^(-1/2)
for each fixed v>1. Hence the faster common color-one branch dominates
the slower branch exponentially in L. Choosing one fixed q with
1/(1+c_+^2 q)<kappa makes this positive current larger than every
constant multiple of p^kappa along the sequence.

Before the two common states are separated, every independent Gaussian
observation sees the common hidden color only through its conditional
mean one half. The variance of the phase-conditional color mean is
p(1-p)/4. Gaussian garbling therefore puts the insertion loss between
zero and p/4. Moving the two common states to distinct locations tends
back to the latent experiment in both bounded Gaussian-mixture
functionals. A p-dependent positive separation preserves the current
lower bound and an insertion upper bound p/2. The final maps are genuine
state-dependent scalar canonical stable maps with fixed ellipticity.

## BPI3. Scope and earlier provenance

BFP is a deterministic-binary strengthening of the finite-atomic CFS
whole-quadrant construction. The repository already contains the broader
periodic full signed obstruction PMS, its all-q canonical transfer ACT,
and its shrinking actual-time realization ASP. Their existence should
not be presented as a newly discovered consequence of BFP. This review
does not re-audit those three older proofs.

PIP is a fixed copied-channel obstruction to controlling the positive
current by any prescribed positive power of the insertion loss. It does
not establish an all-h/all-q obstruction to a more structured estimate.
Neither note supplies the controlled physical-time, initial-entropy,
or near-extremal two-fibre interface needed to resolve the exact kinetic
Holder problem.
