# Audit of activity-priced dyadic regularization and the common-level calibration

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Status: **NO_GAP_FOUND in the stated auxiliary scopes**. This is
an independent written audit, not a formal verification or a
claim that either note proves the unrestricted target.

Exact complete candidates read:

- APR34, `notes/duality_activity_priced_dyadic_costate_regularization.md`,
  **531cfbd386539cd1334281f2c0a40ae168f36e58**.
- THP34, `notes/duality_two_state_height_price_and_common_costate_level.md`,
  **042dd676027b30b7c0c62b00fcb8f6c738ca06fe**.

The full UCO, UVC, FPO and DMC dependencies had already been read
and separately checked in the audits identified by APR. This
audit rederives the new resource, exact dyadic price and finite
calibration; it does not claim a new full historical dependency
audit.

## 1. APR34

The activity h(w)=min(|w|^2,1) is integrable against the original
stable mark measure at both ends. Its occupation/rate pairing is
linear even for separate cohorts. A reference budget with a strict
margin is legitimate. Applying the same scalar concave-value
argument in two coordinates gives nonnegative multipliers and
the displayed joint Slater bound. This is correctly described as
a newly declared program, not a resource imported into old laws.

One physical fair jump pays s h(w), and therefore the midpoint
inequality has factor 2s h(w). At depth n, the unfinished branch
has probability 2^(-n) and its mark has length 2^n r; hence the
exact sum A4 has the correct factors. For 0<r<1, the split at
N=ceil(log2(1/r)) gives r^2(2^N-1)+2^(1-N). Writing u=2^N r
in [1,2), the bound u+2/u<=3 is correct. For r>=1 the sum is
exactly 2. Thus C_infinity<=min(3r,2) is valid.

The terminal exceptional branch has mass comparable to r/R;
sublinear growth bounds its value by C r R^(beta-1), with the
fixed compact start/target terms included. Applying both forward
and reverse trees gives A7. In a justified full-space scope this
yields the stated velocity Lipschitz and oscillation constants.
Two resets cost at most 4s; the intervening finite baseline
activity vanishes with its physical duration. The statement
retains FPO's receiving/source and native box qualifications.

The large-displacement bounded cost is a real limitation. It
would be incorrect to infer that a global truncated activity
budget prevents nearly instantaneous phase operations, or that
the estimate eliminates the time-dependent value level. APR
does neither.

## 2. THP34

Symmetrizing the two allocations preserves the own-height
constraint and cannot decrease the concave overlap. The remaining
one-parameter function T theta(1-theta) is increasing up to
theta=1/2, so the constrained optimum and its derivative are
exact. The two quadratic first variations are theta^2 and
(1-theta)^2. Subtracting tau F with tau L=1-2theta leaves
theta^2 at all four colour/site combinations. Consequently the
gauged backward value (T-t)theta^2 and the exact primal/dual gap
T theta^2 are correct.

The large-allowance scaling gives theta=alpha d/T,
tau/alpha=1-2alpha d/T and gap alpha^2 d^2/T. For
d=alpha^(-kappa), kappa>1/2, this gap is larger than O(alpha).
Thus the claimed warning is mathematically sharp: proving only
phase-flatness and a strict normalized multiplier does not erase
the common level.

The model omits the original nondegenerate kinetic source law.
Its status as a diagnostic, rather than an admissible target
counterexample or an obstruction to every source-aware argument,
is essential and is stated correctly in the candidate.
