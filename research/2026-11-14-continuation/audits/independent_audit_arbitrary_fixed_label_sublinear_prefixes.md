# Independent audit of arbitrary fixed-label sublinear prefixes

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

Exact source read in full:

- SCT v1, `../notes/self_similar_amplitude_prefixes_are_sublinear_for_every_fixed_phase_label.md`, blob `429d6a11ce327f1a49dc8e08aefae0efd33abb5d`.

Result: **PASS for the explicit finite-prefix bound, arbitrary fixed
bounded-label sublinearity, full velocity tails, and the L2-label
extension.** No uniform native changing-label estimate is supplied.

## The finite stopping depth is uniform in velocity truncation

A word of depth n appearing at h>=h_f has a parent scale larger
than C_0h_f and at most r_max^(n-1). This proves SCT3, with its
harmless extra integer margin. Since C_0 has a structural positive
lower bound, replacing h_f by H exp(-L) gives n<=C_1L+C_2 uniformly
in the velocity support radius. Increasing that radius can only
remove fine stopping words; it does not require a larger depth bound.

The original SMT prefix-mean argument still pays all selected words
by the terminal L2 norm: the positive gap form is defined with the
independent residual X' prior, and conditional Jensen averages the
original terminal X. Restricting the nonnegative word sum cannot
increase its bound. The residual norm is charged only at the finitely
many depths that actually appear. This gives the displayed truncated
martingale-tail sum, while the bounded-label cylinder decoding error
retains its complete stable O(h) probability.

## Full tails and the qualitative limit

The velocity cutoff changes total output mass by delta_R and its
numerator by at most B delta_R in L1. The quadratic perspective
therefore costs 3B^2 delta_R at one amplitude, hence exactly the
stated 6B^2 L delta_R upper bound for two amplitudes over the
finite logarithmic prefix. Spatial conditioning at a fixed v is
unchanged by the cutoff, so the unnormalized truncated spatial
tail cost is bounded by the full one. Normalizing the comparison
probability and multiplying back its mass introduces no inverse
retained mass.

The spatial cylinder filtration generates X and retains V. Its
L2 martingale tails tend to zero, and a sum of at most C_1L+C_2
of those tails divided by L tends to zero by Cesaro convergence.
Fixing R first and then using tightness proves SCT2 for the full
velocity probability. The order of these limits is explicit and
requires no moment assumption.

The orthogonal increment identity SCT6 follows by nonnegative
Tonelli: the kth increment is counted min(k,N+1) times. The
example using an absolutely summable series of digit functions
at sufficiently separated indices can indeed make this displayed
upper-bound cost exceed any prescribed sublinear modulus along
a subsequence. The source carefully does not turn that fact into
a lower bound on the actual amplitude integral.

## Density proof and exact uniformity scope

On the fixed input space L2(mu), each stable amplitude gap is a
positive quadratic form bounded by the identity. Its integrated
form is bounded by L times the identity. The triangle inequality
for its square-root seminorm gives SCT7. Bounded finite-depth
spatial labels are dense in L2(mu), and each has the finite SMT
cost needed to apply SAT. Approximation therefore proves the
claimed qualitative result for every fixed L2 label.

The sufficient uniform-family conditions in the source follow
directly from SCT1: uniform bounded labels, uniform velocity
tightness, and uniform spatial martingale convergence, with the
same spatial geometry. None is silently deduced from pointwise
convergence of individual labels. The theorem remains a gamma=1
statement for the fixed self-similar product prior; variable
conditional spatial priors would destroy the common operator
used in the proof.

Provenance: the reviewer authored SMT and SAT and independently
derived SCT7 before the source was written. This separate audit
reconstructs independent_route's stronger finite-depth estimate,
its tail and limit accounting, and the complete assembled theorem.
