# Audit of the binary pair calibration and its spatial realization

Date: 2026-11-16 UTC. Reviewer: /root.

Candidates:

- BIP26 v2, `../notes/native_binary_information_does_not_pay_the_full_posterior_pair.md`,
  blob `65e3821788aa8505dc31281e833dbcc4671b071f`.
- BIS26 v1, `../notes/native_binary_pair_calibration_with_spatial_labels.md`,
  blob `3b04dd6fa1f71f2d7417c40d04949db568480a9e`.

PROVENANCE: I independently reconstructed BIP's full four-atom algebra
and likelihood realization. After that review I proposed the spatial
endpoint refinement which the author developed as BIS. Thus my BIP
review is independent; my BIS review is a disclosed co-derivation check,
not an independent discovery or formal certification.

VERDICT: **NO_GAP_FOUND in BIP's stated snapshot obstruction.** BIS's
spatial refinement is directly verified below. Neither note is a native
dynamic family or an integrated-current counterexample.

## 1. Exact pair and signs

For the stated four joint masses, both total output masses equal c.
The color probabilities are (1/2,1/2) and
(1/2+epsilon,1/2-epsilon). With R=Lambda-lambda and
L=log[(1+2epsilon)/(1-2epsilon)], direct multiplication gives

    m_0'-m_0=c[-Ra+(lambda+Lambda)epsilon/2],
    m_1'-m_1=-(m_0'-m_0).

The conditional Shannon pair is c epsilon L and its coefficient
current is c[-Ra+(lambda+Lambda)epsilon/2]L. Their ratio is therefore
-Ra/epsilon+(lambda+Lambda)/2 and tends to negative infinity for
every fixed lambda<Lambda. All probabilities stay away from zero;
no divergent logarithm or rare zero component creates this effect.

The complete latent pair information tends, after dividing by c,
to 2a log[(1+4a)/(1-4a)]>0. Thus the full posterior cost survives
while the binary cost is quadratic in epsilon. The exact color
information formula is the difference between the sum of colored
entropy pairs and the uncolored pair. Its physical coefficient
analogue has the sign convention explicitly used in the note.

## 2. The posterior vectors are compatible with one fixed kernel

For a fixed positive continuous integrable K and nonzero output
translation u, the ratio K(z+u-y)/K(z-y) takes values on both sides
of one. Otherwise equality of the two integrals forces equality
everywhere by continuity. Translation periodicity would then give
infinitely many separated translates of a positive-mass ball,
contradicting integrability.

A compact segment between one point of each sign has a likelihood
ratio image containing an interval about one. Fixing a sufficiently
small a places all four ratios 1+/-4a+/-2epsilon in that image for
all epsilon in (0,a). They are distinct and positive. The chosen
prior points therefore are distinct and remain in one fixed compact.

The masses c/[4K(z-y_k)] sum to one for the displayed choice of c.
Their first and second joint output densities are exactly the proposed
four vectors. The minimum and maximum of K on the compact segment
bound c away from zero and infinity uniformly. This establishes an
actual posterior construction and uniform prior moments, rather than
merely selecting incompatible posterior probabilities independently.

Smooth bounded scalar coefficients can attain the four prescribed
values by disjoint bump neighborhoods. Individual derivative bounds
are neither uniform nor assumed. The construction already lies in a
bounded scalar-factorization class, which is consistent with the
known regularity theorem because only a snapshot current is refuted.

## 3. Spatial-only refinement and the native boundary

The strict likelihood-sign sets are open in full phase space.
The two endpoint points may thus be chosen with distinct spatial
coordinates. Along their joining segment the spatial projection is
injective. Distinct ratios give distinct segment points and hence
four distinct spatial coordinates. Spatial bumps then realize both
the coefficient values and a [0,1]-valued live test that is flat at
the four support points and matches the two immutable colors.

Because this test depends only on position, every velocity jump
increment and its complete jump energy are identically zero.
Its spatial gradient also vanishes at the four atoms, so its
instantaneous transport derivative vanishes there. All pair values
are nevertheless unchanged. These verifications use exact finite
geometry; they do not impose a future equation on the test.

The latter distinction is essential. The test is not shown to satisfy
the common native backward equation on a physical-time strip, and the
atomic snapshot is not the prescribed repeated source population.
No conclusion about a later same-law integrated current follows.
The notes accurately credit the older MC/DJC mechanisms and only
isolate the sharper fixed-smoother four-atom Shannon ratio.

## Result and next obligation

A bounded binary information bill cannot replace the full latent
posterior bill in a uniform pair inequality, even for smooth scalar
rows and spatial-only instantaneous labels. The exact native problem
still asks whether the common future reward, its receiving work and
the full source chronology pay or cancel this adverse correlation
after integration. The present calibration does not answer it and
does not refute the authoritative Holder estimate.
