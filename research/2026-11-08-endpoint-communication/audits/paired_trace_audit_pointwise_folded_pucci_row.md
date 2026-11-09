# Independent audit of the pointwise folded Pucci row

Date: 2026-11-09 UTC. Auditor: `/root/paired_trace`.
Candidate: notes/pointwise_folded_pucci_row_native_realization.md.
Frozen candidate: 7c1ff7b4ed5a69584c75f81e158f04698308def3.
Disposition: **NO_GAP_FOUND in the stated pointwise-row realization and
fixed-profile common-family theorem.** Written mathematical reconstruction;
not formal verification or a target-resolution certificate.

## Sources and independence

I read the entire candidate and independently reconstructed its coercive
comparison, law change, limit identification, native estimates and
selection extension. FCT, FHC and the complete inherited FHS source and
audit had just been read in full for the separate FHC audit
116dafab437054a3d4366bc572db1bbf78948b74. MRP's exact continuous-profile
realization and AHB's range/growth conventions were also read in full
during this window. I did not author the proposed row or its proof.

The parent independently proposed the row, and cohort_decoder wrote
the candidate. This audit is author-independent. The abstract
discounted Hunt selection is inherited from FHS; the new point checked
here is its application to this EXACT continuous pointwise generator
with folded raw-curvature constraints.

## The pointwise comparison and all constants

Write D=delta_w^2 H and a=D/[epsilon(t)r(w)]. The candidate's row is

    q=(Lambda+lambda)/2-(Lambda/2)psi(a).

Its range is [lambda/2,Lambda+lambda/2], and it is even because D and
r are even. For every original k in [lambda,Lambda],

    (q-k)D
      <=(Lambda-lambda)|D|/2-(Lambda/2)D psi(a)
      <=-(lambda/2)|D|+(Lambda/2)epsilon(t)r(w).

The last step uses |a|-a psi(a)<=1. Thus the error after the generator's
factor 1/2 is precisely at most (Lambda/4)epsilon(t)r(w). The
definition eta=(Lambda/4)epsilon int r nu pays the WHOLE annulus
error for every n, with no missing factor of two.

For the concave tent, each jump remainder is nonnegative, and

    delta_w^2 H=s(U)delta_w^2 U-R_pair.

Since |s|=1, |delta_w^2 U|<=|delta_w^2 H|+R_pair. The original
concavity compensator contains (1/2)int k R_pair nu dt, so its
lower bound is (lambda/2)int R_pair nu dt. Its continuous local
time is favorable and remains present. These constants suffice to
give BOTH inequalities in FPR10, including the displayed lambda/4
raw-curvature coefficient.

The maximum of |q-k| over the two intervals is Lambda-lambda/2,
which is <=Lambda. Hence |dB^n|<=Lambda int_E_n|delta^2 U|/2 is
bounded by (2Lambda/lambda)dK^n, exactly the stated C_0.

## Finite-annulus likelihood and the old concavity clock

Replacing the row on E_n has a bounded, strictly positive intensity
ratio and a finite annular quadratic clock on each finite strip.
The resulting likelihood is therefore legitimate. Its discontinuous
martingale has zero covariation with any continuous martingale part
of the raw field.

The raw drift is the paired integral in FPR8. For H, the original
martingale part has jump Delta H, so its changed compensator gives
the paired delta^2 H integral in FPR9. The OLD path clock C^k remains
an adapted predictable finite-variation process under this equivalent
finite-prefix law, and its pathwise lower inequality still holds.
It need not equal the new law's concavity compensator. The candidate
expressly preserves this distinction, which is essential.

Adding eta dt makes K^n increasing. The two continuous phase
constraints H-e plus or minus U/C_0 have decreasing clocks
K^n minus or plus B^n/C_0. The annular curvature constraints are
also supermartingales by FPR10. Thus the proof does not require
convergence of a cusp sign or of C^k.

## Uniform native estimates and exact row identification

The altered rows stay in one fixed stable interval. Consequently
the AHB range estimate applies directly on each new law; no
annular likelihood norm is used in the native error estimate.
Optional sampling of H-e gives E K^n<=C D_alpha+E_T. Integration
by parts with continuous K^n and H-e gives the displayed quadratic
clock estimate because H-e<=1/2 and H-e>=-O_*-E_T. The constants
are uniform in n. General births have finite locally uniform bounds,
though their deficits need not be small.

For a compact smooth phase test, the small-mark difference between
the annular row and q costs C n^(-(2-sigma)); the large tail costs
C n^(-sigma). Both are uniform in the old hidden history and the
departure phase. For each fixed nonzero w, the prescribed q is
continuous in (t,z), because H and epsilon are continuous and r(w)>0.
The smooth-test r(w) envelope is integrable against nu. Dominated
convergence therefore makes the prescribed generator continuous.
Its transport part is bounded for a compact phase test.

The limiting martingale problem consequently has EXACT generator
A_epsilon. This is stronger than merely retaining a relaxed row
inside the structural box. The standard smooth-test identification
of the semimartingale characteristics gives its explicit compensator
q_epsilon(t,Z_(t-),w)nu(dw)dt, zero symmetric drift, and zero
continuous velocity covariance. The finite-annulus profile
constraints pass separately by the fixed continuous-field argument.

Their canonical Doob--Meyer decompositions recover
|dB|<=C_0 dK and the full curvature inequality. No pointwise limit
of an original history-dependent row, or of its old concavity clock,
is used. Predictable clocks are continuous because the actual phase
has no predictable jumps and the profile is continuous.

## Common phase family, conditional estimates and infinite horizon

The all-birth nonemptiness, locally uniform moment bounds, continuous
fixed generator and closed annular constraints meet the FHC/FHS
selection hypotheses. Additivity of e and the curvature clocks
preserves conditioning and pasting. Selection therefore gives one
normal strong Markov Hunt PHASE family on each fixed finite strip,
all with the same explicit pointwise q_epsilon. It does not require
uniqueness of that martingale problem.

Using the same selected phase kernel over the original initial
(Z_0,I) law preserves the initial tag and makes the subsequent
continuation tag-independent at a given phase. Recomputing the
native budget on this law gives its own clipped fidelity, raw BV,
continuous/BV clipping source and full bracket estimates. Conditional
POST estimates retain the deterministic future debit int eta.

The limiting concavity identity also checks exactly:

    dC^d=dK-eta dt+s(U_-)dB,
    0<=dC^d<=(1+C_0)dK.

It follows by comparing Tanaka with dH=dM^H-dK+eta dt. The negative
eta term is favorable in the upper bound. No continuous local-time
piece is discarded, so the buffered branch-change argument remains
valid.

Finally epsilon(t)=alpha^2/(1+t)^2 gives E_T<=C alpha^2 uniformly
in T. Diagonal compactness can produce a global actual law with
the same fixed generator and all local constraints. The candidate
correctly separates this from a global common Hunt family: the
separately selected finite-strip families need not agree, and their
ordinary weak limit is not declared Markov.

## Exact limitation

The continuity modulus of q_epsilon can depend on the fixed profile,
alpha, epsilon, and the mark scale. The proof supplies no uniform
transition modulus or spatial overlap. Marking a true source on
this selected law is permissible; replacing its law by a later
likelihood still requires the appropriate new source/selection
argument. The native signed-current and physical-time trace gates
are not solved by this realization theorem alone.

The supported new result is the explicit tag- and history-independent
continuous pointwise row together with a full native raw-curvature/BV
ledger and a summable deterministic debit.
