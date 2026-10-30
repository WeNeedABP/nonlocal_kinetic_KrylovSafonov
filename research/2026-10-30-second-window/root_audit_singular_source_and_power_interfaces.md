# Independent audit of the singular-source and finite-matrix interfaces

Date: 2026-10-30. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the auxiliary scopes listed below.**
The spatial production/observation limit remains open. This is a scoped
mathematical reconstruction, not formal verification or a target solution.

## Frozen reviewed versions

| Candidate | Git blob |
|---|---|
| FLC `geometry_fixed_source_log_cancellation_obstruction.md` | `f594efa373bed1d52b6efa244a166b6ae9cda196` |
| RSC `geometry_recent_coverage_on_retained_source_set.md` | `13693866263f70adaa413cbc21f8f6d9e14ed5f1` |
| CSV `geometry_compact_source_entropy_vanishing.md` | `a7684e1b957404776ea43553c53cbfdb0067de74` |
| TSE `age_transverse_source_linear_escape.md` | `b91e31ae31e83f6eafd7db70bee6a8b3f3575cb4` |
| CEP `age_conditional_entropy_positive_current.md` | `6260b0d4883601f40748f32ad2277bac1ed2f1e9` |
| NCT `age_negative_conditional_current_trace.md` | `26fc32a53c5dba3a955eb77befef04977cf0c04a` |
| SMR `flux_small_mark_matrix_entropy_reduction.md` | `7ff14ed2226a827b81cd874b761d5b66d2e3f97a` |
| PCH `age_power_coefficient_heat_potentials.md` | `6c2655ba1fcf8a13ef59bfcd09a990a66c2e76c0` |

All candidates were read completely. Root's HSC and PCE have separate
independent audits by the flux and geometry workers respectively; this
file does not substitute a self-audit for those reconstructions.

## 1. FLC: the unconditional source cancellation is actually false

The inherited HPS shell-resonance argument was reread in full. Its
high-frequency tests force every finite-source forward occupation to
be purely singular; the actual-law construction and its bounded-jump
domination supply the law used by FLC. The fixed compact receiving
source is absolutely continuous in velocity and has nonzero mass.
The original and 2-W occupations remain singular after the bounded
change of law.

The exact recent weight `(W_(t-h)-W_t)/h` has the stated positive
uniform mass on an interior strip and converges weakly to the receiving
source. Every vanishing velocity observation preserves that weak pair
limit. Relative-entropy lower semicontinuity therefore forces the
observed PHASE entropy to diverge, while the recent cap bounds it by
`C+C log(1/h)`. OCE's collision bound, the favorable common scale
derivative, and the exact bounded base terms yield FLC5.2. Integrating
it produces the claimed superlogarithmic signed source production.

The finite-scale chain rule can be justified after time regularization:
positive velocity convolution gives integrable forward generator
derivatives, and the paid moments and positive observed masses control
the logarithmic tests. The example disproves a separate bound on the
conditional source term. It does not disprove the full conditional-
velocity subtraction, the spatial-hyperplane HSC argument, or the target.

## 2. RSC: actual infinite activity repairs the recent-mass ambiguity

The mask `1_S(t,X_t)` is predictable because X is continuous and adapted.
On every rational interval the annular compensated count has variance
bounded by `C epsilon^(-sigma)`. Multiplication by epsilon^sigma and a
geometric cutoff sequence give the stated almost sure convergence by
Chebyshev and Borel--Cantelli. Positive predictable S-time therefore
forces infinitely many actual small jumps based in S.

At almost every current S-time on each path, every preceding interval
has positive S-time by the one-sided density theorem. The independent
fresh-mark product has strictly positive factors, since the sum of
mark probabilities is finite almost surely. The conditional recent
weight is consequently positive at these current points. Integrating
this conditional weight proves exactly the spacetime equivalence in
RSC1.2. It does not assert a selected jump on each marked realization,
positivity at every deterministic time, or a quantitative lower ratio.

Thus in d=1 the old/recent common-delta conditional law is legitimate
on the retained source carrier for this full channel. The later
transverse subsource excludes small-normal marks and correctly does
NOT inherit this positivity statement.

## 3. CSV and TSE: the fixed source is now paid more strongly

On a compact Lusin carrier E the affine velocity graph is closed.
The recent measures are supported on that graph whenever their base
belongs to E, whereas the newborn source gives that graph zero mass.
The weak source limit, tightness and Portmanteau prove `N_h(E)->0`.
The argument controls the FIXED E, not shrinking neighborhoods of E.

CSV's exponential envelope uses three Holder factors of exponent three.
For theta=`1/[12(d+3)]`, these require only a source half velocity
moment, an old half velocity moment via conditional Jensen, and an
inverse half normal-distance moment. The receiving normal density
bound pays the last one. Cauchy--Schwarz and `lambda0<=A0 m` then give
the exact positive birth bound `C N_h(E)^theta`. The full logarithm
has a finite positive part and may have value minus infinity; the
candidate retains finite lower logarithmic truncations before any
chain-rule use. The same envelope gives the small-power birth bound
used in PCE/TSE.

TSE's source is a genuine restriction of the marked births: the old
incoming velocity is bounded, the base belongs to E, and the receiving
increment has a fixed normal component at least delta. Normalization
of the two receiving caps has a uniform positive mass on the unit
sphere. A fixed ball inside a cap proves the uniform full-rank moment
matrix, including its weighted zeroth component.

The conditional stable maximal estimate is valid after each actual
birth stopping time. On its good small-increment event, continuity of
the normal and offset on E makes occupation of E contradict the
transverse receiving velocity. The candidate correctly uses occupation
domination and source/age Fubini here, rather than asserting a trace at
every hitting time. The bad-event probability is `C h delta^(-sigma)`.
Thus `N_h(E)<=C h` for this FIXED source, and its positive logarithmic
birth term is `O(h^theta)` while the p-power birth term is
`O(h^(p-1))`. Both divided-by-age terms are integrable. The whole
denominator equation and fixed-order base-observation limit remain.

## 4. CEP and NCT: a positive current does not give the missing trace

Expanding the phase and base Shannon fluxes proves CEP's nonnegative
conditional entropy density `e=N a Phi(b/a)` and its displayed-velocity
current plus the exact centered-noise error. In the latter estimate,
conditioning r0 onto the observation BEFORE bounding logarithms gives
`int m r log^2r<=4B/e^2+L log^2M`. Together with `r0^2<=M r0`, this
pays the stated cap-and-noise estimate. At the natural IMO scale its
error divided by age is integrable because `1/sigma-1/2>0`.

Finite old second velocity moment is a sufficient condition for the
separate log-weighted fluxes; the candidate explicitly includes it.
Gaussian integration by parts cancels its extra flux exactly. For IMO,
the Stein identity gives `tau_R p_R=R^2 C_R`; the resolvent identity
and the alternative Cauchy formula follow with the stated constants.

NCT was checked directly. Both finite populations are free transports
of their displayed initial measures. In the local tube, the right-side
conditional flux is `F_R=D_R-c_R`, with
`c_R=(1/4)int(p1-p0)^2/(p1+p0)>0`. The interface moves at speed one,
so its divergence is `(F_R-D_R)delta_S=-c_R delta_S`. This remains
negative even though the current is a positive kinetic entropy current
for Gaussian observation and vanishes on S as a measure. The missing
stable lower bound and actual recent source are explicitly essential
scope restrictions; this is a counterdiagnostic to a bare trace sign.

## 5. SMR and PCH: finite matrices are available, spatial payment is not

Even fourth-order Taylor expansion of the observed kernel proves SMR's
exact small-mark diffusion and error. The radial quadratic integral
has coefficient `|S^(d-1)|/[2d(2-sigma)]`; the fourth-order remainder
has size `C delta^(4-sigma)R^(-sigma)` relative to the SAME observed
population. Both error measures have zero velocity mass. In entropy,
`r Phi'-Phi<=C r` gives the logarithmic error bound, and the power
coefficients sum to `2p-1`. The remaining positive tail row retains its
common-row dissipation. Its upper entropy cost can be bounded
independently of delta by integrating the small-mark quadratic bound
from delta R to R. The age absorption with fixed small delta is valid.

For PCH, the recent coefficient potential is the degree-one perspective
of `|g|^2 f^(p-2)`. Expanding its Hessian gives the two stated squares
and the lower gradient coefficient `2(2-p)/p`. The direct old quadratic
has the claimed negative Hessian determinant. Both the inverse-barrier
replacement and the small quadratic perturbation of H_p have the
displayed convex Hessians on their stated coefficient cones. The old
gradient coercivity has a factor p-1, so dividing by it can cancel the
small factor in the physical error. The candidate explicitly preserves
that limitation. Its controlled-indefinite excess exchanges this for
a small endpoint plus a relative-Fisher debit, without calling the
excess heat-monotone.

The physical relative-power diffusion formula was independently
rederived by first expanding the Hessian of log(n/m), then using
`grad log H_p=grad log m+p grad log(n/m)`. It gives precisely PCH13;
the velocity score bounds pay PCH14. No spatial score is thereby paid.

The exact IMO transport current remains `y m_R+R^2 grad m_C`, as all
three notes state. Finite coefficient matrices, absorbable collision
errors, and convex auxiliary potentials do not by themselves remove
this current or justify a joint source/observation limit. That is still
the load-bearing mathematical obligation.
