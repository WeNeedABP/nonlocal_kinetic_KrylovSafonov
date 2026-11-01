# Independent audit of smooth hypersurface excursion exclusion

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_smooth_hypersurface_excursions.md`.
Verdict: NO_GAP_FOUND under the exact stated actual-law and C^k
hypotheses. The borderline k sigma=1 is covered. This is a
partial-carrier result for regular transverse surfaces, not a
closure of the arbitrary Borel graph bottleneck.

## Actual increments and compact localization

The conditional maximal estimate uses the existing law's jumps after
the selected stopping time. A large/small jump split at a fixed multiple
of a r, the actual predictable upper bound, and conditional Doob
inequality give C_a delta r^(-sigma). Evenness removes the finite
annular truncation drift. No physical endpoint Gaussianity or Markov
selection is inserted.

On a compact source patch Q inside U, choose a sufficiently small
closed neighborhood contained in U and a slightly larger one to
control line segments. Source velocities are bounded, and a selected
jump plus the successful future increment bound keeps velocities
bounded. The kinetic integral then keeps positions close to the
source for the common short time. Taking r0<R_*/2 and
c r0^sigma within the fixed future margin pays all deterministic
space/time domain requirements.

The localized BV-composition assertion can, if desired, be formalized
by replacing F by a C^k cutoff extension that agrees with F on the
larger compact patch. Only these agreeing values and derivatives are
used. No global regularity of F outside U is required.

## Pure-jump BV paths and the jet induction

For sigma<1, the expected total variation of jumps of size at most
one is finite on compact time intervals. Larger jumps are finitely
many almost surely. Their individual sizes are finite; no expectation
of their sum is needed. The absolutely convergent small-jump
compensator is zero by evenness, and the assumed canonical drift is
zero. Thus V is a pure-jump BV path and V'=0 Lebesgue-almost everywhere.

For H_j=T^jF, j<=k-1, C^k regularity makes H_j C^1. Its localized
composition with the BV path (t,X,V) is BV, and ordinary differentiability
at the common almost-everywhere differentiability points gives

    (H_j(t,X_t,V_t))'=H_(j+1)(t,X_t,V_t).

The value of V may jump, but these countably many times do not enter
the derivative assertion. For a differentiable function, its derivative
is zero at almost every density point of a measurable zero set: a
sequence of zeros approaches along difference quotients, and the
derivative exists. Applied first to F and then to each H_j that has
already vanished at almost every level-zero time, this gives
H_1,...,H_(k-1)=0 at almost every actual level-zero source time.
It does not assert any jet identity off that time set.

The failed-jet set is deterministic Borel in the prestate. Its
indicator is predictable, and replacing V by V_- changes no time
integral. Annular upper bounds therefore turn the zero occupation
of that set into zero annular jump count from it. This is the correct
way to transfer the dt jet property to the selected stopping times.

## Cone Taylor estimate and critical scaling

The unit velocity normal is a predictable function of the prestate
on the source set where its norm is at least eta. Its fixed-opening
cone has a uniform positive solid angle. Uniform continuity of
grad_v F on the compact patch gives the stated positive first-order
jump displacement for all sufficiently small r. For k=1 this is
an o(r) remainder; the proof correctly does not assume a Hessian.

For sigma<1 and 1<=j<=k-1, H_j has a bounded velocity derivative,
since that derivative uses at most k derivatives of F. Hence the
good-source zero jet implies H_j(t,x,v+w)=O(r). Taylor expansion
along the constant postjump velocity path then gives exactly

    variation of F <=C(r u+u^k).

The actual successful path is within a r in velocity and a r u in
position of this frozen postjump path. Its additional F error is
C a r(1+u), paid by choosing a first. At u<=c r^sigma,

    (r u+u^k)/r <= c r^sigma+c^k r^(k sigma-1).

For k sigma=1 the second term is c^k, which can be made small.
Thus equality in the regularity threshold is valid. For sigma>=1,
k=1 and the bounded first transport derivative gives the same
conclusion by c r^sigma<=c r for r<=1.

The resulting strict lower bound for F on the entire successful
interval also holds at its interior left limits, since F is continuous
and the phase process has the stated one-sided limits.

## Packing and the resulting scope

Every later selected source must satisfy F=0 at its prestate, so it
cannot lie inside any earlier successful interval where F stays
strictly positive. This disjointness is across all scales, not only
within one annulus. The annuli are disjoint, hence one jump cannot
be counted at two scales. All intervals fit into the one fixed
future-extended time interval.

Conditioning at the selected jump time pays the success probability
before compensating the predictable source/cone count. The
future-dependent success event is never used as a predictable
integrand. The lower cone rate is c lambda r^(-sigma); multiplying
by duration c0 r^sigma gives one fixed positive occupation debit
per scale. Summing arbitrarily many scales forces the source
occupation to vanish. Compact exhaustion and normal thresholds
then give SHE1 exactly as stated.

The proof applies to every Borel subset of a regular transverse
surface because it actually excludes occupation of the entire
surface locally. Its constants and usable scales depend on the
surface derivatives and the transverse normal. Thus neither smooth
approximation of an arbitrary Borel graph nor a uniform rough-graph
estimate follows.

