# Independent audit of the expanding receiver and critical-tail improvement

Date: 2026-11-02. Auditor: `/root/copy_current`.
Verdict: **NO_GAP_FOUND** in the stated auxiliary scope.

Audited `trace_spatial_information_expanding_receiver_ball.md` in full,
initial frozen Git blob `65f4632056863d98e93c192acf24a5e2dafc24c2` (EBR).
The appended EBR9 was separately checked at final frozen blob
`58cccc89ca4faf951889cf176e478cef7756d6d1`; EBR1--8 are unchanged.
I independently derived the expanding-ball argument before reading the
author's note. I also read CRP, SPI, OPH, MSC, the exact SFC/NBM interfaces,
and MRP1--7, including the continuous-profile finite-variation source
extension that is needed for EBR7 after EPM selection.

## Receiver geometry and the actual weak critical tail

For incoming and receiving velocities in B_R, the lower kernel is
lambda (2R)^(-d-sigma). The receiver average has volume |B_1| R^d,
so its coefficient is exactly c_(d,sigma) lambda R^(-sigma). The
conditional-variance minimizer is the truncated spatial posterior m_R;
using that posterior as an estimator outside the velocity ball costs
at most the tail probability. This verifies EBR2 with all ordinary and
receiving measures in CRP's declared classes. It never assumes an
ordinary conditional velocity density.

The critical tail uses only the actual predictable upper row and evenness.
On each fixed truncation radius a, the compensated small-jump martingale
has expected quadratic variation at most C Lambda T a^(2-sigma).
The large-jump count has mean at most C Lambda T a^(-sigma). There is
no first-moment assumption on the finite large-jump sum. The annular
drift correction vanishes by increment evenness. On the no-large-jump
event, the velocity increment is precisely that small-jump martingale;
vector Doob and the count bound yield EBR3.1. The argument also works
conditionally at actual stopping times. Bounded initial velocity in the
specific sharp-anchor/common-receiver initialization is preserved by EPM;
it must not be inferred from MRP's weaker general beta-moment premise.

Optimizing R^sigma L+C R^(-sigma) gives sqrt(L), without asserting a
finite critical sigma moment. The entropy calculation uses the same
coefficient and the binary truncation entropy; optimizing
R^sigma epsilon+R^(-sigma)log(eR) gives
sqrt(epsilon log(e/epsilon)). The pure-label Shannon bound then gives
sqrt(L)log(e/L). These constants retain dependence on the fixed horizon,
initial velocity support/tail, and the stable structural parameters.

## Fixed readout and the diagonal copied-horizon limit

EBR6 keeps the same bounded readout in both tested currents. Their
difference is exactly twice the latent color error paired with
L_j P_h b_h. The additive copy's absolute L1 second-derivative estimate,
or its verified relative estimate, and the centered even-row stable
split give |L_j P_h b_h|<=C/h. Thus the integrated color error is
alpha+sqrt(L), with no unproved refitting comparison.

I checked the potentially delicate EBR7 scope. MRP6 clips only after the
original continuous U has been realized as a true martingale. Its clipped
process has an actual continuous predictable BV source with expected total
variation O(alpha), original full-row jump energy O(alpha), the exact
sharp spatial modulus, and uniform label error O(alpha). EPM preserves
the exact U martingale and the initial law, so those arguments apply again
on the selected law. MRP7 explicitly supplies SFC/NBM's finite-variation
source extension, including the correct product rule and all four edges.
No classical differentiability of the clipped field is required here.

For S=p log(1/alpha), NBM's quantitative positive-current estimate and its
signed residual balance are uniform and satisfy S<=sigma/alpha for small
alpha. The resulting EBR7.1 controls the summed absolute current by the
stronger channelwise absolute budget. On alpha^p<=h<=H the SAME original
profile readout gives the error C(alpha+sqrt(L))log(H/alpha^p), which tends
to zero when L<=C alpha. The spatial-color current is intentionally set
to zero below the cutoff; no endpoint integrability of that different
current is presumed. This is a justified diagonal limit, not an exchange
of two uncontrolled limits.

## Preserved open obligation

EBR9's static sharpness example is also correct. Its rare spatial sector
has mass p=R^(-beta), balanced pure labels at velocities +/-R e_1,
and receiving profile Phi(v/R). Direct scaling gives D=C pR^(-sigma),
while spatial risk is p/4 and the global beta moment is one. Choosing
beta=sigma supplies the uniform weak-critical tail and saturates sqrt(D).
This calibrates only the abstract global moment/tail-to-spatial-information
implication. It has not been promoted to an actual kinetic law or a target
counterexample. In particular it does not constrain improvements using
the fixed initial two-anchor geometry and real subsequent time evolution.

EBR strengthens spatial information purity to O(sqrt(L)) in the actual
sharp-family tail scope and gives an explicit shrinking-horizon current
reduction. It does not provide a spatial/temporal derivative of the
spatial posterior, a favorable signed transport/face estimate, or positive
structural communication. The target remains unresolved.
