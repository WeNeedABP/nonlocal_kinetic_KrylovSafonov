# Fresh audit of the boundary-injected receiver comparison

Date: 2026-10-26.

## Required audit record

**CANDIDATE_VERSION:** `boundary_injected_receiver_comparison_20261026b.md`,
Git blob hash `c85df0642ed058a45906b2a71765e3a69a15123d`. This hash was checked
against the supplied local bytes before reviewing and again before writing
this report.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate LLM reviewer
`/root/entropy_flux/boundary_injection_audit`, delegated by `/root/entropy_flux`.
The reviewer read the complete exact target and research procedure, the
complete frozen candidate, LCO, TSU, CRB, and SCI. No previous audit or review
file was read. Source-author status labels and confidence were not used as
evidence. The mathematical checks below were reconstructed directly. This
is an ordinary written-proof review, not formal verification or a claim of
independent human expertise. No additional worker was available: all seven
worker slots were occupied. Observed review timestamps included
2026-10-26T19:07:35Z and 2026-10-26T19:11:41Z.

**SCOPE_CHECKED_AND_NOT_CHECKED:** BIR1--BIR6, as a scalar auxiliary comparison
under a common bounded receiving detailed-balance weight, using LCO's stated
actual-source-law interface. The enlargement of LCO's receiving mark and the
new boundary-injection argument were checked. The older reset likelihood
and crossing construction underlying LCO were not independently re-audited
from their historical source files. The full target's unrestricted kernels,
higher dimensions, and any oscillation-decay/scaling argument are outside
this candidate and are not certified here.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material gap found in the stated conditional scope. Three
interpretations used below are worth keeping explicit: boundary injections
occur only on open components where the tube exists; every density statement
means an almost-everywhere bound for a density version; the receiver Hessian
bound is taken on a compact neighborhood of the alive receiving velocities,
so it also contains the omitted small-jump destinations. These are compatible
with the candidate and require no extra uniform regularity hypothesis.

## Exact conclusion and its extra premises

The target asks for a uniform interior Holder estimate for every dimension
and every measurable increment-even elliptic kernel, with constants depending
only on d, s, lambda, Lambda. BIR does not resolve that target.

The reviewed comparison is in d=1, with sigma=2s. It assumes the initial
low/high configuration and actual source-pair construction of LCO, including
its stopped gap estimates, structural crossing event, admitted compact region,
and individual microscopic consistency allowance. It additionally assumes a
single Borel m on J=(-11/16,11/16), independent of elapsed time and position,
with positive finite bounds and

    m(u) K_r(x,u,u') = m(u') K_r(x,u',u),  u,u' in J.

For one sufficiently small structural width l0, it proves

    delta >= c_* l0 / (17/16 + 23 m_+/m_-).

Here delta is the initial near-extremal gap plus the source-law drift allowance
over T. The constants h, T, l0, c_* are structural; the displayed denominator
retains the additional reference-ratio dependence. The receiver cutoff can
be removed first in this inequality, then the source approximation's own
consistency error. No limiting rough receiving process is needed. Increment
evenness alone does not supply the common m premise.

## Most fragile step reconstructed: BIR1 inflow and exit measure

Fix an entire admissible boundary record. The receiver is driven by independent
fresh randomness, so this produces a deterministic moving tube and a finite-rate
receiving process. Write

    ell_r(x,u) = integral_all K^epsilon_r(x,u,u') du',
    G_r q(x,u) = integral_J K^epsilon_r(x,u,u') q(x,u') du'.

Both rates are bounded for each fixed epsilon, uniformly over admitted states.
Only detailed balance with both arguments in J is needed: if p=m q, the
interior forward velocity gain divided by m(u) is G_r q. The full loss is
ell q, including jumps out of J. In particular G_r 1 <= ell; no detailed
balance assumption involving an exterior destination is used.

The no-jump density created by boundary injection at s is obtained from

    x = b(s) - u(r-s),   dx/ds = u-V_b(s).

On the injection support this derivative is at least kappa, so the incoming
density divided by m is beta/((u-V_b)m) <= M. The area formula is applicable
to the absolutely continuous injection-time map. Its possible global
nonmonotonicity does not create an extra multiplicity: if two injection times
s1<s2 produced the same final point on surviving uninterrupted flights, the
first flight would be exactly at b(s2) at time s2. It would have been killed
there, contradicting survival. This also identifies the appropriate initial
term in the flight/jump expansion.

For clarity, along one backward transport characteristic let zeta be its first
backward boundary contact or its initial time. The corresponding positive mild
map has the form

    F(q) = c_in exp(-integral_zeta^r ell)
           + integral_zeta^r exp(-integral_t^r ell) G_t q dt,

with 0<=c_in<=M; c_in is zero at initial time or an uninjected inflow. Thus

    F(M) <= M exp(-integral_zeta^r ell)
             + M integral_zeta^r exp(-integral_t^r ell) ell_t dt
           = M.

The formula remains an inequality if its initial term is absent. Positive
iteration from zero and the bounded finite-rate expansion give q<=M. A
grazing boundary contact simply ends a surviving characteristic; it does not
create a boundary source. Nondifferentiable boundary times have zero injection
measure. At almost every time with the strict inward speed, differentiability
of b gives immediate entrance, while the positive tube width keeps the other
boundary away. The entrance convention is therefore well defined for the
injected measure. Separate open components handle collapse and reopening
without resurrecting mass.

The high, left-hand exit estimate follows from a pathwise first-hit argument,
not a boundary trace assumption. Put d=X_receiver-a. Before its first zero,
d>0 and -d'=U-V_a. For a continuous nonnegative test Phi, the chain rule for
min(d,z) between a sufficiently late pre-hit time and the first hit gives

    Phi(hit) <= liminf_(z down to 0) z^(-1)
       integral_alive 1_(0<d<z) (U-V_a)_+ Phi(r,U) dr.

This argument allows tangential hits. A finite-rate receiver almost surely
has no velocity jump at the predictable first contact of its continuous
spatial distance. It is therefore legitimate to take Phi continuous along
the path at that hit. Integrating the inequality, using p<=M m, and then
using Fatou gives

    nu_a(dr,du) <= M m(u) (u-V_a(r))_+ 1_J(u) dr du.

The strip may be thinner than z because of the other boundary; its spatial
length is still at most z. Continuous-test domination extends to Borel tests.
The estimate includes grazing exits and implies their zero mass directly.

The preceding argument can start at any positive receiver age: although the
injection is on the right boundary, its distance from the left boundary is
strictly positive. The right contact at age zero is excluded by the specified
entrance convention. Integrating over injection times then gives exactly the
finite total-mass estimate used in BIR4.

There is also no hidden spatial exit atom at a record-determined terminal
time. Before that time, any path destined to hit a boundary exactly at the
terminal time lies in a strip whose thickness tends to zero, by bounded
receiver and boundary speeds. The uniform phase-density bound makes its mass
tend to zero. This covers a collapse endpoint as well. The independent
source-triggered terminal record is nevertheless retained for classical testing.

## BIR2--BIR4: source record and filtration checks

The enlarged interval has length 11/8. For |V_i|<3/4 and u in B*,

    |u-V_i| < 23/16 < D*=3/2,
    q*/|B*| <= lambda (D*)^(-1-sigma)/8 <= K_i/8.

Thus each residual source channel remains at least 7K_i/8. The additive
baseline described by LCO also survives the change: with
p(w)=(q*/|B*|)1_(|w|<=D*), one has

    lambda |w|^(-1-sigma) - p(w)
       >= (7/8) lambda |w|^(-1-sigma).

The finite residual is nonnegative because p dominates the common receiving
channel on all admitted source states. It is still a symmetric, fixed,
positive stable-comparable additive baseline plus finite perturbations. Hence
the described actual-source construction and its qualitative occupation
absolute continuity retain the same mechanism. The three reset stages are
before g; their ratio bound does not worsen beyond the already allowed
7/8 factor. Total original marginal noise retains increment symmetry.

Under LCO's source-law interface, the full first-common-event compensator
bound in BIR2.3 follows by restricting the original stopped terminal gap to
that event, with no spatial success restriction. The entire receiving mark
is retained. This derivation is in the original source filtration.

The injection beta_l is predictable up to dt-null jump times, has total
expected mass at most q*T<=1/16, and is bounded by this full low-gap
compensator. Therefore its initial low color costs at most delta. Adding
independent receiver drivers leaves the source law and these already proved
source expectations unchanged.

For the left exit, (u-V_1)_+<=23/16 and kappa=1/16. BIR1 consequently gives

    nu_high^epsilon <= 23(m_+/m_-) q*H*(u)
                       1_(g<=r<tau) dr du

conditionally on every fixed source record. Integrating this measure inequality
against 1-f(S_r,X_1(r),u), then against the original source law, gives A delta.
This is valid full-record measure domination. It does not assert a source
martingale identity in a future-enlarged or crossing-conditioned filtration.
The receiver's stopped PDE identity is instead applied in the jointly adapted
source/receiver filtration, where its finite-rate generator is valid.

## BIR5: quantitative high-exit mass

On C, Y decreases with speed W between 13/32 and 19/32. Its residence time
in l<Y<2l is at least l/(19/32). Every injection mark u in
J+=(5/8,21/32) has u-V_0>=5/64>kappa there.

For the separate finite-cutoff receiver, split increments at a fixed small
fraction of 1/64. Larger jumps have a uniformly bounded rate. Smaller jumps
have zero compensated drift by the full increment symmetry and uniformly
bounded quadratic-variation rate. The counting estimate and stopped L2
maximal inequality give the claimed C_noise l error over 5l, uniformly in
the finite cutoff and in the conditioned boundary record. Stopping after a
velocity exit still retains its triggering jump; the good-noise event rules
out such an exit because the whole resulting velocity range lies inside J.

The arithmetic on that event is

    39/64 <= U <= 43/64,
    U-V_0 >= 4/64,
    U-V_1 >= 4/64+13/32 = 15/32.

The receiver's distance from the right boundary strictly increases, so it
cannot return there. Its initial distance from the left boundary is at most
2l and decreases at speed at least 15/32, forcing the high hit by
64l/15<5l. A collapse before that hit would contradict the positive distance
from the right boundary. The source gap still has to travel to -h, so at
least 32h/19 time remains; l<=h/16 is more than enough. On C there is no
source exit or common event before T. All receiving positions remain in the
admitted spatial compact set.

Choosing C_noise l<=1/2 and integrating over C and injection marks yields

    nu_high^epsilon(1) >=
       (1/2) q* (|J+|/|B*|) p_c l/(19/32) = c_* l.

This restriction to C is only a positive lower-bound integral. All upper
gap payments remain unconditional, and no original optional identity has
been transferred to the conditioned law.

## BIR6: classical testing and parameter order

For receiver velocities in J and sufficiently small epsilon, the omitted
destinations stay in a larger fixed compact subset of B_1. The individual
classical solution therefore has a finite Hessian bound M_f there. Evenness
gives

    |(L^epsilon-L)f| <= C M_f epsilon^(2-sigma).

The sign in the backward generator is correct:

    (-partial_S-u partial_x+L^epsilon)f
        = -h_f+(L^epsilon-L)f.

The finite-cutoff stopped identity includes spatial exits, velocity overshoots,
source stops and their actual terminal f values. BIR1's phase-density bound
makes essential-null source sets invisible to the integrated receiver
occupation. The finite receiving density in velocity, together with that
occupation property, also makes joint exterior null modifications invisible
to retained velocity exits. Equivalently, SCI's compact cutoff test plus exact
exit-value correction applies here. There is no artificial fixed tail error.

Dropping only nonnegative other terminal colors and using total injection
mass <=1/16 gives

    integral f dnu_high^epsilon
       <= delta + (T/16)||h_f||_infinity
                    + C T M_f epsilon^(2-sigma)/16
       <= (17/16)delta + C T M_f epsilon^(2-sigma).

Adding the high deficit bound and the positive mass bound produces BIR6.2.
At fixed l and fixed actual source approximation, letting the *receiver*
epsilon tend to zero removes only the displayed scalar error. Convergence
of receiver laws is not invoked. Structural constants are uniform in the
*source* microscopic parameter, whose separate consistency error can then
be removed using the LCO/SCI interface. No derivative bound uniform over
solutions or width-dependent uniform cutoff is required.

## Source and hypothesis checks

The following local file hashes were checked:

| File | Git blob hash |
| --- | --- |
| launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 |
| mathematical_research_goal.md | 64805277286a091ae28f0cbea6b485e5fb8ce8d3 |
| linear_common_observation_20261026.md | 375e6979aaa8b9be9fed0a9b7248417015094317 |
| transverse_strip_occupation_upper_20261026.md | 4704441c80755d83bd4dbd10ed1fb70bd6895279 |
| common_reference_receiver_boundary_20261026b.md | 482cf8a28e1b21b32db8350eedbc4e08a5d545f5 |
| steering_classical_interface_20261026.md | 764547c3adad09528467d3acd4cd30ac93844a29 |

TSU was inspected but is not load-bearing for the boundary-injection proof:
BIR5 obtains its required lower injection mass directly from C. CRB's
thin-strip lemma and its cutoff interface were reconstructed above. SCI was
read to check the source/exterior and compact consistency conventions. LCO's
stated source law, crossing geometry and gap interface remain imported inputs
at the scope stated at the start of this review. No literature lookup, numerical
experiment or formal proof assistant was used.

Only this audit file was created by the reviewer. The frozen candidate,
checkpoint, SUMMARY and README were not edited; no commit or push was made.
