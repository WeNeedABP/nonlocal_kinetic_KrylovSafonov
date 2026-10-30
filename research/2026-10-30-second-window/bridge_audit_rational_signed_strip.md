# Independent audit: actual rational-observation signed strip

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_rational_observation_signed_strip.md`, corrected frozen
Git blob `af0e63b144fd3dbab6fdbc0ac947523c93015d51`.
The core calculation below audited predecessor
`cfbbe4cef08b0236dff37c99cf3d53e2e18c8ca3`; RACA7 checks the current
interface update after the extended physical RDG gate; RACA8 checks
the final p=2 future-remainder improvement.
Status: **NO GAP FOUND in RAC1--24.** The corrected RAC6 retains the
conditional-clock versus unconditioned current distinction and leaves
the uniform finite-strip/diagonal comparison unproved.

## RACA1. Observation score and moderation

The rational density has
|grad log p_R|=(d+3)|v|/(R^2+|v|^2)<= (d+3)/(2R).
A velocity derivative of gamma_S*(delta_x p_R) can be placed entirely
on p_R, so the same relative derivative bound holds for any common
Gaussian covariance, including the limiting zero terminal velocity
variance. Positive mixtures preserve it. Therefore both observed
population scores are bounded by L_R, and the ratio score by 2L_R.
The cap gives |grad_v r|<=2L_R/h.

RFV's rational moderation also passes through the Gaussian convolution.
On the fixed A q band, all endpoint moments required for E|w| and
E Omega_R(w) are uniformly bounded under the actual incoming-history
kernel. These bounds are independent of the spatial width and do not
cut off an actual increment.

## RACA2. Both signs of the full finite A term

The actual terminal-Doob product formula uses POST weights multiplying
the state increment. Both current mass derivatives are zero, giving
P_A=integral log r c_n^A-integral r c_m^A. The current accepted birth
is included in beta_after; it is not removed as a separate unaccounted
weight term.

For the recent term, the pullback of log r is still 2L_R-Lipschitz
in velocity. The predictable part eta Z_h(s-) costs eta a_max C_w.
The correlated R_after costs at most a_max(1-eta)C_w by its pointwise
cap, not by an independence assumption. The current birth costs
eta E_A[b_s|w|]/h. This gives RAC8.

The old postweight alpha_after is predictable with respect to the A
endpoint and is at most twice alpha_pre. Applying moderation before
averaging that endpoint gives m_out<=2m and m_in<=2C_A(R)m. Hence
|integral r c_m^A|<=2lambda_A(C_A+1)N. All these measures use the
same normalized actual A-Palm prehistory. Its constant intensity after
N_0 conditioning supplies the mass bound N<=a_max and the predictable
Z_h expectation bound.

Thus |P_A(s,t)|<=C_R[1+exp(-(t-s)/h)/h], and integration gives
C_R[epsilon+1-exp(-epsilon/h)]. This genuinely pays both signs, in
contrast to the Gaussian-only one-sided NAC production estimate.

## RACA3. Matrix divergence removes this observation's leverage loss

For fraction covariance matrices Q_j tau_j bounded by Cq Id, weighted
Stein/EWB gives

    div_v Q_m=-D_m/u,
    div_v Q_n=-D_n/u+J.

Put the derivatives on the observation kernel. Positivity of the
weighted matrix mixture and its operator norm bound give
|div Q_m|<=Cq L_R m and |div Q_n|<=Cq L_R n. Thus

    (D_n-rD_m)/u=J+T,   |T|<=Cq L_R n.

This estimate is pointwise and survives arbitrary incoming-history
mixing. Its validity depends on retaining p_R in CURRENT velocity;
it is not a Gaussian conditional-concentration assertion.

Substituting into WIC's entropy identity gives coefficient ONE on J:
one half comes from the weighted increment, the other from the explicit
EWB current. The anti-heat Fisher remains positive. Since both velocity
scores are bounded, the entire derivative obeys

    |H'(u)|<=C_R(1+theta)qN+2L_R integral |J|.

There is no residual H_pre or inverse-lag leverage term in this bound.

## RACA4. Absolute summability on the actual infinite clock

NAC/FEB and the observation perspective give
sum integral |J_fraction|^2/(q n)du<=C K, with
K=a_max(1-exp(-epsilon/h)). The factor q is correct: operational
current equals the fraction current divided by q, while operational
length is q du. Every terminal-weighted density has the same mass N
conditional on N_0. Cauchy--Schwarz therefore bounds the total current
L1 norm by C sqrt(K N S_strip).

The entropy variation is absolutely summable, bounded conditionally by
C_R[(1+theta)N S_strip+sqrt(K N S_strip)]. Use N<=a_max and
E S_strip=epsilon integral q nu_0(dq). Jensen for the square root is
in the correct direction and yields
C_R[epsilon+sqrt(epsilon K)] after averaging. No independence between
N and S_strip is assumed. This supplies a genuine infinite-interval
passage, rather than a formal chronological successor construction.

## RACA5. The range current and signed strip identity

The future Gaussian covariance uses terminal diag(e,0). Its own kinetic
transport commutator cancels along the physical range. Convolution by
p_R in current velocity then turns the Gaussian-only flux vg into

    v f-(z p_R)*g.

The common v part cancels in relative entropy, leaving precisely
P_R=-integral(D_n-rD_m).grad_x log r. The stated Cauchy normalization
satisfies z p_R=-R^2 grad C_R, so RAC22 has the correct sign and
factor. The Cauchy and rational densities are different; replacing
m_C,n_C by m,n would be invalid.

At fixed positive spatial width and entropy regularization, the
conditional-clock chronology is

    H(t)-H(a)=sum_nonA Delta H+integral(P_R+P_A).

The absolute bridge variation and two-sided A bound justify the signed
upper estimate after dropping the nonnegative initial canonical entropy.
The conditional terminal cap is at most N log(M/(hN)), so its average
is O(1+log(1/h)). This proves RAC24 without an entropy Jensen reversal
or a separate base-current term.

## RACA6. Exact scope of the remaining diagonal

The fixed-width small-strip limit is the nonlinear current of the
SAME N_0-conditioned physical populations. Averaging these conditional
currents does NOT automatically equal the current of the unconditioned
mixture. The corrected source makes this explicit. RAC1--24 only
average valid conditional bounds; their observation/history mixture
steps use convex current perspectives, and their square-root average
uses concavity in the correct direction. No hidden nonlinear current
mixing occurs in those estimates.

RAC25 is an explicitly unproved sufficient comparison if its left side
is the unconditional physical current. A physical gate formulated on
the product of the N_0 label and state would instead match the
conditional diagonal, but requires its own actual evolution/source
proof. In either formulation the entropy edge divided by strip width
prevents a cost-free epsilon->0 passage, and uniform conversion from
one fixed strip to the physical diagonal remains open. No original-
target resolution is claimed.

## RACA7. Matching the labeled physical gate

The updated RAC25 now places the N_0-labeled physical current on its
left side: form the nonlinear current conditionally, then average.
RDG6 proves a physical discounted gate on precisely this product space,
as independently audited in `bridge_audit_rational_discounted_gate.md`.
Thus no equality with the current of unconditioned mixtures is required.
This interface update is valid and leaves RAC1--24 unchanged. The
uniform fixed-strip-to-diagonal comparison remains unproved.

## RACA8. The FPB p=2 refinement RAC19a

The final source adds one paragraph to predecessor
`d57ec2afb1565f9ee9d658dbe3d909a8e5cb3d5a`. FPB with p=2 gives
the actual future-remainder current energy with the whole old measure
as denominator:

    sum integral |J|^2/(q m)<=C K^2.

Since the conditional whole mass is at most two, Cauchy--Schwarz bounds
the total current magnitude by C K sqrt(S_strip). Averaging the non-A
clock and using E S_strip<=C epsilon gives C K sqrt(epsilon). The
predictable terms in RAC16 still cost C_R epsilon, proving RAC19a.
The extra logarithmic current divided by epsilon is therefore bounded
by C_R K/sqrt(epsilon)<=C_R sqrt(epsilon)/h for epsilon<=h. This
vanishes at fixed h uniformly in the position observation width.

The improvement agrees with the independently checked ZTD trace
argument. It changes neither the rational spatial current nor the
critical p/h terminal derivative, and does not furnish the unproved
strict diagonal contraction. The conditional-clock convention remains
the same as the extended RDG physical gate.
