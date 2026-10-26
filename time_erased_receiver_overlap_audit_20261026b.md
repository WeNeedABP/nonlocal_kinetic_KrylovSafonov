# Independent audit of time-erased actual receiver overlap

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Source: `time_erased_receiver_overlap_20261026b.md`,
Git blob e91b425bb6888dacfa0fdf22901543169ad655b8.
Verdict: NO_GAP_FOUND for TER1--TER4 in the stated d=1 BIR/SRE scope.
This is a written review, not formal verification.

Provenance: I authored the earlier ASO geometry and SRE interface on
which TER relies. I did not derive TER's pathwise time-erased comparison
or its clock-reveal application. This is an independent check of that
new calculation with inherited context, not a fresh-start audit of the
entire source construction. The conditional-variance identity is
correctly credited to existing CRP.

I checked the complete TER source and reread the precise ASO1 source
window. On C the birth gates are indeed one: u in (40/64,42/64), source
|V_i|<=35/64, and the incoming margin is at least 5/64. A receiver whose
actual velocity stays within 1/64 of its mark has speed magnitude in
[39/64,43/64] and stays inside B*. The maximal inequality is uniform
for each launch separately, so arbitrary t,x dependence causes no
launch-time reuse issue. Conditioning on the full source record only
fixes the launch and boundaries; receiver randomness remains fresh.

For the low receiver, its latest left-endpoint arrival is bounded by

    L/128 + [(33/64)L+(35/64)(L/128)]/(39/64)
      =(2149/2496)L <7L/8.

Until then the left boundary is below B+245L/512, whereas the interval's
left endpoint is B+248L/512. The right-boundary distance increases and
the left-boundary distance decreases at speed at least 1/16; positivity
at the interval endpoint therefore retains the whole preceding sweep.
The reflected argument uses B+267L/512 versus B+264L/512 at the right
endpoint. Birth positions lie outside the whole target interval on
their respective sides, and all source/time/velocity stops are later
than the sweep on the stated good events.

The one-dimensional change of variables is pathwise: a strictly
monotone absolutely continuous trajectory with speed <=43/64 spends
at least (64/43)dx time on each spatial piece it sweeps. It therefore
does not depend on coefficient regularity or a common velocity path
across launch times. Integrating the good-event probability >=1/2,
launch length L/128, mark width 1/32, and original density 8q/11 gives

    (8q/11)(L/128)(1/32)(1/2)(64/43)=qL/7568.

Multiplication by the common interval length L/32 and P(C)>=p_c
gives the stated q p_c L^2/242176 common spatial mass. All color and
energy budgets remain unconditional; C is used only in this lower bound.

For finite measures nu=nu_0+nu_1, disintegration under erasing r gives
the exact variance identity D_time=V_erased-V_full. Pointwise,

    (1/2)min(a,1-a)<=a(1-a)<=min(a,1-a),

so D_time is at least half the erased overlap minus the full overlap.
This proves TER4.2 with denominator 484352 and the stated SRE errors.
The finite-mass convention introduces no missing factor two.

TER correctly leaves the time-visible lower overlap unproved. Retaining
a sampled observation time retains precisely that missing coordinate;
erasing it also erases information needed to evaluate the original
time-dependent solution. The quantitative reveal defect records this
loss and cannot be discarded as an auxiliary conditioning artifact.
