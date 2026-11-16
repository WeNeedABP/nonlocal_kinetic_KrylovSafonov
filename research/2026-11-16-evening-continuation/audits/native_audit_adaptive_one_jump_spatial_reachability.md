# Independent audit of adaptive one-jump spatial reachability

Date: 2026-11-16 UTC. Reviewer: /root/native_information.

CANDIDATE_VERSION: AJS v1,
../notes/challenge_adaptive_one_jump_polynomial_spatial_reachability.md,
Git blob c7761ef94efc1f0a1952a82d8d8e441931441966.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-worker written
reconstruction of the complete frozen note and its fragile conditioning
steps. I did not propose or derive this candidate. The parent supplied
the file and exact hash for this review. This is not formal verification
or an external expert certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: AJS1--5, including the full-tail maximal
bound, adaptive channel construction, first-event compensation,
postjump conditional estimate, spatial and velocity bounds, and Student
endpoint weight. The older COR/PBO/KMC literature claims are provenance
and scope comparisons; their full theorems are not independently
reaudited here. AJS's proof of its new estimate is self-contained under
the stated existence and semimartingale hypotheses.

VERDICT: **NO_GAP_FOUND in the stated existing-law reachability result.**
No density, overlap, well-posedness, fixed-velocity confinement, or target
Holder theorem is supplied or audited.

## 1. Full-tail stopping estimate

For a stopping time S and a future horizon of length at most u, split
physical jumps at L/4. Their large-mark count has conditional mean

    <= Lambda u int_(|w|>L/4)|w|^(-d-sigma)dw
    <=C Lambda u L^(-sigma).

The compensated smaller marks form a vector square-integrable
martingale with conditional terminal second moment at most

    C Lambda u L^(2-sigma).

Doob's L2 inequality and the large-mark count bound yield AJS5.
Changing between a conventional symmetric truncation and L/4 produces
no drift, since each bounded symmetric-annulus integral of
w q_t(w) is zero at every predictable time/history. In particular
sigma<=1 does not require the first moment of the full large tail.
The lack of a continuous velocity martingale and the zero symmetric
drift assumptions are explicitly used.

The same calculation applies after stopping at the deterministic
target t. Thus the postselection use does not require extending the
law beyond its given horizon even if S+h>b. The bound is conditional
on the whole receiving history and is uniform in the size of V_S.

## 2. Prefix and departure box

Taking L0 large makes the failure probability of the full prefix
velocity bound at most 1/4, uniformly on the compact initial event.
Bounded initial position and integration of that velocity bound give
a fixed compact spatial prefix.

After s0=t-h, the departure state is in that compact. If velocity
stays within 1/2 of v0 until h/2, then its displacement is bounded
by h(|v0|+1/2). Choosing h uniformly small keeps this displacement
inside the spatial margin of the enlarged departure box. Consequently
the probability of leaving that box by h/2 is at most C h, and at
most 1/4 after the stated restriction. This is an unconditional
future failure estimate given F_s0, not conditioning the future
law on survival.

## 3. The adaptive channel is an original-jump marking

For a departure state in the enlarged box and u<h/2,

    w_*=(y-x)/(h-u)-v

is bounded by a structural multiple of 1/h. The mark ball has radius
r/(16h), so every one of its points is within A/h after increasing
A once. The full original intensity density therefore dominates

    lambda (A/h)^(-d-sigma).

AJS7 is consequently a finite predictable subchannel of the ORIGINAL
jump measure. It has total rate

    qbar=c0 |B_1|16^(-d) h^sigma r^d

up to the displayed time/departure indicators. The cancellation of
h^d between its density and mark-ball volume is correct.

The center may cross zero. This creates no problem: the selected
density is finite and the original singular density dominates it;
the singleton zero has zero Lebesgue mass. A finite subchannel can
be marked by independent auxiliary uniforms without deleting,
replacing or moving any original jump. The nonsymmetric selected
ball is a label only. Its reflected complement and every other
physical mark remain present.

The enlarged filtration retaining independent marking uniforms keeps
the original predictable jump compensator unchanged. This is needed
for the subsequent conditional maximal estimate; no independent-increment
or strong Markov property of the original state process is assumed.

## 4. First-event compensation and conditional success

Let tau be the first selected mark, with tau=infinity if none occurs
before the selected window ends. The first-event indicator is
1_(N_(u-)=0). Together with 1_(u<=eta), it is predictable. The latter
indicator is left-continuous and adapted; a jump exiting the box
may therefore be selected from its legal departure state.

Stopped compensation gives

    P(tau<=h/2 | F_s0)
      =qbar E[int_0^(h/2)
          1_(tau>=u)1_(u<=eta)du | F_s0].

For each u in this interval, the probability that the first selected
event has occurred is at most qbar h/2, by its compensator bound.
The probability that departure exit has occurred is at most 1/4.
Under qbar h/2<=1/4 their union has probability at most 1/2.
Integrating the retained probability proves qbar h/4. This reasoning
does not require the exit time and selected count to be independent.

At tau, the actual receiving velocity is

    (y-X_tau)/(h-tau)+e,    |e|<r/(16h).

Therefore the endpoint of its constant-velocity continuation lies
within r/16 of y. AJS5 after this stopping time, stopped at t,
bounds failure of the increment threshold r/(4h) by

    C h [r/(4h)]^(-sigma)
      =C' h^(1+sigma)r^(-sigma).

The fixed small coefficient in
h=c_* r^(sigma/(1+sigma)) makes this at most 1/4.
The conditional bound holds after observing the selected mark and
the full receiving history. Multiplying it by the indicator of
tau<=h/2 is thus legitimate without any future independence.
Integrating gives at least 3 qbar h/16 success probability on the
good prefix event, and at least 9 qbar h/64 after its probability
3/4 is included.

## 5. Exponents, paths and the endpoint ground

The rate/time product is exactly

    qbar h =c0 |B_1|16^(-d)c_*^(1+sigma)
                                 r^(d+sigma).

The later velocity increment changes position by at most r/4.
Adding the marked-ball error gives a terminal spatial error less
than 5r/16. This proves the stated open-ball event with room to spare.

The good prefix is compact. Before selection the state is in the
enlarged departure box. The selected velocity is bounded by C/h,
and the later increments are at most r/(4h). For r<=1 this proves
the full-path velocity bound C/h after enlarging C. After selection,
the ballistic position traces a segment from a fixed compact to y;
the perturbation is at most r/4. The successful full spatial path
therefore stays in a fixed compact.

On that same event g(V_t) is at least
g_*(C r^(-sigma/(1+sigma))). Restricting a nonnegative expectation
to it gives AJS3. A lower bound c_g<v>^(-m) yields the additional
factor r^(sigma*m/(1+sigma)) and hence AJS4's exponent. No velocity
moment or negative tail contribution is used in this step.

## 6. Exact scope retained

The event uses velocities of order r^(-sigma/(1+sigma)). It cannot
be called a reachability event confined to a fixed target velocity
ball. It also concerns an existing full law with the stated
semimartingale characteristics; arbitrary-row existence is not a
consequence of the proof.

Positive mass in every spatial ball, even with this explicit power,
does not imply common-output overlap or a density. The candidate
keeps those distinctions and the target's classical/localization
interfaces explicit. Its stronger polynomial support input is
valid at that scope.

MOST_FRAGILE_STEP_RECONSTRUCTED: the original-jump subchannel was
kept intact under marking; first-event compensation was performed
with predictable departure/first-count indicators; future success
was conditioned on the full marked receiving filtration. No
survival-conditioned or frozen postjump dynamics was inserted.

SOURCE_AND_HYPOTHESIS_CHECKS: exact candidate blob verified locally.
All load-bearing new calculations use only the candidate's stated
uniform compensator bounds, increment evenness, zero symmetric
drift, no continuous martingale, conservativity, and compact initial
condition. Every added power and constant dependency is accounted
for above.
