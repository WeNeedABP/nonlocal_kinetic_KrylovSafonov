# Independent audit of the expanded-gray Gaussian fine faces

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Audit identifier: **AGGF27**, version 1.

Target: GGF27 version 1,
`../notes/alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
frozen blob `adcda82400e3aa11c85e5c1c59907baa1be62bba`.

**Finding:** no gap found in the native earlier stopping, skipped-band
flip budget, sharp Gaussian fine face, or normalized BPF face estimates
GGF1--13. The receiving-gain/exit-sink cancellation is correct at the
linear forward-equation level. There is one precise qualification to
the claim that GGF15--16 hold for a completely general exit measure:
time atoms require the nonlinear secant chain rule below. The written
first-derivative formula is exact on the nonatomic part. This does not
change the negative exit sign, the unpaid logarithmic weight, or any
fine/coarse face conclusion. No target resolution is established.

## 1. Inputs actually checked

I read the complete frozen GGF note and the following complete
supporting statements and proofs:

- CPB v2, blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, in
  `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`.
- GSM v2, blob `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`, in
  `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`.
- RRP v2, blob `af4902ae2fb3a7182a5275638cf8fa503bb8298c`, in
  `../../2026-11-10-transport/notes/pointwise_folded_comparison_uniform_row_perturbations.md`.
- STF, blob `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`, in
  `../../legacy-root/notes/2026-10-27a/same_time_sharp_failure_profiles_20261027a.md`.
- BPF, blob `36bbd00ea2d52419a69c013eb4575ab9efbee323`, in
  `../../2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`.

The GSP covariance and same-prior Gaussian identities were separately
checked in `joint_current_audit_gaussian_small_mark_power_remainder.md`,
blob `01056ac67d5b66551148c054f3e310df07190ad6`. No unproved phase
density or smoothness uniform in the classical index is inserted here.

## 2. Actual earlier stop and the full flip compensator

The set W<delta or W>1-delta lies inside GSM's original good sender
set. Its existing all-mark smooth row therefore still differs from
the folded selector by at most the allowed structural amount. RRP6
retains the two separate nonnegative losses

    (lambda/8) int |delta_w^2 H| nu(dw)
      +(lambda/2) int R_w nu(dw),
    R_w=s(W)delta_w^2 W-delta_w^2 H.

This is stronger than relying only on the abbreviated raw-curvature
lower bound displayed in GSM8. Write

    r(v,w)=H(W(v))+s(W(v))[W(v+w)-W(v)]-H(W(v+w)).

Then R_w=r(v,w)+r(v,-w), and all r are nonnegative. Evenness and
the structural upper bound of the ACTUAL q_s give

    int q_s(v,w) r(v,w) nu(dw)
      =(1/2) int q_s(v,w) R_w nu(dw)
      <=C int R_w nu(dw).

Consequently its complete actual concavity compensator is paid by
the same stopped K. A low-to-high jump has r=2W(v+w)-1>=1-2delta;
the reverse jump has r=1-2W(v+w)>=1-2delta. The expected number of
direct component flips before the earlier stop is therefore O(alpha)
with the stated fixed-alpha prelimit error. No receiving marks have
been removed in this calculation.

At a first gray exit no later than the box exit, H of the true
receiver is at least delta. The original overshoot bound controls
the possible negative H at other stopped endpoints. Taking
expectations in the stopped fold identity gives both GGF1 bounds.
Initial gray points are included by their own initial bit error.
For the surviving population, any current-component disagreement
with the immutable bit requires an initial wrong component or one
of the counted flips. This proves GGF4 with O(alpha), rather than
the weaker total gray-exit probability O(alpha/delta).

These facts hold on the actual unnormalized killed population.
They do not condition a path law on survival. The source paragraph
correctly leaves an additional hypothesis: its own first-source
initial fidelity and counted fold estimates must be supplied. A gray
receiving source event is immediately removed, so its surviving
receiver is not silently renamed an unrestricted product law.

## 3. Separation, classification, and the two BPF faces

The same-time sharp STF bound and the fixed-alpha uniform classical
approximation imply that low and high good sets have rho_0 distance
at least the displayed h. Taking logarithms of that expression gives
log h>=-C-C delta/alpha after the prescribed classical passage.
The metric rho_0 is the l8 combination of the velocity metric and
the spatial snowflake metric |x-y|^(1/(1+sigma)), so the nearest-set
classification uses its triangle inequality legitimately.

The reconstructed GSP covariance has velocity scale R, spatial
scale R^(1+sigma), and structural normalized positive covariance.
The two Gaussian coordinate tails prove GGF7. The covariance need
not be block diagonal. A wrong classifier either sees an actual
component/tag disagreement or a noise excursion of size at least
a fixed fraction of h. The optimal binary squared-loss risk is
bounded by that classifier's error, also for a subprobability.

With L=log(1/alpha), delta=alpha log L, R_f=L^-K and
p-1=c_*/log L, one has

    delta/alpha=log L,  h>=c L^-C,
    (h/R_f)^2>=c L^(2(K-C)),
    R_f^(-d(2+sigma)(p-1))=exp(K d(2+sigma)c_*).

The choice K>C+1 makes the Gaussian error smaller than alpha for
all sufficiently small alpha. The gray killing probability tends
to zero. The observed density supremum is the Gaussian supremum
times a mass no larger than one; no density of the actual prior is
needed.

BPF3 and BPF7--8 then yield GGF11--12. For subprobability mass M,
the entropy bound may be proved by adding pure-tag mass 1-M on a
disjoint atom; concavity of binary entropy then gives the same
C B log(e/B) upper bound. The unscaled matrix contribution after
division by p-1 is O(alpha log L), and the density entropy
contribution is O(alpha L). Both tend to zero. Positive two-color
mass on common compact phase cores at a fixed coarse covariance
gives the order-(p-1) lower face directly from positive Gaussian
likelihoods on a common compact observation ball. Vanishing killed
mass preserves such pre-existing coarse core bounds.

This repairs precisely the old BPF fine-face parameter estimate.
It does not supply the signed matrix, density-score, or moving
small-mark-cutoff current between those faces.

## 4. Exit current: correct signs and the time-atom qualification

The killed forward identity with the TRUE receiving exit measure
is correct. For an actual jump exit, the full generator's gain at
the receiver is canceled by the same receiver contribution in the
exit measure. The departure loss remains. This cancellation is
linear and precedes every nonlinear entropy estimate. Bounding
the gain and sink separately is not a sharp joint killed current.

For a continuous-in-time exit measure, the ordinary first derivative
of the density polarization is

    -p sum_i [P^(p-1)-P_i^(p-1)] dk_i.

It is nonpositive; 1-r^(p-1)<=(p-1)log(1/r) gives GGF16.
The Gaussian example in the note correctly has log(P/P_0)=
log(1+exp(2y/R^2)), hence exit debit at least 2m/R^2. It is only
an algebraic demonstration that exit mass alone does not pay the
logarithm, exactly as the author states.

However, the note explicitly permits an exit measure with time
atoms, including initial-gray killing, without a separate atomless
proof. Let d_i(y) be a nonzero exit atom at time t and suppose the
incoming observed densities just before that removal are P_i^-(y).
Set

    P_i^theta=P_i^- -theta d_i,  P^theta=sum_i P_i^theta,
    0<=theta<=1.

The exact nonlinear jump is the secant formula

    Delta R_p|exit
       =-p sum_i int_0^1 int
          [(P^theta)^(p-1)-(P_i^theta)^(p-1)] d_i(y) dy dtheta.

Its sign remains nonpositive. Its logarithmic bound is GGF16
with the same theta integration, and its Shannon limit uses
log(P^theta/P_i^theta) along that removal. Endpoint ratios alone
are not a general exact chain rule for a finite jump. Initial
killing may instead be incorporated into the declared initial
alive measure, leaving that atom outside the evolution identity.

Thus GGF15--16 are correct as differential/Gateaux formulas or on
the nonatomic part, but the fully distributional assertion needs
this secant convention at atoms. A versioned correction, retaining
the original v1, is sufficient; no change to GGF1--13 is needed.

## 5. Exact remaining obligations

The favorable face estimates have not paid the JOINT killed
collision current, the matrix-label variation at changing cutoff,
or the density-score part of its polarization. The improved
stopped-endpoint fidelity available from CPB11 is useful additional
native data, but its use against an exit-weighted observation
logarithm requires an actual estimate. A small number of exits or
a small raw label error cannot simply replace that logarithm.

The exact target remains unresolved. The mathematical next step is
the complete same-law killed binary physical/copy identity with
its receiver cancellation performed before estimates.
