# Independent audit of position-independent kernels

## CANDIDATE_VERSION

Complete SHF1–SHF6 in `spatially_homogeneous_fourier.md`, frozen Git blob
`e9de79a9fab9997e16dfa03e76c0e0ac93eed51e`, and complete XH1–XH5 in
`spatially_homogeneous_holder.md`, frozen Git blob
`4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec`.

Both hashes were verified from the workspace before review. No mathematical
source was edited during this audit.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not an author of either candidate. The
reviewer first reloaded SUMMARY and the exact target, then read both
complete candidates and the load-bearing dependencies identified below.
The reviewer had previously audited the scalar coupling and its
all-dimensional extension, and rechecked their construction and estimates
for the present use. The reviewer also previously audited several other
restricted results in this project. This is not a fresh-context or blinded
review; author status labels, prior verdicts, and a root self-check message
were visible, but were not used in place of reconstruction.

An additional child reviewer separately reconstructed complete SHF1–SHF6
at the same frozen hash and reported NO_GAP_FOUND. Its reconstruction
specifically checked conditional small-noise steering, equal-mass
restrictions, complex terminal cancellation, scaling, iteration and
Fourier inversion. The child inherited this review context, so a blinded
check is not claimed. This is written LLM scrutiny, not formal
verification or external expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The Fourier statement is checked for every dimension d>=1, every
0<sigma<2 and fixed 0<lambda<=Lambda, and arbitrary Borel dependence on
time, base velocity, increment radius and increment direction, subject to
increment evenness and independence of position. Its actual processes
have coefficient lambda below some delta>0 and arbitrary admissible
coefficient above delta. The constants are independent of delta, initial
time and velocity, and all coefficient oscillations. The terminal test in
the Fourier operator is any bounded Borel complex-valued function with
its pointwise supremum norm.

The consequence is the target interior Euclidean Holder estimate for the
proper subclass whose original kernel is independent of position. The
solution and source may depend on all variables. As explicitly stated in
XH1, the classical domain has local C1 regularity in time and position and
C2 regularity in velocity, with the corresponding derivatives continuous
on compact interior sets. The two data norms are essential norms.

This audit does not certify the unrestricted position-dependent target,
uniform joint phase-space density bounds, existence of a limiting rough
process, or a broader interpretation of classical solutions permitting
only conditionally convergent principal values. No such conclusions are
needed or asserted by the candidates.

## VERDICT

**NO_GAP_FOUND** in the complete frozen SHF1–SHF6 and XH1–XH5, with the
proper-subclass scope above.

## ISSUES

No material gap located. In particular, the equal-mass branch restriction
and cancellation for arbitrary complex terminal functions are present;
a bound for the characteristic function with terminal function one alone
would not have justified the operator iteration. The actual-kernel
absolute-continuity argument in XH2 replaces, rather than invokes, the
extremal selector of CB7b, which need not preserve position independence.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Velocity coupling is available in exactly the required class

For the two velocity starts, write their difference as a. The two baseline
channels have densities

    q_a(w) = (lambda/2) min(nu(w),nu(w+a)),
    q_{-a}(w) = (lambda/2) min(nu(w),nu(w-a)).

Their paired increments are respectively (w,w+a) and (w,w-a), sending a
to zero and 2a. Their common rate is
`c_(d,sigma) lambda |a|^(-sigma)`, with a finite positive structural
constant. The remaining baseline is synchronous. The identity
`q_a(u-a)=q_{-a}(u)` checks the second marginal; the total removed marginal
`q_a+q_{-a}` is even in each coordinate. Consequently using these finite
channels without compensation adds no hidden marginal drift.

The two residual kernels are even, nonnegative and supported above delta.
Synchronizing their minimum leaves difference intensity
`|r_1-r_2| <= (Lambda-lambda)nu`, with no spurious factor two. In all
dimensions FC5 directly bounds the positive part of the second difference
of `|a|^gamma` by `C gamma |a|^(gamma-sigma)`: use the Hessian on
`|w|<=|a|/2`, and
`2 gamma |a|^gamma (1+|w|/|a|)^gamma0 log(1+|w|/|a|)` outside.
Choosing gamma small makes the negative reset/doubling contribution
dominate for every fixed contrast.

The finite residual cutoff is essential to the construction and is
satisfied here. On compact time intervals residual proposals are finite;
between them the difference only resets or doubles. The unsuccessful
off-diagonal rate decreases by `2^(-sigma)` after each doubling, so there
is no accumulation at the diagonal. Common infinite-activity stable
jumps leave the difference unchanged. Acceptance uses current states and
time, not future noise. This supplies Borel coupled path kernels and the
actual marginal laws even for merely Borel coefficients.

Annular localization, nonnegative overshoot cost, Fatou, and the absence
of finite off-diagonal accumulation give the nonnegative supermartingale
`|A_t|^gamma`. Its maximum tail is bounded by
`min(1,|a_0|^gamma R^(-gamma))`; integration gives the maximum beta-moment
for every beta<gamma. Combining the occupation of `|A|<R` with that
maximum estimate gives the meeting tail `C|a_0|^gamma H^(-gamma/sigma)`.
These are precisely SHF2.1–SHF2.2 with beta=gamma/2. No kinetic
coalescence, terminal-focus assertion, or all-horizon extension of the
separate focusing theorem is being used.

### 2. Rare steering events do not invalidate the small-noise estimate

The two jumps at times 1/4 and 3/4, with increments plus/minus pi e,
return the velocity to its initial value and give integrated displacement
plus/minus pi e/2. The displayed linear endpoint map in SHF3 shows that
fixed small time and mark neighborhoods give the claimed errors,
uniformly in e and the starting velocity after translation.

At a radius r_0<1, the full large driver can be realized by the independent
proposal measure with u in (0,Lambda). Both chosen proposals have
u<lambda/2 and hence are accepted at every state. Require no other large
proposal. This event has a positive probability depending on r_0 and the
fixed neighborhoods; no uniform lower bound as r_0 tends to zero is used.
The splitting is valid whether delta lies above or below r_0.

Condition on all large proposal times, increments and uniform marks, not
on their state-dependent acceptance decisions. The small driver remains
independent noise. Its acceptance, although state dependent, is still
predictable in the conditional filtration; all imposed large data are
now fixed. Increment evenness removes each finite-annulus drift. Thus
the accepted small sum is a conditional square-integrable martingale and
Doob gives `E(sup|M|^2 | large data) <= C Lambda r_0^(2-sigma)`.

On the selected large configuration the actual path is that two-jump
skeleton plus M. Its integrated error is at most sup|M|. Choose r_0 so
the conditional failure probability is at most 1/2, then multiply by the
large-configuration probability. No subtraction from a vanishing rare
event probability occurs. This gives both disjoint Borel path events
with a common positive lower probability p_eta, uniformly in delta and
the coefficient.

### 3. Equal masses yield cancellation for an arbitrary complex test

Let the probabilities of the two steering events be m_+ and m_-, both at
least p_eta. Restrict and multiply each by p/m_+, respectively p/m_-.
Because p<=p_eta/2 and the events are disjoint, these are nonnegative
submeasures of the original past law, each of mass p, and their remainder
has mass 1-2p. Continuing all three with the original velocity transition
law is an exact decomposition of the full path law.

Couple the normalized pasts, then condition on both. Their velocity
endpoints are at distance at most 2eta. Run the same-kernel velocity
coupling for H=A eta^sigma. First choose A so the meeting failure is at
most 1/16. The maximum beta-moment gives

    P(|integral_1^(1+H) (V^+-V^-) dr| > 1/8)
        <= 8^beta H^beta C_0 (2eta)^beta.

After A is fixed, choose eta so this is at most 1/16 and H<=1. All these
choices are structural. With probability at least 7/8 the terminal
velocities coincide and the scalar phase difference is within
`2eta+1/8 <= 1/4` of pi. The common initial velocity phase cancels.

If the common terminal value of a complex test is f(V), its modulus is
at most one and
`|exp(i theta_+)f(V)+exp(i theta_-)f(V)| <= 1/4` on this event.
The bound on its complement is two. The expectation of the paired sum
is therefore bounded by 1/2. Restoring the common mass p and the
remaining mass gives `1-2p+p/2 <= 1-p`, uniformly for every bounded
complex terminal function. There is no assumption that the endpoint
velocities have a density, and no independence between the good event
and the terminal test is required.

After velocities meet, the future kernels coincide because they depend
only on time and velocity. The two accumulated positions differ, so
this implication is unavailable for the unrestricted target class.

### 4. The uniform block estimate has the right semigroup interface

For nonzero xi set `r=|xi|^(-1/(1+sigma))`. The centered rescaled velocity
has coefficient `k(s+r^sigma u,v_0+r z,r w)` and cutoff delta/r; its
ellipticity interval is unchanged. The original phase becomes a
deterministic unit factor times the unit-frequency phase in direction
xi/|xi|. The terminal test's pointwise norm is unchanged.

The block length is consequently `L_0 |xi|^(-sigma/(1+sigma))`.
The Markov property of V and additivity of the integral give the exact
composition rule on bounded Borel velocity functions. Each remaining
partial block has norm at most one. The integer full-block estimate
then yields SHF1.3 with
`C=(1-p)^(-1)` and `c=-log(1-p)/L_0`. The zero-frequency bound is one.
The same constants apply at all starting times and velocities, including
arbitrary measurable time variation. Time reversal and transport sign
changes only replace the coefficient by another admissible time field
and/or change the Fourier sign.

Fourier integrability gives the spatial density bound with exponent
`nu=d(1+sigma)/sigma`. Convolving first with a Gaussian and passing by
dominated convergence verifies inversion without presupposing spatial
absolute continuity. Killing is used only as domination of occupation,
not as a claimed Fourier semigroup for the killed law.

### 5. The Holder consequence preserves the proper subclass

The coefficient can be extended by lambda outside the equation velocity
and time ranges while remaining position independent. A Borel
representative in (t,v,w), followed by symmetrization and clipping,
preserves the equation almost everywhere by Fubini and absolute
second-difference integrability. Replacing only |w|<delta by lambda
preserves this subclass and gives the explicit additive baseline plus
finite residual law required by SHF and the comparison argument.

For qualitative joint endpoint absolute continuity at fixed delta,
condition on the entire finite residual proposal configuration. Its last
proposed time q precedes the endpoint almost surely. The post-q state
depends on baseline noise only up to q, and there are no further
proposals. The remaining independent kinetic lambda-stable endpoint
noise has an integrable characteristic function: the positive-interval
integral of `|eta+u xi|^sigma` has a positive lower bound on the unit
sphere in (xi,eta). Its convolution with any post-q law is absolutely
continuous. Using the last accepted jump instead would not give the
needed independence; the proof correctly uses the last proposed jump.

Tonelli now gives avoidance of every spacetime null set by full and
stopped occupation from every deterministic start. This is qualitative
for each delta; it supplies exactly the essential-source interface,
without a density constant uniform in delta or a limiting process.

The spatial density bound alone gives, for a time-position set B,
`E integral_0^(T wedge tau) 1_B <= a+C a^(-nu)|B|` when T<=1.
The interval below a costs at most a. Setting
`a=|B|^(1/(1+nu))` for |B|<=1 and using the total-time bound otherwise
gives the stated PO modulus. Zero-measure sets follow by taking a to
zero. The assertion is uniform from all deterministic starts and hence
available conditionally at the Markov restarts in CB2–CB5. Scaling,
Galilean translation and time reversal preserve position independence.

For the normalized solution, exterior clipping changes only a joint
null set and preserves the equation almost everywhere. For either sign,
`g=1 +/- u+H(t+1)` is nonnegative at every receiving velocity and is a
supersolution almost everywhere. With a velocity cutoff chi equal to
one on all comparison velocities, `G=chi g` has `L_k G<=L_k g` there.
Thus localization has the favorable sign and does not create an
uncontrolled source. The actual small-jump replacement costs at most
`C(Lambda-lambda)||D_v^2G|| delta^(2-sigma)`, which tends to zero for
this fixed classical solution. Adding `e_delta(t+1)` makes G_delta an
almost-everywhere supersolution for the actual cutoff kernel.

The operator expression is bounded Borel on each compact comparison
region. Null-set avoidance therefore justifies stopped classical
comparison from every start. Smooth spatial and time extensions can be
chosen outside the comparison geometry; the jump operator only changes
velocity and is unchanged there. Velocity overshoots retain nonnegative
values. No source representative is evaluated on an exceptional null
set with positive occupation, and no extremal coefficient is selected.

CB2–CB5 then supply the half-measure-to-point estimate with constants
independent of delta. Their open-box steering, short-time confinement,
projected large-set hitting and geometric level-set recurrence use only
the uniform ellipticity, actual Markov restarts, PO and this stopped
comparison. Letting delta tend to zero and choosing H small gives OS.
The NB2 tail clipping changes only the source; rescaling preserves the
position-independent coefficient. Its tail exponent below sigma,
source normalization and interior cylinder geometry give the stated
Euclidean exponent beta_0/(1+sigma) and essential-norm estimate.

## SOURCE_AND_HYPOTHESIS_CHECKS

The following workspace blob identities were checked. The listed scope
specifies what was used, rather than endorsing unrelated claims in each
file.

| Source | Frozen/current blob | Load-bearing scope |
| --- | --- | --- |
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` | Exact target, procedure and Section 9 audit fields |
| `scalar_coupling_probe.md` | `45292c4a2feb92d0188446803beb88193493c48b` | SCP1–SCP6 finite-remainder construction, localization, maximum and meeting estimates |
| `focusing_coupling_probe.md` | `d23a8fa861a6001693c303b3f300c2a46d23c454` | FC5 all-dimensional velocity-coupling extension; no kinetic focus iteration used |
| `conditional_holder_bridge.md` | `2cd23572809bca17986841017590f6810fba2d10` | CB1 PO interface and complete CB2–CB6 comparison-to-oscillation route; CB7b selector excluded |
| `projected_hitting.md` | `74d190becf40462d9a469b9a74a21972569cb871` | PH1–PH2 projected large-set hitting and confinement |
| `nonlocal_bridge.md` | `98b0ccf67dd52113fa215e4a5e93707b4d44edf3` | Complete NB2 clipping, iteration and Euclidean conversion |
| `time_dependent_reference_holder.md` | `637abb483ddb16c1a524b6b7055de737e41ed35e` | TR3–TR4 last-proposed-jump AC and actual-kernel essential-source interface, rederived in XH2–XH4 |

The previously audited purely geometric Corollary 10.2 of
Imbert–Silvestre is used in exactly the form stated in CB5. No regularity
or Harnack theorem for a different kernel class is imported. This review
checked that its stated hypotheses and recurrence apply here; it does not
claim a new independent proof of the external geometric covering theorem.

The dependency chain is acyclic: scalar velocity coupling gives Fourier
operator cancellation; Fourier inversion gives projected occupation;
actual-cutoff AC separately gives the essential-norm comparison; the
existing geometric bridge and tail iteration then give the proper-
subclass estimate. Full-joint forward concentration examples and the
unresolved position-dependent problem do not enter as premises.
