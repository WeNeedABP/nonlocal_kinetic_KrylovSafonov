# Independent audit of the fixed graph linear amplitude loss

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Result: **PASS as a frozen-prior obstruction; no native-law conclusion.**

Exact source: `notes/a_fixed_compact_graph_prior_has_linear_logarithmic_amplitude_loss.md`,
blob `5bb50760e64f185783024ad102e19a0975573a0c` (GGP v1).
Exact local input: GLB `1940a0917f861d0bbc3a0d180acc9c601ddd9390`.

The auditor authored GLB's short-block phase and full-density comparison
after a shared discussion with root and the GGP author. This audit is
therefore an independent verification of the saved recursive assembly,
limits, and scope, with explicit shared provenance for its local lemma.

## Checks of the complete assembly

1. The integer spatial grid delta_n=b^(-n) and real kinetic age
   h_n=delta_n^(sigma/(sigma+1)) satisfy every required relation for
   arbitrary real 0<sigma<2. The grid commutes with translation by one;
   no integer assumption on the stable order or on the age ratio is made.

2. Each nearest-rounding correction has sup norm at most rho_n/2.
   Their geometric sum gives one uniformly convergent periodic velocity
   graph for each color. A single smooth velocity label is exactly binary
   on all finite-stage and limiting supports. The limiting prior and
   label do not depend on the lower cutoff.

3. The identity x+h_n V_(n-1)=(1-r)x+r R_(n-1) proves monotonicity
   before rounding. Each old step-map value has at most one interval,
   so the number of nonempty parents in a period is at most the number
   of grid values in its degree-one range, plus one endpoint interval.
   Skipped grid values and arbitrarily short surviving parents cause no
   increase. On every parent the slope and constant are exactly those
   required by GLB, and total positive velocity-jump variation is
   1/h_(n-1). The small uniform velocity deviations verify GLB's
   cross-color separation at arbitrary parent pairs.

4. GLB's positive band constant is uniform once r is below its fixed
   threshold. Increasing b afterward only decreases the retained global
   density errors. Thus choosing b also to pay the limiting-graph error
   does not invalidate the local theorem. The output displacement to the
   limit is O(delta_n r^(1/sigma)); the full stable L1 translation bound
   converts it to O(r^(1/sigma)), uniformly over the whole fixed-width
   age band and both amplitudes.

5. The two-color perspective b^2/(a+b) has both partial derivatives
   bounded in absolute value by one. Consequently every density
   comparison pays the complete numerator AND denominator. No receiving
   color is analyzed in isolation from the other color's density.

6. The real-line wrapping comparison uses X uniform on one period,
   bounded graph velocities, and the FULL stable tail at radius h.
   Its probability is O(h) for every stable order because the stable
   parameter is kappa h^(sigma+1). The periodized colored law can be
   coupled to the real colored law with that error; its full potential
   discrepancy is O(h). This error tends to zero on each fine band and
   is summable across the geometric sequence.

7. The bands are disjoint for the chosen small age ratio. Counting the
   complete bands above any lower cutoff gives L/|log r| minus a fixed
   constant. The omitted ages have nonnegative WHOLE channel gaps by
   data processing. This is legitimate after GLB has paid the signed
   output-region issue; it is not a renewed pointwise sign assertion.

8. Full phase mollification has a coupling displacement at most
   eta(1+h), and the label remains binary on its fixed plateaus.
   Integrating the stable translation estimate from the finite h_min
   gives exactly C eta h_min^(-beta). Choosing eta after the finite
   prefix proves the stated smooth compact corollary, with no assertion
   of a single smooth prior having the infinite-prefix lower bound.

No correction is requested. The construction excludes the proposed
unqualified o(log cutoff) statement for arbitrary fixed compact phase
priors. It is nonproduct and does not contradict SAC/SMT/SAT/SCT. The
all-scale likelihood premise is explicitly open in GGP v1, and no
admissible kinetic evolution, native failure sequence, or classical
counterexample to the authoritative Holder target is supplied.
