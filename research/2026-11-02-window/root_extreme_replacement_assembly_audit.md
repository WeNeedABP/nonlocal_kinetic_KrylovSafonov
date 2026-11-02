# Root assembly audit: an extreme whole-graph replacement and regular clock factorization

Date: 2026-11-02. Auditor: /root.
Verdict: NO_GAP_FOUND in the explicit bounded-jump scalar auxiliary
scope. This is an unconditional REPLACEMENT-LAW result in that scope,
not a new hypothesis on the original classical problem and not yet
its complete resolution.

## EAR1. Frozen chain and exact conclusion

- ABR, rank_averaged_borel_feedback_realization.md:
  4d4f9291a57051fc464e5a233690f50d94c014b7.
- EOS, rank_extreme_occupation_sourced_uniqueness.md:
  fe96093eb5ff81840b0ddfdd509d852e04a2dad4.
- ECI, root_extremal_flow_clock_identification.md:
  bc7829c9deadb76485462f9df39aed3e180bc43a, its full proof before the
  later audit-status annotation. Independently audited by all three
  workers; their records name this frozen proof.
- MAF, current_markov_marked_anchor_factorization.md:
  b8e3385b0ca602483780fbd86bb7b566e862fe02, originally proved under
  MAC's right-process premise. Its marked-clock algebra and factors
  transfer by ECI as explained below.
- MSO, rank_markov_support_selection_obstruction.md:
  e665f42ae4fcf0f5ce1f52986c2b4900ed67d28c, retained as a check on
  what ordinary compactness alone does not prove.

If an actual whole-graph law exists in ABR's even small-floor,
bounded-jump H6 class, there exists another actual law with the SAME
Borel graph and initial phase distribution, the same averaged Borel
phase row, and all those structural bounds. On this replacement law,
any intrinsic continuous L2 clock whose expected phase measure is
absolutely continuous with respect to ordinary phase occupation has
the corresponding state-density dt representation. In particular its
regular anchored partner clock satisfies dA_*=p(t,R_t)dt, and all MAF
regular anchored-path factorization conclusions hold.

The replacement's marginal curve may differ from the original curve.
Every partner, source category, pressure and label is recomputed from
its own actual law. No generic Borel-right Markov family is asserted.
The regular factorization does not identify the other endpoint or
remove singular pressure.

## EAR2. ABR's realization theorem has the stated scope

Root read ABR completely and independently checked all five clauses
of Kurtz--Stockbridge Condition 1.2 in the primary paper, together with
Corollary 1.12 and the explicit warning in Remark 3.5:
https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/90/90-179-1-PB.pdf

The even row set is compact metrizable in the weak-star topology of
L-infinity against the finite weighted jump measure. The smooth-test
jump quotient varies continuously in L1 of that measure, so the
controlled generator is jointly continuous and bounded even though
its chosen feedback row is only Borel. Fixed actions have the actual
additive kinetic Levy realization. A countable C2 core and products
pay the remaining domain conditions.

The original expectation equation disintegrates to a Borel feedback
row. The cited corollary realizes exactly that forward curve. It
asserts a martingale solution, not a Markov selection. ABR's proper
Lyapunov cutoffs separately rule out the compactification's possible
escape and reentry at infinity. The bounded-jump characteristics then
identify the physical cadlag process, continuous kinetic position,
pure-jump martingale velocity and H6 envelope.

Independent uniform marks are revealed only at their own actual jumps.
Thinning an annulus by lambda0/k gives its deterministic finite marked
compensator. The exponential-martingale formula gives the genuine
Poisson channel relative to the enlarged past, with even marks. This
retains the actual continuation and does not declare it independent
of a residual path that can respond to the source.

## EAR3. Compactness is global; the Borel supports pass by barycenters

I reconstructed EOS1 directly. The concave proper cutoffs imply a
uniform moment envelope for EVERY positive controlled forward solution,
so no saturated artificial budget is needed. Uniform core Lipschitz
bounds in time, tightness and the compact action space give compactness
of (mu,xi). The joint generator is bounded continuous; its time
boundary has zero xi mass. Hence the forward equations pass to the
limit. The stated countable affine coordinate embedding is a valid
locally convex metrizable ambient realization.

Root opened and checked Bishop--de Leeuw Theorem 4.2, printed pages
316--317, in the primary PDF:
https://www.numdam.org/item/AIF_1959__9__305_0.pdf

Apply its extreme-point representation in the GLOBAL compact class.
Equality of the barycentric xi measures extends from continuous tests
to all Borel sets. Tonelli then preserves both nonnegative zero costs:
off the ordinary velocity graph, and off the fixed feedback-row graph.
No weak closedness of either Borel support constraint is needed.

Keeping the entire action occupation dt mu delta_k is essential. A
barycentric equality of mean rows would not preserve the feedback
support. Conversely, a likelihood tilt changing k is not a midpoint
decomposition of that Dirac action occupation. This avoids a false
inference that all interior controls are excluded by extremality.

## EAR4. Dominated sources and full future paths

For two fixed-row flows with the same initial submeasure, or the same
possibly atomic birth source, subtract their equations. The source
cancels. Domination by C mu gives weak tightness and makes the signed
homogeneous difference weakly continuous. Small positive and negative
perturbations of the extreme probability flow remain positive, solve
the same controlled equation and have the same initial probability.
Extremality therefore forces their equality.

I also checked EOS6's stronger born-path statement. Weighting by a
birth test retains the martingale problem and domination. Equality of
the weighted first observed state follows from sourced uniqueness.
Weighting by a bounded state test at that observation then permits
homogeneous uniqueness on the next segment. Splitting the random birth
among deterministic observation intervals handles cemetery coordinates.
Induction on rational cylinders, including the terminal coordinate,
identifies the entire born-path measure. Equality of one-time marginals
alone is not being substituted for this step.

For any randomized stopping rule and bounded past weight H, actual
future subpaths and future subpaths averaged at (tau,Z_tau) have the
same birth law and dominated alive marginals. The preceding result
identifies them. Mixing two stopping rules with an initial independent
coin makes their future conditional kernels agree on any overlap of
their phase birth measures. This is exactly the local comparison ECI
needs, without universal state-space kernel perfection.

## EAR5. Clock energy and marked endpoint factorization

All three independent ECI audits reconstruct the state cap a<=n,
finite uniform inverse-level sampling, mixture with uniform ordinary
time, and use of the UNTRUNCATED intrinsic future tail. The mean clock
phase measure is dominated by n dt mu, so the sampling kernels agree.
The continuous finite-variation identity for the squared clock
DIFFERENCE then has zero expectation. L2 pays the finite-level limit;
rational terminal times and continuity give indistinguishability.
Increasing the state cap recovers the full clock.

PPA's regular anchored restriction is a Borel phase-state restriction
of AES's continuous L2 intrinsic clock. Its expected phase measure
has density p with the checked factor one. ECI thus pays the anchored
history trace on the selected law. Marking the INDEPENDENT partner
path first only changes one deterministic partner measure and preserves
first-segment locality. The marked clock is dominated by a constant
times the unmarked anchored clock. Applying ECI again gives MAF's full
anchored-path bridge times off-pressure-path product disintegration.

The mixed-Monge-Ampere coefficients consequently factor as
(a_g+b_g)Pi_ac and a_g b_g Pi_ac. For a nonnegative actual source tag,
|sigma_T-a sigma|<=sigma_T and integral a dPi_ac<=2 Lambda_T. SCP pays
these regular geometry terms at its o(1/h) age scale. The signed
secant still involves (T_other-a)/(v_other-u), and its small-gap limit
and nonlinear test derivative are not supplied by this factorization.

## EAR6. Nonatomicity is reproved for the selected law, not inherited

A non-atomic barycenter can have atomic components. That inference is
explicitly avoided. The selected law has the same GLOBAL small-mark
lower floor and stable upper bound. FTC2 adds an independent finite
outer compound Poisson completion only for a domination proof, then
uses PTC5's actual-law projection concentration. The no-added-jump
event gives a multiplicative, not additive, error. Thus every positive
time spatial marginal of the selected law satisfies a uniform power
concentration estimate on buffered strips.

Root reread FTC and the full inherited PTC proof and both PTC audits:
current_small_mark_completion_concentration.md;
../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca;
audits e186a2682c2534d91c2c9efce5d7206a1a6d5408 and
42a7a25cae5f99aa48b277d21672b37f973daebf.
The independent selected-jump endpoint deficit, maximal tail and
radius-to-time band induction have their exact unrestricted-row scope.
No moment or Markov premise is added by PTC. All cumulative/quantile
uses for the new law therefore retain their needed nonatomicity.

## EAR7. What remains open

MSO's abstract nonclosure examples remain valid: neither ordinary
fixed-marginal weak compactness nor finite-grid Markovization alone
proves a Markov limit. EOS bypasses that problem for this selected-law
clock calculation. It does not furnish a universal right family.

Actual annular births have postjump PHASE source off the ordinary
graph, even though their BASE source is proportional to the old base
law. Dominated source uniqueness equates continuations only when their
full phase birth measures agree. It cannot replace that postjump
source by an old ordinary phase state. Off-anchor and singular-phase
clocks therefore remain, as do the signed base entropy current,
receiving derivative and singular-pressure obligations. The exact
classical Holder target is still UNRESOLVED.
