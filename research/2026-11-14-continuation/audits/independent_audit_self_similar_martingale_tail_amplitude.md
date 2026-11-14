# Independent audit of the self-similar martingale-tail amplitude theorem

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Result: **PASS at the stated finite-tail-energy, gamma=1 scope.**

Exact source: `notes/self_similar_amplitude_budget_with_spatial_martingale_tail_energy.md`,
blob `84fb78795e74c6a8254fd4b95bbaf190688b0ddb` (SMT v1).
Dependency reconstructed in this run: SAC v1,
`db3b43fa486703db4441ba5622aa88b66d6ad825`.

The auditor had independently reached the finite spatial martingale-tail
scope and communicated a complementary prefix-potential monotonicity
argument before reading this source. This is therefore an independent
check of the exact saved proof, not independent discovery of its topic.
The author owns the stronger terminal-label Jensen implementation used
in the saved proof.

## Exact points checked

1. For every fixed residual spatial prior and parameter u, the two
   amplitude potentials act on the SAME input Hilbert space L2(m_v).
   Stable convolution gives operator order for T* T even though the
   output L2 probability spaces depend on amplitude. Their positive
   difference is a contraction. No operator commutation is used.

2. SMT5 keeps its two spatial variables distinct. The original terminal
   X is averaged within its cylinder to produce c_C(v). The independent
   residual X' defines the fixed observation operator. Since A_C is
   already fixed for this cylinder and acts only on v, convexity of
   its positive quadratic form gives exactly the displayed Jensen
   inequality. It does not substitute c(X',v) for the original label.

3. Multiplication by the cylinder probabilities and Tonelli convert
   the word sum into a sum on the unique original X branch. For each
   fixed terminal function c(X,.) the amplitude intervals have the
   same structural overlap as SAC, including unequal fixed contraction
   ratios. Integrating their multiplicity against the scalar Stieltjes
   measure proves SMT6 with the terminal L2 norm. The test function may
   depend on that terminal X because the branchwise bound holds for
   every test function on every branch.

4. The full residual-space amplitude gap is itself a positive
   contraction quadratic form. Hence its value on c_C+e_C is at most
   twice its value on c_C plus twice ||e_C||2 squared. Summing the actual
   stopping-line age intervals gives precisely the unweighted sum of
   spatial martingale tails in SMT9; no boundedness of ordinary
   martingale square variation is substituted for this stronger cost.

5. The cylinder revelation error remains valid for an arbitrary bounded
   phase label. A predictor that uses the decoded cylinder agrees with
   the revealed posterior on correct decoding, and the error is at
   most 4B squared on the complementary event. The full stable tail
   gives the summable O(h) error exactly as in SAC.

6. Orthogonality gives sum_n ||c-c_n||2 squared = sum_k k||Delta_k||2
   squared with n beginning at zero. The Holder estimate and its
   logarithmic sum retain their dependence on the spatial regularity
   constant. A fixed smooth approximation does not make that constant
   structural across a native approximating sequence.

7. Spatial mollification carries the original latent label. Both
   density and numerator are convolved by the same mollifier, so SAC's
   two-region argument applies. The proof correctly distinguishes the
   carried label from evaluating c at the perturbed spatial point.

8. For gamma greater than one, the perspective integral after revealing
   a cylinder has weight w_C^gamma ell_C^(-d(gamma-1)). This is not the
   branch probability w_C. SMT expressly does not extend its probability
   telescope to that setting.

No correction is requested. The theorem does not settle arbitrary
bounded measurable labels, a general all-scale KLP amplitude criterion,
nonproduct phase priors, or the native kinetic Holder target.
