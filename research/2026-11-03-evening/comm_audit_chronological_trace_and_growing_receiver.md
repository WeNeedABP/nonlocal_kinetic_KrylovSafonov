# Independent audit of chronological outgoing trace and growing receivers

Date: 2026-11-03. Auditor: `/root/communication2`.
Candidates read in full:

* `defect_chronological_gaussian_outgoing_trace.md`, frozen
  `0e11029ab85935b3b8cc5f8e5ab319a01b6ae4ba` (CGT), including the
  absolute-loss addition CGT17a.
* `defect_growing_receiver_ball_spatial_trace.md`, frozen
  `5c21d342bd6ff47b3630299a2bcce739583eb961` (GRB), including its
  compact-anchor tail refinement GRB4.

Verdict: **NO_GAP_FOUND** in the stated actual-law comparisons and
original-profile trace refinement. This is an independent mathematical
reconstruction, not formal verification. Neither result proves the
required cross-color overlap or the unrestricted target.

## 1. Conditional future control retains the actual filtration

Splitting velocity marks at a fixed multiple of `K h^(1/sigma)` gives
a conditional large-mark probability `C Lambda K^(-sigma)`. The
remaining compensated small-mark martingale has conditional bracket
`C Lambda h(K h^(1/sigma))^(2-sigma)`. Conditional Doob gives the
same probability bound after division by the squared threshold.
Evenness removes the finite-annulus truncation drift. No first moment
of large jumps, Markov selection, or lower bound is used.

Choose one structural K so the combined failure probability is at most
one half. Integrating the actual velocity increment pathwise then
controls `X_(t+h)-X_t-hV_t` by `K ell`, with
`ell=h^(1+1/sigma)`, on an event of conditional probability at least
one half given the full incoming filtration.

Both Gaussian translation formulas in CGT were checked by taking
their exact ratios. The lower formula has exponent
`|z+b|^2/(2r^2)-|b|^2/r^2`; the upper formula has exponent
`-|z-2b|^2/(4r^2)+|b|^2/(2r^2)`. Thus all variance factors and
constants in CGT5 and CGT18 are correct.

Apply the lower formula on the good event and integrate that event
conditionally. This gives the actual future observed density lower
bound CGT6, rather than a density assertion about the physical
endpoint. The immutable tag belongs to the incoming sigma field,
so multiplication by either tag indicator before averaging is legal.
An incoming measurable weight can likewise be retained on both sides.
The note correctly excludes an anticipatory success indicator from
this step.

## 2. One future posterior really works on both observations

For tagged densities, `H(u,v)=uv/(u+v)` is increasing and homogeneous.
Consequently the direction of CGT8 is correct: the risk of the narrower
incoming outgoing-position copy is bounded ABOVE by a fixed multiple
of the actual future spatial-copy risk. The deterministic time shift
is bijective, so exact time observation and the buffers in CGT9 survive
ordinary-time integration.

More strongly, density domination transfers the squared loss of the
same future posterior, not merely its optimal risk. Jensen after the
additional Gaussian averaging proves CGT15. At the current time,
`g_(ell/sqrt(2))<=2^(d/2)g_ell` proves CGT16 using that time's exact
posterior. Combining these two losses gives the displayed ballistic
finite difference of the one deterministic smooth readout. There is
no division by h in the proof, and the note expressly does not infer
a controlled transport derivative from this logarithmic error.

The added absolute-loss statement CGT17a was checked separately.
For a binary posterior b, its conditional absolute loss is exactly
`2b(1-b)`. Apply the SAME tagged-density domination to this nonnegative
loss, and then average the posterior to form F_ell. This proves
absolute incoming error at most `2 c_*^(-1) R_ell(t+h)` and absolute
current error at most `2^(1+d/2) R_ell(t)`. The triangle inequality
gives the stated ballistic L1 consistency at the same rate. No square
root, changed predictor, or new population is required. This argument
uses the binary-linearity fact already present in CPT's terminal
readout identity and does not alter CGT's h-normalization limitation.

For any bounded ideal shift, the upper translation estimate first
dominates its observed kernel by a centered Gaussian of width
`sqrt(2) ell`. The actual future copy of width `2ell` dominates that
centered Gaussian by the already proved conditional lower estimate.
The two comparisons therefore combine in the stated direction in
CGT20, even if the ideal shift depends on the incoming history. No
independence of its mark from the tag is needed for this upper bound.

The two-mark ideal displacement has size at most ell, so it is a
valid instance. This proves a trace for that ideal channel on ordinary
incoming occupation; it does not identify the actual future with that
channel. RWT's separate actual/ideal selected-population comparison
is consequently not erased or silently imported.

## 3. The growing receiver cancellation and optimization are exact

The complete inherited OLU source
`../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
frozen `dff516979027fa63cb85d0d789f7e5fd17514f06`, was independently
read in full for this audit. Its capped LINEAR receiver estimate
retains the original unclipped martingale and genuine overshoots.

For `|v|<=R`, `y in B_R`, the fixed channel density is at least
`c R^(-d-sigma)`, while the common receiver averaging density is
`C R^(-d)`. Hence the comparison costs `C R^sigma`, not
`C R^(d+sigma)`. Since the label is binary and the field lies in
`[0,1]`, absolute wrong-color error commutes with the receiver
average exactly. This proves GRB6 from the capped receiver input.

The averaging operation preserves the sharp spatial modulus with its
same `1+O(alpha)` coefficient. At threshold
`epsilon=alpha s/(16q)`, the two opposite level sets have separation
at least `exp(-qC_1-s/4)`. The displayed logarithmic inequalities and
the range `alpha s<=q` justify this uniformly. The nearest-set
classifier sees only exact time and noisy position; its count cap and
velocity cutoff are paid only through their unconditional bad masses.
Thus no posterior or physical law is changed by either localization.

Balancing `R^sigma(n+1)/s` against `R^(-beta)` gives
`R=(s/(n+1))^(1/(sigma+beta))` when this exceeds one. The inherited
count choice `n(s)=O(log s/loglog s)` pays its genuine count tail.
The resulting exponent is exactly `beta/(sigma+beta)`. It improves
OLU's exponent while retaining dimension in the constants and all
its normalized-profile hypotheses.

## 4. The actual compact-anchor family has the claimed square-root rate

For this extension the complete DSC source
`../../direct_same_time_contact_overlap_reduction_20261027a.md`,
frozen `05030514477db8193b9b0181d14d1831ad114ec6`, was read directly.
DSC3.2 uses the SAME uniform initial velocity probability on one fixed
compact receiving annulus for the two spatial anchor populations.
That law is a permitted prescribed initial law in MRP1.3. Thus the
stronger hypothesis `|V_0|<=R_0` is genuinely available for the
specific sharp-target family, although not for every law satisfying
only MRP's beta-moment interface.

With that initial bound, splitting actual marks at R/4 and applying
the same conditional martingale maximum argument gives
`P(sup_(t<=T_*)|V_t|>R)<=C_* R^(-sigma)` for large R. The large marks
cost their probability of occurrence, not their first absolute
moment. The truncated martingale is square integrable. Thus no
sigma-th velocity moment, or moment at the tail endpoint, has been
smuggled into the argument.

Replacing the tail term in GRB9 by this genuine bound and balancing
`R^sigma(n+1)/s` with `R^(-sigma)` gives
`R^(2sigma)=s/(n+1)`. The resulting rate is exactly
`C_* sqrt(L(s)/s)`, with the same actual count cap, observation
population and range `alpha s<=1+sigma`. The refinement is valid
for every fixed target order `0<sigma<2` and every d, with structural
constants depending on the fixed receiving annulus as stated.

## 5. What remains unpaid

The chronological estimate uses only the stable UPPER bound. It
therefore cannot by itself manufacture communication from the lower
row. The growing receiver estimate uses the actual lower channel,
but only to preserve label readability after a small spatial copy.
Neither gives a positive common component of the two colors, a
Lebesgue density for the physical endpoint, or an iteration through
copied sources treated as unchanged actual sources. Those limitations
match the statements being audited.
