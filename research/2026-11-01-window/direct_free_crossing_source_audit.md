# Audit of the free Cantor crossing-source diagnostic

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_free_crossing_source_singularity.md`, blob
`338b3a8185c85e12d87bade876a0c2b6e8f22cb9`.
Outcome: **PASS at its explicit zero-lower-activity scope.** It is
not a target counterexample.

The base-R Cantor product has covering exponent 4d<1, so the ratio
map on each compact region |v-v'|>=1/n gives a compact exceptional
time image of Hausdorff dimension at most 4d. Their countable union
E is Borel and Lebesgue null. Outside E the phase-to-position map
is injective; its joint-time inverse is Borel by the injective Borel
map theorem. This supplies the asserted whole occupation graph.

Uniform unconditioned projection concentration follows by conditioning
on one of the two independent initial Cantor coordinates. Under
|A|+|B|=1 and t in [0,2], one of |A| and |At+B| is at least 1/4.
The argument gives no conditional future innovation after the initial
state is retained, exactly as the source records.

For W>0 the level strip is traversed once during
(tau,tau+delta/W). Its weighted integral converges to W^(p-1) at
tau and is bounded by one for p>1, so dominated convergence proves
the weak trace formula. The displayed first-generation event has
probability 1/16, W bounded below, and crossing time strictly inside
the observation strip. The trace therefore has positive mass.
Every crossing time lies in E, while conditioning on the other
initial variables gives the trace's positive time-Frostman exponent.

Open time neighborhoods of E have arbitrarily small ordinary
occupation, but Portmanteau preserves the full positive trace mass
in each such neighborhood. The closed phase box causes no open-set
issue here because all paths lie in it, so the assertion reduces
exactly to an open time-set assertion.

The example satisfies kinetic chronology, bounded martingale
velocity, monokinetic occupation, upper activity, and unconditioned
projection concentration. It deliberately has zero jump intensity.
It therefore rules out an inference of arbitrary-source domination
from those properties and the PCT/PTF estimates alone. The missing
conditional positive lower activity remains a genuine additional
input; it has not been simulated or removed by the example.
