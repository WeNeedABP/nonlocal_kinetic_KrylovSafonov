# Bounded-count reset entropy and energy transfer

Date: 2026-10-26. Author: /root/solution_overlap.
Status: algebraic corollary of independently audited SRE; author checked.
The unrestricted target remains unresolved.

Use the same compatible marked reference and actual original residual
kernel as single_reset_entropy_transfer_20261025c.md. Allow at most N
added tagged resets before disabling the addition. Suppose j/K<=M,
with bounded total added rate for each member of the comparison family.
The predictable compensator gives E_Q integral j=E_Q N_tag<=N, so

    H(Q|P)<=N log(1+M).                               (BCE1)

More precisely, for finitely many nonoverlapping predictable sequential
stages k (at most one stage active at a time), each used at most once and
having pointwise ratio bound M_k, the entropy is at most

    H(Q|P)<=sum_k log(1+M_k).                         (BCE2)

These are augmented-path entropies. The same current auxiliary marking
is present under P and Q; all original residual jumps remain active.
For each fixed parameter value the finite-rate likelihood is justified
as in the SRE audit. The bounds do not arise from conditioning out noise.

Let a normalized PDE gap 0<=g<=1 have initial value <=epsilon and original
drift bounded by eta. Write delta=epsilon+eta T and
d_delta=delta(1+log(1/delta)). The original maximal-supermartingale argument
from SRE5, followed by entropy transfer, gives

    E_Q sup g <= b
       :=min(1,[H_bound+log2]/log(1/d_delta)),         (BCE3)

when 0<d_delta<1. The exact original-K square identity now contains at
most N tagged square differences. Terminal square costs at most sup g,
each negative tagged square difference costs at most sup g, and each
tagged squared increment also costs at most sup g. Consequently

    E_Q integral Gamma_K(g) <=(1+N)b+2 eta T,
    E_Q integral Gamma_j(g) <=N b,
    E_Q integral Gamma_(K+j)(g) <=(1+2N)b+2 eta T.    (BCE4)

The statements are unchanged for a coordinate of a joint path system:
only tags changing that coordinate enter its square identity, while the
whole joint entropy controls its supremum. The actual generator residual
must be used in eta, including approximation errors if present.

This permits a fixed number of finite-rate preliminary steering resets
before the single intense strip reset of SRE3. If those preliminary ratio
bounds are fixed and the strip ratio is O(1/l), then H_bound=O(1+log(1/l)).
No success geometry is inferred from the count bound alone; the actual
crossing event or pressure-moment lower bound must still be supplied.

A useful scale choice if the second coordinate was also precontrolled is

    L=log(1/delta),      l=L^(-a),       0<a<1.

Then b=O(log L/L) and b/l=O(log L/L^(1-a)) tends to zero. Thus even an
O(b) actual second-coordinate energy can pay the same-U strip comparison
whose squared cost is O(b/l), instead of requiring that coordinate's
uncontrolled O(delta) energy. This is only a rate calculation using the
displayed actual-energy interface. It does not identify positions within
the strip or establish their missing spatial translation bound.
