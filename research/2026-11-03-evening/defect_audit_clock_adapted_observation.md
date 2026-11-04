# Independent audit of a wider observation for receiving clocks

Date: 2026-11-04. Auditor: `/root/defect`.
Source: `root_clock_adapted_terminal_observation.md` (CTO), final Git
blob `e015d0b5876bfdd1cb90176017a62e6128e5a1b9`.
Verdict: **NO_GAP_FOUND at the stated receiving-response scope.**

The whole source was read. Its only required clarification was the
terminal-time selection order: an integrated GRB/UCT risk bound does
not give small risk at an arbitrary prescribed terminal time. The final
version explicitly chooses the width from a clock bound uniform over
the admissible time interval before selecting tau, or retains small
risk at the already fixed tau as a separate premise. That correction
was verified.

## 1. The pointwise bound is enough for this particular clock quantity

The already independently reconstructed RHT gives, for the smoothed
heavy-tail posterior and its deterministic additive continuation,

\[
 D_{i,\delta}(t,z)
 \le C((\tau-t)/\ell)^\sigma\Psi(|u^a(t,z)-i|),
 \qquad\Psi(w)=w\log(\mathrm e/w)\le1.
\]

It includes both absolute coefficient work and the full positive
logarithmic Bregman heat, uniformly down to delta=0. Correct-probability
positivity is retained when that limit is used. Taking the supremum
over the terminal strip gives `C(h/ell)^sigma`, uniformly at every
source with a specified bounded even row.

Integration against any finite positive random measure therefore gives
CTO2 immediately. This step really needs only its expected total mass;
it does not use posterior fidelity on that measure. It is consequently
valid even for a singular or anticipatory measure as a pointwise
integration inequality. The source correctly does not turn such a
measure into a physical compensator or assert a Dynkin identity there.
Chosen pre-jump or post-jump evaluations must each be used consistently;
both satisfy the same numerical pointwise bound without being identified.

## 2. The width choice pays both required numerical factors

If `h^sigma a_h->0`, then
`x_h=h^(1+sigma)+h^sigma a_h` tends to zero. For `0<theta<1`, taking
`ell_h^sigma=x_h^theta` gives an approximate identity, and for small h

\[
 \frac{h^{1+\sigma}}{\ell_h^\sigma}\le x_h^{1-\theta},
 \qquad
 \frac{h^\sigma a_h}{\ell_h^\sigma}\le x_h^{1-\theta}.
\]

These are exactly the HOC comparison exponent and the integrated
receiving-response bound. The first tends to zero, so the exponential
conditional-comparison constants remain structural; the second tends
to zero and pays both receiving terms. No assumption of uniform
integrability of the clocks is needed for this conclusion.

For bounded expected clock mass and `ell=h^b`, `0<b<1`, the exponent
is `sigma(1-b)` for receiving response and `1+sigma(1-b)` for HOC.
If the clock mass grows as `h^(-a)`, the additional restriction
`b<1-a/sigma` is exactly what makes receiving response vanish. The
example `ell=sqrt(h)` has receiving order `h^(sigma/2)`. Every power
and limit in CTO3 checks.

The condition is sufficient only. If it fails, the actual pointwise
factor `Psi(w)` can still make the receiving cost smaller than this
supremum estimate. No necessary lower bound on an actual clock cost
is inferred.

## 3. Posterior fidelity and time selection remain separate

At a width satisfying the HOC exponent bound, the same original
terminal posterior transfers ordinary stopping-birth fidelity with
factor C and unweighted endpoint entropy with bound
`C r_h log(e/r_h)`. The selected original/TSC law must be the same
population that supplies r_h.

When using GRB/UCT, its input is integrated over a deterministic
terminal interval. The corrected source first fixes ell_h using a
clock upper bound uniform on that interval, and only then selects
tau with small risk. If only one previously fixed tau has the clock
bound, small risk at that same tau remains an additional premise.
This avoids a circular change of terminal time after choosing the
observation from its clock.

For fixed power b, `log(1/ell_h)=b log(1/h)`, so the existing
logarithmic risk rates retain their order. The alpha range and the
order of limits are unchanged: choose the width and strip first,
then alpha sufficiently small. Fixed width does not itself make the
risk vanish as alpha alone tends to zero.

## 4. What this does not transfer

The response has a small factor `(h/ell)^sigma`. A bare clock-weighted
endpoint loss has no such factor, so bounded first clock moment does
not imply `E[A_h L_h]->0` just because `E L_h->0`. CTO correctly
retains WPT's separate weighted-fidelity obstruction. It also does
not establish the clock's admissibility, its positive communication
mass, a normalized cohort's moment bound, a rough-profile trace, or
the earlier buffered entropy estimate.

Thus CTO is a rigorous improvement of the final-strip receiving
interface, with its exact numerical and chronological premises intact.
