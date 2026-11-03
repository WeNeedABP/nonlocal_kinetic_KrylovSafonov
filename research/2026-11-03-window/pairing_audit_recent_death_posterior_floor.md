# Independent audit of the recent-death surviving posterior floor

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Verdict: **NO_GAP_FOUND in the stated ordinary-surviving-law scope.**

## RQA1. Exact files and hypotheses

Read completely and reconstructed
`alternative_recent_death_stopped_posterior_floor.md`,
blob `478d69dfa815241ead7a3dcee872d1626bc8653d`.

The complete WPD source,
`alternative_weighted_pointwise_decoder_all_dimensions.md`,
blob `c465ab198d25b3592c4e65e8d1080c038608efbc`,
was also read in full. I reconstructed its local product bounds,
far receiving-mark translation, one-sided \(LF\) inequality and
ratio barrier. The FULL lower stable floor is used there; the
recent-death theorem does not silently replace it by a small-mark
floor.

The genuine stopping, original continuation and source conventions
are those of RFC/RVC at the exact versions cited in RDP. The
population here is the ORDINARY surviving law with fixed terminal
weight \(w(v)=(1+|v|^2)^{-1}\), not a moving age population.

## RQA2. The conditional forcing window is the correct input

For each \(r\ge\ell^{1/(1+\sigma)}\), let
\(h_r=\epsilon\ell/r\). WPD's actual ratio ODE over this interval
gives its single-threshold tail with coefficient
\(c\ell r^{-1-\sigma}\), conditional on any genuine incoming
history. This is the proof-level forcing-window statement; it
does not need the longer sufficient terminal-age condition used
when WPD states all scales simultaneously from a prescribed origin.

RDP's condition
\(\epsilon\ell^{\sigma/(1+\sigma)}\le t_*\) guarantees
\(t-h_r\ge0\) for every retained \(t,r\). Multiplying the conditional
inequality by \(H_{t-h_r}\), which is known at that actual time,
is legitimate. The future row remains the full original row.
All test directions and centers are deterministic parameters once
\((t,y)\) is fixed. Countable approximation supplies the common
measurable version for Borel output-dependent choices.

Subtracting the actual terminal-alive population removes only
\[
 q_r(t,y)=E[1_{\{t-h_r<\tau\le t\}}
                   w(V_t)g_\ell(y-X_t)] .
\]
The velocities and positions in this expression are the original
terminal future after the death, not new dynamics or the stop
phase. Positivity gives the exact RDP7 sign: the main density can
be reduced from the incoming-alive continuation to \(\rho_H\),
while the removed tail costs at most \(q_r\).

## RQA3. Recent deaths have precisely the required integrated cost

The observation integrates to one and \(w\le1\). For each realized
positive death time, the set of retained terminal times whose
preceding window contains that death has length at most \(h_r\).
Therefore
\[
 \int_{t_*}^{T}\!\!\int q_r(t,y)\,dy\,dt
    \le h_r P(\tau\le T).
\]
This calculation includes source-caused deaths, death-time atoms
and arbitrary dependence between the stop and the jumps.
Changing the strict/equality convention affects only time
endpoints. A death at zero contributes no later window, because
all incoming times are nonnegative.

Multiplication by \(2a^2r\) and integration in \(r\) is a valid
lower layer-cake bound for the clipped square. Its positive
coefficient is
\[
 \ell\int_{\ell^{1/(1+\sigma)}}^{r_*}r^{-\sigma}\,dr
                         \asymp\Psi_\sigma(\ell).
\]
Its negative contribution is bounded by
\[
 C\int r h_r p_d\,dr
          =C\epsilon\ell(r_*-\ell^{1/(1+\sigma)})p_d
          \le C\ell p_d .
\]
Every integrand used in these comparisons is nonnegative, so
Tonelli and restriction to an arbitrary Borel output set are
legal. This reconstructs RDP2 with the exact gain of one
observation scale over crude whole-population deletion.

## RQA4. Exceptional outputs, covariance and initial-color restrictions

The clipped loss is continuous in direction and center for each
posterior by bounded convergence, even without an unweighted
velocity moment. A countable dense family therefore gives a
measurable infimum. On the exceptional set choose a measurable
approximate minimizer with error a small multiple of
\(\Psi_\sigma(\ell)\). RDP2 then absorbs half its main term and
gives
\[
 \int_{\{D_H<c_0\Psi_\sigma(\ell)\}}\rho_H
           \le C\frac{\ell}{\Psi_\sigma(\ell)}p_d .
\]
Finite weighted second moments are automatic from
\(|v|^2w(v)\le1\). The minimum-eigenvalue direction and weighted
mean consequently turn the clipped-loss floor into the claimed
matrix covariance floor off this exceptional set.

The three exceptional-mass scales in RDP3 are correct:
\(O(p_d)\), \(O(p_d/\log(1/\ell))\), and
\(O(p_d\ell^{(\sigma-1)/(1+\sigma)})\).
They are spacetime-output WEIGHTED masses, not fixed-time
pointwise probability bounds.

An extra bounded nonnegative initial-history weight is known at
every restart and gives exactly the stated weighted death cost.
This includes an immutable initial color. It does not include
an arbitrary terminal selector or a moving BCM/age factor.

## RQA5. Retained limitation

The theorem proves a positive covariance interface for the
ordinary genuinely stopped laws, with the correct recent-death
chronology and no inverse fine-copy loss. It does not lower-bound
the total observed density or pay the multiplier \(2b_y/p\).

The actual positive-age PIG calculation,
`pairing_positive_age_inverse_density_multiplier.md`,
blob `4ef2049e643ca39c885daf604e546f4ff2c2dd6d`,
is compatible: it has even a fixed positive weighted covariance
floor while its inverse-density multiplier grows. No conclusion
about the missing nonlinear work/source pairing or EWR sign
follows automatically from the covariance estimate.
