# Audit of the merged time–phase native barrier

Date: 2026-11-05. Reviewer: `/root`, independently reconstructing the
written calculation of `/root/native_overlap`.

CANDIDATE_VERSION: `notes/native_overlap_merged_time_phase_barrier.md`,
Git blob `b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent proof followed by root
reconstruction; no formal verification or external expert review.

VERDICT: **NO_GAP_FOUND in the explicit barrier/source lemma and its
conditional native reduction.** The finite-height spatial overlap theorem
and the exact unrestricted target remain unproved.

## 1. Scope and inputs actually inspected

The complete candidate, LPB and its matching audit, FLR and its matching
audit were read. LPB's full radial estimate and native range/exterior
ordering are the inherited inputs. This audit reconstructs their use here;
it does not independently re-prove the entire failure-blowup chain or the
original target. The original increment-even row is retained throughout.

## 2. Positivity and confinement

Write `r=(2+t)^(1/sigma)`, `y=(x-tv)/(1+t)`, and
`R=(r^2+|y|^2+|v|^2)^(1/2)`. Both `r` and LPB's
`Rhat=(1+|y|^2+|v|^2)^(1/2)` are at most R. Monotonicity and
nonnegativity of `L_gamma` give `Phi_alpha<=2 Psi_alpha` exactly.

There is also a direct coefficient choice from the inherited positive
fields. If LPB has `W_i/alpha+K_old Phi_alpha>=Phi_alpha`, then
`W_i/alpha>=-(K_old-1)Phi_alpha`. Thus any
`K>=2(K_old-1)+1` gives

    W_i/alpha+K Psi_alpha
      >=[K-2(K_old-1)]Psi_alpha >=Psi_alpha.

The same classical/exterior diagonal used for LPB is sufficient. This
confirms that K does not acquire a hidden horizon or alpha dependence.
The candidate's direct exterior argument is consistent with this simple
comparison. Bounded limiting height controls both v and x on a fixed strip.

## 3. Most fragile calculation reconstructed: time-dependent radial mass

Put `theta=t/(1+t)` and `X=x/(1+t)`. Completing the square yields

    R^2=(1+theta^2)|v-theta X/(1+theta^2)|^2
          +r^2+|X|^2/(1+theta^2).

In LPB7, the radial mass is therefore at least r, and the velocity
dilation lies in `[1,sqrt(2)]`. Stable scaling contributes only the
factor `(1+theta^2)^(sigma/2)`. The full absolute curvature is bounded by
`C R^(2alpha-sigma)<=C r^(2alpha-sigma)`, because `2alpha<sigma`.
This is the point that removes the earlier nondecaying phase term.

For transport, `T y=-y/(1+t)` and `T v=0`, so

    T Psi_alpha=R^(2alpha-2)[r r'-|y|^2/(1+t)].

After discarding the nonpositive term, `2alpha<2` and `R>=r` give

    T Psi_alpha<=r^(2alpha-1)r'
       =(1/sigma)(2+t)^(2alpha/sigma-1).

No absolute bound on the favorable transport term is asserted or needed.
Combining this with the full absolute collision estimate proves the
displayed bound for every admissible original row, without differentiating
that row or changing any receiving value.

## 4. Native limit and parameter order

The original normalized source tends to zero after the native classical
index is chosen. On each fixed finite horizon the explicit source tends
uniformly to `C/(2+t)`. Smooth local convergence of the barriers preserves
FLR's finite-contact passage; the genuine far receivers remain original.
The common-subsequence and time-synchronization argument is unchanged.
Nonnegative barriers preserve the same complementary-deficit separation.

The limiting integral is `C log((2+H)/2)`. At positive alpha the integral
is instead

    C sigma/(2alpha) [(2+H)^(2alpha/sigma)-2^(2alpha/sigma)].

The candidate explicitly keeps H fixed before alpha tends to zero. The
audit does not approve an arbitrary growing `H=H_j` diagonal. A later
large-time proof must use the already extracted limiting fields or supply
its own quantitative simultaneous order.

## 5. Consequences and limits

The source improvement is supported. By itself it establishes no spatial
projection overlap. In particular, it does not remove ODS's deleted-tail
potential: ODS already retains a logarithmic horizon range cost, and its
factor `exp(CN)` comes from the removed jump rate multiplying the raw
deficit. A different estimate is needed to remove that factor.

NEXT CHECK: derive the minimum/receiver defect measure with the new source
and identify which geometric quantity it controls. Retain singular time
losses when passing classical minima to the common epigraph limit.
