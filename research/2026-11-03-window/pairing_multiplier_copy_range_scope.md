# Copy-range condition for the density-sensitive multiplier criterion

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: required scope clarification, identified by /root's audit.

This companion applies to
`pairing_density_sensitive_multiplier_payment.md`,
blob `0cbcbb56ffc6e7fc728ed42a46f85c3e258007d8`.

DMP3's far-output estimate assumes \(0<\ell\le1\) and
\(Q\ge2X_*+2\). Accordingly DMP4, including DMP8--11, is stated
with the additional SMALL-COPY RANGE condition
\[
                         \ell_{H_0}\le1 .
\]
Since \(z\mapsto\ell_z\) is increasing, the preceding tail bound
then applies to every copy height integrated in those formulas.

Equivalently, for a general fixed upper height, one can retain
\[
            Q\ge2X_*+2\max(1,\ell_{H_0})
\]
and repeat the same far-tail calculation. The constants then
retain that actual fixed cutoff. The compact square-root bound
DMP5 needs no \(\ell\le1\) restriction.

No exponent, source correction, or claimed smallness is changed.
The conditional lower-copy integrability threshold remains
\(q>1/(1+\sigma)\); the actual work estimate supplying it is
still unresolved.
