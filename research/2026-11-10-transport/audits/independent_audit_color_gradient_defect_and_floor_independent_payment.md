# Independent audit of color-gradient defect coercivity and floor-independent live payment

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Verdict: **NO_GAP_FOUND in the stated coercivity and native-reduction scope**.

Exact source audited:
notes/regularized_color_gradient_defect_and_floor_independent_live_payment.md,
blob 339b9379c796492031a1436546be9062e866fc4d (**CGD**).

The complete source was read. The exact BRP, BRCI and BLF sources were
read in the preceding current audit, and CBF
938529b7a5bb5f0cd8a5a514b8c591de0e652fa2 was re-read in full here
to verify the exponential-floor range. The new convex-analysis and
jump estimates were reconstructed independently.

## 1. The expanded cone is legitimate

BRP regularization is a linear map on raw colors, preserving P.
The pullback of its positive-color reference cone is the convex cone
P>0, Q>=cP, P_(i,eta)>=0, even when a raw P_i is slightly negative.
The original homogeneous concavity and positivity remain valid on
this pullback. This is an analytic extension of the same formula,
not an alteration of the actual positive populations.

For e=(-1,1,0), P and Q stay fixed along Y+he.
If |h|<=eta P/8, every regularized color is at least 3eta P/8.
Thus the stated color-direction Hessian bound
C eta^(p-2)/P follows from the explicit H_eta'' and bounded f.
It remains valid when an original raw color is zero.

The global derivative bound |D|<=C eta^(p-1) allows the quadratic
constant to be enlarged so that the optimizer
h=-(D(Y')-D(Y))/L lies inside that admissible interval.
The supporting-plane inequality at Y' and the lower Taylor bound
at Y then yield
Dcal(Y|Y')>=P eta^(2-p)|D(Y')-D(Y)|^2/(2C_2).
The sign and orientation agree with BRCI's sender Y, receiver Y'.
No bound on P/P' or Q/P beyond the original reference cone is used.

## 2. The small-mark absorption uses the actual bracket

For |w|<=1 the natural ground-state ratio is uniformly bounded,
and ell(w) has a fixed positive lower bound. Hence
Q_row<=C a(w), where a is BRCI's structural common coefficient.
This is a small-mark comparison only; the source does not extend
it incorrectly to large physical marks.

At fixed y,w, conditional Cauchy--Schwarz gives
|E(Q_row DeltaF k_tau) DeltaD|
 <=sqrt(B(y,w)) sqrt(C a(w)P(y)) |DeltaD|.
Applying CGD4 and Young proves exactly
theta a Dcal+C_theta eta^(p-2)B.
The B term is the actual incoming/output density of the full
stopped-field jump bracket under the changed natural law.
The exiting receiving value is retained, and DeltaF=0 after exit.

After integration, its payment is the fixed-age NCJ/LFC budget.
The same W_(h0)<=1+N/a count domination is used as in those notes.
No original compensator is renamed as a transformed bracket.
The negative common defect is consumed only by the specified
fraction; choosing theta=1/2 leaves at least half the whole defect.

## 3. The complete large-mark part has no copy-floor logarithm

On |w|>1, |DeltaD|<=C eta^(p-1), and the full natural jump rate
is uniformly bounded. Cauchy--Schwarz over the actual joint
horizon, path, output and mark measure therefore gives
C eta^(p-1)sqrt(D_j(alpha)).
The first factor is again the actual stopped bracket; the second
is at most a fixed horizon times the bounded large-mark rate.

This argument retains every large receiving mark.
Its constants are independent of tau_f because no posterior
spatial score or inverse copy scale is used. Combining it with
the small-mark absorption proves CGD9, with the stated powers
eta^(p-2) and eta^(p-1).

## 4. The fixed-age source clock is the full extended source

For a nonnegative homogeneous concave function on the cone,
gradPsi(Y) dot Z>=Psi(Z)>=0 for every cone vector Z.
The literal extended birth vector Y_B lies in the cone, including
its actual postreset field and induced reference component.
Likewise Y-h0 Y_nu=(1-h0)Y_mu lies in the cone.

Euler's identity therefore gives
gradPsi(Y) dot Y_nu<=Psi(Y)/h0, while
gradPsi(Y) dot Y_B>=0. The reverse source is precisely their
difference, so its upper bound is E/h0.

This is a one-sided estimate on the same current gradient.
It requires no immutable-field replacement, relative-density
comparison, eta-dependent gradient bound, or separate source
refit. The reference source is included once through its actual
linear map. Fixed h0 produces no age derivative.
The h0=1 endpoint is also legal by cone closure at zero.

## 5. Remaining reference and BV terms

BRCI/HSR's homogeneous plus artificial structural reference correction
is bounded by C E with a constant independent of eta and the floor.
It excludes the literal source already handled above, so there is no
double counting. The field-only BV term uses the NMS actual drift,
giving C eta^(p-1)alpha Phi_sigma(alpha).

The field/output cross has the sign from BLF, but its absolute
small/large estimates above are sufficient for the upper comparison.
The positive error measure in CGD11 can be chosen from the remaining
native bracket, large-mark cross and actual BV variations.
All these bounds survive the prescribed classical/true-exit passage
at fixed alpha, eta, h0 and positive tau_f.

Thus CGD11--12 are valid integrated upper comparisons.
No term from the heterogeneous Z sender has been placed into the
error measure.

## 6. Exact exponential-floor and regularizer choices

CBF4 applies to tau=e^(-z) when alpha gamma z<=1+sigma.
For the exact ballistic observation its gamma is one, by CBF3.
Consequently z=c_f/alpha with fixed 0<c_f<1+sigma is permitted,
and the immutable-bit fine risk is O(alpha).
The same-law live-field error changes Brier risk by O(alpha).

BRP's power comparison then yields
E_fine<=C(alpha^p+eta^p).
With eta=sqrt(alpha), this is O(alpha^(p/2)).
The two new error powers are
alpha eta^(p-2)=alpha^(p/2) and
sqrt(alpha)eta^(p-1)=alpha^(p/2).
The BV term is alpha^((p+1)/2)Phi_sigma(alpha), smaller by a
factor tending to zero under the established NMS logarithmic rate.
These calculations do not require a polynomial observation floor.

All parameters are fixed before the original classical and true-exit
errors are removed. Positive-floor derivative bounds may be large;
the limiting native estimate is uniform because its proof uses the
defect and the actual bracket, not those derivative constants.
The coarse face remains positive from the original product birth,
W_(h0)(0)=1, the preserved color masses, and the small initial F-I
error.

## 7. Verdict and exact remaining premise

CGD establishes a floor-independent live-field error payment by
using part of the actual common concavity defect. Together with
the exact fixed-age source clock it makes an exponential fine
floor compatible with a vanishing O(alpha^(p/2)) native error.

It still leaves the specific residual
Z minus one half of the common-flow defect.
The source correctly states that a C E/tau upper bound would
amplify exponentially over the new interval and would not close.
This audit supplies no heterogeneous-current estimate, no
native counterexample, and no target resolution.
