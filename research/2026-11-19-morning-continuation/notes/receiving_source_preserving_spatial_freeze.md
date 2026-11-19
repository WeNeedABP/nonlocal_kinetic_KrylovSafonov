# SXF32: original-contact source payment under a nearby spatial freeze

Date: 2026-11-19 UTC. Author: `/root/receiving`.
Status: complete auxiliary pointwise estimate and an actual finite-interlacing law construction; independent audit requested. The order range is 0 < sigma < 1. This is a new source certificate for a changed, explicitly specified law. It is not a comparison with the unchanged union law, and it does not close the native communication parameters.

## 1. Exact inputs, frozen row, and scope

Use the compatible nonnegative union envelope U of UGL32,
blob `5c721217102b734b832735f360707121a55f0c78`, and the fractional selector and square-root metric estimate of FSR32, blob `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`. Both complete sources were reread.

The original fields h_i are globally nonnegative, have the original small-power receiving growth p < min(1,sigma), and satisfy at every valid original sender

(T + L_(k_i)) h_i <= A - R_i,     lambda <= k_i <= Lambda.

All rows are increment-even. The paired generator convention is L_k f = (1/2) integral k delta_w^2 f nu(dw), with nu(dw) = |w|^(-d-sigma) dw. Every original receiving value remains the original h_i at the full velocity receiver.

Write

Q_t(x,c;y,v) = |x-y-(t-T_*)(c-v)|^2/(2 delta) + b |c-v|^2,

D = 1/(2 delta),     A_Q = b + S^2/(2 delta),     S = sup |t-T_*|.

The envelope satisfies globally, at the same physical time,

|sqrt(U(z')) - sqrt(U(z))| <= sqrt(Q_t(z'-z)),             (SXF1)

and delta_w^2 U <= 2 A_Q |w|^2 for vertical marks.

Fix

0 < sigma < 1,     sigma < kappa < 2-sigma,
beta = 2-kappa-sigma > 0,     0 < epsilon <= 1.

Let xbar(t) be one deterministic continuous spatial path. Define the full position-independent row

qbar(t,c,w) = m - (Lambda/2) B_w /
                    sqrt(B_w^2 + epsilon^2 r_kappa(w)^2),

m = (Lambda+lambda)/2,     r_kappa(w) = min(|w|^kappa,1),
B_w = delta_w^2 U(t,xbar(t),c).                          (SXF2)

Thus lambda/2 <= qbar <= Lambda+lambda/2, with the same full stable tails. No original source inequality is assumed at the frozen point xbar(t): the source is used only at the actual true contacts.

The estimate below holds at actual centers z=(x,c) satisfying

U(t,z) <= H,     |x-xbar(t)| <= r <= 1,                  (SXF3)

whose original contacts belong to the original source region. The radius r is chosen small enough to satisfy the explicit outer-tail absorption condition in Section 4.

## 2. The scalar estimate keeps the extremal curvature margin

For real A_w, B_w and s>0, put f_s(B_w) = B_w/sqrt(B_w^2+s^2). The elementary inequalities

|A_w| - A_w f_s(B_w)
 <= |B_w| - B_w^2/sqrt(B_w^2+s^2) + 2|A_w-B_w|
 <= 2s + |A_w-B_w|^2/s

give

qbar A_w <= m A_w - (Lambda/2)|A_w|
                  + Lambda s + (Lambda/(2s))|A_w-B_w|^2. (SXF4)

Here A_w = delta_w^2 U(t,x,c) and s=epsilon r_kappa(w).

For every true original contact (i,y,v), let G_w be its full same-penalty receiving gap. Then

delta_w^2 h_i(t,y,v) = A_w + G_w + G_(-w),     G_w >= 0. (SXF5)

If g_w=G_w+G_(-w), the extremal row m-(Lambda/2)sign(A_w) satisfies, for the original k_i,

[(m-(Lambda/2)sign(A_w))-k_i] A_w <= -(lambda/2)|A_w|.

Consequently

(qbar-k_i) A_w - k_i g_w
 <= -(lambda/2)|A_w| - lambda g_w
           + Lambda s + (Lambda/(2s))|A_w-B_w|^2.        (SXF6)

After integration with the paired factor 1/2, the original source inequality therefore yields

T U + L_qbar U
 <= A - R_i - (lambda/8) A_(h_i) - (lambda/8) A_U
        + (Lambda/2) integral s nu
        + (Lambda/4) integral |A_w-B_w|^2/s nu.          (SXF7)

This uses |delta_w^2 h_i| <= |A_w|+g_w. The retained negative gap margin is more than is needed for the two displayed curvature costs. Formula SXF7 is interpreted first on finite symmetric mark annuli and at directional differentiability points of the envelope, exactly as in UGL's active-branch argument.

## 3. Small marks: a positive power of the spatial freezing radius

Let d_r = sqrt(D) r and H_1 = (sqrt(H)+sqrt(D))^2. By SXF1,

U(t,xbar(t),c) <= H_1.

The FSR estimate at each center gives, for |w|<=1,

|A_w| <= [4 sqrt(H A_Q)+2 A_Q]|w|,
|B_w| <= [4 sqrt(H_1 A_Q)+2 A_Q]|w|.

On the other hand, at any received velocity,

|U(t,xbar,c+w)-U(t,x,c+w)|
 <= 2 d_r sqrt(U(t,x,c+w)) + d_r^2
 <= 2 d_r [sqrt(H)+sqrt(A_Q)|w|] + d_r^2.

Applying this to the two receivers and twice to the center gives a constant C_* depending only on H,D,A_Q such that

|A_w-B_w| <= C_* min(r,|w|),     |w|<=1.                (SXF8)

For example, take C_* to be the maximum of the sum of the two preceding velocity Lipschitz constants and
8 sqrt(D H)+4 sqrt(D A_Q)+4D.

Let omega_d=|S^(d-1)|. Direct splitting at |w|=r proves

integral_(|w|<=1) |A_w-B_w|^2 / r_kappa(w) nu(dw)
 <= omega_d C_*^2 [1/beta + 1/(kappa+sigma)] r^beta.      (SXF9)

Indeed the two radial integrals are integral_0^r u^(1-kappa-sigma)du and r^2 integral_r^1 u^(-1-kappa-sigma)du. The positivity beta>0 is the exact reason this direct source argument covers sigma<1. It does not impose the stronger Hellinger requirement sigma<2/3.

## 4. Every large receiver is retained and paid by the same curvature

A quadratic-in-w bound would lose the stable tail. Instead use the full nonnegative receiving values.

At any phase point z', SXF1 implies

|U(z'+(xbar-x,0))-U(z')|^2
 <= 8 D r^2 U(z') + 2 D^2 r^4.

Weighted Cauchy–Schwarz on the two receivers and twice the center gives

|A_w-B_w|^2
 <= 32 D r^2 [U(z+(0,w))+U(z-(0,w))+2U(z)]
                         + 32 D^2 r^4.                 (SXF10)

Set N_out = integral_(|w|>1) nu(dw) = omega_d/sigma. Nonnegativity and the exact paired identity imply

integral_(|w|>1) [U(z+(0,w))+U(z-(0,w))+2U(z)] nu(dw)
 <= A_U^(>1)(z) + 4 H N_out.

Hence

integral_(|w|>1) |A_w-B_w|^2 nu(dw)
 <= 32 D r^2 A_U^(>1)
       + [128 D H r^2 + 32 D^2 r^4] N_out.              (SXF11)

No classical-stage growth constant appears in this estimate. The subcritical growth assumption is used only to know that the literal receiving integrals exist at each fixed stage.

Impose

8 Lambda D r^2/epsilon <= lambda/16,
equivalently r^2 <= lambda epsilon/(128 Lambda D).       (SXF12)

Then the large-mark curvature term in SXF7 is absorbed by half of its existing A_U reserve. With

E_fr =
 (Lambda epsilon omega_d/2)[1/(kappa-sigma)+1/sigma]
 + (Lambda omega_d C_*^2/(4 epsilon))
                    [1/beta+1/(kappa+sigma)] r^beta
 + (Lambda N_out/(4 epsilon))
                    [128 D H r^2+32 D^2 r^4],           (SXF13)

the resulting original-contact estimate is

T U + L_qbar U
 <= A + E_fr - R_i
                - (lambda/8) A_(h_i) - (lambda/16) A_U. (SXF14)

It holds for every active original contact i, so one may use the measurable active contact minimizing R_i+(lambda/8)A_(h_i). All original curvature is still charged at the actual original sender, and all original receiving gaps are unchanged.

For fixed metric, H and epsilon, E_fr tends as r decreases to the explicit O(epsilon) regularizer source. Neither the metric constants nor the order-dependent denominators are uniform as they approach their excluded boundaries.

## 5. A concrete actual Markov law with the source certificate

To avoid inserting an unproved uniqueness assertion for the full qbar martingale problem, fix an inner core radius 0<rho<1 and put

qbar_rho(t,c,w) =
 Lambda+lambda/2,     |w|<=rho,
 qbar(t,c,w),         |w|>rho.                          (SXF15)

This is an additive symmetric stable small-jump core plus finitely many state-dependent outer proposals. The standard finite interlacing construction gives a conservative consistent strong Markov velocity family. Position is its literal integral, X'=C. The row is position independent, so the already established NDF theorem applies to this exact family.

The upper-core change has a one-sided source cost. Since qbar_rho-qbar >=0 on its core and delta_w^2 U <= 2 A_Q |w|^2,

L_(qbar_rho) U - L_qbar U
 <= Lambda A_Q integral_(|w|<=rho) |w|^2 nu(dw)
 = Lambda A_Q omega_d rho^(2-sigma)/(2-sigma)
 =: E_core.                                           (SXF16)

Thus SXF14 remains valid with source A+E_fr+E_core. This is the ordered upper-core mechanism already used in OEG; it is restated here to make the changed law explicit. No lower-core replacement is made.

Let K be a compact safe center region with a strict future buffer, contained in the strict versions of SXF3 and in the all-contact-valid region. Stop the actual qbar_rho family at its honest first exit tau from int K, bounded by the prescribed horizon T. The same nonnegative class-D source passage as UGL gives

E U(tau,Z_tau)
 + E integral_0^tau [ell+(lambda/16)A_U](t_0+s,Z_s) ds
 <= E U(t_0,Z_0) + (A+E_fr+E_core) E tau,               (SXF17)

where ell=min_active [R_i+(lambda/8)A_(h_i)].

For clarity, the construction can first delete an even smaller inner annulus from the additive core. The original smooth-field omission is O(r_small^(2-sigma)) at each fixed classical stage, while SXF16 is uniform in that smaller cutoff. Compact-contact continuity, nonnegative-cost Fatou, and the upper-row spare moment give the same conditional source supermartingale as UGL. A smooth slowing clock equal to one near K can be used during this passage; up to the honest exit it identifies with the already specified finite-interlacing core family. The class-D and optional-stopping argument is performed before using tau, so no discontinuous exit map is passed through a weak limit.

Literal exit receivers, including unbounded velocity overshoots, remain in U(tau,Z_tau). Since qbar_rho has the same structural upper bound, compensation and SXF5 also retain the full original same-penalty gap budget. This is the source law on which any following receipt or occupation must be evaluated.

The source certificate is uniform in the native exponent and classical index at fixed metric, H, r, epsilon and rho, whenever the original entrance and A are uniform. Derivative and growth constants enter only cutoff passages already completed at that fixed stage.

## 6. What is gained and what is still missing

NDF, at blob `0f184cb691962419934f90accfa723bed27e1a36`, was read in full. It already proves spatial Fourier decay and smooth spatial marginals for position-independent finite-interlacing families with arbitrary velocity/mark dependence. Its proof uses actual reset channels and common velocity continuations; it does not require velocity endpoint densities. That theorem and its original proper-class Hölder consequence are not new claims here.

The new estimate is SXF14–SXF17: the nearby frozen full selector, with its explicit ordered core, has an independently proved original-contact source reserve for every sigma<1. It uses the same original fields, true contacts, full receiving tails, and physical clock. It does not transfer a source estimate from the unchanged q_U law by assertion.

The safe spatial radius generally decreases with the sharp compatible metric. Two unit-separated native anchors cannot both be put into a single arbitrarily narrow strip around xbar(t). Pasting separately frozen local blocks introduces a further history and communication problem. No global common-mass estimate or favorable metric/retention comparison follows from SXF17 alone.

For sigma>=1 the interval sigma<kappa<2-sigma is empty. The small-mark calculation above then provides no finite frozen-source error; the full outer-tail absorption does not repair that inner-mark gap. A stronger mixed spatial/velocity estimate or a signed native argument remains necessary.

The next executable use is to insert this explicit own-law source certificate into a local frozen block and keep its actual exit/receiving masses when comparing with NDF, rather than subtracting a generic whole-path TV error from a much smaller selected communication component.
