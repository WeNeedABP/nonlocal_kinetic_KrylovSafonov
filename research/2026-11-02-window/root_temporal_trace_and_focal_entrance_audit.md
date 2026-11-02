# Temporal clock traces and the focal entrance distinction

Date: 2026-11-02. Auditor: /root.
Status: NO_GAP_FOUND in the auxiliary conclusions below. Neither
provides the missing spatial entropy pairing.

Audited full texts:

- RCT `current_reverse_projection_clock_trace.md`,
  `84762be07f8bfcf9c8ad2f42f0c3289ca86415af`.
- ZFE `direct_zero_speed_focal_entrance_gate.md`,
  `29f0363a6d75e3fe8ef1213920c5498fcdc889fb`.
- The full independent RTP audit
  `rank_audit_reverse_tag_projection_time_regularity.md`,
  `65e7f626ec6ad1ed282017b7b94d3bcf5dbb77ea`, including its separate
  reconstruction of the continuous-clock trace extension.

## 1. The regulated reverse version is the correct object

On each bounded window, RTP's conditional martingale has a reverse
regular version with an L2 maximal bound. Its explicit future-count
term is finite variation with an L2 maximum. Their combination is
regulated in physical time and represents the ordinary conditional
tag mean in dt dP. Adjacent windows agree in that measure and hence
at all common continuity points. This is sufficient to patch the
version on the interior horizon.

A raw future filtration need not already be right-continuous. RCT
does not equate it with its completion at an arbitrary singular stop.
Its proof uses the ordinary dt identity, the regulated version, and
the independently paid EOS clock sampling identity. The countably
many discontinuities of a regulated path are the only temporal
exceptions subsequently relevant to a continuous clock.

## 2. Averaging future increments pays the whole-clock identity

At ordinary t, an intrinsic clock's increment over (t,t+epsilon]
is a phase-future functional. Conditional future independence permits
the past tag T_h(t) to be replaced by its ordinary phase mean. Integrate
in t/epsilon and apply Fubini against the clock. Both sides become
past temporal averages of regulated paths against dA. The products
with a bounded continuous state test are still regulated.

A continuous clock has no mass on any pathwise countable jump set.
Thus the averages converge dA-almost everywhere, including the stated
one-sided values. The L2 maximal bounds times the L2 clock mass pay
expectation convergence. The left endpoint causes no additional atom.
This establishes the state-tested integral identity for the full
clock, without a dt density premise.

An equivalent useful variant inserts a bounded nonnegative Borel
state test into the integrator A^f=integral f(t,Z_t)dA_t first.
It is again continuous and intrinsic, so only the tag and its reverse
version need be frozen in time. Signed tests follow by subtraction.

## 3. Equality of past and future temporal traces pays state measurability

For almost every path the ordinary Borel conditional mean equals the
regulated version for Lebesgue-almost every time. Its left and right
time averages therefore agree at every continuity point of that
version. The left average is a past functional; the right average
uses only the future phase segment. At inverse-clock sampling times,
EOS/SCF conditional independence and bounded truncation give zero
conditional variance of their common value given the phase state.

The common trace is consequently a Borel phase coefficient under the
clock measure. The state-tested identity in the previous section
identifies it with the clock conditional mean of the actual history
tag. This proves RCT7 for full pressure, including singular and
off-anchor pieces, and for bounded partner-marked clocks.

The conclusion is a TEMPORAL trace along actual trajectories. It is
invariant under ordinary occupation-null changes of the initial Borel
version, but it can differ between two velocities at the same (t,x).
It is not the arbitrary point value of a Borel ordinary mean there.
The convex Jensen statement has exactly its stated integrability
qualification. Discontinuous source clocks retain their tag jump
and reverse jump-square term.

## 4. The focal zero-speed competitor has a deliberately limited scope

Since the active measure p=a rho is supported on the velocity graph,
a may be replaced by a times that graph's indicator without changing
its value rho-almost everywhere. This representative is zero for
full phase Lebesgue-almost every point. Fubini therefore makes
vertical constant-(z,W) paths solve the bare focal martingale generator
from almost every bounded-density birth.

Those paths generally fail t=T(z,y) and have a constant putative
physical clock. They are not competitors for the actual physical
martingale problem or for EOS's dominated uniqueness. The common
coordinate identity and strict actual inverse clock must remain in
any active-occupation argument. In particular this calibration is
not a whole-graph stable process or a classical target counterexample.

## 5. The actual source germ is nevertheless determined

Bounded full-phase birth density permits ambient differentiability
of the deterministic Lipschitz T at almost every birth. On the
available positive W band, its negative T_z derivative gives a
denominator 1-W_0 T_z bounded away from zero. Right continuity of W
and the physical kinetic identity give Delta z=W_0 Delta t+o(r),
where r is the increment of external level and Delta t<=r/b.
Expanding T only at this PAID birth point yields

        Delta t/r -> T_y/(1-W_0 T_z)
                    = q/(c+W_0-Q_t).

Thus critical q=0 births have zero initial physical speed in that
level clock. This is compatible with its strictly increasing inverse
on every later interval. No ambient derivative or positive lower
speed is being assigned at subsequent singular receiving points.

The paid birth germ and RCT's temporal tag trace locate the remaining
entrance/current issue more precisely; neither supplies a normal
current bound or a spatial derivative of log(1+a_h).
