# Independent audit of the common-graph static diagnostic

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_common_graph_static_gate_test.md`, revised to
retain the radial cutoff in its actual experiments.
Outcome: **NO GAP FOUND after the cutoff clarification.** This remains
a static diagnostic and supplies no compatible kinetic path law.

The main delicate density step CGS5 survives the source-dependent digit
reset. For a fixed output y, its period and output digit are fixed.
Each possible old digit d0 determines exactly one preimage y0 in that
same period. At fixed source x and hidden B, the map from A to y on
that branch is affine with derivative epsilon_j q_theta. Its indicator
contains every source-dependent reset condition; discarding that indicator
only increases the density. Integrating the Gaussian B and summing the
M_j possible old digits produces precisely the displayed upper bound.

The drift estimate used before that step is also valid. The coarse digit
field is constant on a partition with minimum cell width ell_j. A shift
of size o(ell_j) has at most three contributing cells at each image
point, so x+h_j b_<j(x) pushes the uniform source to a bounded density.
The remaining drift is bounded by C epsilon_j Lscale_j. Integrating the
supremum of a width-epsilon_j Gaussian over shifts of that size costs
C(1+Lscale_j), independently of any fine-scale discontinuities. Therefore
the endpoint density is at most C M_j(1+Lscale_j)<=C j^(5/4), which is
stronger than the requested C a_j^(-2).

The radial cutoff must be retained for exact domination by rho, whose
spatial support is bounded. Without it the Gaussian A gives positive
endpoint mass outside that support. This was identified during the audit
and the source now uses the cutoff in the experiment, keeping the
untruncated Gaussian only as a dominating density calculation. The cutoff
has probability tending to one, so the finite-quantization information
argument is unaffected.

Uniform source digits are independent of the new Gaussian pair. Hence
the wrap probability estimate is valid despite correlations among
different source digits. The coarse-boundary event tends to zero by the
chosen scale separation, and the tail amplitudes are uniformly o(r_j).
These facts give the stated unconditional decoder convergence.

For raw conditional information, every fixed finite Gaussian quantization
is decoded with error tending to zero, while its entropy conditional on
the retained label approaches the untruncated entropy. Finite-alphabet
entropy continuity and the usual error bound therefore give arbitrarily
large information lower bounds. No continuity of infinite-alphabet
relative entropy is presumed. For noisy observations, conditional relative
entropy to the Cauchy channel centered at the known y0_j is bounded by
the stated shift cost; the pathwise remainder bound then gives the
sigma-power estimate. The hidden Gaussian need not remain independent
of the retained label after radial conditioning for this upper bound.

The source correctly withholds a conditional velocity maximal estimate,
an X'=V realization, and a predictable stable compensator. The static
digit replacement would not by itself justify any of those statements.
