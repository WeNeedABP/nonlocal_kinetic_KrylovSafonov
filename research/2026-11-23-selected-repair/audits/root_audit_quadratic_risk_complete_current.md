# Independent audit of the complete quadratic-risk current

Date: 23 November 2026. Auditor: `/root`.
Subject: **QRC37**, `notes/repair_quadratic_risk_complete_weighted_current.md`,
exact Git blob `6087ed009d4a9b09f7e37628c709143ababd3f6b`.
Verdict: **NO_GAP_FOUND at the stated finite-stage auxiliary scope**.
The order-one weighted-kernel loss current remains unresolved. This review
does not certify a closed propagation argument or the target theorem.

## Reconstruction

I read the complete source and independently expanded the quadratic
variation, finite copy, source ledger, and constant-floor square.

1. The observation mass in Q3 is essential. The Euler identity Q4 gives
   the exact kernel derivative Q5, including changes of that mass.
   Completing the square under the receiving kernel gives Q7 with the
   negative adaptation square. Since the actual observer removes future
   variance, this square contributes positively in Q9. The old decision
   and actual receiving decision are not identified.
2. The physical product in Q10 is exact. The two contributions involving
   `(Delta xi)^2` combine as `k' (Delta xi)^2`, which is nonnegative.
   The remaining mixed increment uses the complete `Delta(K w)`.
   The complete actual material derivative of xi is retained.
3. The future buffer gives Q13 without a negative forcing debit.
   For each cap, the exponential Taylor remainder is at least
   `s_* exp(-2B) beta^2 (Delta f_i)^2/2`. Since the sum of the two
   squared cap increments is at least `2H^2 (Delta xi)^2`, Q14 has
   exactly the displayed constant `c_B=s_* exp(-2B) B^2`.
4. The full physical mark integral in Q17 is finite:
   `int min(kappa^2 |w|^2,1) nu(dw)=C kappa^sigma` for `0<sigma<2`.
   Young's inequality spends one declared half of the actual Q13
   energy and leaves `C/(R(T-t))`. The source term integrates to
   `C/H` by ACP's actual source ledger, with no posterior replacement.
5. For the constant floor, changing the receiving output variable
   converts the loss difference to
   `2(xi-r)(Delta xi-Delta r)+(Delta xi-Delta r)^2`.
   After subtracting the actual field-linear term, Q4 cancels the
   remaining linear decision term. This proves Q22. Minimizing
   `(u-v)^2+Z u^2` in u gives `Z v^2/(1+Z)`, proving Q23. The source
   explicitly forbids adding this reserve to a comparison that already
   spent the same floor, or spending the same gray energy twice.
6. The determinant identity in Q24 follows from
   `E(h_0 h_1'-h_1 h_0')^2=2(a^2-b^2)`. The exact ratio
   `sqrt(g_0/g_1)=exp(B(xi-1/2))` and the compact feature band give
   the stated Q26 comparison with posterior variance. No lower bound
   on the output density or the random observation mass is needed.
7. The finite copy integral has a valid full-mark limit: the Gaussian
   L1 change under added variance is bounded by
   `C min(b kappa^2,1)`, and the stable variance exponent is less
   than one. This is distinct from replacing the weighted actual
   receiving kernel by convolution of its old value.

## Version correction and remaining scope

The first frozen version, `745ccdce07c31a73d972e9e40c8de8be112a2dd1`,
had a redundant factor w in the prose bound preceding Q20. I flagged
it; the author preserved its exact bytes under
`versions/repair_quadratic_risk_complete_weighted_current_745ccdce.md`
and corrected that phrase. Q20 already had the correct expression.
This audit applies to the corrected hash above.

Q18 is therefore a useful complete inequality: all actual field sources
and all receiving products containing `Delta xi` have small debits,
while the true copy adaptation and the available floor reserve remain
visible. Q19--Q21 still contain an order-one loss multiplying
`K B_q(w)+Gamma_q(K,w)`. Neither Q17 nor the integrated small xi energy
controls that term without an additional algebraic or dynamical estimate.

Any later use of optimality must construct the selector for this changed
quadratic functional. Its source derivative sign and the original law's
feasibility do not establish optimality by themselves. The conditional
coarse/fine transfer uses the inherited native interfaces with structural
rescaling of R; it is not a new uniform overlap theorem for arbitrary priors.
