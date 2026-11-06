# A finite-scale inverse packet lemma for actual annular flights

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Auxiliary finite-scale calculation, author checked.** This tests the proposed
inverse-additive route. It retains the actual noise error and the thickening of
the target set. It gives a precise packet conclusion but does not turn small
Lebesgue area into a suitable packet cover or a separated narrow resonance set.

## IP1. A bounded-error uniform shift forces either expansion or packets

Let C be any real random variable, U uniform on [-L,L] and independent of C,
and R any possibly dependent error. Suppose

    P(|R|>delta)<=epsilon_1,
    P(C+U+R in B)>=1-epsilon_2,

where B is a deterministic Borel set and `B^delta={x:dist(x,B)<=delta}` has
finite Lebesgue measure. Put `epsilon=epsilon_1+epsilon_2`. Then for every
`0<eta<1`, C lies, with probability at least `1-epsilon/eta`, in a union of at
most

    |B^delta|/[2L(1-eta)]                              (IP1.1)

intervals of radius2L. Integer rounding is interpreted by the existence of an
integer number N no larger than the displayed bound. In particular, if the
displayed bound is smaller than1 and epsilon<eta, the hypotheses are impossible.

**Proof.** If the endpoint lies in B and the error is <=delta, then C+U lies in
B^delta. Thus

    E q(C)<=epsilon,
    q(c)=|[c-L,c+L] outside B^delta|/(2L).

Markov's inequality gives probability at least `1-epsilon/eta` to the set
G={q<=eta}. Pick a maximal subset of G whose distinct points are at distance
at least2L (with endpoint intersections harmless). The corresponding intervals
of radius L are disjoint up to endpoints, and each contains at least
`2L(1-eta)` of B^delta. Their number is bounded by (IP1.1). Such a finite maximal
set exists by successive selection: the bound forbids an arbitrarily long
selection. Maximality covers G by radius2L intervals. This proves the claim.
No regularity of the error map or of the law of C is used.

The conclusion is an elementary inverse expansion statement. It is stronger
than merely `|B^delta|>=2L(1-epsilon)`, because it bounds the number of separated
focal-center packets. It is weaker than concentration in much narrower packets.

## IP2. An actual finite-variation flight supplies the error hypothesis

Now let `0<sigma<1` and let an actual kinetic process have an even predictable
jump density bounded above by `Lambda |w|^(-1-sigma)`, with zero velocity drift.
At an actual anchor time s, let a chosen constant-intensity baseline channel
have supplied a mark W uniform on [r,2r], independently of the pre-anchor
filtration. Such a channel is available from the target lower bound: take a
constant flat density no greater than `lambda(2r)^(-1-sigma)` on [r,2r] and
its reflected interval, and use the positive-mark anchors. Its times and marks
are ordinary independent Poisson proposal data, not anticipated future events.

For a deterministic duration tau>0 after s, the exact displacement is

    X_(s+tau)=X_s+tau(V_(s-)+W)+R,
    R=int_s^(s+tau) (s+tau-u)dJ_u.                    (IP2.1)

For every delta>0, uniformly conditional on the full anchor state and mark,

    P(|R|>delta | F_s)<=C_sigma Lambda
                              tau^(1+sigma)delta^(-sigma),   (IP2.2)

with a larger fixed constant if the right side is truncated by1. To prove it,
split future jumps at `a=delta/(2tau)`. The probability of any jump larger
than a is at most `C Lambda tau a^(-sigma)` by its compensator. The expected
total variation of jumps of size <=a is at most
`C Lambda tau a^(1-sigma)`. On the event of no larger jump,
`|R|<=tau TV(J_small)`, and Markov's inequality bounds its failure probability
by `C Lambda tau^2 a^(1-sigma)/delta`. Both terms have the scale in (IP2.2).
This uses finite variation, including all smaller jumps, and does not freeze
the coefficient after the anchor. The same proof applies to a stopped process
with an additional explicit failure probability for an exit before s+tau.

Write

    C=X_s+tau V_(s-)+(3/2)tau r,
    U=tau(W-(3/2)r),       L=tau r/2.

Under the pre-anchor (Palm) state law of that constant channel, U is independent
of C and uniform on [-L,L]. Thus IP1 applies to any near-lossless endpoint
membership statement for a deterministic receiving slice B, with the error
probability from (IP2.2). If s is random, the receiving slice at s+tau and the
packet conclusion must be treated conditionally in s; they cannot be silently
replaced by one common fixed set of packets.

For example, take `tau=theta r^sigma` and `delta=A tau^(1+1/sigma)`. The error
probability is at most `C Lambda A^(-sigma)`, while

    delta/L=2A theta^(1/sigma).

Choosing A large and then theta small gives a fixed small error probability
and a target thickening much smaller than the annular displacement span. The
anchor rate times the flight duration is of order theta. All parameters are
finite and chosen before any microscopic coefficient cutoff.

## IP3. Two focal packets: an exact resonance conclusion and its loss

Suppose IP1 is applicable to two focal variables

    C_i=X+a_i V+d_i,       a_1!=a_2,

with uniform-shift half-widths L_i and deterministic packets centered at
`c_(i,j)`, of radius2L_i. Outside the sum of their stated failure probabilities,
V belongs to intervals centered at

    S={ [c_(2,j)-c_(1,l)-(d_2-d_1)]/(a_2-a_1) }

with radius

    r_V=2(L_1+L_2)/|a_2-a_1|.                         (IP3.1)

This follows by subtracting the two affine identities. It is a genuine
finite-scale inverse relation, requiring no Jacobian of a state-dependent
flow. However, it does not automatically meet the separated-resonance estimate
in `separated_resonance_budget_20261025.md`:

* The difference centers in S may be arbitrarily close or dense in a bounded
  interval, even if each of the two packet-center lists is separated.
* Even when a lattice is used to choose the packets, their radius is comparable
  to the lattice spacing. Extracting a k-separated subfamily then enlarges the
  velocity band to order k, whereas SR1 is small only when its width is much
  smaller than k.
* For time-dependent receiving slices, these resonance centers can vary
  arbitrarily with the anchor time. SR1 concerns one deterministic velocity set.

These are exact outstanding obligations, not conclusions supplied by a small
Lebesgue measure of the original receiving set. In particular |B| small does
not control |B^delta|: a union of very narrow intervals on a much finer grid
can have arbitrarily small measure and a delta-thickening covering an interval.
The actual quantization construction FVA demonstrates why this distinction is
material even with symmetric martingale noise and a real annular reset.

## Current implication

IP1–IP3 provide a rigorous finite-scale packet statement for an actual noisy
annular flight. A further inverse-additive theorem would have to supply narrow,
persistently separated packets or another usable structure while paying the
thickening and time-dependence costs. No such theorem, arbitrary-set occupation
bound, or target Holder estimate is established here.
