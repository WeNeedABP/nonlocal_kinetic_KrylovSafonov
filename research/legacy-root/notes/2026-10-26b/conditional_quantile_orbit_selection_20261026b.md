# Local rank-orbit choices inside conditional physical-bin couplings

Date: 2026-10-27. Author: `/root/entropy_flux/tube_adjoint`.
Status: proved finite improvement to CBQ's cost matrix, not a sign claim.
Input: `conditional_bin_quantile_transport_20261026b.md`, frozen
`85c2329e97d1683578fa4c34095ac354dd0ef8f9`.
This uses RPA's existing freedom of measure-preserving rank permutations
on the ACTUAL normalized conditional laws. The additional observation is
that the two rank orientations can be selected separately on each small
reflection orbit, rather than once for an entire physical-bin pair.

## CQO1. Exact reflection-orbit coupling

For a fixed signed physical-bin pair, let `Q_i,Q_j` be its actual
conditional mark quantiles, and let `E^+(u),E^-(u)` be CBQ3.3's same-rank
and reversed-rank envelope costs. Define for `0<u<1/2`

    B^+(u)=E^+(u)+E^+(1-u),
    B^-(u)=E^-(u)+E^-(1-u).

On each pair `{u,1-u}`, select the identity if `B^+(u)<=B^-(u)` and
the reflection otherwise, using a deterministic tie rule. Equivalently,
let `A` be the reflection-invariant measurable subset where identity
is selected and define

    pi(u)=u on A,       pi(u)=1-u off A.

This is a Lebesgue-measure-preserving involution: reflection preserves
both `A` and its complement, while identity plainly preserves `A`.
Thus `(Q_i(u),Q_j(pi(u)))` for uniform `u` couples the two ACTUAL
conditional laws exactly. Its cost is at most

    U^orbit_ij=int_0^(1/2) min{B^+(u),B^-(u)}du
             <=min{U^+_ij,U^-_ij}.                    (CQO1.1)

The choice is based only on verified upper bounds, which is sufficient:
each selected map's actual paired-rank cost is bounded by the selected
sum. No inequality interchanging a supremum with a minimum is used.
All integrals retain their signs. One-null blocks are allowed as before.

Replacing CBQ3.4 by `min(C^rect_ij,U^orbit_ij)` preserves its exact
marginal lift, paired-mass minimax, and justified partial-synchronization
interfaces. The rank policy is chosen independently in each matrix
block; its two conditional marginals remain the same in every choice.

## CQO2. Finite formula from already enclosed rank cells

Let an even number `M` of uniform cells partition `[0,1]`. Write
`k*=M-1-k`. Suppose `e^+_k,e^-_k` are CBQ5.2's upper bounds on the
average cost over cell `k` for the identity and reflection maps,
respectively; its union-interval suprema are such bounds. Then

    U^orbit_(ij,M)=(1/M) sum_(k<k*)
             min{e^+_k+e^+_(k*), e^-_k+e^-_(k*)}      (CQO2.1)

is a rigorous implementable upper cost. Select identity or reflection
on the WHOLE paired cells according to the smaller sum. Both maps
preserve the union of those two cells, and the orbits are disjoint.
Therefore the complete rank map preserves Lebesgue measure exactly.
The matrix bound obeys

    U^orbit_(ij,M)
      <=min{(1/M)sum_k e^+_k,(1/M)sum_k e^-_k}.       (CQO2.2)

For odd `M`, add the middle cell's contribution
`min(e^+_middle,e^-_middle)/M`: both identity and reflection preserve
that cell separately. The half-rank point has zero measure.

Only pairwise sums and minima are added to the existing per-cell
arrays. No new global transport variables or mass adversary are needed.
As before, mathematical interval enclosure and floating evaluations
must be distinguished; a numerical implementation needs outward error
control before its values become certificates.

## CQO3. General finite within-block rank assignments

More generally, for equal rank cells `J_k` of length `1/M`, any
permutation of the cells with translation inside each cell preserves
Lebesgue measure. Coupling actual conditional quantiles through this
map therefore preserves both conditional laws exactly. For a pair
`J_k,J_l`, an upper bound on

    H(Q_i(u)-Q_j(u+(l-k)/M)),       u in J_k,

is obtained from their corresponding CBQ interval unions. A finite
assignment minimizing the sum of these upper costs supplies another
valid per-physical-block matrix entry. Doubly stochastic mixtures of
these cell maps are also allowed. Product sampling within rank cells
is a further valid competitor if its cost is separately enclosed.

This is the existing finite rank-permutation principle applied locally
inside a physical-bin conditional distribution, with CBQ's density-ratio
envelopes. It does not claim an optimal conditional transport map, or
make all kernel shape uncertainties independent in the actual process.
The inexpensive reflection-orbit subgroup in CQO2 is already no worse
than CBQ's two global orientation choices.
