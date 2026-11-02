# Audit: full phase entropy and localization of the entrance mark

Date: 2026-11-02. Author: /root. Status: NO_GAP_FOUND in the displayed
auxiliary scope. The unrestricted target remains unresolved.

Complete versions independently reconstructed:

- FPE `current_full_phase_reverse_entropy_balance.md`,
  `2e4c173f72fdad9b71a21afb867c032fc7fa156b`; its original core
  `828671393631bddb7279fb77b52072ec06790f63` was also read in full.
- MEL `rank_marked_entrance_atom_locality.md`,
  `91a1085e57e3790c5dec1ff13e620dd53625abc9`; the original core
  `af5aa8114d79b7130b6b2d4c0ae0576b786c6cf5` was read in full.

The independent direct audits of both cores were read. The explicit
hinge moment payment in the revised FPE follows a root audit request;
it is a clarification of the valid threshold passage, not a change
to the entropy identity.

## PMA1. The forward--backward product has the correct endpoints

Write B for the physical-right version of Phi of the reverse posterior.
Its physical left trace is obtained from past time averages and is
forward predictable. Its physical-left version is a backward cadlag
semimartingale. These are compatible regulated versions, with the same
ordinary time law. No claim that B is a forward semimartingale is needed.

On any deterministic partition, the algebra

`Delta(Bf)=B_left Delta f+f_right Delta B`

is exact. Choose partition points from a dense set excluding expected
reverse jump-square atoms. At these deterministic points B's two
versions agree. The first sum converges against the forward martingale
test to the integral with B_-. Its bracket is bounded by dt, and the
regulated pointwise convergence plus fixed-h supremum moments pays L2.
The second sum is the backward integral with physical-right f. Cadlag
right continuity of the phase gives the required convergence even at
the atoms of the reverse bracket. Bounded test values and the fixed-h
bracket moments pay that limit after localization.

There is no separate cross term to add: the right value in the second
summand already contains the product of simultaneous increments. In
particular, at a physical velocity jump the reverse dissipation is
tested at the physical POSTphase. Using a prephase value would change
the identity.

The ordinary drift of the forward test is its original deterministic
feedback generator. Inserting reverse Ito therefore gives FPE5 with
that ORIGINAL row, the reaction `-a Phi'(a)/h`, the true post-source
increment minus its shifted Bregman defect, and the negative non-source
reverse convex measure. Phi(r)=r recovers the actual recent-population
equation. Base-only tests recover LRE. Both are independent sign checks.

## PMA2. The threshold current is normal in physical coordinates

For the negative hinge eta_c(v)=(c-v)_+, symmetry of the increment row
makes L eta_c nonnegative. The integral in c of its symmetric second
difference is w^2, so

`int L eta_c(v) dc=(1/2)int w^2 K(v,v+w)dw`.

The bounded-jump quadratic budget is finite for every 0<sigma<2.
The generator may be infinite at the single threshold c=v; this does
not affect the integrated positive measure.

The revised FPE explicitly pays the unbounded hinge if it is used:
fixed-h reverse martingale terminal variables have all finite moments,
BDG gives all fixed moments of their quadratic variation, and bounded
Phi'' controls the full convex remainder by a multiple of [Y]. Holder
with the actual H6 velocity bound therefore pays its first velocity
moment. Source and reaction terms have the same payment from Poisson
and velocity moments. Finite total variation alone would not have
justified the hinge test.

Alternatively, a compact smooth threshold test has a bounded velocity
primitive, constant outside a compact velocity interval. Its kinetic
transport grows at most linearly in v, paid by the entropy-weighted
velocity moment; its velocity generator is bounded. This directly
proves the threshold identity without an unbounded hinge test.

Differentiating the hinge equation in c gives the exact signs

`div_(t,x,c)(psi(a)1_(u<c), u psi(a)1_(u<c), -W)
                                                =Q(v<c)dc`.

Local mass is finite for all components, and the cumulative finite
signed phase measure Q is locally finite in c. Compact cutoff yields
a normal physical current. Under y=x-ct with t<=0 its middle component
is `(u-c)psi(a)1_(u<c)+tW`, nonpositive. The signed TRUE boundary remains;
none of its negative source defects or reverse remainders is removed.

Normality in physical coordinates is weaker than a normal lift through
the inverse Minty map. Nor is an arbitrary Borel graph/history
restriction automatically normal. FPE correctly states both remaining
obligations. The new nonlinear posterior-entropy boundary must not be
confused with an earlier linear-tag physical current.

## PMA3. A coherent marked entrance kernel

A bounded continuous mark test f gives an actual weighted source tag
with exponential decay and jump f(w)/h. Its reverse representation has
the same chronology as RTP, with future marks known in the marked
future filtration. The positive unit-tag kernel bounds its mass.
Countably many Laplace rates and a countable continuous mark core
therefore determine one finite positive entrance measure on age times
the compact mark set. Its source moments follow from the same fixed-rate
supremum argument as EAM/JRS. Signed tests follow by linearity; the
Portmanteau argument is first used with nonnegative tests.

PCA's receiver clock may be built from category B while the age label
uses category A. RCT projects the actual A tag on that continuous B
clock, and SCF transfers only the future phase trace to the B birth
layers. Thus no equality of A and B histories is assumed. EJC's ordered
fixed-h, clock-age, then h limit gives the true cross-category inequality
in MEL7. The two count factors are integrable by their finite moments.

For B=A, the current source coin can be integrated conditional on the
full phase path. Its mark is exactly w0=v-u(t,x) at actual annular
jumps, by predictable compensation of the ordinary graph. A countable
nonnegative continuous test core yields the MEASURE inequality

`kappa_src^A({0},dw)<=p_A theta_A delta_(w0)(dw)`.

Taking its total mass proves that the zero-age mark measure is exactly
`m0^A delta_(w0)`, with `m0^A<=p_A theta_A`. This is a genuine diagonal
support statement for one coherent kernel, stronger than unrelated
scalar trace bounds.

## PMA4. Disjoint bands and the remaining infinite-scale estimate

For disjoint A and B mark supports, their postphase supports are
disjoint after expressing the incoming velocity as u(t,x). Since the
characteristic of C^B is beta_B, C^B has no jump mass simultaneous with
an A-mark physical jump. MEL7 therefore removes the A-age zero atom
on beta_B. A constant lower subrow is equivalent to the full actual
B-jump measure on a fixed band, with bounded density ratio; the same
conclusion holds there. Nonsymmetric source colors, if needed, change
only the independent labels, not the original even physical row.

Combining with the separately audited JRS expansion gives

`h E sum_(fixed B jumps) D_psi(a_h(t-)||g_h(t+))->0`

for every fixed B disjoint from A. This cannot be summed uniformly
over infinitely many bands approaching zero. The own-mark atom is
still allowed to reach the annular scalar optimum p_A. Thus neither
MEL nor the full phase normal current yet yields the O(1/h) base
current bound. A quantitative estimate that survives the shrinking
small-mark exhaustion, or a valid nonlinear chart restriction, remains
the next substantive obligation.
