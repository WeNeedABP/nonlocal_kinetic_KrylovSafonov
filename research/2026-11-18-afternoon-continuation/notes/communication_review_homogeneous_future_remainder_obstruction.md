# COM-VHC30-A1 — Review of the exact homogeneous future calibration

Date: 2026-11-18. Reviewer: `/root/communication`. Review version 2.

## Final exact-selector correction

The authoritative corrected source is VHC30 v4,
`de5789506a5626b469f09ccf44da39394e3f965b`.
I compared its entire diff against the previously reviewed v3 and
reopened CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d` in full.
CPB1 fixes `psi(s)=s/sqrt(1+s^2)`, not tanh. Therefore the old
review's identification of the tanh row with the EXACT saved CPB
row is withdrawn; its analytic proof remains valid for that variant.
Version 4 makes the actual row, clock integral and angular reference
use this exact rational psi, with the same saved epsilon(t).

The repair is mathematically complete. The exact derivative is
`psi'(s)=(1+s^2)^(-3/2)`, hence psi is odd, increasing and
1-Lipschitz, with positive derivative lower bound on every fixed
bounded interval. For x=|s|,
`x-x^2/sqrt(1+x^2)=x/[sqrt(1+x^2)(sqrt(1+x^2)+x)]<=1`,
so the complete native clock inequality is unchanged. The true
angular and finite-mark arguments remain in the same fixed interval;
their nonzero separation therefore gives the same structural signed
remainder lower bound using the displayed derivative. All full-mark,
Fourier-inverse, initial-law and phase-refresh estimates are unchanged.
The latter are uniform over every actual even row in the same bounds,
so no transfer of occupation from the old tanh law is being made.

**Verdict for the corrected VHC30 v4 exact-CPB theorem: NO_GAP_FOUND.**
The earlier review bytes are preserved as
`2e2501b04b177c39c429fc3f5e0033cbc2b4b0c8`.
The detailed historical variant calculation follows, with its old
exact-law identification understood only as corrected above.

## Historical v3 variant calculation

**Verdict: NO_GAP_FOUND in VHC30 v3's declared one-color,
canonical-reference obstruction.**

Frozen source read in full:
`forecast_homogeneous_future_selected_remainder_obstruction.md`,
blob `1c5835786ec57593809b6c46d7502da8fe4a7962`.
FTM30 v3 `e19e3c22b8541480a637a54dddcc1d40679eba7f` and the full
GMR30 source `fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447` were
also read. I derived the marked phase-refresh input independently
in LVO30 `a8109ded0588cddb0ccd0b7205248b1bae4ef728` and checked
its application here against the actual selected law.

## 1. Periodic inverse and its complete estimates

The forcing `f_n=chi(cos nv-a_n)` has exactly zero mean, and the
mean correction a_n decays faster than any prescribed power by
smooth periodic Fourier decay. The stated nonzero-frequency inverse
therefore gives exactly `L_sigma h_n=n^(sigma-2) f_n`.

For r=0,1,2, comparison with `-c_sigma^(-1)n^(-2)chi cos nv`
is valid with error `O(n^(r-3))`. Near either frequency band
`|k-mathord{+/-}n|<=n/2`, the mean-value bound on the multiplier
gives `C n^(r-3)|k-mathord{+/-}n|`; summing against the rapidly
decaying coefficients of chi proves the claim there. On the
complement one chooses a sufficiently high fixed Fourier decay
order; the nonzero integer frequencies have `|k|>=1`, so there
is no missing low-frequency singularity. The mean correction and
the absent zero coefficient are rapidly decaying errors too.

Consequently `||h_n||<=Cn^(-2)`, `||h_n'||<=Cn^(-1)`, and
`||h_n''||<=C`. Their combined bound
`|delta_w^2 h_n|<=C min(|w|^2,n^(-2))` integrates over the ENTIRE
stable mark line to `C n^(sigma-2)`. On the plateau where chi=1,
the leading second derivative has the stated POSITIVE sign,
`h_n''=c_sigma^(-1)cos nv+O(n^(-1))`.

## 2. The original equation is exactly homogeneous

The forcing support is separated from the zeros of cos v, so the
ratio `f_n/cos v`, extended by zero outside that support, is a
smooth periodic function. Since `sigma<2`, the perturbation in the
denominator of k_n tends uniformly to zero. The midpoint m has a
fixed positive distance from lambda and Lambda, which gives the
declared original scalar ellipticity for all sufficiently large n.

Direct substitution gives

`TH_n=alpha^2 m c_sigma exp(m c_sigma t)cos v`,
`L_sigma H_n=alpha^2[-c_sigma exp(m c_sigma t)cos v
                                      +n^(sigma-2)f_n(v)]`.

Multiplication by the actual scalar k_n cancels these exactly on
the whole strip. Outside the forcing support k_n=m and the same
identity holds. No small residual source or one-time material jet
is being substituted for the homogeneous equation.

The raw height, material derivative and full absolute stable
curvature have the uniform bounds claimed. Positivity of order
G alpha follows for alpha sufficiently small, independent of n.
The field has no nontrivial anchor normalization.

## 3. Saved CPB time profile and the actual corrected clock

Version 3 consistently uses
`epsilon(t)=alpha^2/(1+t)^2`. The selected row lies in the fixed
interval `[lambda/2,Lambda+lambda/2]` and is increment-even.
Using the exact original equation, its drift is the true paired
mark integral of `(m-k_n)-(Lambda/2)tanh(delta^2H/(epsilon r_0))`.

The two inequalities
`|m-k_n|<=(Lambda-lambda)/2` and `s tanh s>=|s|-1` give exactly

`(T+L_q)H_n<=-(lambda/4)A_H
             +(Lambda/4)epsilon(t) integral r_0 nu_sigma`.

Replacing epsilon(t) by its upper bound alpha^2 gives the declared
deterministic C_reg. Subtracting `C_reg alpha^2 t` changes no
receiving second difference, and yields the exact nonnegative
clock K with `K>=lambda A_H/4` and `K<=C alpha^2`.
The source-zero equation belongs to the RAW field H_n; the source
correction is properly used only for its native supermartingale
ledger. The text keeps these roles distinct.

Finite interlacing above an inner mark cutoff and the unchanged
additive ell-stable channel provide actual laws. Uniform compact
test convergence has error `O(eta^(2-sigma))`; time/phase acceptance
is continuous for each fixed n. The limit retains the full original
selected compensator and the prescribed initial point V_0=0.

## 4. The phase-refresh input is a genuine same-law statement

The real increment density reserved on
`2pi/n<|w|<4pi/n` is below the complete actual lower density.
Uniform real intervals of exactly one period make the RECEIVING
phase Haar-uniform conditional on its pre-mark history.
The full future row remains unchanged after each marked jump.

The stable maximal inequality is applied conditionally AFTER that
real receiving mark to pay the quiet-future requirement. Only then
is the predictable phase-birth event compensated. The successful
count has mean `c a_n tau_n`, while its second factorial moment is
bounded by that of the total channel count, `(a_n tau_n)^2`.
The stated factorial inequality applies to the successful count
using this upper bound. Choosing the structural coefficient in
`tau_n=c_0n^(-sigma)` small gives both phase signs with fixed
probability at every t>=tau_n. Stationarity and periodicity of the
actual row are not required.

The short-time plateau estimate subtracts an unconditional original
exit probability from each endpoint event. It does not condition on
survival or alter the native law. Thus both sign populations in the
plateau have the stated lower mass at each physical time, not merely
after integration over time.

## 5. Canonical error, true receiver range, and variance

On the source plateau the angular argument contains
`c_sigma^(-1)cos nv+O(1/n)`. On the complete band
`C_0/n<=|w|<=c_1`, the actual h_n receiving term is bounded by
`4||h_n||/w^2<=C/C_0^2`. This is a GLOBAL receiving bound; it does
not require either receiver v+w or v-w to remain in the plateau.
The slow cosine multiplier differs from one by `O(c_1^2)`.
These facts prove the full difference of arguments in equation (16).

Both arguments stay in one bounded structural interval, uniformly
in n,t,w on that band. Tanh's derivative consequently has a fixed
positive lower bound there. Choosing c_1 small, C_0 large, then n
large gives actual error signs matching the two cosine sign events,
with a uniform nonzero magnitude. The extra `(1+t)^2` factor is
retained and is between one and four on the strip.

Two independent copies of the SAME actual one-time law show that
the centered variance is bounded below at every eligible t,w.
This does not infer pointwise-time variance from an integrated
second moment. The error outside the two events is irrelevant to
the lower variance estimate.

Finally, on this radial band the actual moment or variance is
bounded above and below structurally. GMR's logarithmic factor is
therefore bounded and at least one. Its full nonnegative norm is
bounded below by the integral of `r^(-1-sigma kappa)` on the band,
over `tau_n<=t<=T_0`. This grows like `T_0 n^(sigma kappa)` at
every fixed kappa>0; at the formal zero endpoint it grows
logarithmically. The omitted marks in this LOWER bound have
nonnegative contributions, so no receiving debt is removed.

The conclusion concerns the canonical angular remainder, even after
deterministic centering, for one near-constant positive height. It
does not exclude alternative intrinsic feature representations and
does not include the target's two anchors or complementary colors.
