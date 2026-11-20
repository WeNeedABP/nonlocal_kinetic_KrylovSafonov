# Independent audit of the mirror Schur two-mark estimate

Date: 20 November 2026. Auditor: `/root/native_challenge`.

```
CANDIDATE_VERSION:
  notes/mollification_mirror_schur_two_mark_geometry.md
  Git blob 616a33b81a313985455bd5f4588a0ac6f3de2456
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent reconstruction from the complete source. Not formal
  verification; actual native source/core transfer is expressly excluded.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked G1--G20, trimmed-clock Chernoff bound, Palm carrier, both tail
  mechanisms, all powers of b/r/delta, and conditional Hellinger step.
  Did not prove native spatial purity, operational velocity cores, or
  payment of their omitted tails.
VERDICT:
  NO_GAP_FOUND in the stated scalar-clock and bounded-core scope.
ISSUES:
  None requiring correction. A tail allowance uniform in lag does not
  pay the fine-width integral, and the candidate correctly retains it.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  The ONE future plus CURRENT remaining-variance branch and the order
  of the conditional Hellinger estimate before clock averaging.
```

## 1. Exact Schur geometry and original current carrier

For the matrix in G2, direct inversion gives the velocity leverage
`1/[2b(q+c0)]`, while regression by `beta_q=S1/(S0+q)` gives spatial
conditional covariance `2bD_q I`. These are different Schur quantities;
the candidate keeps them distinct.

Fubini over the original variance mark and its variance location gives
`int nu(dQ)int_0^Q f(Q-eta)deta=(c_a/a)int q^(-a)f(q)dq`.
Thus the complete source-score measure is exactly G5. This manipulation
is applied only after a pointwise conditional bound eliminates the
source/height dependence. It does not factor a future-dependent native
source budget.

## 2. The trimmed largest-atom bound

Let theta=r z^(-a). After splitting future atoms at z/2, the event of
at least two larger atoms costs O(theta^2). With exactly one such atom,
independence of the smaller-atom sum and its truncated first moment
give O(theta^2) again.

For the remaining case, choose `t=2 log(1/theta)/z`. Convexity gives

    r int_0^(z/2)(exp(tQ)-1)nu(dQ)
       <=C_a theta[exp(tz/2)-1]<=C_a.

Chernoff at level z then costs `exp(C_a-tz)<=C_a theta^2`.
The calculation uses a finite truncated first moment, never the full
stable first moment. For theta not small the probability bound is
trivial. This reconstructs the complete trimmed-sum statement G6.

The variance minimization formula for K permits centering at the time
of the largest atom, so `K<=r^2(S0-J_*)`. This proves G7 without
mistaking one broad rank-d covariance for a full phase covariance.

## 3. Mirror-weighted tail and the two branches

The exact identity
`D_q=K+(S1^2/S0)q/(q+S0)` implies
`D_q<=K+r^2 min(q,S0)`. With `z=h/(2r^2)`, the event D_q>h therefore
lies in the union of K>h/2 and {q>z,S0>z}.

On the mixed branch, discard the positive c0 from the denominator:
`int_z^infinity q^(-a-1)dq=z^(-a)/a`. The stable tail then gives
`C r z^(-2a)`. No independence between S0 and c0 is needed.

On the two-future branch, `c0=S0K/S2>=K/r^2>z`, and the exact beta
integral gives `C c0^(-a)`. Together with G7 this is
`C r^2 z^(-3a)`. For theta<=1 it is bounded by the mixed order.
For theta>=1, the total mirror mass is `C/r`, from scaling and the
finite negative Gramian moment, while `r z^(-2a)=theta^2/r>=1/r`.
This proves G8 in all regimes.

Layer cake for exp(-H/D_q) gives a Gamma integral with index 1+2a.
The separate two-future bound gives index 1+3a. Substituting
`H=c delta_x^2/b` and the outside factor 1/b yields exactly

    b^(2a-1)r^(1+4a)delta_x^(-4a),
    b^(3a-1)r^(2+6a)delta_x^(-6a),

respectively. These verify G15--16. In particular the critical mixed
branch remains present.

## 4. Conditional geometry and the explicit discarded tails

On a fixed clock/source fibre, `0<=beta_q<=r`. The bounded-velocity
and spatial-separation assumptions imply separation of the adjusted
means x+beta_q v by at least delta_x/2. A nearest-set classifier
therefore has Gaussian errors for each colour. Cauchy--Schwarz on its
two decision regions costs only a change in the exponential constant
and produces `C sqrt(M0M1)exp[-c delta_x^2/(bD_q)]`.

This is done BEFORE clock averaging. Taking a square root of the
averaged polynomial stable tail would lose an exponent and is not
the proof supplied. Uniform conditional masses then permit the bare
clock integration G8, even if the actual source labels themselves
depend on the clock.

G20 follows by expanding one square root at a time and applying output
Cauchy--Schwarz. Its tail terms are actual positive population masses
on their original fibres. A fixed tail fraction epsilon consequently
costs `C M sqrt(epsilon)/(b r)` and cannot be discarded across an
unbounded logarithmic scale window.

The stated native limitations are material: phase-separated low/high
height sets can be separated only in velocity, and intermediate bridge
velocities are not bounded merely because the physical endpoints are.
The candidate proves the geometric estimate under its declared cores
and leaves those source/receiver transfers open. No stronger native or
target conclusion is justified by this audit.
