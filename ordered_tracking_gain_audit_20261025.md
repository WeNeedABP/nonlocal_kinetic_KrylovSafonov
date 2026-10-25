# Whole review of odd-score tracking and ordered density transfer

Reviewer: `/root/kinetic_abp`. Date: 2026-10-25.

**Verdict: NO_GAP_FOUND for the complete auxiliary claims OST1--OST4 and
OED1--OED4 at the frozen versions below, in their expressly conditional
actual-law scopes.** Neither file proves a multiscale chain, a projected
occupation bound, or the target Holder estimate.

Frozen sources reviewed completely:

- `odd_score_tracking_gain_20261025.md`,
  `7fbc2211c8c8adee613d2ee085c446d4bcf50593`.
- `ordered_emission_density_transfer_20261025.md`,
  `83195ec5671bd95133cde6d0acb934d9c9e16e29`.

Relevant dependency calculations were reconstructed from RKC
`00aa8b54047201991686bd9f90183448a17de3cd`, KCD
`229a68176fc838d571f38f267014a5e4cc9a6e47`, MCT
`4c10b689f038f73288ea71503d1bb380ad4a712b`, MSC
`612e708e741ea91a2bdadbd6b6ecd1dd4bec3e60`, AEB
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`, and AEK
`8aed2cc2769337ac9293a911638f94e78b54a17b`. This is a written independent
calculation by another project agent, not external expert certification.
The reviewer has discussed adjacent whole-path mechanisms with the authors
and root, but did not author either reviewed source.

## 1. Odd-score cancellation uses exactly one base kernel

For the fixed odd vector score, the centered difference at zero vanishes
componentwise. For every fixed actual base state, keep its entire measurable
coefficient fixed. The test identity

\[
 \delta_w^2\chi_r(z)
 =\int_0^1 D\delta_w^2\chi_r(\theta z)z\,d\theta
\]

and the bound

\[
 |D\delta_w^2\chi_r(\theta z)|
 \le C\min\{|w|^2/r^2,1\}
\]

give the bound `C Lambda |z| r^(-sigma)` after integration. Independently,
the amplitude/second-derivative split for chi_r gives
`C Lambda r^(1-sigma)`. Their minimum proves OST1.2 in every dimension.
No estimate of a coefficient difference between velocities is present.
Symmetric truncation preserves the argument because it only removes pieces
from the absolute majorants.

Under OST2's normalized root-matrix assumption, the inverse unnormalized
matrix costs exactly `2/m_delta`. The core contributes at most
`C gamma r`, `C gamma^2 r^2`, and `C Lambda gamma r^(1-sigma)` to the
normalized score, transport product, and collision score, respectively.
The complement contributes the same expressions with gamma or gamma^2
replaced by epsilon_0, using compact support in the first two expressions
and OST1.2 in the last. Bounded killing costs
`C Q (gamma+epsilon_0)r`. This reconstructs both OST2.4 bounds without any
velocity moment assumption.

The common-time, continuous-space weak-equation version of the root
identities is material. A generic a.e. differentiable Borel center could
not be evaluated on an arbitrary singular actual path. OST refers to the
specific RKC chain-rule setting and does not make that substitution.

## 2. All-dimensional core damping and the elapsed-time gain

For a radial quadratic-core bump psi, the small increments have nonpositive
centered second difference in a sufficiently small core. Outside a fixed
small increment ball, its positive part is at most `C gamma^2`; a fixed
annulus with both receivers outside the bump support contributes a negative
constant times lambda. This proves the KCD core sign in arbitrary dimension.
Integrating the core and complement gives

\[
 \int\phi_\delta L\psi_r\,d\mu
 \le-c\lambda r^{-\sigma}m_\delta
\]

once gamma and epsilon_0 are below fixed thresholds. The negative constant
can then be kept fixed as those parameters decrease further.

The chosen score is a constant multiple of the bump gradient, so its root
annuls every center derivative of Z. The compact-support transport term is
bounded by `C r Z/delta`, and evaluation along an actual path in the
`A r` velocity neighborhood adds at most the same bound times A. Choosing
`L` large in `delta>=L r^(1+sigma)` yields OST3.1 with a fixed kappa.
Nonnegative killing has favorable sign. For first-large-jump killing, the
retained generator minus its killing rate is bounded above on psi by the
full generator, as KCD explicitly requires.

Along an actual segment, `dot b` is the material derivative in OST2.4 plus
`(V-b) dot grad_x b`. Dividing its norm by `E>=a r` gives OST3.3. The norm
of the vector gap is absolutely continuous and is bounded away from zero;
no fixed gap direction is required. If E contracts by theta, integration
of the absolute logarithmic speed gives

\[
 t_1-s\ge r^\sigma\beta^{-1}\log(1/\theta).
\]

Insertion into the independent damping inequality gives
`Z(t_1)<=theta^(kappa/beta) Z(s)`. This is a valid elapsed-time argument,
not multiplication of unrelated one-sided density bounds.

The endpoint comparison is
`(1-C gamma^2-epsilon_0)m_delta<=Z<=m_delta`. Thus the factor
`c_core^(-1)` in OST4 is necessary and correctly retained. OST4 is now
explicitly one-dimensional, giving the scale factor
`c_core^(-1) q^(1-kappa/beta)`.

### Scope correction made during this review

The first reviewed OST version, `770ad4f65c78be272bbf1f4836d675efc67868af`,
had not distinguished the one-dimensional smoothing factor in OST4 from
the all-dimensional OST1--OST3. The author corrected this by restricting
OST4 to d=1. This review uses the corrected frozen version. If one instead
uses standard d-dimensional rescaled positive polynomial kernels, the
comparison factor is `q^[d(1+sigma)]`, and the conditional time-weighted
factor becomes `c_core^(-1) q^[d(1+sigma)-sigma-kappa/beta]`. The arbitrarily
large conditional exponent still permits contraction, but that extension
is not needed for the corrected source's claim.

## 3. Ordered anchors and the exact signed density identity

For OED1, the earlier good event forbids every later jump of size at least
`eta r_i/4`. A later anchor's jump exceeds r_j, so coexistence forces
`r_j<eta r_i/4`. Taking the earlier velocity persistence bound at the left
limit of the later anchor and adding its pre-jump core condition gives
`|b_i-u(s_j,X_sj)|<=eta r_i+eta r_j<2 eta r_i`. This proves only a
parent-scale error. The source correctly declines to replace it by a
child-scale error.

For OED2, write `p=mS`, `C_q=Cov_delta(q,V)`, and `E=b-u`, with b fixed
at the parent post-jump velocity. The exact moment equations give

\[
 \dot E=p_x/m+C_q-(E+\zeta)u_x,
 \qquad
 {d\over dt}\log m=-u_x+(E+\zeta)m_x/m-\bar q.
\]

Dividing the first equality by E and subtracting the second yields
OED2.1 with all signs as written. The bounds

\[
 |p_x|/m\le CS/\delta,\quad |u_x|\le C\sqrt S/\delta,
 \quad |m_x|/m\le C/\delta,\quad |C_q|\le Q\sqrt S
\]

give OED2.2. With `r'=r/q_*`, its time integral is exactly bounded by

\[
 C{\epsilon\over L}
 \left(B+{\eta\over q_*}
       +{A^2+A\eta\over a\eta q_*}\right)
 +Q\epsilon r^\sigma\left({A\over a\eta}+1\right).
\]

In particular no heat-flux term, pressure contribution, or killing
covariance was silently removed. The finite-moment and common-time path
chain-rule premises are part of OED2; it is not claimed for an untreated
full stable law with divergent moments.

At the prescribed first inward crossing, the endpoint gap ratio is at
most `a eta/[(1-eta)q_*]`. The two-sided logarithmic error estimate gives
the stated upper density ratio. The upper-gap stop is separately required
and explicitly retained.

## 4. Scale comparison, coherence, and the actual stopping restriction

The one-dimensional kernel ratio is

\[
 {\phi_{\delta'}(z)\over\phi_\delta(z)}
 =q_*^{1+\sigma}
 \left[{1+(z/\delta)^2\over1+(z/\delta')^2}\right]^p
 \le q_*^{1+\sigma}.
\]

Multiplying this, the preceding gap ratio, and `h'/h=q_*^(-sigma)`
leaves exactly `(a eta/(1-eta))exp(Ecal)` in OED3.2. No missing q factor
remains. The MSC posterior comparison gives
`|u_delta'-u_delta|<=B_*^p sqrt(S_delta)` with
`B_*=q_*^(1+sigma)`, so the stronger variance requirement in OED3 is
sufficient for child-core coherence. High density alone does not give it.

The stronger child-scale good event has failure bound
`C Lambda epsilon eta^(-sigma)q_*^sigma`, by the actual large-jump count
and truncated-martingale estimate. That event forbids the child annular
jump itself. Consequently a parent segment using it must stop at a
continuous downcrossing or immediately before the child jump. It cannot
coexist through a common later observation time with that child anchor.
OED4 states this correctly. Neither OED1's ordinary coexistence nor the
conditional probability estimate supplies the variance, root continuation,
core persistence, or Palm multiplicity assumptions needed for a recursion.

## 5. What remains open after the review

The density drops are conditional on actual persistent-core segments with
the specified velocity-noise and gap controls. There is no estimate here
for first loss of the core, renewal at a different root, or accumulation
of entry costs. The positive annular counting budget AEB and these
conditional drops therefore do not yet yield a uniform all-scale chain.
The exact target and its projected-occupation bridge remain unresolved.
