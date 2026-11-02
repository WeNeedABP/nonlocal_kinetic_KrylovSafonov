# Independent audit of projected linear traces

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `lower_activity_projected_linear_trace_all_dimensions.md`,
blob `867c2cd2de238446e5c110624e00263755bc3cda`.
Outcome: **NO_GAP_FOUND** in PLT1--4.

The normalized isotropic density projects exactly to the normalized
one-dimensional stable density, so relative row error is preserved.
Evenness passes through reflection of the transverse coordinates.
The finite difference between full-mark and projected truncations is
odd and has zero drift; no scalar Markov assumption is needed.

The small-full-mark qualification is handled correctly. Its removed
large full marks project to a finite signed even measure, possibly
with very small projected marks, so a scalar lower cutoff cannot be
invoked literally. PLT3--5 instead use the finite total mass and q'
moment of that error and the renormalized second-difference bound for
ALL scalar increments. That bound is available from BLT4 without an
assumption that the increment stays away from zero. The ordinary
buffered PTC negative logarithm pays the shifted error on average.

The projected upper/lower structural bounds supply PTC uniformly over
deterministic unit directions. Applying the scalar BLT/LPC arguments
then gives the stated linear tube, polarity, finite transverse
meetings, and rank BV. The expected smooth-rank variation is paid
directly by the projected linear tube, so the proof does not introduce
a first-moment assumption for the full sigma<=1 tails.

The statements are correctly limited to each fixed direction and
level, or countable intersections. Neither an uncountable simultaneous
assertion nor unrestricted row contrast follows.
