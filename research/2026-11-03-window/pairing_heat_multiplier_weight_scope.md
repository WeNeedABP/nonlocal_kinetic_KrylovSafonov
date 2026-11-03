# Required copy-weight scope for HMI numerical corollaries

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: required scope companion to HMI.
Source: `pairing_heat_aware_information_multiplier.md`,
`6287d13e4f54930c171fdb519805f111a9e217bc`.

HMI9 is valid as stated for every nonnegative decreasing copy weight
\(v\), with both weighted integrals retained. In the numerical
power-example following HMI11 and the finite-floor estimate HMI12,
one must additionally assume
\[
                           0\le v(z)\le1.
\]
This includes the intended exponential rectangle weight \(e^{-az}\).
For a bounded nonnegative decreasing \(v\), the same formulas hold
with an extra factor \(\|v\|_\infty\) on the risk-norm bound and its
square root after applying HMI9.

No unweighted power bound is asserted for an unbounded decreasing
weight, for example \(v(z)=1/z\). HMI1--9 and its exact source/heat
ledger are unchanged. This companion supplies the necessary range
qualification; it does not alter any current or physical source.
