# Conditional spatial antiatoms from retained lower activity

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: proved actual-law auxiliary lemma; not a raw-information bound.
The argument retains arbitrary predictable row response and applies
inside TGI's complete selected-clock conditional law. The stronger inherited PTC theorem was recovered after this proof;
lower_activity_clock_conditional_power_concentration.md now extends
its power bound to the same full-clock conditional law and small-mark
cutoff. The present elementary argument remains a self-contained check.
It narrows UCD's upper-only coding diagnostic, but does not exclude singular continuous
conditional spatial laws or prove the target estimate.

## CSA1. A uniform natural-scale concentration bound

Consider X'=V on an interval [s,s+h], with even predictable velocity jump
row between lambda_0 |w|^(-d-sigma) and Lambda_0 |w|^(-d-sigma) on
0<|w|<R_*, and with the inherited stable upper maximal estimate for the
remaining marks. There is no continuous velocity martingale or symmetric
truncation drift. Deterministic known finite velocity jumps are allowed;
their known spatial displacement is absorbed into the center below.
All bounds can be read conditionally on an enlarged initial sigma field,
provided these same compensator hypotheses continue to hold there.

Choose a small fixed Gaussian channel

    J_r(w)=kappa r^(-sigma) gamma_(r^2 I)(w)1_{|w|<R_*}

below half the lower row. Its fresh thinning has deterministic intensity,
and the TGI2 orthogonality proof preserves the remaining compensator
when its COMPLETE future marked clock is fixed. Fix structural a>0
sufficiently small and set h=a r^sigma. Condition on the clock event A
of exactly one selected jump in (s+h/4,s+h/2] and no others up to s+h.
For small r its conditional probability is bounded below by c a,
uniformly in the initial history. Its selected mark is rG, where G has
standard Gaussian density truncated on |G|<R_*/r.

For every target y measurable with respect to the initial history and
retained outer clock, conditional on the jump time and that history, the Gaussian spatial contribution (s+h-tau)rG has
concentration on a ball of radius 2epsilon h r at most C_d epsilon^d.
The truncation changes the density bound by a factor at most two for
small r. The remaining physical spatial displacement R satisfies, even
after this complete selected clock has been revealed,

    P(|R|>epsilon h r | initial history, selected clock)
                                      <=C a epsilon^(-sigma).

Choose epsilon>0 so C_d epsilon^d<=1/4, then choose a>0 so the second
bound is <=1/4. Their choices are fixed structural numbers. The union
bound, averaged over the actual selected mark, proves

    P(|X_(s+h)-y|<=epsilon h r | F_s, known clock)
                                               <=1-c_0,    (CSA1)

where c_0>0 is structural and independent of y,s,small h,initial state,
and the predictable coefficient response. The estimate is uniform over
all such random centers: the Gaussian density estimate is pointwise
uniform in the center before its initial history is averaged. Since
h r=a^(-1/sigma)h^(1+1/sigma), this is a natural kinetic spatial scale.
The event A itself is not silently assumed to have probability one:
the final deficit c_0 includes its probability c a.

Known finite jumps in an outer selected skeleton only change the known
center x+h v by their integrated displacement. The extra selected
channel is thinned from the remaining row and its proof is unchanged.
Thus CSA1 applies conditionally on the full outer TGI skeleton, whose
remaining row retains lambda/2 lower intensity by UCD3.

## CSA2. No conditional spatial atom at a deterministic endpoint

Fix an initial source time t0 and terminal t>t0, and retain the complete
finite outer selected skeleton on [t0,t]. Under its conditional law use
the original physical filtration enlarged at t0 by this skeleton. Fix
a deterministic target y. Let s_n in (t0,t) increase to t through
deterministic times and apply CSA1 with h_n=t-s_n. For all n
large enough,

    E[1_{X_t=y}|F_(s_n), known outer clock] <=1-c_0.

The event {X_t=y} belongs to the limiting past sigma field because X is
continuous. Upward martingale convergence therefore makes the left
side tend to 1_{X_t=y}. This forces P(X_t=y)=0 under the indicated
conditional law. The same proof works for a target measurable at the
initial conditioning time, by conditioning it first.

More precisely, apply this argument in almost every regular conditional
law after source history and the finite outer selected skeleton have
been fixed. Its initial value is then deterministic, and the conditional
compensator hypotheses hold by TGI2. Each such conditional endpoint
law has no atoms. A proof by contradiction can test a measurable atom
of a conditional probability kernel; equivalently, first disintegrate
and use the argument separately at every deterministic y in that law.
The constants are uniform, so no atom-size threshold is required.

The argument also applies to any fixed nonzero scalar projection
ell.X_t: replace the d-dimensional small-ball estimate by the bounded
one-dimensional Gaussian projection density. Thus the conditional
spatial law charges no fixed affine hyperplane. This statement is still
far weaker than absolute continuity.

This applies even with the complete two selected Gaussian marks fixed,
not merely with TGI's smaller visible label L retained. The law may
still depend on those marks through its actual feedback row.

## CSA3. What the lemma does not prove

Non-atomic conditional endpoint laws can be mutually singular. Thus
CSA2 does not bound I(Z;X_t|L), does not justify evaluating a rough
carrier decoder at a spatially smoothed endpoint, and does not yield
a transition-density or total-variation estimate. In particular the
claim that all conditional endpoint laws are non-atomic is far weaker
than the overlap needed for TGI's two reflected innovations.

The lower bound enters essentially through the additional Gaussian
clock. UCD1's lattice coding has atoms conditional on its hidden scalar
and hence cannot persist verbatim in this class. Singular continuous
coding is not excluded by this argument.

## Inspected inputs

- carrier_packing_two_gaussian_hidden_innovation.md, especially TGI1--2:
  actual finite Gaussian thinning and conditional remainder compensator.
- lower_activity_tgi_upper_only_coding_diagnostic.md, UCD3: retained
  lower floor after outer-clock conditioning.
- carrier_packing_dynamic_roughness.md: symmetric stable upper maximal
  estimate. No frozen-prior or independent additive-remainder claim is
  used.

Repository search note: a targeted search of existing research and
SUMMARY.md for non-atomic/antiatom/spatial-atom terminology found no
previous assertion of this selected-clock conditional endpoint lemma.
Older nonatomic examples and rank/CDF assumptions have different scope.
