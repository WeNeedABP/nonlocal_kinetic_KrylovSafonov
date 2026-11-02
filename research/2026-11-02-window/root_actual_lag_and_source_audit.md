# Independent audit of the actual lag and source comparisons

Date: 2026-11-02. Reviewer: `/root`.
Status: NO_GAP_FOUND in the stated actual-source, bounded-clock and
moment scopes. The exact unrestricted target remains unresolved.

## Frozen principal inputs

| Note | Git blob reviewed |
| --- | --- |
| `current_small_mark_completion_concentration.md` (FTC) | `d15b87dee21c3c77af26452736516fc0854db66d` |
| `current_focal_age_source_concentration.md` (FAC) | `ff1c6f1c0b2183a4f37258ae77214510db2e70c7` |
| `current_actual_lag_tilted_heat_payment.md` (TLH) | `6f56fb842676fa20e0e62bcf0258cc9509cdaca6` |
| `current_fine_physical_recursion_with_young_debt.md` (FPR1--6) | `acf89ac8b6be989d083f688777a620e149387fb1` |
| `current_observation_creates_binary_heat_loss.md` (OBL) | `136c1ded8351e6ebf5598c1b659056f82c669773` |

FPR7 was subsequently appended in response to the review clarification
below; its argument is reconstructed here. The audit retains the
inherited PWT, LAM, PRV and TSO actual-source conventions. It does not
re-audit their entire earlier chains.

## 1. Small-mark completion and focal concentration

FTC adds an independent compound-Poisson tail to the original process.
The enlarged predictable row retains the original hidden path and has
a full stable floor. On the independent no-added-jump event the paths
agree exactly. Its probability is exp(-q_M t), so dividing the completed
PTC bound by this probability gives the original concentration bound
with a MULTIPLICATIVE constant. No additive error, first tail moment,
new source, or independence of the original residual from its source
mark is used. A stopped law that loses the small-mark floor still needs
the explicitly retained localization.

For FAC the postbirth good-velocity event bounds the error in
X_(r+u)+a V_(r+u) by (u+a) times the velocity-increment bound. Its source
mark therefore spreads the focal coordinate at scale u+a. The PTC
operational clock is comparable to u(u+a)^sigma for a>=0. Combining
the upper-activity source estimate with that clock gives the displayed
power gamma, uniformly on the fixed available horizon. Integrating the
exact correction kernel d=q-p, comparable to ell/[H(u+ell)^2], gives
the C/H focal concentration for b. The logarithmic cohorts retain the
stated extra factor 1+log(1+a/ell). These are upper concentration
estimates, not conditional fiber density or Fisher estimates.

## 2. The invalid observation shortcut is explicitly removed

OBL's two spatial atoms have different n:b ratios. After velocity blur
alone each spatial fiber has constant ratio, hence zero vertical binary
heat loss. A common spatial Gaussian blur mixes the two fibers and
creates a velocity-dependent ratio with positive loss. The channels
commute. Thus contraction of binary ENTROPY VALUES does not imply
contraction of their heat-loss difference under another observation.
The discarded native-to-observed comparison cannot be used downstream.

The direct rational/Student velocity-score bound in RHM remains valid:
both numerator and denominator scores are uniformly bounded at fixed
R, even after common Gaussian convolution. It pays the vertical
increment directly, independently of the false shortcut.

## 3. TLH's signed chronology and all subtraction signs

At fixed current s the true past cohort decreases with terminal lag:
n_l'=-D_l, while b_l'=D_l and q=n_l+b_l is fixed. For the convex
homogeneous binary entropy C0, differentiation therefore gives

    partial_l E C0 = E integral D_l log(b_l/n_l)-L_tilt,C.

The upper ratio b_l<=C n_l controls the POSITIVE part of the transfer;
the proof does not bound its negative part by that constant. Both lag
faces have magnitude O((1+log H)/H). Keeping them yields the stated
averaged tilted-loss bound, uniformly in fine spatial blur. Nonnegative
heat loss and fixed-mark convergence justify clock exhaustion by
Fatou; observation-loss monotonicity is not assumed.

I checked the death order separately. Up to H, its difference has
positive density a(1-exp(-al)) on [1,1/ell] and negative density
-a exp(-al) above 1/ell. Its total integral is nonnegative because
(ell^(-2)-1)/2>=1/l^2>=exp(-l)(1+l)/l^2 on the stated strip.
Multiplication by the decreasing exp(-au) preserves the sign. Hence
the actual coarse death dominates the actual shifted-past death.

In the physical-balance subtraction, solving for past minus coarse
current gives PLUS the tilted-heat difference and PLUS the death
difference. The former has precisely RHM/TLH's paid orientation; the
latter is nonpositive. The old-source difference is also favorable.
The remaining receiving-source term is O(1/(H ell)) by the actual
source domination. The entropy defect is paired only with the
physical-time derivative or its two faces, not divided by ell.

The attenuation perspective psi(theta r)-theta psi(r) is concave.
Its tilted heat loss, death difference, and old-source contribution
have the favorable signs claimed in TLH6. Thus the final signed
past-minus-theta-coarse comparison is correctly

    C [1+(1+log H)/(H ell)].

This pays a comparison of actual currents, not an individual fine
current or a change of observation family.

## 4. FPR: the future source is order one and the remaining term is exact

At fixed terminal time the actual past weight has no age death. At
fixed current time it has derivative -D_l. These two facts give FPR5--7
and the two equivalent expressions for Y. The test pairing
(-chi' w+chi w')A is exactly partial_s at fixed terminal t. FPR11's
tilted heat has the opposite orientation to TLH's small correction;
it cannot be dropped by citing TLH8.

The future Doob weight is a conditional RUNNING source reward. Its
terminal derivative is the endpoint k_h(0)M_s(t) plus the integral of
k_h', and its current-time derivative contains the negative boundary
k_h(t-s)g_s plus the same Hilbert source martingale. The actual past
birth cancels that boundary. The formulas retain the original full
clock conditioning and do not freeze a new future law.

Conditional Jensen and ordinary L1 time-translation continuity of the
bounded actual rate g show

    R_s^(s+l) -> (1-theta) g_s

in the displayed integrated L1 sense, uniformly on the comparable lag
strip. This has no algebraic rate. In particular the future addition
is generally order ONE and is not TLH's O(1/H) population.
Recombining the two Doob comparisons cancels all Doob, Palm and state
response terms and returns the same physical identity. It does not
remove its young-age term.

## 5. Review clarification: a crude Y bound exists but does not close

The actual caps give n_[h]<=k_h(0)m and mass(n_[h])<=C. Hence
A<=F_[h]<=C H. Also mass(D_[h])<=C/(hH), so
integral D_[h] log(1+n_[h]/m)<=C/h. Source domination pays the
receiving term with the same or smaller budget. Thus a smooth lag
test with ||w'||_1<=C/ell gives

    |Y_(h,ell)|<=C[H/ell+1/h]<=C_theta/h.

It would be inaccurate to describe Y as having no upper estimate at
all. What remains missing is a closing gain. These are LOGARITHMIC-AGE
currents, with exact mixed death D_[h], not the exponential-age
F_[h]/h in FSC. The crude estimate can allow entropy of order H.
Moreover a full-Gram estimate at the diagonal lag ell=h^theta does not
replace FSC's vanishing observation/lag limit at EACH fixed h. The
graph/source visibility has no quantitative rate permitting that
exchange of limits. FPR7 records both qualifications explicitly.

Finally, WSC's weighted pressure bound concerns actual source--crossing
pairs. A generic recent-age label has secants divided by V-V', unlike
a Lipschitz velocity entropy. Its identification with a paid Student
current is a new mathematical obligation, not a consequence of this
audit.
