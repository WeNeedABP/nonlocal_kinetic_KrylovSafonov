# Root reconstruction of the graph, source and noisy-observation interfaces

Date: 2026-10-30. Reviewer: /root.
Status: scoped reconstruction of complete sources, not formal verification.
The unrestricted authoritative Holder estimate remains unresolved.

## GNR1. Frozen sources and reviewer independence

The complete arguments reconstructed here are:

- CVR, cutoff_cohort_volterra_and_reset_germ.md,
  1f97f4d468bbab5e517fc7915cbe6a75963b1b65.
- SGS, scalar_normal_current_sparse_good_scales.md,
  85ff326c60e2cf278ab0d9bb72264982e4c979c4.
- CGS, scalar_critical_grid_sparse_cover_obstruction.md,
  fbfc025e5497cd76c383c6cd87bbebb146c95fe3.
- NGB, scalar_noisy_position_arbitrary_hyperplane_bound.md,
  4c9f15064d9f5327c4c54b5ef6d42d48163d9508.
- SAC, current_single_active_shell_endpoint_cascade.md,
  f228a7724c948302ead2ce44aa9e49ace93f9601.
- RFT, cutoff_recursive_osgood_hyperplane_tubes.md,
  1fbac54d53cbebf209b6cfb4a10830b68067d2d5.

Root proposed SPG's partial-range proof, the varying-normal extension,
QCG/QOG's first-success/lattice arguments and RFT's variable-intensity
barrier. Root also participated in SGS's sparse-scale calculation and
suggested the critical-dimensional test leading to CGS. Accordingly this
note is NOT an independent audit of those root contributions. Independent
cutoff, scalar and current audits are preserved separately. The two-grid
CGS construction, NGB calculation, CVR representation and SAC cascade
were authored by the respective workers and are reconstructed below.

## GNR2. The positive-source Volterra representation retains its exact limitation

The birth weights in OBS are known at their stopping time. Disintegrating
weighted actual births together with their retained past gives future
kernels with the correct original conditional martingale characteristics.
Thinning by a function of birth time and position changes only the birth
marginal, so the same conditional kernel can be retained. This does not
supply a phase transition semigroup at a later, non-birth observation.

The exact identity mu=H+T_a mu has a<=n and operator mass bound
||T_a eta(t)||<=n int_s^t ||eta(r)||dr. Iteration gives the factorial
remainder (n(t-s))^j/j!, so the positive series and its uniqueness for
THIS prescribed kernel are legitimate. Starting its generations at H
keeps all birth inputs dominated by the actual source, avoiding an
unsupported extension of the kernel. Bounded-rate branching is
nonexplosive, and the spine reset survival factors cancel the positive
Feynman--Kac potential term by term. This verifies the displayed one-time
and occupation equivalence. It is not equality of full weighted path laws.

At a Gaussian reset, averaging before the mark gives a position-only
future law with nondegenerate right velocity germ. The observed postmark
right-continuous filtration already knows the realized velocity, since
it is the right derivative of X. These are different conditional kernels.
The premark average therefore cannot satisfy PSM's position strong Markov
hypothesis. This is a precise remaining birth-trace issue, not a hidden
use of generator uniqueness.

## GNR3. Sparse good scales and the stronger critical-grid obstruction

For SGS, Diophantine separation in each parent is of order
R_(n-1) M_n^(-2-epsilon). With theta<1/2, the entire child projection has
much smaller diameter R_n=R_(n-1)M_n^(-1/theta). Restricting to finitely
many sufficiently late parents gives genuine disjoint projected children.
A first-differing-child argument then bounds inverse oscillation at half
the gap by R_n. Its ratio to every r^gamma, gamma<=1, tends to zero.
This is consistent with NHC/NDO's bad intermediate scales and failure
of concave Osgood covers; a concave extension must fill those gaps.

CGS changes exactly that inequality. Its theta=1/2 children have length
R_parent/M^2. The unmultiplied Dirichlet shift produces projected child
centers within 1.8 child lengths while their velocity separation is at
least c R_parent M^(-kappa). The projected convex intervals overlap by
a fixed fraction of the child size. At the next level, a strip of width
10Delta contains cM' grid points from each child, by the explicit interval
count of admissible velocity indices. There are cM' disjoint common strips.
High conditional mass in the two children therefore forces occupied
points within CDelta_(n+1), without requiring fine-scale uniformity of
Kronecker rotations. This is the load-bearing distinction from SGS.

Cylinder density gives such a good pair at every sufficiently large
level of every positive restriction. The intervals
[20Delta_(n+1),20Delta_n] cover all small radii, and supergrowth of M_n
makes the oscillation divided by r^gamma diverge for every gamma>0.
The all-finite-power Osgood failure follows by taking gamma=1/(2p).
These are statements about every positive piece, not just the full graph.

For the singular projection step, root reopened the primary source
[Tao, arXiv:0706.2646v2](https://arxiv.org/pdf/0706.2646): Theorem 1.6 on
printed page 2 and Proposition 1.16 on printed page 6, including its
spherical/Hausdorff comparison. The critical product has positive finite
H1 measure by its Frostman bound and level covers; both coordinate
projections are null. Thus the cited projection theorem applies. PSH's
upper-bound-only normal-current argument then gives monokineticity in
dimension one. The H1-null radial proof of NHC is not used at this
critical dimension. The zero jump kernel plainly fails the target lower
bound. No actual-law counterexample is obtained.

## GNR4. The noisy-observation theorem uses an actual-law input absent from CGS

NGB's beta=sigma/(1+sigma) moment is strictly below both one and sigma.
Integrating the stable displacement tail gives exactly E|Delta X|^beta
<=Ch, after removing the full past free-flight contribution. Conditional
on the entire actual joint (V_t,Delta X), comparing shifted Gaussian
densities preserves V_t and pays TV by C epsilon^(-beta)h. Correlation
between V_t and the displacement is not discarded. Only the new Gaussian
is independent. With the replacement center determined by the retained
past, conditional PTC may be integrated against any Borel observed normal
and center. The balance h=epsilon^beta(r/epsilon^gamma)^zeta, with
zeta=theta*sigma/(theta+sigma), pays both terms exactly.

The bounded-reset extension subtracts the actual finite reset jumps to
form a stable-component proxy; it does not condition on a no-reset
future. The comparison costs Qh and requires no reset-mark moment.

For the covariance tail, the minimum-direction selection is Borel.
At width sqrt(2)kappa^(1/(2d))epsilon^gamma, at least half of each
degenerate fiber lies in its selected slab. Retaining that fiber mass
gives exponent delta=zeta/(2d). Spatial convolution commutes with the
FULL stopped matrix divergence, including endpoint measures, so PWI
applies before any observation restriction. In the strong Lq calculation,
a=d(q-1), b=a/[d(1-a)] cancel determinant powers; b<delta gives exactly
q<1+delta/(1+d delta). The remaining epsilon exponent is
2d*gamma*(q-1). All displayed scale losses are real and explicit.

The separate CGB note, root_critical_grid_fails_kinetic_blur_bound.md,
c5471e77d36188e198413f4ed79123d884a034bb, shows CGS violates the exact
NGB observation scaling. Its candidate-count/posterior estimator proof
has a separate independent current audit. This prevents an inference
that a generic weaker blurred bound already defeats the new actual-law
estimate. Removing its epsilon loss remains unproved.

## GNR5. The temporally separated endpoint cascade has the claimed narrower scope

SAC activates at most one shell at each time, so its global row-square
integral is directly C epsilon^2 by change of mark scale. Its actual
recursion on every strict preterminal interval uses finitely many burst
proposal clocks. Summable shell amplitudes make the total residual jump
variation finite through the accumulation time, paying the actual cadlag
endpoint and martingale passage.

The single-burst Dynkin identity has a negative constant forcing term.
A scalar gap suppresses the incoming phase and the double-frequency
term; finite proposal coupling controls its perturbation. Later bursts
cannot amplify discrepancies against the scalar reference: every velocity
increment difference is counted explicitly and contributes at most
H_m delta_m to terminal position. The chosen frequency separation pays
the total low-frequency error. The adapted near-terminal cosine probes
then have negative conditional means and bounded martingale differences.
Their averages force one common null endpoint carrier. Integer-frequency
orthogonality and a summable dyadic L2 bound pay its Lebesgue-nullity.

The same carrier applies to each earlier deterministic start, then to
arbitrary initial laws by the measurable transition construction. On
every strict preterminal interval a finite, strictly positive likelihood
gives equivalence to scalar dynamics, hence phase occupation AC. The
single endpoint has zero occupation time. Inherited SEC/FGC/KES already
contain endpoint purity/segregation phenomena; SAC's new claim is the
one-active-shell global square-budget scope. It does not produce a
readable occupation label or a target counterexample.

## GNR6. Recursive tube estimates and the exact unresolved interface

RFT's future-block event is measurable at its block endpoint. Conditional
on that endpoint, the same terminal tube bound applies to every retained
past, with the original deterministic normal/center field unchanged.
At the block's start the preceding successful trial is already measurable,
so the conditional maximal bound supplies the extra factor K q_j theta^(1+k/2).
No independence or phase Markov property is inserted.

The finite barrier U_j=exp[-a sum_(l=j)^(N-1)q_l] has its exact next-step
ratio exp(aq_j), and every further ratio is bounded by exp[a q_0(k+2)].
The geometric future series is at most one half after a fixed structural
choice of theta. The normalized recurrence decreases in the actual success
probability, so its lower bound c q_j suffices. This closes finite backward
induction down from the trivial terminal-width scale. Averaging a fixed
logarithmic lattice offset captures J_epsilon, without monotonicity of q.
This reconstructs exp(-cJ), critical positive powers and the improved
iterated-log rates. The independent scalar audit discloses and preserves
the sharper half-fiber covariance transfer.

Verdict: NO_GAP_FOUND in the exact auxiliary scopes above. The central
remaining task is still an unsmoothed actual-law communication or source
trace theorem. CGS prevents the graph-cover premise from being supplied
by normal currents alone. NGB supplies a stronger actual-noise estimate,
but its density/covariance conclusions deteriorate as the spatial
observation scale vanishes. The exact sharp-field budgets and receiving
source must enter a further argument that removes or pays that loss.
