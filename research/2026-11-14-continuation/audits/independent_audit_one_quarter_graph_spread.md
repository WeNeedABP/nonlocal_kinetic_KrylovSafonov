# Independent audit of the one-quarter graph spread

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS.**

Audited source: `../notes/commensurate_graph_spread_improves_to_one_quarter.md`,
CGQ version 1, exact blob
`1f2875cbaf4cd879c420408c72ca0fb10ae799b9`.

The conditional-A proof in CGL supplies the bound
C_m sqrt(epsilon)/|b| for every nonzero b; its derivation itself
does not require the earlier chosen epsilon^(1/3) threshold.
Thus |b|>=epsilon^(1/4) gives the claimed one-quarter power.
In the complementary case, bounded Y and |a|>=1/2 place U in an
interval of length C_m(epsilon+|b|). Its unconditional uniform
distribution supplies the same power. Independence of U and Y
is unnecessary and is not asserted. Moderate epsilon are paid
by enlarging the constant.

The audited parentwise affine scaling, bounded likelihood ratios,
actual posterior mixtures, and arbitrary independent convolution
from CGL preserve any such uniform power estimate. They therefore
transfer the improved exponent exactly as stated. The prior and
amplitude countercalibration are unchanged. No correction or
new native-law inference is required.
