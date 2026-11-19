# Quantitative small-lag test for the exponential-feature history certificate

Date: 2026-11-19. Author: kinetic-mollification workstream.
Status: exact consequences and a certificate limitation. This is not a
counterexample to the target or to a sharper source-correlated comparison.

## 1. Full inputs retained

The exponential-feature classifier and exact mirror normalization are
`mollification_mirror_clock_exponential_feature_risk.md`,
blob `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd\), independently audited
at `fdf5c9c861bac195f4f5e011285cffe66cef44ff\).

The same-carrier coherent replacement is
`duality_mirror_gaussian_source_freezing.md`,
blob `6b85d200869d86f5cbca269169c408f7b0778c4c\), independently audited
at `b61a714237a69c57e2561056df20c49040a65014\).

The complete positive matrix action and signed rectangle were read:
`challenge_positive_matrix_brier_risk_log_coercivity.md`,
blob `9f6b30714c5459e2fba91c0d312930702b77895d\), and
`challenge_signed_positive_brier_clock_rectangle.md`,
blob `dcf5ed1b368154216ee3ae531cc4ee82fa6d315c\).
The exact receiver-height criterion is
`root_coarse_coherent_receiver_height_gate.md`,
blob `58a99412c04d04225f8c64b44404dbeb9cf37496\).

Let \(b\in(0,1]\) be the FIXED Gaussian observation amplitude and let
\(\tau>0\) be the native exponential-feature parameter. They are distinct.
The source generally depends on \(\tau\). All source horizons extend
through the actual future target \(T+R\).

## 2. The two separate history decay rates

Retain the two terms of M11 rather than replacing them by one exponent.
For \(r=e^{-\sigma z}\), \(p\in(0,\sigma)\), and
\(\gamma=4b_0<1\), that estimate is
\[
 {\cal R}^g(z)\leq C\overline M
   \{e^{c_{\rm floor}\tau-b_0\tau z}+e^{-d z}\},
       \qquad d=p(1-\gamma).                                \tag{Q1}
\]
The native scale window remains
\(z_0\leq z\leq Z\leq c_f/\alpha\). Set
\(R=e^{-\sigma z_0}\) and suppose
\(z_0\geq\max(1,2c_{\rm floor}/b_0)\).

The elementary entropy inequality
\[
 (x+y)\log\frac{eM}{x+y}
       \leq x\log\frac{eM}{x}+y\log\frac{eM}{y}
\]
holds when the terms are in the meaningful mass range; using their
trivial mass caps covers the remaining initial compact range.
Integrating the two exponential terms separately gives the explicit
finite-floor history certificate
\[
\begin{split}
 {\cal H}_{\rm pre}(R)
 \leq \frac{C\overline M}{b}\bigg\{&
   \frac{1+\tau z_0}{b_0\tau}
          e^{c_{\rm floor}\tau-b_0\tau z_0}\\
  &+\frac{1+d z_0}{d}e^{-d z_0}\bigg\}.                       \tag{Q2}
\end{split}
\]
The same formula holds for either Brier or squared-Brier risk in the
mirror risk-log integral. It is uniform in the finite upper width \(Z\)
and retains the declared limit order.

In terms of \(R\), the first exponent is \(b_0\tau/\sigma\);
the second is
\[
                    \delta_{\rm noise}
                       =\frac{p(1-4b_0)}{\sigma}<1.           \tag{Q3}
\]
Increasing \(\tau\) improves the first exponent, but does NOT improve
the second. The second term comes from the COMPLETE current and future
clock noise under the normalized mirror measure. Its \(p\)-moment
argument requires \(p<\sigma\). Thus the presently proved certificate
has a power strictly below one even when \(\tau\) is very large.
This is a statement about the available upper bound, not a lower bound
on the actual history cost.

The endpoint \(p=\sigma\) is not available from that argument: the
normalized mark marginal is
\(u^{-1-\sigma/2}\log(1+u)\,du\), whose \(u^{\sigma/2}\)-moment diverges.
A sharper classifier might use more of the phase geometry, but it
cannot cite M7 at the divergent endpoint.

## 3. The coherent-feature replacement has its own scale price

For fixed source horizon and fixed \(b>0\), the mirror source-freezing
theorem gives, on \(h\leq r\leq2h\),
\[
 C_b\sqrt{Th}\,[1+\log(2+T/h)]^m
 \{\delta_A^{1/(2p_*)}+\sqrt{c_{\rm src}T}+(2+T/h)^{-1}\},
                                                                    \tag{Q4}
\]
where \(p_*>1\), \(m=1+(1-a)/(2a)\), \(a=\sigma/2\).
The exponent \(p_*\) in the source moment is unrelated to the noise
moment \(p\) in Q1.

For \(R\leq T/4\), summing dyadic \(h\leq R\) gives a
\(\sqrt{TR}\) times a fixed logarithmic power, retaining the displayed
source factors. The risk-log continuity modulus adds at most another
fixed logarithmic factor. In particular it is summable, but at fixed
source constants its certified scale decay is only
\[
                 O(\sqrt R\,\operatorname{polylog}(1/R)).   \tag{Q5}
\]
This error is not erased merely by the \(O(\alpha)\) fidelity of a
different, immutable original bit. It compares the actual coherent
terminal feature to the actual pre-current exponential feature and
pays its true pre/post root jump.

## 4. What follows for a rare coarse-face certificate

Suppose an available common-output lower bound has mass
\(cR^P\), possibly times the original physical-time weight, and the
coherent lower bound is
\[
              \frac{cR^P}{2}e^{-\tau H_\gamma}.              \tag{Q6}
\]
If \(P\geq1\), Q2 alone cannot certify that the history error is smaller
than Q6 by sending \(R\) to zero with fixed remaining parameters:
the displayed error certificate has the slower power Q3.
The source-freezing certificate Q5 has the same problem whenever
\(P>1/2\), unless its actual source factor is reduced by a separate
coupled parameter estimate. The receiver-height exponential only
makes this comparison more demanding.

This is a failure of that sufficient parameter certificate. It does
not assert that the true history term is as large as Q2 or Q5, or
that no better common component exists. A relative receiving estimate,
a paid cancellation against the positive Fisher term, or a sharper
geometry-specific noise estimate could change the comparison.

The signed rectangle also has its literal terminal-age face. Its crude
bound is \(M_0R/4\), and its once-paid bracket has the actual
\(R\{K_A(T+R)+c_0(T+R)\}\) price. These terms have not been included
in Q2 and must still be compared separately.

## 5. A constant-row birth-channel calibration

A simple calibration explains why a uniformly large birth-channel
common mass cannot be assumed at small \(R\). Start the two coloured
phase measures at \((0,0)\) and \((e,0)\), with \(|e|=1\), and use the
constant-row future-clock Gaussian channel with a fixed \(b>0\).

Its spatial marginal noise is a symmetric \(\sigma\)-stable vector.
Indeed, conditionally on the clock its covariance is
\[
                2b\int_0^R(R-s)^2\,dS_s\,I,
\]
so its characteristic function is
\[
 \exp\!\left[-c b^{\sigma/2}|\xi|^\sigma
                     \int_0^R(R-s)^\sigma\,ds\right]
   =\exp[-c' b^{\sigma/2}R^{1+\sigma}|\xi|^\sigma].            \tag{Q7}
\]
For a fixed positive threshold, its tail is bounded above by
\(C b^{\sigma/2}R^{1+\sigma}\). One elementary proof splits the
stable Lévy process into jumps larger than half that threshold and
its centred smaller-jump martingale: the large-jump probability and
the small-jump second-moment bound both have that order.

Classify the two spatial means by the half-space through their
midpoint perpendicular to \(e\). The common mass of the two FULL PHASE
output laws, even if the clock is also revealed, is no greater than
the common mass of their spatial marginals. The sum of this
classifier's two errors therefore gives
\[
                 b_{\rm common}(R)
                  \leq C b^{\sigma/2}R^{1+\sigma}.            \tag{Q8}
\]
This is an upper bound for this birth-channel example, not a lower
bound for a general coarse face at positive physical time.
It rules out a universal birth-channel minorization with a slower
power below one. It is fully compatible with actual later-time
communication under the constant-row kinetic process.

## 6. Remaining concrete obligation

The weighted classifier removes the former logarithmic-width
divergence, and the positive matrix action preserves a favorable
original Fisher term. The next necessary comparison is consequently
more specific: either pay the observation-noise part of Q2 using that
same positive original Fisher/source reserve, or prove a receiver-relative
height/common-mass estimate that dominates ALL the actual source and
boundary terms. Summability and independent smallness of individual
terms do not by themselves prove the strict signed rectangle inequality.
