# Independent audit of the all-speed linear time modulus

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `carrier_packing_linear_crossing_time_modulus.md`, blob
`b6cdffac7110803c6e991539f6a579ce0e79cc2d`, LTM1--3,
read in full on this date. Verdict: **NO_GAP_FOUND**.

The positive-power source potential has cost C(1+B^q) at a crossing
with relative speed bounded by B. No individual velocity bound is
needed: the pair process itself has the actual even stable row and
its maximal increment estimate. At the first retained crossing in
an interval of length h, either the relative velocity moves by B or
the initial spatial difference is at most 3Bh. Thus its probability
is bounded by C[(Bh)^beta+h B^(-sigma)]. Polarity and absence of
jumps at the level justify the finite attained crossing-time
enumeration; no future event is used as a compensator weight.

Coarea applies pathwise because D is absolutely continuous with
cadlag, hence pathwise bounded, derivative Y. Integrating its
fixed-level estimate over the tube mollifier uses only uniformity
over a compact set of shifted levels. It produces the positive-power
patch bound C B^(q+beta)h^beta.

Hölder interpolation with the globally paid power 1-a uses weights
q/(a+q) and a/(a+q), exactly yielding
B^(a(q+beta)/(a+q))h^(beta a/(a+q)). The global positive-power
estimate pays the remaining speed tail by B^(-q). Balancing the
two terms gives

    kappa=beta a/(q^2+2aq+a beta),
    theta=q kappa,

as stated. In particular kappa<1, so the optimized patch also has
Bh<=1. No full first velocity moment is hidden in either global
power estimate.

The passage from the tube to expected meeting count is the
nonnegative outgoing Fatou argument. The exact conditional meeting
representation in PRC7 then bounds expected rank variation by that
count. This proves a time Frostman estimate, not time absolute
continuity or a source-support transfer.

The same proof applies to the strict-contrast class in SCL8: its
audited negative exponent and one fixed positive GPC exponent provide
all the premises, while PTC and the upper maximal bound are unchanged.
This extension preserves the strict inequality in the contrast
condition and makes no claim at its endpoint.
