# Independent audit of the Gaussian full-mark Osgood current

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Candidate: GOC35-contact,
`../notes/contact_gaussian_full_mark_osgood_current.md`, exact Git blob
**40c216a644e0b22bea13f30bffb996f9fdba6411**.

## Verdict and scope

**NO_GAP_FOUND in the stated same-prior auxiliary estimate.** I read the
complete frozen candidate and independently reconstructed G4--14. No
repair is requested. This is a written mathematical audit, not formal
verification. The result does not by itself bound the kinetic horizontal
current, remove a nonintegrable inverse-age coefficient, or resolve the
unrestricted target.

## 1. Exact current and Gaussian weighted deficit

The Euler derivatives of B=int u0 u1/(u0+u1) are p^2 for color zero and
(1-p)^2 for color one. They are exactly (I-p)^2. Thus the full sourcewise
kernel difference in G4 is correct with every hidden row retained. Even
pairing controls its absolute value near zero by the Gaussian L1 second
increment C|w|^2/r^2. The large-mark rate is finite and the test is bounded.
The full expression therefore exists before any lower estimate.

Under the original joint prior/noise law, xi is standard Gaussian even
when the posterior deficit D=(I-p)^2 is concentrated on unusual outputs.
For L=log(eM/B), delta=L^(-1/2), and a fixed sufficiently large A_N, the
region |xi|<=A_N sqrt(L) has weighted factor at most C_N L. Its integral
against D is at most C_N B L. On the complement D<=1, and the ordinary
unconditional Gaussian tail, including its polynomial and exponential
weights, is at most C_N M exp(-2L)<=C_N B. This proves G6 without a false
conditional Gaussian-tail premise. The same calculation works with an
unobserved base variable because the whole joint noise marginal remains
Gaussian and the total original prior mass is M.

## 2. Paired derivative, optimized cutoff, and all receivers

Whitened Gaussian differentiation along a gives
[(a.(xi+theta a))^2-|a|^2]g(xi+theta a). For |a|<=delta<=1 its absolute
value divided by g(xi) is bounded by
C|a|^2(1+|xi|^2)exp(delta|xi|). Integrating the second-derivative identity
for the paired increment proves G7. The upper row bound can then be
applied inside the same original joint deficit integral; no source-row
regularity or receiving-density bound is used.

The small-mark integral is C r^(-sigma) B L delta^(2-sigma). At every
mark outside delta r, the full incoming square in G4 is nonnegative;
dropping it loses at most the outgoing source-deficit mass
C r^(-sigma) B delta^(-sigma). With delta=L^(-1/2), both terms have the
claimed exponent L^(sigma/2). This is a second-order computation and is
valid for every 0<sigma<2. No remote receiver has been deleted or
replaced by a truncated feature.

Splitting a constant floor c_* is legitimate sourcewise. On a finite
symmetric annulus its convolution current is exactly
c_* int u(y)int|p(y+Jw)-p(y)|^2nu(dw)dy: expand the two Euler tests and
use the output conditional mean p(y). Its integrand is nonnegative.
The paired full current converges absolutely by the initial Gaussian
bound, so monotone convergence of the annular energy proves both the
full identity and energy finiteness. Applying the preceding loss bound
to q-c_* gives G12 with the COMPLETE constant floor, including large
marks. In particular Lambda=c_* has zero rough-row loss.

## 3. Osgood consequence and retained limitation

For beta=sigma/2 in (0,1), omega_M(b)=b log(eM/b)^beta is increasing and
concave for 0<b<=M/4. Its reciprocal integral diverges at zero after the
substitution L=log(eM/b). From E'<=A E L^beta one obtains
(d/ds)L^(1-beta)>=-(1-beta)A, which is exactly G14. A nonnegative forcing
with vanishing total mass can be put into the initial comparison datum
using the integral inequality and monotonicity of omega_M.

These statements require a bounded coefficient A over the interval in
question. The candidate explicitly does not infer this at a kinetic
observer whose mark metric gives r^(-sigma) comparable to inverse age.
It also retains the exact horizontal Stein current. At a FIXED velocity
width, MVC's classifier budget does imply the stated
O(alpha log(1/alpha)^(sigma/2)) negative current. Passing to a moving
kinetic covariance or a communication theorem remains a separate task.

## 4. Provenance and next executable use

The weighted Gaussian-deficit lemma is credited to BGR27 v2 rather than
claimed as new. I reconstructed the lemma needed here directly, so this
audit does not depend on an unread stronger historical claim. The source
current cancellation agrees with my earlier NPC35 audit
**6bf413f76eb3d2065f953ae0b1cfd5f6dc37df75**.

The useful next test is a genuine kinetic same-posterior information
balance in which the horizontal term is paid at a nondegenerate
observation scale. The current note supplies its full rough jump loss
with the correct Osgood exponent; it does not supply that missing
transport balance.
