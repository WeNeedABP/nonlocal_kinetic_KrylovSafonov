# Independent audit of the full-history pivotal terminal Euler bound

Date: 2026-11-18 UTC. Reviewer: /root.
Reviewed: PTH28 v1, receiving_full_history_pivotal_terminal_euler_bound.md,
Git blob **a29407bba13edccfcf4476e4ba6581af1ea6058b**.
Outcome: **NO_GAP_FOUND within the stated auxiliary scope**.

I read the complete proof, checked its conditional product identities,
moment exponents, actual future-test projection and terminal calibration.
The statement supplies an absolute source bound. It supplies neither a
relative signed current nor a marked receiving-event estimate.

1. PTH1 follows from the conditional Doob decomposition of the bounded
   submartingale. The continuous compensator is crucial for the NTE
   factorial moment statement. The terminal original bit is never
   renormalized. Fixed original priors are retained in PTH13.

2. Conditional independence applies to complete one-copy paths together
   with their own terminal channel noise. For a chosen block j, its
   pivotal polynomial is a sum over exactly m successes among the other
   2m coordinates. Each monomial therefore has expectation D^m U^m,
   proving PTH6, including the binomial coefficient. Tonelli with the
   j-th random compensator measure is legitimate after the product-stop
   indicator is discarded. No independence after a product stop is used.

3. Holder with exponents 1/r and 1/(1-r) gives D<=epsilon^(1-r).
   Interpolation of the integer factorial moments gives
   ||K||_a<=C a epsilon^(1/a) for every a>=1, including a near one.
   PTH9 and PTH10 consequently have the exact rare exponent q(1-r).

4. Differentiating R_p directly gives
   beta_i=Q^p(1+Q)^(-2p)[(1-p)+pQ]. The stated two-branch upper bound
   is valid for all Q>0 and p in (0,1/2]. At r=1-p, the prefactor p
   cancels the compensator Holder constant 1/p. There is no hidden
   reciprocal-p constant in PTH12--13, while the exponent qp remains.

5. The conditional expectation of the terminal full-population Euler
   gradient is a genuine positive martingale. Optional projection
   against the continuous predictable clock proves PTH14. A test known
   only after a deterministic PKC exponential tilt gives exactly the
   discount written in PTH15. Removing that discount would be invalid.

6. The full/alive identity PTH16 is exact. In the Gaussian calibration,
   write Q0=epsilon^2 phi_0+(1/2-epsilon)phi_1 and Q1=phi_0/2.
   The elementary bound
   R_p(a,b)<=a^(1-p)b^p+a^p b^(1-p), followed by subadditivity of
   the scalar powers, bounds the same-center contribution by
   C_p epsilon^(2p) and the separated contribution by
   C_p exp[-p(1-p)/(2epsilon)]. On |y|<=sqrt(epsilon), the separated
   density is exponentially negligible, so beta0^alive is at least
   c_p epsilon^(2p-2). Multiplying by the actual full removed-cohort
   density epsilon phi_0 proves the stated lower bound. Constants in
   this calibration are explicitly allowed to depend on fixed p.

The calibration is not claimed to realize an SBR stop. It correctly
rules out a replacement justified only by fixed priors, a common channel
and small removed mass. Its complete-path pairing is not the alive Euler
mass. The original full experiment, conditional independence and genuine
future-test premises must remain attached to every use of PTH13.

No target proof or counterexample is obtained by this audit.
