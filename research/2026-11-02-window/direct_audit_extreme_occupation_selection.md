# Independent audit: extreme occupation selection and sourced future uniqueness

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: `rank_extreme_occupation_sourced_uniqueness.md`, Git blob
`fe96093eb5ff81840b0ddfdd509d852e04a2dad4` (EOS1--9).

**Verdict: NO_GAP_FOUND in the stated scalar bounded-jump auxiliary
scope, with the actual controlled-generator superposition theorem in
ABR as an explicit dependency.** This audit reconstructs the compact
class, its Choquet support argument, the dominated perturbations, and
the full sourced-path conclusion. The exact unrestricted Holder target
is not resolved by this result.

## 1. The compact class and why its moment condition is legitimate

The phase generator acts on `C_c^infinity(R^2)+constants`. The action
space is the weak-star compact metrizable set of increment-even rows
between the stated small-mark lower floor and bounded-jump upper
bound. ABR2 establishes that, for every core test f, `(z,k)->A^k f(z)`
is bounded and jointly continuous. The Borel selected feedback itself
is not being treated as continuous.

For W=1+sqrt(1+x^2)+v^6, evenness cancels the odd powers in the velocity
expansion and bounded jumps give A^k W<=C W. The increasing concave
cutoffs chi_R(W) are constants plus compactly supported smooth tests.
The tangent-line inequality for each jump gives

 A^k chi_R(W)<=chi_R'(W) A^k W<=C chi_R(W).

Thus Gronwall and Fatou bound the W moment of *every* admissible FP
curve by the same expression in the fixed initial moment. No external
inequality has been imposed on the convex class. This distinction
matters: the later positive midpoint perturbations need only remain
probability solutions, after which they automatically obey this bound.

The moment bound gives uniform tightness of all time marginals. The
core identities give equi-Lipschitz time dependence for each smooth
test. Diagonal Arzela--Ascoli and tightness therefore yield a uniformly
narrowly convergent subsequence of curves. The action occupation
measures are tight because their time-state marginals are dt mu_t and
the action space is compact. Their marginal identity is closed. The
controlled generator is bounded continuous, and the time marginal is
Lebesgue measure, so the integral on [0,t] passes to the limit for every
t. Consequently the class is compact and convex. The indicated
countable-coordinate embedding supplies a locally convex metrizable
setting for the usual compact metrizable Choquet theorem.

The ABR superposition dependency is used twice: to realize any member
of this class as an actual law with its barycentric Borel feedback,
and later to realize the selected extreme member. ABR's separate
Lyapunov compact-containment argument is needed to make those paths
cadlag in physical phase space. EOS does not replace this step with
formal forward-equation disintegration.

## 2. Both Borel supports really survive Choquet decomposition

The point being decomposed has the *full* action occupation

 xi=dt mu_t(dz) delta_(bar k(t,z))(dk).

It is essential that this coordinate is a measure on row actions,
not only the averaged generator. Equality of Choquet barycenters in
this coordinate is equality of finite Borel measures: continuous
tests determine the measures. Tonelli then applies to the two fixed
nonnegative Borel costs

 1_(v!=u(t,x)),                 1_(k!=bar k(t,z)).

Both have zero integral in the barycenter and hence zero integral in
almost every component. The selected extreme component consequently
has the same Borel physical graph at ordinary occupation times and
the same Borel feedback row at its own time-state occupation. Its
initial probability is exactly the common prescribed mu_0 because
that constraint belongs to the global class.

No closure of the zero-cost subclass is needed. No claim that a weak
limit preserves a Borel graph is made. Also, the new component's
marginals need not equal the barycenter's marginals. This last
qualification is consequential for nonlinear pressure constructions:
all partners, cumulative coordinates, and source cohorts must be
recomputed from the selected actual law.

A related application precision is worth recording. Spatial
nonatomicity does not generally pass from a barycenter to its
components. Here it is available independently from the actual-law
FTC2 finite-tail completion and inherited PTC5 terminal-projection
concentration theorem. Every selected component has the same global
small-mark floor, so those results give nonatomic spatial marginals
at every positive buffered time. The argument does not infer
nonatomicity from Choquet barycentric equality.

## 3. Dominated homogeneous and sourced uniqueness

For a signed homogeneous zero-initial difference delta with
|delta_t|<=C mu_t, choose epsilon sufficiently small that
mu_t +/- epsilon delta_t are nonnegative. Their total mass is one.
Their action measures are obtained by placing the same feedback atom
bar k(t,z) above the perturbed state measure. The forward equation is
linear in that fixed feedback; hence both perturbed pairs belong to
the global controlled-FP class. Their midpoint is the selected
extreme pair. Extremality gives delta=0.

For two common-source flows, the source measures cancel exactly,
including atoms at zero or an interior time. The difference satisfies
an ordinary homogeneous integral identity against each core test and
has zero initial measure. Its weak continuity follows from these
identities plus uniform tightness inherited from domination by mu_t.
Thus the same perturbation argument applies even when the individual
source flows jump. There is no need to smooth a genuine source atom
or impose a boundary convention inconsistent with optional stopping.

This proves precisely restricted uniqueness for flows dominated by
the selected mu. It does not assert uniqueness from every phase point.

## 4. Equality of whole born-path laws is paid, not assumed

EOS6 does more than compare one-time marginals. Multiplication by a
bounded nonnegative function of birth metadata preserves the common
source and domination, so sourced uniqueness first identifies the
joint metadata/state law at the first observation after birth.
Multiplication by a past observation test preserves the martingale
problem thereafter. Homogeneous dominated uniqueness then identifies
the state law at the next observation. Splitting birth time between
successive observation times makes this induction valid for every
finite product of future tests, with cemetery values before birth.

Rational observations, the terminal time, and the birth metadata
determine a cadlag born-path law. Consequently the two finite
born-path measures agree, rather than merely having matching
one-time state marginals. Each use of the martingale problem here is
for the same deterministic Borel feedback row; replacing that row by
an arbitrary adapted control would invalidate the closed flow
identity after history weighting.

## 5. Randomized stops and overlapping sampling measures

For a true stopping rule tau and 0<=H<=1 measurable at tau, optional
stopping gives the actual sourced flow

 E[H 1_(tau<=t) delta_(Z_t)],

with source E[H delta_(tau,Z_tau)]. The deterministic-feedback
martingale problem continues after tau, including in the allowed
independent-randomization/source-mark enlargement.

Let K_(b,z) be the conditional unweighted actual future law at this
stop. The comparison measure beta_H(db,dz) K_(b,z) is bounded by the
unweighted born-path law, so its alive marginals are also dominated
by mu_t. It has the same source as the H-weighted actual law and
solves the same martingale problem. The full born-path uniqueness
proved above identifies them. This is the required future conditional
independence from the enlarged past at this stopping rule.

An initial fair coin selecting between two valid stopping rules is
again a stopping rule for the same martingale problem. Applying the
preceding identity with the coin included in H identifies their
conditional future laws on the overlap of their time-state sampling
measures. In particular an inverse-level sample from a continuous
adapted clock can be compared with an independent uniform physical
time whenever its mean clock measure is absolutely continuous with
respect to dt mu_t. The cemetery convention at an unattained clock
level adds no terminal source atom.

## 6. Joint receipt with the clock-energy theorem

The separate audit `direct_audit_extremal_clock_identification.md`
checks root ECI at blob `bc7829c9deadb76485462f9df39aed3e180bc43a`.
EOS supplies its actual extreme-feedback/DU premise; ECI then uses
intrinsic continuous L2 clocks, state caps, the sampling comparison,
and the continuous finite-variation square identity to identify the
clock pathwise with its mean phase density.

Together these arguments remove a separate Borel-right-family
premise for the indicated regular anchored clock on a *replacement*
extreme whole-graph law. They do not preserve the old path histories,
and they do not eliminate singular pressure, the unweighted secant
current, or the tagged receiving-gradient/divergence debt. The exact
research target remains open after this auxiliary chain.
