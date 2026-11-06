# Whole review of the critical two-copy entropy

CANDIDATE_VERSION: `critical_pair_log_entropy_20261025b.md`, Git blob
`7a9fb30ddb37dbb6801a362aa4eb556e8505826f`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete written review by `/root`,
a different writer from `/root/signed_transport`. The reviewer had previously
discussed the density coercivity split and suggested pursuing a pair spatial
primitive. This is not a fresh-context or formal verification claim.

SCOPE_CHECKED_AND_NOT_CHECKED: All CPL1--6, including the actual bounded-jump
large-jump-killing convention and the conditional occupation implication.
The exact original target in checkpoint.md was read. The signed transport
premise CPL4.2 is unproved and is not part of the positive verdict. No full
kernel-class Holder theorem or target counterexample is certified.

VERDICT: NO_GAP_FOUND in the stated auxiliary and conditional scope.

## Reconstruction of the fragile steps

1. The Gaussian identity has factor sqrt(4t/pi): completing the square
   leaves exp(-t(v-w)^2) and a center integral sqrt(pi)/(2sqrt(t)). Thus the
   positive mixture of Q^2/m is exact, and its convexity follows directly
   from the positive-semidefinite perspective Hessian. The uniform entropy
   bound is integral_e^1 z^(sigma-1) dz<=1/sigma.

2. For the critical deficit the substitution z=|A|u gives an integrable
   u^(sigma-1) behavior at zero and u^(sigma-3) at infinity. This checks
   both endpoints 0<sigma<2; the lower estimate uses a real interval
   [|A|,2|A|] contained in [e,1]. The Hessian bound scales with e+|A|,
   including A=0, and does not assume the limiting cusp is C2.

3. On M(e+|A|)<=|w|<=r0/2 the two receiving deficits have size at least
   c|w|^sigma, while the central deficit is at most C|A|^sigma. A fixed
   large M absorbs the latter. This supplies a genuinely negative annular
   centered increment. Its lower-ellipticity integral is a logarithm.
   All potentially positive near/resonant increments were separately
   checked: the small-radius part costs
   r^(sigma-2)int_0^(r/4) w^(1-sigma)dw=O(1), and the middle part costs
   r^sigma int_(r/4)^(Mr) w^(-1-sigma)dw=O(1).
   The remaining fixed tail is uniformly bounded by the entropy range.
   Thus no unjustified global sign for H_e is being used.

4. Removing velocity jumps larger than one changes the bounded pair test
   by O(1). Under infinitesimal bounded killing the nonnegative pair
   numerator decreases; the normalization derivative is bounded above
   by Q_*Phi_e. This validates the O(m) error for the APC1 actual killed
   law. Spatially convolved source kernels retain the required even bounds.
   A hard physical boundary sink is not silently differentiated.

5. The function (1/2)log_+(1/u) is convex: at u=1 its derivative increases
   from -1/2 to zero. Jensen therefore has the correct direction. The
   small-variance density split uses log(mS)<=mS. Large variance and small
   mass are covered by pressure and mass exactly as stated. Monotone
   convergence acts on the nonnegative logarithmic collision integrand;
   both entropy endpoints are uniformly bounded before the limit.

6. With p_g=Q/m the perspective Hessian gives the exact dual quantity
   2m p_g^2|b_g-b|^2. Weighted Cauchy--Schwarz replaces one Gaussian feature
   by |V-b|^2 times that feature. The same positive mixture is then bounded
   by S/sigma. Matrix Young with eta=(1+m)^(-1) gives precisely the paid
   pressure remainder and the stated unpaid Fisher term.

## Source and hypothesis checks

The elementary entropy and annular proof is self-contained. The required
moment and pair-pressure bound was checked against APC1 in
`adaptive_pair_collision_20261025.md`: start at bounded velocity, retain
only |w|<=1, kill at the first larger jump, and keep its bounded rate.
The transfer to the previously reviewed PO-to-Holder bridge is explicitly
conditional on a uniform signed transport bound over starts, time offsets,
regularizations and horizons. An LlogL modulus is sufficient for the stated
uniform-integrability conclusion; no power modulus is claimed.

ISSUES: No material gap found in CPL1--6. Constants in the conditional
transport premise must retain the stated uniformity. The nonlinear smoothing
commutator reference in CPL6 should be read together with NCO; its existence
is an obstruction to an unproved proof step, not part of a positive closure.

NEXT OBLIGATION: Prove CPL4.2 by a signed spatial/time interaction, or a
stronger actual physical-time Fisher bound. The auxiliary Gaussian scale
derivative cannot be substituted for that missing estimate.
