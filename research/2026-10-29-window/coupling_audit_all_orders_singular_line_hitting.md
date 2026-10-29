# Independent audit of the all-order singular line-trace construction

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND at the stated actual single-line trace scope.**

## ALA1. Frozen candidate and exact interfaces

Complete source read and reconstructed:
`trace_all_orders_singular_line_hitting.md`,
`4c695d135f9940f65d825d140fac0874a66daa90` (ASH).
The complete RCG source was reread for this audit:
`coupling_reciprocal_clock_generator.md`,
`eb05e2790378d92ae58269a5194d84d2825a52e3`.
SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
`368f441dc47a034c7d94047e6997b9e4fa907087`, and its full one-band and
carrier interfaces were independently reviewed earlier in this window.

The single-state-kernel and first-receiver interfaces were separately
reconstructed in the exact versions ASH cites:

* SHT `02030a9e2c5e1eeaa7c97be22e67663623513bd3`, audit
  `coupling_audit_stable_singular_hitting_time.md`,
  `177b8675a1c72af3e7300b21dd027a4a5ddca093`;
* ULC `1e92a2bd06736e9372568a34d84a586541d98747`, audit
  `coupling_audit_universal_line_receiver.md`,
  `2ca393111c3efaa1d4748bba8aab4325a272be61`.

PTC `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca` was read in full;
OLU3 `dff516979027fa63cb85d0d789f7e5fd17514f06` was directly reread
for the controlled-law limit used here.

## ALA2. Any order and any prescribed strict contrast

The factor v^(1+2sigma) is exactly the reciprocal linearization
factor required by RCG4.3. The original row in ASH2 is even in the
raw velocity mark, and its geometric shell supports are disjoint
at every state. A narrow cone around v=1 makes the multiplicative
factor arbitrarily close to one. Smooth cutoff and extension then
keep the entire global row within any prescribed strict interval
[lambda,Lambda]. All choices are fixed; no limiting contrast or
vanishing lower bound is used in one constructed example.

For a compact smooth test, the shell-tail sum is
sum M_j^(sigma-2), finite precisely because sigma<2 and the gap is
fixed above one. It proves generator continuity away from countably
many spatial clock-reset levels. Replacing only the smallest marks
by the constant lambda baseline gives explicit finite-proposal
laws with uniform error C_f delta_n^(2-sigma). OLU3 first produces
an actual predictable stable limit; PTC and X'=V then give zero
occupation of every reset level. Consequently the off-reset
continuous generator passes to the exact prescribed Borel row.
The increasing-horizon limit is conservative. This is the direct
global existence argument, not an assumed original uniqueness or
an unverified post-exit pasting rule.

## ALA3. The auxiliary pasted law keeps every receiving mark

Start with any actual original solution in the stated birth box.
The positive velocity cone makes position a valid stopped clock.
The nonlinear reciprocal transformation retains the actual exit
jump. A receiving original velocity of exactly zero has zero mark
compensator mass, while a continuous cone exit stays away from
zero; the reciprocal exit value is therefore finite almost surely.

The exact transformed generator equals the desired even target
principal operator plus the RCG difference of receiving test
values. That difference already includes the transformed PV drift,
the receiving tail, and the reciprocal pole. There is no separate
drift term to discard. Appending the well-posed target law after
exit gives target plus this error before exit, and exactly target
afterwards. The exit jump belongs to the former regime; no extra
jump is inserted at the append time.

This auxiliary construction changes neither the original physical
law nor its continuation. It is used to prove a statement about
the retained original prefix on its survival event.

## ALA4. The reciprocal moment uses the correct tail class

Before exit, reciprocal velocity is bounded. Its only unbounded
exit values arise from an original receiving velocity near zero.
The pre-jump velocity stays in a fixed positive cone, so those
marks stay away from zero original mark size and their receiving
density is uniformly bounded. Integrating |v'|^(-beta0) there is
finite for beta0<1. The original physical stop duration in the
stated inner box is uniformly bounded by H/v_-, so the original
compensator controls the exit beta0 moment. Continuous exit values
are bounded and need no tail estimate.

The appended target increments have finite beta0 maximal moment
when beta0<sigma. Together these facts give exactly the required
beta0<min(1,sigma) supremum moment. The argument does not pretend
that the pasted reciprocal law has full global stable bounds:
its reciprocal receiving tail can instead have Cauchy behavior.
No PTC claim for that auxiliary non-even law is used.

## ALA5. Conditional focal bias is paid before survival is selected

In a j-th microscopic clock window, the one-band backward test is
bounded by one and has reciprocal-velocity Lipschitz norm at most
C_L M_j. RCG4.2 therefore bounds the added generator error by
C_L(1+M_j^(sigma/2)). Multiplication by the fixed L-cycle duration
L M_j^(-sigma) yields the displayed vanishing error
O_L(M_j^(-sigma)+M_j^(-sigma/2)). The much larger position frequency
n_j does not enter because velocity jumps do not change position.

The other-shell comparison is SEC's uniform bounded-test estimate:
coarser shells use bounded test increments, and finer shells use
second differences. A fixed large gap pays it before increasing
the first frequency to pay the reciprocal error. Both estimates
hold conditionally on the entire reciprocal past, including the
exit flag. After exit the extra error is zero. Thus conditional
Dynkin gives the asserted negative digit bias on the whole pasted
law, without conditioning its compensator on survival.

The bounded localization is legitimate even though reciprocal
velocity need not have a first moment. The backward test's time
derivative and transport derivative cancel through its equation;
the remaining generator residual is uniformly integrable. The
test is bounded and the retained jump receiving tails have finite
intensity away from the local stable singularity. Stopping first
on compact phase sets and then removing the stop consequently
passes the conditional martingale identity. Clock-reset values
are matched continuously as in SEC, so there are no missing
deterministic boundary jumps of the test.

## ALA6. The same null carrier works after every recorded birth

The beta0 moment pays the summable difference between terminal
digits and digits measurable at the next, later window start.
Their bounded martingale-difference averages vanish. The uniform
negative conditional bias then gives the asserted terminal digit
limsup. Distinct integer frequencies are orthogonal; their dyadic
mean squares are summable. Borel--Cantelli proves that the defined
dyadic carrier has Lebesgue measure zero.

The carrier uses only the fixed shell subsequence and fixed bias.
It does not depend on the initial absolute time, the original law,
or the recorded past. A finite initial segment of windows may be
discarded after any birth. On no cone exit before the hit, the
auxiliary terminal reciprocal position equals the original
absolute hit time. Restriction therefore transfers the carrier
to the original prefix without a weak null-set passage or a
change of its physical probability law.

## ALA7. Positive mass, conditional nonatoms, and the exact receiver

The original stopping-time maximal bound, with a fixed smaller
inner-cone distance if needed, gives the uniform survival mass
at least one half after H is fixed sufficiently small. Its
positive velocity bounds give a positive minimum hit age.

ASH7's interval argument is exact: on survival and hit age in
[u,u+r], the original position at birth time plus u lies in
[H-v_+ r,H]. Conditional original PTC at elapsed time u bounded
away from zero gives a uniform C r^beta bound. Rational interval
coverings yield a conditional nonatomic hit subprobability;
indeed they give a conditional Frostman bound. This avoids any
unjustified PTC application to the pasted reciprocal process.
The predictable-hit argument also preserves positive velocity
at the hit itself.

For the first receiver, the original lower bound dominates the
factorized channel when q ||rho_0||_infinity D0^(1+sigma)<=lambda.
Its marked first-count compensator has the exact receiver product
and retained prebirth history, as in ULC. The unchanged plateau
and bounded-count argument gives positive first-birth mass.
The common absolute-time null carrier survives these actual
random births. Conditional age carriers are its translates by
the observed birth clock; unconditional age mixtures are not
claimed singular.

## ALA8. Exact audited scope

The construction proves the single-line obstruction for every
0<sigma<2 and every prescribed strict contrast, including a
literal original first receiver and the full retained past.
It does not replace that line by an independent second actual
kinetic population. It supplies neither an immutable spatial
occupation tag nor a vanishing-energy sharp family. The precise
classical Holder target remains unresolved.
