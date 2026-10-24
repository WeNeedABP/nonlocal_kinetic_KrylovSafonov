# Whole-candidate audit of the switched-focus Hölder theorem

**CANDIDATE_VERSION:** `switched_focus_holder.md`, frozen Git blob
`3b3e4a89c6bf20629fbc7372635d87eab5b8335c`, SFH1–SFH6.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Written reconstruction by the
`proof_route` worker on 2026-10-24. The candidate was authored by `root`,
with a common-layer improvement suggested by `theorem_interface`. The
reviewer did not author or edit this candidate, but worked in the shared
research context and authored the earlier CFO and SHF dependencies. Thus
this is an independent review of the new whole candidate, not a blind or
fresh-context review of every previously established lemma. A separately
delegated worker, `proof_route/switched_packing_check`, independently
reconstructed SFH1–SFH3, the reversal/scaling in SFH4, and SFH6 from the
same frozen file and reported NO_GAP_FOUND. That subcheck excluded the
source comparison and Hölder iteration. No formal verification is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The complete stated proper-subclass
theorem, for every dimension and every fractional order, including
countably many intervals, accumulation points, arbitrary real focus
parameters, the quantitative packing hypothesis, the one-process cutoff
construction, projected occupation, actual-kernel comparison with essential
norms, scaling, and the local Hölder consequence. The classical domain is
the explicitly stated local C1(t,x)/C2(v) domain with derivatives continuous
on compact interior sets. This review does not endorse an extension to a
conditionally convergent principal-value notion without that control. It
does not prove the unrestricted target, remove the closed-phase or packing
assumptions, or establish uniform integrability of joint phase-space laws.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material mathematical correction is required in the frozen
candidate. The qualifications just stated are part of the theorem, not
missing hypotheses supplied by this review.

## Frozen dependencies and exact interfaces

The following files and versions were checked against the candidate's
interfaces:

- `closed_focus_occupation.md`,
  `89101a60b6afba1373f5c74e6b8c69d73a740373`, CFO1–CFO6; its existing
  complete separate review is `closed_focus_audit.md`,
  `e1f3881c125b49de9600f0c2d4c68ed6b2ffe37e`.
- `closed_focus_holder.md`,
  `9469e7ea3ff07af47f8aba7eb3bd102eaa547081`, CFH2–CFH4.
- `spatially_homogeneous_holder.md`,
  `4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec`, particularly the
  essential-source and actual-cutoff comparison in XH4.
- `projected_hitting.md`,
  `74d190becf40462d9a469b9a74a21972569cb871`, PH1–PH2.
- `conditional_holder_bridge.md`,
  `2cd23572809bca17986841017590f6810fba2d10`, CB2–CB6 and the
  classical-domain/cutoff qualifications in CB7.
- `nonlocal_bridge.md`,
  `98b0ccf67dd52113fa215e4a5e93707b4d44edf3`, NB2.

The CFO weighted Fourier theorem invokes the already frozen scalar
velocity coupling and its all-dimensional extension. Those earlier
complete scoped audits are retained as dependencies; this report does not
represent a new blind proof audit of their entire construction. The new
candidate does not invoke any unproved full-class PO, rough limiting
process, entropy bound, or kernel-selection closure.

## Reconstruction of the new occupation step

Fix one physical cutoff delta. The globally defined piecewise coefficient
is Borel because there are only countably many Borel pieces. A full
lambda-stable driver plus a finite-rate residual proposal process defines
one actual kinetic process. In particular no infinite concatenation of
Markov laws is needed when interval endpoints accumulate. The residual
rate is bounded by a structural multiple of delta to the power minus
sigma, independently of the piece index. The case lambda=Lambda uses
only the additive driver.

For a deterministic observation interval J, its nonempty intersections
with the partition are intervals. Conditional on the complete state at
the left endpoint of any such interval, future independent drivers give
the same closed-focus cutoff process on that interval. A partition
boundary need not carry a specified value of the coefficient: one time
has zero compensator and zero occupation measure. All incoming states
are allowed by CFO4.4, so the conditional estimate can be averaged over
an arbitrary incoming law, including a singular one.

For clarity, CFO's density estimate uses only the last subinterval of
length

\[
 h=\tfrac12\min\{t-s_j,|T_j-t|\}.
\]

On that subinterval the normalized closed phase
`U=(X+(T_j-r)V)/(T_j-t)` has a deterministic positive stable baseline
bounded above and below structurally and a residual vanishing below a
fixed positive fraction of delta. The ratio
`(T_j-r)/(T_j-t)` lies in `[1/2,3/2]`. The exact identity expressing
`X_t` as a fixed conditional shift plus the weighted integral of U has
weight in `[4/9,4]`. Thus CFO1 supplies a conditional density bounded by
`C min(t-s_j,|T_j-t|)^(-D)`, with
`D=d(1+sigma)/sigma`. The bound is uniform in the full incoming state,
the focus parameter, and the particular coefficient. Earlier pieces or
an earlier crossing of the focus do not affect it.

This proves SFH2.1 without any independence assertion concerning the
incoming position and closed phase. Optimization together with the
trivial time bound gives `M_j<=C min(L_j,e_j^(1/(D+1)))`. Tonelli applies
to the nonnegative occupation integrands. The null complement of the
time partition contributes zero for every path, regardless of the values
assigned to the kernel there.

The stronger common-layer estimate was checked separately. In each
piece, remove the first epsilon units of its intersection with J and the
epsilon-neighborhood of its focus. The removed length is at most
`min(L_j,3 epsilon)`. Therefore

\[
 \sum_j\min(L_j,3\varepsilon)
 \le 3\varepsilon^{1-\theta}\sum_jL_j^\theta
 \le 3A|J|^\theta\varepsilon^{1-\theta}
 \le 3A\varepsilon^{1-\theta}.
\]

At every other time, the conditional spatial density is bounded by the
same `C epsilon^(-D)`; summing its contribution gives precisely
`C epsilon^(-D)|E|`, without a factor counting pieces. For
`0<|E|<=A`, choosing
`epsilon=(|E|/A)^(1/(D+1-theta))` proves

\[
 \mathbb E\int_J1_E(t,X_t)\,dt
 \le C A^{D/(D+1-\theta)}
       |E|^{(1-\theta)/(D+1-\theta)}.
\]

The choice is admissible because epsilon is at most one. The hypothesis
implies A>=1 by choosing an interval inside one nonempty piece. Large
sets are handled by the bound one, and null sets by sending epsilon to
zero. Consequently the displayed modulus in SFH3 is valid also for
completed Lebesgue representatives. Stopping or killing only decreases
the occupation integrand.

## Scaling, exceptional sets, and actual comparison

Time reflection changes the focus to `t0-T_j` after reflecting velocity.
The absolute-value time lengths in the packing condition are unchanged.
Under a Galilean kinetic scaling of radius rho, both sides of the
packing inequality gain the common factor `rho^(-sigma theta)`, and
the new focus is `(T_j-t0)/rho^sigma`. The transformed representation
in SFH4 follows by direct expansion of `x+(T_j-t)v`; the phase and its
increment have the same factor `rho^(1+sigma)`. The physical cutoff
becomes delta/rho. Uniformity in arbitrary real focuses, already present
in CFO, is exactly what is required here. The relevant comparison
intervals are contained in the original time interval, so no packing
condition on a fictitious exterior-time extension is required.

The phase coefficients are extended globally in their phase argument.
Extending by lambda outside a base-velocity ball would generally destroy
closure and is correctly not used. Null-set Borel repairs and pointwise
symmetrization/clipping preserve the equation almost everywhere on the
classical interior. For almost every fixed time away from its focus,
the coordinate changes involved are nonsingular; Fubini gives the needed
joint almost-everywhere statements.

For each fixed delta, the full phase-space law at every positive elapsed
time is absolutely continuous. One can condition on the entire finite
proposal configuration, including proposed marks. The state just after
the last proposed jump uses only the additive stable noise up to that
time. The remaining stable noise is independent and its integrated
kinetic endpoint has a density over the positive final interval. The
last proposed time is strictly before a deterministic endpoint almost
surely; the no-proposal case uses the entire interval. State-dependent
acceptance does not invalidate this conditional independence. Hence the
unstopped, and therefore stopped, occupation avoids joint Lebesgue-null
sets. No uniform bound for these full densities is needed or claimed.

With a sign chosen as in CB6, the normalized function
`g=1±u+H(t+1)` is nonnegative and is an actual-kernel supersolution
almost everywhere. If a nonnegative velocity cutoff chi is one near the
comparison velocities, then `G=chi g` satisfies `TG=Tg` there and
`L_k G<=L_k g`. Replacing k by lambda on small increments produces an
absolute error at most

\[
 C(\Lambda-\lambda)
 \|D_v^2G\|_{L^\infty(K')}\delta^{2-\sigma},
\]

because the symmetric second difference is quadratic locally. Adding
that error times `t+1` yields a nonnegative supersolution for the actual
cutoff kernel. Its derivative constant may depend on the individual
test function; delta is sent to zero for that fixed function before the
uniform estimate is asserted. The qualitative occupation absolute
continuity just proved allows the almost-everywhere differential
inequality to be integrated in stopped Dynkin comparison from every
deterministic interior start. Compact nonnegative spatial extensions and
velocity overshoots have the required signs. This argument uses the
represented actual kernel, not CB7's extremal selector, which need not
preserve the subclass.

## Reconstruction of the Hölder interface

PH1 converts the projected occupation modulus into a positive hitting
probability for a nearly full phase-space cylinder. The receiving
velocity fibers have a fixed positive Lebesgue volume outside a small
projected exceptional set; stable lower ellipticity bounds their landing
intensity from below. The finite-cutoff process has all the stated pure
jump, compensation, strong Markov, and confinement properties. PH2 and
CB2 use only those characteristics and the common ellipticity bounds.
Their open-box accessibility does not require a density lower bound on
arbitrary receiving sets.

CB3 then propagates a nearly full cylinder to its whole forward stack.
Its density threshold can be fixed before the stack length. CB4 gives
the radius restriction for high cylinders, and CB5 applies the geometric
covering statement to obtain
`e_(k+1)<=a_m e_k+C b^k`, with `a_m<1` after choosing the stack length.
The resulting half-measure-to-point implication uses only the verified
occupation modulus and actual supersolution comparison. Its constants
may depend on theta and A through that modulus. CB6 gives one-scale
oscillation reduction after sending the individual cutoff error to zero.

I checked the primary geometric source directly in the PDF of
Imbert–Silvestre, arXiv:1608.07571v3, Section 10, Corollary 10.2 and
Lemma 10.9: <https://arxiv.org/pdf/1608.07571>. The stack shape and factor
`(m+1)/m` agree with CB5. Its hypothesis concerns bounded measurable
sets and every high-density cylinder, which CB3–CB4 supply. No analytic
regularity theorem from that paper is applied to these kernels. The
oppositely written factor in one line of the corollary's proof is not
needed; the displayed statement and union-of-stacks bound give the
factor used here.

Finally, NB2 clips rescaled solutions only outside the current velocity
ball. On the half-ball, the stable upper bound controls the clipping
error using the nested-interval envelope and an exponent strictly below
sigma. This changes the source but leaves the kernel and its packing
constant unchanged. The geometric scale loss from clipping is included
in NB2's choice of rho/2. The intrinsic exponent beta can be chosen
below `min(1,sigma)`, and the Euclidean exponent is
`alpha=beta/(1+sigma)`. The fixed target interior has a uniform positive
margin, so the indicated cylinder cover and the bounded-supremum term
give the target-shaped norm estimate with exactly the additional
dependencies stated in SFH1.

## Examples and precise limitation

For a consecutive geometric partition, any testing interval meets at
most two partial pieces. Complete intervening pieces have a geometric
theta-power sum bounded by the largest one's theta-power divided by
`1-r^theta`; that largest piece is no longer than the testing interval.
This verifies the advertised constant `2+(1-r^theta)^(-1)`, including an
accumulation endpoint. Conversely, N equal pieces have quotient
`N^(1-theta)`, so SFH6 correctly does not assert uniformity over an
arbitrarily rapid equal-length switching sequence.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The common removed-layer sum and
the restart-free conditional density argument, followed by the
actual-kernel almost-everywhere comparison. Each is valid with the
stated quantifiers. Countable switching is handled without an assumed
limiting rough evolution and without a uniform joint-density estimate.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The allowed constants, classical
domain, global phase extension, uniformity over arbitrary real focuses,
and packing at every subinterval are all used explicitly. No conclusion
is drawn for arbitrary independently x- and v-dependent kernels or for
partitions without the displayed uniform packing. The exact unrestricted
problem in `checkpoint.md` remains unresolved by this result.
