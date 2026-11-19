# Independent audit of SMU32

Date: 19 November 2026 UTC. Reviewer: `/root/alternative`.
Source: `../notes/native_smoothed_union_actual_law_and_color_retention.md`.
Frozen blob: `c1d97f510f7fe31d10399f2513826c2fcfb706b6`.
Verdict: **NO_GAP_FOUND** in the native actual-law construction,
averaged original-gap budget, and fixed-metric active-color retention.
The common-mass and original-contact communication gate remains open.

The complete SMU32 and SDE32 (`1a0d1f018dca1e6deb955d016ff10a3530c8b92e`)
sources were read. UGL32 and ZBU32 were previously read completely
and their relevant source/gap passages were reread in this review.
SCM32 is this reviewer's own derivation and has separately received
the root audit `b85deb6a17d4b027383d2f2bddc53d74fecb82c0`; this
audit does not present a second self-audit of SCM's Jensen estimate.
It checks the new native instantiation and averaged color claims.

## 1. Pure-envelope source and convolution premises

At a differentiability point, the compatible envelope identity gives
TU=T h_i at every active original contact. Pairing the full receivers,
delta^2 h_i=a+G_w+G_-w. With q_*=m-r_*sign(a), the original ellipticity
margin gives

    TU+P^-U <=A_j-(lambda/4)A_U
                          -(lambda/2)int(G_w+G_-w)nu.

Since A_h<=A_U+int(G_w+G_-w)nu, this dominates the two lambda/8
curvature terms in SMU2. The original k_j is unchanged in this
calculation; no chosen auxiliary row replaces the original PDE.

The compact active-contact graph and continuity of the full original
A_h allow a Borel cost-minimizing contact. The resulting minimum is
lower semicontinuous. Finite-annulus A_U is continuous and its
monotone full limit is lower semicontinuous. At the fixed classical
stage, phase semiconcavity and local Lipschitz bounds are uniform on
compact time strips, giving a locally finite Hessian measure and
the stated small-mark L1 difference bound. Subcritical full tails
make all convolution interchanges legitimate. The source implies
local integrability of the nonnegative residue as well. Thus SCM's
source premise really is supplied, including possible negative
operator infinities on a Lebesgue-null cusp set.

The phase convolution makes the source valid at every phase for
almost every physical time. More explicitly, at a fixed classical
stage U is locally Lipschitz in time, and the compact phase
convolution gives a time derivative which is continuous in phase
outside one time-null set. The averaged residue is continuous in
phase for almost every time. An almost-everywhere phase inequality
therefore extends to all phases at those times. This is stronger
than an unpriced Lp source error on a possibly singular occupation.

## 2. Actual law, slow clock, full tails and class D

The translated centers differ from their base centers by a fixed
Euclidean amount once the metric, eta and time buffer are fixed.
The ZBU zero-penalty competitor and quadratic coercivity then put
EVERY translated contact in the original R_j source box for large
j. It is not enough to check only the selected minimum-cost contact;
the written argument correctly checks the full contact set.

The smoothed q_V is continuous in time and phase at each nonzero
mark. At a fixed classical stage V has locally bounded phase
Hessians and is locally absolutely continuous in time. The finite
annulus free-flight construction, with the WHOLE physical generator
multiplied by chi, therefore has the actual V chain rule. If N is
the exceptional null set of physical times, an increasing absolutely
continuous clock Theta satisfies int chi 1_N(Theta) ds=0; on a flat
clock interval chi=0. Thus the exceptional-time qualification does
not reintroduce an a.e.-to-path gap.

Removing an inner annulus changes the V generator by at most
C_K r_small^(2-sigma). The upper-row moment estimates give
tightness and exclude a new Brownian component. Continuity of the
full compact-test generator identifies the full compensator. The
averaged residue is jointly lower semicontinuous by nonnegativity
and Fatou under the compact translation kernel. Its conditional
source contribution passes in the favorable direction. The positive
sublinear source is continuous and has smaller growth than V, so
the same spare stable moment supplies its uniform integrability.

The conditional source, not merely an unconditional formal drift,
survives the monotone-class passage. Values of V at bounded stops
are uniformly integrable by subcritical growth; the positive source
integral is integrable, and the nonnegative accumulated residue is
dominated by its integrable terminal value. These facts give the
stated class-D source supermartingale and justify optional stopping
at the honest original-domain exit. The true postvalue at a velocity
overshoot is retained.

The growing-box exit estimate uses the same ZBU spare-moment split:
the global cutoff term costs M_j times the exit probability, and
the remaining small-power growth costs the alpha and 2alpha powers
of the path supremum. With 2alpha<beta_mom all displayed powers
of R_j are negative. Compact compatible translations add no growing
j-dependent displacement. Midpoint continuation is made only after
that literal exit, without extending the source there.

## 3. Low color across all translation offsets

For V<=H, the square-root Lipschitz bound between any two offsets
and the reverse L2 triangle inequality give U(tau_e z)<=H_tilde
for EVERY supported offset, not merely almost every one. Each
original contact has its own field value and shifted-center penalty
at most H_tilde. The metric triangle inequality increases its
penalty from the unshifted center to at most H_hat. Its field value
remains at most H_tilde<=H_hat; no assertion that it minimizes at
the unshifted center is needed.

The ZBU unit-modulus/complementary-barrier comparison applies to
ANY such two original candidates. It forbids opposite colors across
different offsets when gamma_(alpha,j)>0. This proves V=V_i on
the low sublevel. Applying the same argument to the two separate
averages shows that at most one V_i is low. Continuity of V_i then
gives a measurable low-color decoder whose continuous change must
pass through high height. The reasoning does not replace V by
min(V_0,V_1) away from that sublevel.

## 4. Exact averaged receiving gaps and actual flips

At each offset the selected original contact realizes the ell
residue already paid in the source. Its literal receiver at mark w
keeps the same penalty at the translated postjump center. Averaging
the exact full receiver identity gives

    int Gbar nu <=(1/2)average(A_h+A_U).

The actual q_V is bounded above by q_+, so compensation against its
OWN sending law and SMU6 gives SMU13 with C_gap=4q_+/lambda. The
full exit-causing mark is included in this positive gap budget.

For a LIVE low-to-low flip, fix the SAME offset before and after
the actual physical jump. Both shifted envelope heights are at
most H_tilde. The literal old-contact receiver and any new-contact
candidate have penalties at most H_tilde at one translated
postjump center. ZBU's original complementary-gap computation
therefore gives G_e>=gamma_(alpha,j), uniformly in e. Averaging
retains this lower bound. No independently refitted receiver or
different offset after the jump has been used.

The flip comparison is used before the original-domain exit;
an exit-causing jump whose postcenter is no longer source valid
is covered by the separately added actual exit probability. Its
positive gap is nevertheless still present in the source budget.

At the initial own anchor, the original own-field competitor gives
V_I<=2delta_j/alpha+eta^2, stronger than a generic triangle bound.
Uniqueness of the low V_i makes the initial low color exactly I.
The height-hit optional stopping and full averaged gap count give
SMU16 with no omitted initial mismatch or color-relabeling event.
The retained color is an active original-contact color, as stated;
raw original-profile fidelity at the unshifted center is not proved.

## 5. Source scale and entropy-interface scope

The scalar Bihari bound and W_j(T) have the correct source terms.
After fixing H,L and a metric, taking eta^2<=T and C_eta<=1 makes
y0_j<=T+o_j and a_j structurally bounded. Since T<=1,
T<=T^(1-theta), the Bihari expression is at most C T after the
classical limit, and W_j(T)<=C T as claimed. No metric-dependent
running source is hidden in this statement; the metric instead
forces eta to be small.

The displayed comparable choices give log A_Q^*=O_sigma(L+log H)
and log(1/eta)=O_sigma(L+log H+log(1/T)). The SDE square-Dini
calculation therefore has the stated logarithmic metric cost.
Its full EAD conclusion is a separate inherited entropy theorem,
not a phase kernel lower bound or a common original-contact
component. The actual averaged original curvature/material work
in SMU17 follows directly from the original h_i,j identity and
the already paid averaged residue.

The note correctly leaves the comparison of communication mass
with O(T/H+T/gamma_*) open. No mathematical revision is requested.

## Final clarified source version

I read the strictly pre-exit clarification in SMU14/16 and verified
the final source blob `9f224af52845aed9e6755efef01dd6abc2fea4f3`.
It requires s<tau_j with both centers live for the sharp gap
comparison, retains the complete exit gap in SMU13, and states the
high-height and live-flip events separately in SMU16. This exactly
matches Section 4 of the present audit. The NO_GAP_FOUND verdict
is bound to these final clarified bytes as well as the original
formulas checked above.
