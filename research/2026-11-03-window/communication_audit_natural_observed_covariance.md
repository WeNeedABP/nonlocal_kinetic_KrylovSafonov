# Audit: all-order averaged natural-scale observed covariance

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in the exact actual-law, averaged-output scope.

Audited in full:
pairing_natural_scale_observed_covariance_floor.md,
2f3fe17c8d1cc49384ed7af5d26b5012b341344f.

The BGS and SBG constructions were separately reconstructed in this
window, including SBG's scope companion. The posterior localization
idea was independently derived before the frozen NPF proof; this
audit checks the final directional matrix statement and all variants.

## ANP1. Posterior calculus has no density or amplitude debt

A strictly positive C1 probability kernel with |grad k|<=A k is
bounded: integrating its bounded-log-gradient comparison over a
fixed-radius ball bounds every value. Its derivative is bounded too.
For a bounded readout, the posterior numerator, denominator, first
and second moments can therefore be differentiated by domination.
The denominator is positive everywhere.

For the fixed scalar direction B=e.W, the two exact identities are

    grad g=E_y[(B-g)a_y],
    grad s^2=E_y[(B-g)^2(a_y-E_y a_y)].

The derivative of the posterior mean drops out of the second
identity because E_y(B-g)=0. These give |grad g|<=A s/ell and
|grad s^2|<=2A s^2/ell. Gronwall along segments gives the stated
variance comparability even at zero variance. One need not divide
by s^2 or assume a lower bound for the observed density.

All constants used subsequently depend on the posterior variance,
not on the amplitude of the bounded readout. Its identity on the
paid core |V_T|<=R is the only place the original physical velocity
is substituted for that readout.

## ANP2. The incoming focal center is lawfully measurable

The observation noise is independent of the ENTIRE original path.
Revealing it initially leaves every original predictable
characteristic unchanged. The scalar posterior g and variance s
are functions of the terminal JOINT LAW, already fixed before
this revelation; they are not fitted to a realized future.

At S=T-delta, C=X_S+delta V_S+N_ell is known. The noise cancels
exactly from Q-C. Thus the original maximal bound pays the focal
position error by C delta^(1+sigma)ell^(-sigma), without any
moment or tail assumption on N_ell. The original velocity
increment has the separate C M^(-sigma) failure bound.

If s(Q)<=epsilon and |Q-C|<=ell, variance comparability gives
the left-known good-center event H. On its ball the posterior
gradient is bounded by L_*=A exp(2A)epsilon/ell. Euclidean ball
projection is nonexpansive and jointly measurable, so h_C is a
legitimate globally Lipschitz graph selected by the left history.
Its value outside the ball is an explicit extension, not a
future-conditioned graph or a measurable-selection assumption.

## ANP3. Directional augmentation is essential and correctly paid

The full vector graph freezes the transverse component at the
actual V_S and uses e h_C in the selected direction.
It therefore is fixed by the left history with deterministic
Lipschitz bound L_*.

On the five good events, its terminal residual has scalar part
at most epsilon and transverse part at most M delta^(1/sigma).
It would be wrong to invoke BGS's full-vector tube bound on
epsilon alone. NPF instead uses the exact scalar projection of
the transformed process:

    |e.A_T E_T|
      <=epsilon+C delta L_*
                         [epsilon+M delta^(1/sigma)].

This follows from ||A_T-I||<=C delta L_*.
At delta=c0 ell^(sigma/(1+sigma)) and
epsilon=a delta^(1/sigma), the transverse contribution is
C M c0^(1+1/sigma)epsilon. Choosing M first, then c0,
pays it by a fixed multiple of epsilon. The conditions
delta<=1/8 and delta L_*<=1/8 together also place the construction
inside BGS's delta(1+L_*)<=1/4 interval.

The transformed scalar row is still the actual even comparable
row. Conditional PTC bounds its fixed zero-centered interval,
without conditioning on A_T, Q or a terminal velocity.
Lipschitz graph mollification preserves the uniform constants
and only adds a terminal radius tending to zero. No convergence
of the different random matrices is required for that passage.

## ANP4. Probability budget and the matrix conclusion

The paid bad probabilities are 1/8 for the original clipping
tail, 1/16 for the focal remainder and 1/16 for the velocity
increment. Each of the two posterior error events is bounded
by eta/epsilon^2, with eta=E s^2(Q). No independence among these
events is assumed.

The good intersection consequently has probability at least
3/4-2eta/epsilon^2. PTC makes it at most 1/4 after choosing the
structural a. Hence eta>=epsilon^2/4, exactly NPF21.

Every constant is uniform over deterministic unit directions e.
This proves a lower bound for each quadratic form of the integrated
covariance matrix, not merely a trace bound followed by a symmetry
claim. The original row need not be isotropic.

## ANP5. Conditional, moment and small-floor variants

For the finite-second-moment version, bounded k and its relative
gradient bound also dominate the unbounded first and second
posterior numerators. The same proof applies directly to V.
There is no unjustified matrix monotonicity under clipping.

For conditional renewal, the known Galilean subtraction changes
neither the actual row nor the posterior sigma-field, up to a
known position translation. The conditional maximal estimate
pays the clipping radius B0 h^(1/sigma). Since the lower constant
does not depend on that radius, it may shrink with h.
The internal straightening interval is c0 h and fits inside the
actual available h interval. Conditioning is on the genuine
incoming or source POSThistory, with an independent new copy.
The conditional matrix inequality holds simultaneously almost
surely by first using a countable dense set of unit directions
and then continuity of its finite quadratic form.

For a small-mark lower floor, adding an independent finite tail
to the EXACTLY TRANSFORMED semimartingale is the SBG argument.
The new scale restriction delta<=(1+q)^(-1) pays its no-jump
factor. The physical path, focal center and clipping events all
remain original. Stable upper maximal bounds continue to pay
the same error events.

Student observations satisfy the bounded-score premise directly;
the exact stable copy uses its already verified relative score.
No copy-noise moment is required in either case.

## ANP6. Limits of the conclusion

The covariance in NPF is that of the physical readout
F_R(V_T), conditioned on a spatial copied output.
It is not automatically the covariance of a complete
physical-minus-copy velocity, whose copy velocity can correlate
with the output. No such stronger identification is made.

The bound is integrated in that output. It gives no pointwise
output covariance floor, no exact-position conditional density,
and no common-component lower overlap. Its natural lower bound
tends to zero with ell, so it is compatible with an arbitrary
rough exact-position Borel decoder. A signed current or actual
source-to-horizontal trace still needs its own proof.

The conditional fresh-renewal input is genuine new actual-row
structure. The inherited NVC theorem retains its stronger
pointwise statement in its narrower stated scope; NPF does not
replace or silently enlarge that claim.
