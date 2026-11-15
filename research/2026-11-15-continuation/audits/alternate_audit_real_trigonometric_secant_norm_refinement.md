# Independent audit: sharp real-trigonometric grid norm refinement

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Verdict: **CHECKED / NO GAP FOUND in the explicitly inherited parent-certificate scope.**

## Exact bindings and provenance

- SGN note `../notes/lag_real_trigonometric_secant_grid_norm_and_exact_certificate_refinement.md`:
  `ae093948b34438caf65b9796033b22d4035c1495`.
- Refiner `../code/lag_real_trigonometric_secant_norm_refinement.py`:
  `2d5a06ad9ebef40a4152141d080f9c02ce18b5f9`.
- Saved self-test `../results/lag_secant_norm_self_test.json`:
  `d8b3247d628aa42b25cd1aeb0d8a7d17d3df6014`.

I independently reconstructed the zero-count argument before the author
froze SGN. I then read the complete frozen proof and implementation,
reopened the exact Fourier-realness validator and parent grid routine,
and checked the backend phase normalization. This audit discloses that
prior proof discussion; the implementation checking is separate from it.

## Inequality and normalization

At an absolute global maximum normalized to +1, comparison with
sec(n phi) cos(n(theta-phi)), phi<0 small, gives strict alternating
signs at its extrema. A putative value below cos(n delta) yields three
zeros in one extremal interval, including the maximum itself; the other
2n-1 intervals give their own distinct zeros. The resulting 2n+2 zeros
contradict the degree-2n polynomial obtained after multiplication by
exp(i n theta). The comparison amplitude is strictly above one, so the
difference is nonzero. The reflection and shifted nearest-grid argument
therefore give

    ||p||_infinity <= sec(pi n/N) max_grid |p|,  N>2n.

The degree-zero case is separate and exact. Tensorization applies to
REAL sections, as required; all exact controls are checked for conjugate
symmetry. Convex Bernstein time interpolation then takes the maximum
over every control of every piece, without sampling physical time.

The backend `phase(r)` is exp(i*pi*r), so its real component at n/N is
the required cos(pi*n/N), with no missing factor of two. Positive lower
cosine endpoints give an upper rational reciprocal product. Multiplying
the parent's upper grid maximum and rounding UP to the dyadic scale
preserves the norm bound. Taking the minimum with the already valid
parent norm is legitimate. The unchanged source upper bound and
oscillation lower bound are combined by exact rational division.

## Parent-certificate interface

The refiner binds the EXACT input bytes to the parent's input SHA256,
checks consistent arithmetic precision, revalidates every real control,
and checks its degrees against the recorded grid. Piecewise inputs also
pass the inherited exact complete-time/C1 validator. A recorded control
count is checked when present; older parent formats without that field
remain supported through the explicitly trusted, previously audited
parent grid routine, which loops over all controls.

This is deliberately NOT an independent verifier of an arbitrary JSON
parent. It reuses that audited parent's grid maximum, source bound,
point values, and complete-source scope. The output states that premise,
binds the parent bytes, and preserves the parent source status. It does
not upgrade a merely sampled source estimate into a certificate.

## Independent reproduction and saved numerical meaning

`../results/alternate_secant_norm_audit_reproduction.json` records:

- A fresh passing self-test, including the shifted tensor cosine that
  attains the factor, the constant case, and rejected Nyquist inputs.
- Exact equality of EVERY recomputed refiner field for the saved
  frequency-2, frequency-8 order-3, and frequency-8 order-5 refinements.
- Rejection of changed input bytes and nonreal Fourier controls.

The frequency-8 norm decreases from 1.55710077285 to 1.23932424985.
The two source bounds remain respectively 23.77158212373 and
0.998305472456. The postprocessor does not attribute the latter source
improvement to the norm inequality. All are finite-profile calibrations;
none resolves the unrestricted Holder target.

No correction was requested.
