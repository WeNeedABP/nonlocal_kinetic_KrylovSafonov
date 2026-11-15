# Fresh whole-note audit: common reset couplings imply local classical Holder estimates

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND for MCH v2 in the exact CFE proper class.**

## Binding, convention and provenance

Reviewed the complete MCH v2:
`../notes/uniform_common_reset_couplings_imply_local_holder_estimates.md`,
blob `f0e1683c88859509978cb1d481220f7410a00d1e`.

I first reconstructed v1 `09bb49916348779c04b53a9ceda92bd6921253c6`
and identified the essential-supremum issue for exterior velocity
overshoots. The author added Section 6.1; I then read the complete v2
and checked the repair. I did not coauthor the reset or fractional-radius
construction. I previously audited COR and MTS, which are inherited
inputs; those shared inputs are disclosed rather than relabeled as a
new independent proof of the Fourier theorem.

The authoritative target was reopened in full from
`docs/research/TARGET.md`, blob
`7cec0ec9965a2ec783f4c80b2af915ee29632f24`.
Its original marked source is
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`.

The classical convention used here is the repository's EXISTING one,
not an added exterior smoothness assumption:
SCI3 in
`research/legacy-root/notes/2026-10-26/steering_classical_interface_20261026.md`,
blob `764547c3adad09528467d3acd4cd30ac93844a29`, read in full, states
local C1 regularity in t,x and C2 regularity in v, with compact-continuous
interior derivatives and bounded measurable exterior velocity values.
A broader notion with only conditionally convergent pointwise PV and
no local absolute domination would need a separate Dynkin-domain
argument; MCH does not establish that different convention.

I read complete KMC v1
`fe941fa50f3234c146d7cade261fbf9579832795`
and its fresh audit
`9d57b567dd333e07a543df51277bea75c33fc962`.
The exact CFE, AFC, COR and NCM versions were also reopened in the
preceding COR review and retained here.

## 1. Exact one-attempt input and class transformations

KMC supplies a measurable coupling of COMPLETE original path segments
with their correct individual marginal laws, common physical meeting
time, and one common continuation after a successful matched reset.
The first-reset common mass uses all-versus-first subtraction of order
delta squared; it does not use a false survival factor against the
unconditioned original occupation. MCH imports this input accurately.

The normalized pair can be centered at the first initial phase point
and boosted by its velocity. The second point lies in a fixed unit
compact after the kinetic scaling whenever the displayed separation
bounds hold. KMC's phase algebra keeps the positive mark envelopes and
small reserve unchanged under that transformation.

For backward representation, u=-v and elapsed time r=T-t give
X'=u and transformed centers xi, Txi-zeta. Original increment
evenness removes the mark sign. Thus every restarted backward segment
is in the SAME proper class, with the same structural coupling
constant. No independently selected row or hidden-color row is used.

## 2. Failed-attempt fractional moment

The original full-row maximal tail gives the conditional tail for B
under any segment coupling, because only its two individual marginals
and a union bound are used. Integrating that tail gives a finite beta
moment for every beta<sigma.

The endpoint position difference includes both the initial spatial
difference and the duration times the initial velocity difference.
Their bounds are respectively r^(1+sigma) and 2r^(1+sigma); the two
velocity increment integrals contribute at most 4B r^(1+sigma).
The velocity endpoint bound is r(1+2B). Hence MCH2 follows with no
unweighted first moment of the complete tails.

For R>=1, concavity gives
R^alpha-1<=(alpha/beta)(R^beta-1). Multiplication by the failure
indicator and removal of that indicator from the nonnegative
remainder proves MCH3. This calculation does NOT require failure
to be independent of the endpoint displacement. Choosing a small
positive structural alpha makes the conditional killed-radius
moment contract by q<1.

A coupling that succeeded globally but left the local PDE region is
correctly counted as a bad terminal event, not as a continued failure.
Therefore the next alive event is a subset of the original failure,
which is the direction needed for the contraction.

## 3. Random radii, time budget and local exits

The radii never decrease. Conditional induction therefore proves
E[1_(A_n)r_n^alpha]<=q^n r_0^alpha, including histories removed by
either precheck. For r_n<1, r_n^sigma<=r_n^alpha because alpha<sigma.
Summing these moments pays the expected total planned duration,
including the final rejected duration. On the time-precheck event
that sum exceeds H_0; Markov's inequality gives the stated bound.
The union bound at radii at least one gives MCH6.

For simulated stages the conditional alpha moment of B_n gives MCH7.
Since alpha<=1, the alpha power of the sum of the individual stage
velocity displacements is at most their alpha-power sum. The chance
that either concatenated marginal moves in velocity by 1/8 from
its original start is consequently O(r_0^alpha).

On the complementary event velocities remain in B_(3/4). The total
simulated duration is at most H_0=1/16, so position transport moves
by less than 1/8. Starts in B_(5/8) therefore remain inside the
position buffer as claimed. Complete segment displacements can be
used even when a local exit occurred earlier; this only overcounts
bad paths. Actual jump overshoots are retained.

These checks prove MCH8 without asserting a fixed success probability
after conditioning on local survival. No segment beyond the permitted
physical time strip is needed for a rejected plan.

## 4. Conditional individual Dynkin and the discrete telescope

At each stage boundary the entire next paired segment is sampled from
the coupling kernel. Conditional on that JOINT past, each INDIVIDUAL
segment law is its original Markov law from its current state.
Its own phase exit is a stopping time for that individual segment.
Thus its own stopped Dynkin identity is legitimate conditionally
at the boundary, even though the paired segment is not coadapted
at intermediate times.

Subtracting those two conditional identities leaves the two end values
on a continued stage, zero on a good matched stage, and a bounded
terminal difference on a bad stage. Iterating the conditional
expectations at the discrete boundaries is valid. It never applies
optional stopping in an enlarged anticipating physical-time filtration.

The unfinished difference is at most 2M P(A_n). Since r_n>=r_0,
the radius-moment contraction implies P(A_n)<=q^n. Alternatively,
for fixed r_0>0 each attempted duration is at least 2r_0^sigma,
so the finite time precheck ultimately stops all unresolved attempts.
The source sum is paid by the already bounded expected durations.
This proves the same-time estimate MCH9.

## 5. Essential source norm and measurable exterior velocity data

For each fixed (t,x), the local small-mark integral is continuous in
interior v by even pairing, local C2 control and the finite-library
state-Lipschitz row. For marks separated from zero, write the integral
in the receiving variable. The change of its kernel splits into a
state-Lipschitz row difference and an L1 translation of the fixed
integrable tail kernel. Bounded measurable receiving data suffices
for the latter continuity; no mark smoothness or exterior continuity
is required. The outgoing part is continuous as well.

Therefore the classical representative of h is continuous in v at
each fixed (t,x). Fubini upgrades its essential bound to every interior
v outside one null set of (t,x). CFE/AFC gives absolute continuity of
dt Law(X_t) on every positive-age strip from every deterministic start.
A countable strip exhaustion removes the age-zero point. The same
holds conditionally at any stage boundary and after the stated
reversal and scaling. Restricting to a marginal's own pre-exit
occupation only decreases that measure. Thus the source integral
uses the exact essential norm in the target, without a full phase
density assumption.

For f itself, all interior stopped values obey its essential bound
by classical continuity. A stopped velocity outside B1 can only be
an actual jump from a sender in B_(3/4), hence has size at least 1/4.
The full receiving density is bounded by
C(1+|y|)^(-d-sigma)dy there. Its Levy-system measure is dominated by
that density times the actual spatial dt occupation. It is therefore
absolutely continuous in (t,x,y). The exterior product-null set on
which a representative might exceed M is invisible to these jumps.
This validates the 2M terminal bound in v2 without assuming full phase
occupation density.

The stated own-exit Dynkin formula with merely bounded exterior data
is also justified: a localized interior classical extension agrees
before exit; its difference from f is supported at receivers separated
from those alive senders. The finite-rate receiving correction cancels
the tail-generator difference exactly. It introduces no fixed O(M)
source error. This is the same classical-domain mechanism recorded
in SCI3, now with actual CFE spatial occupation supplying the needed
null-set invisibility.

## 6. Unequal times and Euclidean exponent

For a small time difference, the preliminary backward segment exits
the B_(5/8) buffer with probability O(Delta t). On a fixed small
velocity-displacement event, the deterministic position transport
cannot reach that buffer; the maximal tail pays its complement.

The full velocity p-moment is O((Delta t)^(p/sigma)) for p<sigma.
Taking p=alpha for velocity and p=alpha/(1+sigma) for the position
noise is legal. The extra time factor in the integrated velocity
noise gives
(Delta t)^[alpha/(1+sigma)]
(Delta t)^[alpha/(sigma(1+sigma))]
=(Delta t)^(alpha/sigma).
The deterministic free-flight term has exactly the kinetic spatial
power shown in MCH10.

On the no-exit event the same-time estimate applies pointwise to
the random endpoint and the earlier deterministic point. On the
exit event the own-exit terminal and source bounds give the stated
O((M+H)Delta t) debit. Because alpha/sigma and alpha both exceed
alpha/(1+sigma), every term is bounded by the Euclidean separation
to the exponent alpha_E=alpha/(1+sigma). Large separations use
boundedness. The resulting exponent lies strictly between zero
and one, and adding the sup norm gives the target's full C^alpha_E
norm form.

## 7. Scope of the checked theorem

The local equation is used only before the own phase exit, inside
the original Q. Position exits remain inside B1, and arbitrary
velocity overshoots lie in the original all-velocity domain D.
Times stay strictly positive. No exterior equation is assumed.

The proof establishes the exact type of local classical estimate for
the stated CFE kernel representation, uniformly over finite library
size and all frequencies, time/mark oscillations and individual
coefficient derivative norms. The structural small contrast and
fixed positive Fourier envelopes are essential inherited hypotheses.
This does not solve the unrestricted measurable-kernel target and
does not assign the GSM selector to CFE.

After the explicit v2 essential-supremum repair, no further gap was
found. This audit was written through the GitHub connector after
executor access became unavailable; no local-file write is claimed.
