# Independent review of TBC29 v2

Reviewed on 18 November 2026. TBC29 v2 has source blob
**5c0f2fe296957d756381e9d19f37266c2c11f01a**. Verdict
**NO_GAP_FOUND** for (1)–(7), their corrected scale interpretation,
and the stated conditional native application.
[Frozen v2 source](../notes/native_tilted_brier_and_censored_powers.md)

The source diff against v1, **297323db57c8c429ce5f9c39cf5e9e54a27c0906**,
changes the version header and the scale interpretation in the final
paragraph. I matched the remaining proofs and formulas against the
independent reconstruction in the v1 review, blob
**a292f482ee3ec92c0650efd63784280ff36283b4**. It checks the original
source-mark covariance with sign \(-\int W\Delta^2u\), the full-annulus
\(U^{\sigma/(2M_0)}/h\) gain, the exact upper tilt atom and every
original sink debit. [Detailed current and transformation review](audit_entropy_tilted_brier_and_censored_powers_v1.md)

## Corrected rate and the time face

Let \(\Delta=m_2-m_1>0\) and \(d_\ell={\rm dist}(\ell,[m_1,m_2])\).
For every log odds \(\ell\),
\[
 \frac1{\Delta}\int_{m_1}^{m_2}e^{-\gamma|\ell-m|}\,dm
 \le \min\{1,2/(\gamma\Delta)\}e^{-\gamma d_\ell}.
\]
This follows both from the supremum over the interval and by integrating
the two exponential tails, with the extra distance factor outside the
interval. Thus the small-interval bound claimed in v2 is uniform.

For \(\eta=\gamma/(1+\gamma)\), the posterior bound in the source is
\(2(e^{m_2}b)^\eta\). In the declared regime and with
\(m_2\le ckz/2\), it is at most
\(2C^{\eta k}e^{-\eta ckz/2}\). The remaining factor \(k\) is absorbed
for sufficiently large \(z\), uniformly over positive integer \(k\).
Along \(h=e^{-\sigma z}\), \(dt=-dh=\sigma h\,dz\).
The debit per unit log width therefore decays exponentially in \(kz\).
Conversion to a physical-time density restores \(e^{\sigma z}\),
so the same conclusion follows there for fixed \(k\) sufficiently
large in terms of the overlap constants. This verifies the correction
to v1's rate interpretation.

There is also a direct check in the strongest separated regime. Since
\(T_m\le\min(x,e^m y)\) and \(U_m\le1/4\), the actual atom debit
in (6) is bounded by \(Ck e^{(1-\theta)m}b/h\). This uses the
full amount of the small overlap without averaging. Formula (7)
continues to localize the posterior layer in regimes where this simple
mass estimate is large.

For the homogeneous inequality on a decreasing-width characteristic
the integrating factor is \(h^{-a}\), \(a=Ck\theta\): its derivative
along increasing physical time is \(a h^{-a-1}\). On a time face
\(\int_0^H h^{-a}\,dh=H^{1-a}/(1-a)\) when \(0<a<1\).
The coefficient \(a/h\) itself has an unbounded logarithmic primitive.
These agree with the two separate statements in v2.

The overlap premise \(b\le C^k e^{-ckz}\) concerns the actual selected
population on the declared widths. Genuine receiving removals are
paid by \(Ce^m\) times their removed mass, including finite secants at
atoms. Neither the overlap premise nor payment of the accumulated
intermediate-width and true receiving debits follows from the
unrestricted classical target hypotheses. The time/width comparison
and the target remain open.
