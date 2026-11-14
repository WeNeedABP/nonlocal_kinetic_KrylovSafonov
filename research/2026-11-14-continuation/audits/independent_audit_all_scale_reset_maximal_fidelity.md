# Independent audit of the all-scale reset maximum

Date: 2026-11-14 UTC. Author: /root/independent_route.
Verdict: **ASM v1 passes with its finite upper scale and genuine-event
restrictions retained.** It does not prove a linear first moment of
the all-scale maximum or an arbitrary physical-time maximum.

The complete audited source is
`notes/all_scale_velocity_maximal_fidelity_at_genuine_reset_events.md`,
blob `60f46a1d6afe6bb205926132b61e9d1cfcc52b2e`.
The complete PSM, VSC, VSR and SVS dependencies were read and the
relevant estimates independently reconstructed in this continuation.
PSM's independent audit is
`31606f7f31f264d0c4a9ae688c4ad6510fe1f702`.

## 1. The deterministic weighted weak estimate

The probability weight is m=c_g g^2 dv. It is not globally treated
as a Muckenhoupt weight. The proof correctly separates local balls
from the complete remote tail.

On |y|<=1, the relative translation ratio of g is uniformly bounded.
The truncated Student kernel is radial decreasing with mass at most
one. Its positive ball layer-cake representation therefore bounds
the near convolution by the centered maximal function over radii
at most one. The denominator P_lg>=c_Lg gives the claimed near
part of ASM3, uniformly over all l in (0,L].

For a witnessing ball B of radius at most one, the bounded logarithmic
derivative of g gives uniform comparison of g^2 throughout 5B.
Consequently m(5B)<=C m(B), and an unweighted witnessing average
greater than delta implies delta m(B)<=C int_B h dm. The ordinary
disjoint-ball/fivefold-cover argument thus proves ASM4 without a
false global doubling premise. Exhaustion is legitimate because m
is a finite regular Borel measure and the local maximal function
is measurable.

For the tail, the calculation after Tonelli is exactly

    int g(u)h(u)[int_(|v-u|>1)
                         g(v)|u-v|^(-d-sigma)dv]du.

The bracket is bounded by Cg(u), the complete natural large-mark
receiving estimate. Hence the tail operator is strongly L1(m)
bounded. This includes remote incoming points near the origin even
when the sender is far away; none has been discarded. Markov's
inequality and the union bound then give ASM1.

The finite upper scale L is essential to this proof. Its constants
are not asserted uniform as L tends to infinity. Since the normalized
positive convolutions are bounded by one, integrating the weak bound
against p delta^(p-1) proves ASM2 for every p>1. At p=1 the logarithmic
divergence is real in this argument; the source makes no false linear
first-moment claim.

## 2. Binary affinity and the stable family

For i=0 or 1, the equality
|F_l-i|=P_l[g|F-i|]/P_lg follows from positivity and binary affinity.
Thus the deterministic h in ASM1 is exactly the actual receiving
binary loss of the unsmoothed field at fixed physical (t,x).

SVS provides the stable density upper bound by combining its global
Gaussian-mixture bound with the off-origin estimate p_a(y)<=Ca nu(y).
With l=a^(1/sigma), this is bounded by a structural multiple of r_l.
The lower bound P_a^st g>=c_Ag and the Student upper comparison
P_lg<=C_Ag then prove ASM7. Both ground comparisons are required;
they are available in the cited sources. The union of the two
families only changes the weak bound by a finite factor.

Continuity in positive scale follows from kernel L1 continuity and
boundedness of gh, so the suprema can be taken over rational scales.
There is no measurability gap in the postmark scale selection.

## 3. Actual marked-event chronology

At a genuine product event, its time, position and original bit are
known before its new velocity is sampled from eta. ASM1 therefore
applies conditionally at that precise history. Summing the resulting
nonnegative event indicators and using PSM8 gives ASM8. The union
probability is bounded by that sum, proving ASM9.

The p-moment bound ASM2 gives the expected sum of E_k^p. The pth
power of their maximum is bounded by that sum, so ASM10 follows.
The literal initial product source is covered by the same conditional
receiver argument and its native unsmoothed source fidelity. No new
future law or source distribution is inserted.

Because the deterministic estimate already takes the supremum over
all scales, a scale can now be selected after observing the receiving
velocity. This changes the diagnostic, not the process. This upgrade
would not follow from PSM's bound for a single predictable scale
without the deterministic maximal inequality.

## 4. The retained limitations

Integrating min(1,Ch/delta) gives the stated h[1+log_+(1/h)]
first-moment bound. Averaging over the initial source uses concavity
of that expression on [0,1]; a linear bound for p>1 is separate.
The scaled velocity-derivative corollaries follow pointwise from
VSR/SVS and therefore require no extra event chronology.

Every physical sample remains an actual finite-rate product event.
The estimate says nothing about a spatial crossing between those
events or a supremum over all physical times. The target and the
horizontal communication/transport interface remain unresolved.

