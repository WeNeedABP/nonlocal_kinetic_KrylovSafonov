# Independent audit of ETP30's taper and auxiliary stability

Date: 2026-11-18 UTC. Auditor: /root/forecast_energy.
Identifier: **FE-ETP30-A1**.
Frozen source: ETP30 v1,
20486e40ead791c69f849ca896fa73d73ca697d1.

Verdict: **NO_GAP_FOUND in the declared auxiliary scope.**
This includes the exact taper expansions/current, fine-scale
separation, and the two-minimizer dilation comparison in sections
8--9. The full native signed dilation comparison remains unproved.

## 1. The taper is a positive finite hinge mixture

For a_i<=g, on the support H<a_i one has
g-H=(g-a_i)+(a_i-H). Expanding the m-th power gives ETP4.
Outside that support both sides vanish. The reflected case a_i>=g
gives ETP5. At equality only power m+q remains. Every coefficient
is nonnegative.

The powers are all >1 when m,q satisfy the declared conditions.
Thus the full receiving Fenchel identity can be applied term by
term at the same actual decision and receiver. The finite family
can be included in FQS by choosing its smallest denominator first.
No negative-coefficient cancellation is needed.

The loss is convex and decreasing in H and convex in the decision.
Its native clock and source derivative in ETP8 have the correct
two terms, with scales 1/g and 1/delta respectively.

## 2. True receivers and the two-scale fine face

A true middle receiver has H'>=g, so the taper and every decision
loss are exactly zero. This is a literal receiving zero, not merely
a probability estimate for an early stop.

A nonzero opposite receiver crosses from the original own band
below g<1/4 to the opposite band above 1-g>3/4. Its clipped jump
is at least 1/2, so CPB's actual clipped bracket gives probability
O(alpha), independently of the smaller g. Its raw loss is bounded
by ETP14; the fixed finite raw moments pay its square moment.

The true box exponent is the sum m+q. This is legal because those
powers are fixed before alpha becomes small and j tends to infinity
first. No full raw value is clipped.

For the fine face, opposite live colors have W gap >1-2g regardless
of the decision width delta. The good-input sharp distance is below
the corresponding gap. Thus only one color can have good input at
a given output. The stated endpoint decision zeros that color
because H>=-eta on the good phase set. This proves the claimed
dependence of the fine floor on g/alpha, including fixed delta.

The coarse factor tends to one because m alpha/g=m/A tends to zero.
All bad-phase/noise bounds use actual normalized observations and
finite raw moments. The parameter ordering through the FQS minimum
power is consistent.

## 3. The tapered KKT weights are sufficient

The actual decision derivative is v_i=r(H_i)^m u_i. Multiplying the
FKG pair bound by the two taper factors is dominated by the
displayed weight

    Theta_tilde_i=(1+O_i/g)^(2m)
                         (1+2O_i/delta)^(2(q-1)).

At the outward decision endpoint the square-root version of the
same weight dominates v_i. The power relation uses the weighted
mass int r(H)^m G dmu_i; it does not substitute an unweighted mass.
All required integrated moments are bounded because m,q are fixed,
alpha/g tends to zero, and delta>=g.

The positive decision-scale PCM perturbation has derivative
between v and 2v and particle loss between the base and twice
the base. Hence the extended risk-sensitive KKT proof has
constants uniform in every finite PCM cutoff.

## 4. The unsigned perturbation price is genuinely small

The fractional-clock estimate uses f=K^chi Z_delta^(1-chi).
For 2chi r0<=1, its K moment is paid by concavity from EK=O(alpha);
the remaining factor is a fixed polynomial raw moment.
This proves ETP20 with (alpha/delta)^chi.

At fixed delta the price is a positive power of alpha. Multiplying
by any fixed exp(CA), and by the logarithmic age length when
gamma=0, still gives zero because A=o(log(1/alpha)).
Thus ETP21 is a valid new unsigned-age payment. The source correctly
distinguishes it from the older delta~alpha A schedule.

The augmented H-convex receiving loss is a positive mixture of
products of the taper and shifted (q-1)-power hinges. The same
positive expansions apply. Its exact native clock coefficient
in ETP19 includes the taper derivative as well as the ordinary
PCM derivative; neither is omitted.

## 5. The decision-stability estimate is correct

At a fixed output let F(a) be the BASE decision objective,
a0 its constrained minimizer, and a1 the augmented minimizer.
The function sqrt(ell_a(H)) is convex in a for q>=2.
Consequently

    F(a1)-F(a0)-F'(a0)(a1-a0)
       >=int G |sqrt ell_a1-sqrt ell_a0|² dmu.

The constrained KKT inequality gives F'(a0)(a1-a0)>=0.
The nonnegative added component gives

    F(a1)-F(a0)<=B_aug-B_base.

This proves ETP23 output by output and after integration.
It does not borrow the wrong minimizer in a native derivative.

The normalized score S=r partial_r log G has all fixed moments
under the actual FQS fast/Student observation uniformly in alpha.
The score bound with sqrt(log(e+|N|²)) follows from b_A<=3/2,
and the fixed polynomial tail is more than sufficient for these
logarithmic moments.

For ETP24 write the loss difference as the product of its square-root
difference and square-root sum. Cauchy uses ETP23 for the first factor.
For the second, the pointwise raw bound for all decisions and the
independent normalized score moment give a uniform constant.
No posterior score moment is asserted.

The added-component dilation at the ACTUAL augmented optimizer
is paid separately by the KKT test with the actual score. Its
fractional K moment and raw weight are exactly the ones already
justified above. Combining these two terms proves ETP25.

## 6. What this audit does not infer

The dilation stability bound compares explicit auxiliary terms in
two exact envelope identities. It does not compare their full
native receiving currents at different decisions.

The source correctly keeps the taper work at scale 1/g, not
1/delta. The small decision-scale perturbation has typical slope
alpha^(chi-1), and its ratio to 1/g tends to zero. Thus the paid
perturbation cannot be declared a free amplification of the
base taper clock.

The general target remains open. No complete Holder result follows
from this audit without the remaining signed current estimate.

Supporting sources inspected: ETP30 v1 above; FQS30 v1
39c3b06d8d93225dcef4cca9979c689f843f0c6a; PCM30 v1
9bbea091aa535bb5df6aa661aa952f50c62ba3b1; FLG30 v2
9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a; CPB v2
9c264371414cff9e6206dfe9c9abb6c36147c00d.
