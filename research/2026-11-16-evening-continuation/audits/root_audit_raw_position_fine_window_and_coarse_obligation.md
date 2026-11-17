# Root audit of the raw-position fine window and compatible coarse face

Date: 2026-11-17 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND under the explicitly retained decoder/fidelity premises.**
Target: PFF26 v1, blob `de00abb3341dcbd4479ec8f2f1173e73bf87e4e5`,
`notes/fourier_raw_position_fine_window_and_coarse_face_obligation.md`.

I read the complete frozen PFF proof and reread the complete STB v2
`8a30f8d9d82ae97508e65ba65730ba696582dc91` and HVR
`39f5d7e13dbbb32466bbae912a7c1c5a05834c14`.
The exact same-decoder hypotheses are present in STB1,6; the
classifier and retained-weight layer cake are STB7--15.
HVR6 already supplies literal receiver fidelity in its native scope.

## Reset, disintegration and noise

At a genuine reset, (U_after-I)^2 is at most twice the sender
fidelity square plus twice (U_after-U_before)^2. Integrating the
actual reset kernel and dividing by its rate gives PFF1.
The entire receiver is retained and only ordinary actual work is used.

Under the literal product receiver, I and the new velocity are
conditionally independent given X. Since U is the common harmonic
field rather than a color-dependent target, the conditional square
splits into p(1-p) and (U-p)^2. This proves PFF2--3 even for a
singular spatial marginal. The Markov conditional variance identity
then gives PFF4 exactly. The compact continuous L2 approximation
argument proves qualitative small-noise convergence without a density;
it does not yield a sequence-uniform rate.

## Exact classifier and its rate

The sharp coefficient 1+C alpha in the SAME decoder modulus is
essential. For z>=z0 and alpha z<=c_f, expand the exponential
modulus at alpha z, choose b0 smaller than the resulting gap
coefficient, and absorb C alpha by increasing z0. The two
same-time level sets are separated by exp(-gamma z).

The raw Student displacement exceeds a quarter of this separation
with probability at most C exp[-(1-gamma)beta z], for any fixed
0<beta<min(1,b-d). The full retained-weight classifier error is
therefore the bad-decoder indicator plus this summable tail.
Integrating the indicator in z BEFORE estimating it gives
(1/(b0 alpha)) times the actual integrated decoder fidelity.
This is bounded under PFF5. It proves PFF8 with all original
birth/time weights retained.

On the predeclared window [Z,2Z], Z=b_win log(1/alpha), division
by its length gives the logarithmic fine-risk bound.
Bounded-field variance transfer adds only twice the actual live
fidelity. Taking an affine predictor can only lower the scalar
output risk. Thus PFF9 is correct.

The window's smallest epsilon is alpha^(2b_win).
Inserting it into the uniform ZPT error gives exponent
a_p-2b_win(1+beta_sigma/2), with the additional logarithmic
fidelity factor allowed by PFF7. The stated strict inequality
makes this positive. Both estimates apply to the SAME family.
Classical errors are removed at fixed alpha and a finite positive
floor; no unproved diagonal rate or adaptive future information
is used.

## Coarse scope

At a genuine product birth the immutable affine risk equals its
raw-position Brier risk, but need not stay positive as noise vanishes.
For separated compact color supports, the nearest-support classifier
gives the displayed Student-tail upper bound. In the two-point
example a fixed output region away from both points also gives
the same lower power.

Accordingly the selected fine risk and the ZPT error can both
vanish while no compatible nonvanishing raw-position coarse face
has been established. A changing observation adds its derivative,
and a different TBC coarse observation cannot be relabeled.

The contribution is an exact specialization and reconciliation of
inherited results, with its decoder and quantitative fidelity premises
explicit. It does not pay immutable pressure, a moving-noise endpoint,
or the old-parent source, and it does not resolve the target.
