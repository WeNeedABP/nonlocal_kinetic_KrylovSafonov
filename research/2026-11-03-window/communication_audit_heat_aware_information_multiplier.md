# Independent audit of the heat-aware physical information bound

Date: 3 November 2026. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND in the combined statement.**

Read completely:

- HMI, `pairing_heat_aware_information_multiplier.md`,
  `6287d13e4f54930c171fdb519805f111a9e217bc`.
- Required companion,
  `pairing_heat_multiplier_weight_scope.md`,
  `96fae359c688b435f451bd8a32c64140b7a6e835`.
- The CIG/CIS and relative-kernel inputs were read in full for the
  independent DMP audit
  `communication_audit_density_sensitive_information_multiplier.md`,
  `6c91d8ecc8f4a26003ffe936197e0028476f4186`.

## AHM1. The conditional gradient estimate is exact

The two independent stable noises have equal half exponent, so
their convolution is exactly the specified full copy. The
physical path and its weight are not altered. The Markov chain
from the original variables to the first output to the second
output gives
\(b(Y)=E[b_-(Y_-)\mid Y]\). The integrated conditional variance
is exactly \(E(\vartheta z)-E(z)\), also for a subprobability
after multiplying the normalized identity by its total mass.

Differentiating only the last positive copy kernel gives the
displayed covariance-with-score formula. The half-copy score
is bounded by a structural multiple of \(\ell_z^{-1}\);
conditional Cauchy--Schwarz therefore proves HMI5. This uses
no original-profile derivative or physical-position density.

For bounded actual velocity,
\[
 |\operatorname{Cov}(I,V\mid Y)|^2
       \le \operatorname{Var}(I\mid Y)
                       E[|V-E(V\mid Y)|^2\mid Y]
       \le R_*^2 b(1-b).
\]
Another Cauchy--Schwarz inequality gives HMI6 for the ABSOLUTE
spatial current integral, not just its signed value. It is
valid in every dimension and without a spatial support bound.

## AHM2. The two copy integrations retain the right interval

With the same physical-time weight in both factors,
Cauchy--Schwarz and the exact copy-semigroup entropy identity
give HMI7--8. Physical sources do not enter the copy derivative:
the positive physical population is held fixed while the
independent observation varies.

For the next Cauchy--Schwarz step, the two factors are
\(v(z)z\ell_z^{-2}R(z)\) and
\(v(z)z^{-1}\int_{\vartheta z}^zH(s)ds\).
Fubini confines the latter to
\(s\in[\vartheta z_0,H_0]\), with
\(s\le z\le s/\vartheta\). Since \(v\) is decreasing,
\(v(z)\le v(s)\), and the remaining integral of \(1/z\) is at
most \(\log(1/\vartheta)\). This proves HMI9 with its exact
lower-copy extension and no missing face.

The kinetic scale gives
\(z\ell_z^{-2}=C A^{-2/\sigma}z^{-1-2/\sigma}\).
The stated finite-floor inverse power and the power-risk
sufficient condition then follow by direct integration.
The unweighted total heat is at most \(M/4\) times the physical
time-weight mass: at each time, total information loss is at
most \(m_1-m_1^2/m\le m/4\).

## AHM3. Required weight clarification

During audit I identified that HMI9 permits an arbitrary
nonnegative decreasing copy weight, whereas the numerical
power example and finite-floor bound later omit that weight.
An unbounded example such as \(v(z)=1/z\) would invalidate
those unweighted numerical conclusions.

The required companion correctly restricts those numerical
corollaries to \(0\le v\le1\), including the intended
exponential weight, or inserts \(\|v\|_\infty\) for a bounded
weight. The exact weighted HMI9 remains unchanged.
With this qualification all displayed estimates reconstruct.

## AHM4. Scope retained

The remaining premise is the actual power-weighted copied-risk
norm. Normality, a covariance floor, or merely logarithmic
risk control does not by itself pay that norm down to zero
copy. The complete physical source coefficient is unchanged,
including true PRE-weight/POST-phase death conventions.
The EWR current still contains the nonnegative copy heat.

In particular, applying Young's inequality here produces an
upper bound with a POSITIVE heat term. It does not produce a
favorable upper sign for the entire EWR current. HMI is a
valid quantitative payment of the physical multiplier
conditional on the stated risk estimate, with the full source
and copy ledger retained.

