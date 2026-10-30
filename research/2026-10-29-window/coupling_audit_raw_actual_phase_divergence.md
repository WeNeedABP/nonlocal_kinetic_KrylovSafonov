# Independent audit: actual raw-shell phase divergence

Date: 2026-10-29. Auditor: `/root/coupling`.
Result: **NO_GAP_FOUND in RAD2--4**. The stopped likelihood separation
in RAD5 is assigned to the separate full binary audit.

Audited source: `trace_raw_focal_actual_path_singularity.md` (RAD),
Git blob `38e182709255bf91664b02ad65ee65b6b9835bba`.
The complete candidate was read; this audit reconstructs the square-
phase, increment, and nested-time passages requested by its author.
The complete RMT source was also read:
`trace_raw_mark_reciprocal_entropy_threshold.md`,
`1b87ba6ae74a1c561ddf2237eab22ac663c9e264`.
RCG and SEC retain their exact hashes and previously audited interfaces
listed in RAD. The statements here concern fixed 1<=sigma<2.

## 1. Uniform square-phase excitation

The shell-j normalization has xi'=eta, since
n_j tau_j/M_j=1. Its own sawtooth coefficient stays in [0,1] and has
at most one interior reset on the unit window. For the terminal
square phase, the free noise coefficient is c_*+1-u. Therefore its
frequency-two stable characteristic has modulus at most

    exp[-(a0-epsilon)c_sigma 2^sigma/(1+sigma)]<1,

uniformly in c_* in [0,1] and in the initial phase. This yields a
strictly positive lower bound on the reference expectation of cos^2.
The independent no-dominating-proposal event has a fixed positive
probability, and the payoff is nonnegative. It consequently gives
RAD2.1 for the one-band actual law.

The backward terminal-square test has uniformly bounded first and
second phase derivatives. Differentiation acts on the smooth phase
coefficient and on the test; it never differentiates the raw annular
mark indicator. The finite-annulus perturbation is bounded on C_b^2,
and the additive kinetic reference preserves those derivative bounds
on a fixed time interval. Patching at the single deterministic reset
does not add an unpaid term.

The coarse/fine mark errors are respectively bounded by the test
supremum and its centered second difference, giving precisely the
two geometric powers stated in RAD2. On the pasted reciprocal law,
RCG's additional velocity-Lipschitz error is O(1+M_j^(sigma/2))
before exit and zero afterward. Multiplication by tau_j makes it
vanish. The exit jump remains in the reciprocal regime. This proves
the conditional square-phase bound under the ENTIRE pasted law;
no future cone-survival conditioning was introduced.

## 2. Increment estimates for the non-even reciprocal law

The reciprocal small-mark row is uniformly bounded on the live compact
cone. Off a fixed small interval it has uniformly finite intensity
and beta moment for beta<1, including the Cauchy receiving tail at
the exit jump. After exit the ordinary target row has the same needed
bounds for beta<min(1,sigma).

RMT2.6 gives a uniform finite first absolute mark variation of q-a.
At an arbitrary smaller symmetric truncation radius delta, the actual
drift is exactly

    int_(|z|<=delta) z(q-a)nu.

This follows by subtracting the intervening q annulus from the
unit-truncation drift and using evenness of a on that annulus. Its
absolute value is uniformly bounded. Thus the proof is not applying
an even-stable increment theorem to the non-even reciprocal row.

For delta=h^(1/sigma), the small compensated martingale contributes

    [C h delta^(2-sigma)]^(beta/2)=C h^(beta/sigma)

to the beta moment. Subadditivity, valid for beta<1, makes the larger
jump contribution at most C h delta^(beta-sigma)+C h. The drift
contributes C h^beta. Because sigma>=1 and beta<1, both remaining
terms are bounded by C h^(beta/sigma) for h<=1. This proves RAD3.1
with the exact pasted characteristics.

The corresponding fixed-truncation maximal argument gives a finite
beta moment of the velocity supremum on every finite horizon, for
the stated deterministic initial state or bounded mixtures. The
identity Y'=R then pays RAD3.3. In particular the large reciprocal
exit jump is included, rather than being discarded by stopping just
before it.

## 3. Nested-time approximation includes both phase coordinates

The terminal phase coefficient m_j(s) is frozen at the terminal clock
in both T_l and Z_l. Since |m_j(s)|<=M_j, their error has TWO terms:

    C n_j^beta E|Y_s-Y_a|^beta
       +C M_j^beta E|R_s-R_a|^beta.

RAD3 and the prescribed superfast subsequence make their sum over l
finite. Keeping the second term is essential; replacing it by position
increments alone would not justify the claimed approximation.

For each fixed terminal clock, Z_l is measurable at the next time of
the increasing filtration. Its bounded martingale differences have
vanishing averages by the square-summable 1/l martingale series and
Kronecker's lemma. Tonelli supplies almost-sure summability both of
the actual approximation errors and of their conditional expectations.
The uniform conditional lower bound on T_l therefore gives the stated
positive liminf of the actual terminal square average.

This proves infinitely many nonvanishing phase squares for each fixed
clock. Joint measurability of the deterministic clocks and cadlag
paths permits Fubini, giving the conclusion for almost every clock
simultaneously, almost surely. No uncountable intersection or phase
density assumption is used.

RMT2.4--5 then imply divergence of the actual square, Hellinger, and
both entropy rates wherever the reciprocal state is in the live cone:
for sigma>=1, infinitely many uniformly positive squares force the
weighted geometric series to diverge. The Jacobian background is
square integrable and cannot cancel this divergence. Right continuity
from a strictly interior initial velocity gives a strictly positive
initial cone lifetime on every path. Thus the integrated rates diverge
on every positive horizon, exactly as claimed in RAD1(2).

These are actual path-law comparison obstructions. They do not prove
singular spatial occupation, an immutable spatial tag, or failure of
the classical Holder target.
