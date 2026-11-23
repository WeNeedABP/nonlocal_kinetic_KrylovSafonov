# Independent audit of NAI36 v2

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the declared native-construction and receiving scope.**

Reviewed complete candidate:
`../notes/particle_zero_anchor_initialization_and_full_phase_receiver_price.md`,
blob **`8b278d134f60fb82c01b09d56282491317c723ed`**.
No edits were requested. Version 1's time-zero path shortcut is not
used in this review; the v2 weak physical entrance and positive good
HSP entrance are checked separately.

Fresh source checks included complete ZBU32, blob
`13364903477669cc33c67f721b252a011b191c57`; HNU H1--H18;
RTM35 v4's value, source, construction and entrance sections; complete
NCE36 v2; complete DSC, blob `05030514477db8193b9b0181d14d1831ad114ec6`;
and HLS32's logarithmic relative-derivative theorem. The established
FMC/HCL/HAT/HSP construction theorems retain their stated scopes. This
audit checks their changed initialization and the new quantitative
receiver/coarse calculation, not a new proof of those antecedents.

## 1. The native zero entrance is a legal replacement

ZBU gives nonnegative own heights and exact limiting zero height at
the original sharp anchors, with finite-stage error `2 delta_j/alpha`.
Its source estimates hold from the original time zero. HNU H1--H16
are algebraic/full-row consequences on that same interval; their
positive-age restriction belongs to the later witness theorem H17--H18.

RTM R24 explicitly allows the point initialization
`target=Xi_n(0,z_i,n)`, with `V_0<=F_n(0,z_i,n)` and zero relative
cost and mismatch. All three nonnegative parts of RTM R9 therefore
tend to zero. Coercivity of the fixed relative cost gives concentration
of the initial physical measure at z_i; its height graph tends to zero.
The label coordinate of the complete mismatch and the own native
plateau give tag i. No uniform continuity of the native label near
the anchor is required for this argument.

NCE uses its compact witnesses only for an initial value bound, not
as competitors matching subsequent complete targets. Replacing that
initial bound by the smaller Dirac bound preserves the subsequent
growing source compacts and the order: feature/compact/kappa choices,
then alpha, then the classical index. The relative-cost source is
unchanged and is included in Abar. RTM's original source inequality,
applied at each deterministic time, gives the linear bound Abar t;
Fatou transfers the original height moment at good times. Its full
physical current retains the initial Dirac term.

HSP is invoked only after a common positive good entrance delta.
Its original marginal height moment then is at most Abar delta,
and its honest stopped source bound is exactly the one in A8. Thus
there is no claimed augmented path through time zero. The physical
initial-current information and the later HSP path information have
not been conflated.

DSC3.3--3.4 indeed supplies the positive structural spatial anchor
gap for the original sharp pair, not a newly selected pair. That
nonzero gap is retained in every later price.

## 2. One-time physical estimates require no pre-entrance path

For a bounded velocity tail test at scale r, the full even-row
generator has bound C r^(-sigma). Integration of the complete weak
equation from its Dirac initial term gives the first A10 bound.

For a fixed terminal t, the forecast variable
`x+(t-s)v-x_i-t v_i` has zero kinetic material derivative and jumps
by `(t-s)w`. The full generator of its smooth r-tail cutoff is bounded
by `C(t-s)^sigma r^(-sigma)`. Integrating in s gives the position
bound `C t^(1+sigma)r^(-sigma)`.

These are bounded physical tests. If their lack of compact support
requires an approximation, transported cutoffs in `(x-sv,v)` have
zero material derivative; their full-row errors tend to zero by the
bounded-test stable estimates. No first velocity moment is required.
The candidate's complete feature/transported-cutoff interface is
therefore the correct one. Only after delta is the actual conditional
path maximal estimate used.

## 3. Full-phase channel and the short count

On the support of the bounded compact receiving bump,
`|u-V_i|<=C R_phys`. Thus a fixed sufficiently small c makes each
`j rho` dominated by its original stable physical row. The two
channels have identical receiving density and total intensity 2j.
Since the new radius is at least `h^(1/sigma)+|W|`, its rate is at
most the already proved PMR rate. This proves the conditional count
bound without changing a physical characteristic. The equality
`j=c h^(-1)(1+R)^(-sigma)` in A13 is exact for the stated sum norm.

At the good entrance, A10 gives the bad-event probability
`C[delta^(1+sigma)+delta T^sigma]`, after the fixed anchor velocity
and spatial displacement have been included. For delta<T/2 it is
O(T^(1+sigma)). Conditional future count pays this bad event by
K_pair times its probability.

On the good event, before the first position approach to d_*/4,
`j<=C c h^sigma`. Its integrated compensator is O(c T^(1+sigma)).
Reaching that position threshold from distance at least d_*/2,
while the initial relative velocity is at most d_*/(16T), forces
a relative-velocity increment of at least c d_*/T somewhere in the
actual future path. The stable maximal estimate gives probability
O(T^(1+sigma)). Conditional A12 pays all counts after that stop,
including every later return.

The stop does not discard a receiving mark: the stopped compensator
includes its possible endpoint mark, and the position is continuous,
so the pre-stop rate bound holds there as well. The remaining count
excludes that mark as prescribed by A12. This verifies A14 with the
factor c retained.

## 4. True post-power interpolation and potential source

The compensated pair height `Z=S+2 Abar(T-t)` is nonnegative and
has initial expectation Q<=2 Abar T. The post-count crossing lemma
gives the weak bound `(1+K_pair)Q/y`; the total expected count gives
the independent bound m_T. Layer cake integrates their minimum:

    a integral_0^infinity y^(a-1) min(m_T,CQ/y)dy
                =(CQ)^a m_T^(1-a)/(1-a).

This proves A18 with exponent
`a+(1-a)(1+sigma)=1+sigma-a sigma` and factor c^(1-a).
The count is applied to actual post-heights; a simultaneous receiving
height overshoot is covered by the crossing atom. The zero cases are
the correct limits.

The integrable total reward defines one class-D conditional terminal
potential on [delta,T]. Its true compensator gives A20. The original
adaptation/independent acceptance convention is inherited exactly as
in SRP/PCE. A common-u coupling of the two original post-total heights
and `x^a+y^a>=(x+y)^a` proves A21 before expectation. This is an
ORIGINAL receiving-power source, not a completed receiving source.

The exponent claim A22 is equivalent to `a<1-1/sigma^2`, a nonempty
choice precisely in its stated sigma>1 range. It alone makes no
coarse-versus-tail comparison.

## 5. Coarse lower value and all parameter prices

HLS gives a global logarithmic score bound for the fixed positive
hard-cap density. Integrating along the segment from zero proves
`log p(z)>=log p(0)-C|z|log(2+|z|)`, hence A23.

After T and the finite parameters are fixed, A10 permits a common good
delta for which the relative phase is in a fixed anchor neighborhood
with probability at least 7/8. Since h0 is comparable to T, its
normalized displacement is at most C T^(-1-1/sigma). Markov's
inequality applied to the exact A20 entrance expectation gives the
second 7/8 event. Their intersection has mass at least 3/4; no
independence between phase and height is presumed.

Applying the deterministic kernel lower bound and the height threshold
on that intersection gives A25. In particular the factor theta eta,
the power c^(1-a), and the initial theta Abar delta remain in the
exponent. The constants may depend on the fixed power a and observer
parameters; none is asserted uniform under changing those choices.

The large physical receiving balls still require NCE/EGB's full native
receiving scope, or their actual legal restriction. The positive
central sending floor used in TEX does not hold at the original zero
anchors merely because eta is large. The note correctly keeps that
issue, the same-potential tail comparison, and all genuine exits open.
Within those declared limits, the zero-anchor initialization and the
full-phase rare-channel/coarse estimates pass this audit.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
