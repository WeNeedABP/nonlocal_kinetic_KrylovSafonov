# Independent audit of the full-phase microcell transfer calibration

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Candidate: `copy_full_phase_vertical_transfer_microcell_calibration.md`,
Git blob `b73886bc3b500f17ebb2c31b98f0cacdeade33a8`.
Verdict: **NO_GAP_FOUND** in MVC1--6 in its stated frozen-observation
scope. This receipt does not certify an actual kinetic counterexample or
an original sharp-profile/source-budget realization.

## Reconstructed checks

1. **The copy and its tails are the stated ones.** The map
   `(r,w)->(-rw,w)` has absolute Jacobian `|w|`. On its wedge the phase
   Levy density is `c(1+x/v)|v|^(-2-sigma)`, bounded above by
   `C|(x,v)|^(-2-sigma)`. The positive slope interval gives a characteristic
   exponent bounded below by `c0|xi|^sigma`. Splitting at unit phase radius
   leaves a Schwartz bounded-jump density and an integrable large-jump
   density dominated by the convolution-stable power profile. The
   compound-Poisson expansion therefore proves the asserted joint upper
   tail. The relative derivative transfer only uses the already paid
   additive-copy score on a fixed extracted slope interval. The projected
   amplitude is `c integral_0^1(1-r)^(1+sigma)dr=c/(sigma+2)`.

2. **The global risk estimate retains the cell displacement.** In the
   rare middle sector the output is `X+h(2I-1+G_x+G_v)`, so the half-cell
   classifier error is bounded by the boundary-strip length
   `C min(1,n h(1+|G_x+G_v|))`. The stated spare stable moment yields
   MVC3.1. The two regimes `S=log(1/h)<=log n` and `S>log n` give the
   uniform logarithmic rate with the claimed exponent.

3. **The debit compares one fixed latent shear.** Revealing the sector
   in both experiments bounds the unrevealed debit by the rare-sector
   debit plus the coarse sector-classification error. The latter is
   `O(h^delta)`. The middle-sector centered numerator splits into a
   translated uniform-box difference, with L1 norm `O(h)`, and two
   oscillatory convolutions. The cell primitive has size `O(1/n)` and
   zero endpoints, so integration by parts gives `O(1/(n h))`. The
   elementary perspective bound converts that L1 numerator estimate to
   the fine centered information. This proves MVC4.1 without identifying
   a shear change with an amplitude debit. In logarithmic coordinates
   the two cell-error terms are exponential tails on either side of
   `S=log n`; their weighted integrals yield MVC4.2 for every `eta<beta`.

4. **The full-phase asymptotic is uniform on the whole displayed band.**
   The rare-sector density is `epsilon_n/8` times the spatial integral
   over the box, and each half-cell contributes its factor one half.
   Thus the limits are exactly `r_v(v-1)/16` and `r_v(v+1)/16` after
   division by `epsilon_n`. Box truncation costs `O(h^(1+sigma))`.
   Oscillatory averaging costs `O(1/(n h))`, uniformly on compact
   velocity sets. Each outer atom contributes `O(h^(1+sigma))` to the
   unnormalized density. The upper band endpoint makes its ratio to
   `epsilon_n` at most `O(epsilon_n)`, while the lower endpoint makes
   `1/(n h)<=n^(-1/2)`. All errors therefore vanish uniformly as claimed.

5. **The positive energy lower bound uses a fixed, legal mark interval.**
   The limiting posterior cannot be constant: a constant ratio of the
   two translates would have ratio one after integration and would make
   the positive integrable stable density periodic. Choose two compact
   velocity intervals where its values differ, and one compact mark
   interval separated from zero connecting them. Uniform convergence
   then bounds the copied posterior difference below and the density
   below by `c epsilon_n`. This supplies MVC5.2 using only positive
   stable mark mass. The band has logarithmic length asymptotic to
   `(1/2)log n`, so its vertical energy budget diverges like
   `(log n)^(1-beta)`.

6. **The exclusions in MVC6 are necessary and are retained.** The prior
   is compact and the bit is exactly spatially measurable, but there is
   no evolving full-row law with the required persistent marginals.
   Nor is an original sharp U with its O(alpha) martingale/source budget
   supplied. Pairing neighboring half-cells verifies the stated lower
   fidelity cost for a spatial-only sharp-alpha approximation. The
   velocity-encoding remark is an example of a possible additional
   cost, not an asserted universal lower bound for every sharp profile.

The result therefore rules out precisely the static transfer based on
the listed risk, moment and projected-debit inputs. Actual chronological
source fidelity or original-profile information could still provide the
missing full-phase transfer.
