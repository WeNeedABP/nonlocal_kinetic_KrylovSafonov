# Scoped audit of actual completion and the averaged raw program

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: [repair_complete_current_and_averaged_knapsack.md](../notes/repair_complete_current_and_averaged_knapsack.md), **ACK37**, exact Git blob **65edddc55ca7611ab0347c268f35e01bee519765** (9870 bytes).
Verdict: **NO_GAP_FOUND in the exact identities and finite-annular reductions.** No sublinear penalty bound or target consequence has been proved.

## 1. Review scope

I read the complete candidate and reconstructed its formulas using the complete NCA35 source `616db0c2580d130098cb78f1ee33dc29e02be3eb` and audit `4858011ea38c0183c28b94de071f23fb2f93306f`, PGC35 source/audit `d51f6af0382a6a33828fdc439d07c9addbe04fd8` / `80b91d9b118cb35215c0cd1029a93376a3f517d7`, and RTO35 source/audit `b892602da21bb595d11a16dc13a3cc885e57455c` / `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`. The inherited SLO realization and NFR floor comparison are used at their declared versions and scopes; this audit does not independently rebuild their existence proofs.

The RTO common free-transport chart is retained in the current calculation. Its transformed material derivative is Y, and its prescribed covariance-removal term is the stated copy generator. No extra independent observer or change of physical chart is inserted.

## 2. Completion is on the actual row

The uncompleted first-variation derivative is the material term plus the raw current and the covariance-removal term. Adding and subtracting the **actual** `bbar_i L_q fhat_i` gives A3 exactly. Since `bbar_i<=0` and the shifted actual sources are at most `-eta-delta J_i`, their multiplication reverses the inequality and gives A4 with the correct positive sign.

The source bound is covariance independent. The nonpositive height gradients may therefore be averaged first, and `|bbar_i|=-bbar_i` is the corresponding average magnitude. The matching completed constant floor pays exactly the prescribed covariance copy by RTO/NFR; its spent reserve is not reused. What remains is A5, the actual completed excess plus the favorable actual source contribution.

In particular an additional absolute material debit would double count a term already completed in A3. The original material derivative has not been replaced by one belonging to a different row; SLO's actual source inequalities are an explicit hypothesis of the calculation.

## 3. Active source and the signed pc term

For the active cap, the constraint is

\[
 \int_E r d\,dm\le C+\eta-\delta J_i-Yf_i-aL_1f_i=c.
\]

The full outside contribution belongs to the constant floor and is included in c. At an inactive global maximum, its material derivative vanishes and its receiving increments are nonpositive. Its source constraint is automatic for the declared reserve.

Subtracting only the completed constant-floor current from the full physical derivative leaves the floor **source** and the raw excess. The active shifted floor source is `-c-eta-delta J_i`, while the inactive shifted floor source is `aL_1 f_j-C-2eta`. Multiplication by the negative gradients gives exactly A9, including the favorable inactive term. The equality with V uses the actual raw optimizer on the positive fixed-terminal objective, as stated; it is not an assertion about arbitrary feasible rows outside that region.

The expression `M(c)=pc+V(c)` is therefore correct. When c is negative, pc is a real debit. A10 merely rewrites it as completed excess plus favorable constraint slack, and does not remove it.

## 4. Dual and negative-height comparator

For the finite annulus, the Lagrangian of the raw program is

\[
 \lambda c+\int_E r(\overline A-\lambda d)dm,
 \qquad \lambda\ge0.
\]

Maximizing pointwise over `0<=r<=Q` gives A11. The stated strict feasibility is the appropriate constraint qualification; integrability and weak-star compactness hold on this fixed finite annulus. The data are even, so the restriction to even rows changes no pointwise value.

Adding pc and setting `rho=lambda+p` gives exactly A12 with the lower bound `rho>=p`. Removing that lower bound would change the program. The raw optimizer is not silently promoted to an optimizer of the completed integrand.

If c is negative, feasibility implies enough capacity in `d<0` to choose `int r|d|=-c`; a proportional part of the minimal-height row already supplies one such choice. For this comparator the slack is zero, and its completed contribution is `int r(Abar-p|d|)`, precisely A13. This is where the exact NCA linear credit cancels the mandatory source debit. The remaining selected decision term has no sign supplied by an unselected floor identity.

The separate both-inactive case is correctly retained and does not divide by an undefined active height.

## 5. Averaging before the NCA square estimate

At fixed time the common shift multiplies every feature and every nonconstant raw term by s. The old decision is unchanged by that common feature factor. Because the raw prior variation is linear in the backprojections, its covariance average is exactly A14 with `phibar`; the fixed gray constant contributes no paired increment.

NCA's algebra requires the same bounded backprojection values at source and receivers, positivity, and the cap feature relations. It does not require the squared increment to be taken before a separate covariance average. The averaged backprojections retain the required bounds. Repeating NCA's product expansion and Young inequality directly therefore gives A15. The active linear coefficient is the **shifted averaged** gradient p, whereas S and the displayed decision expression are unshifted and each receives the common factor s.

Jensen proves `|E Delta phi|^2<=E|Delta phi|^2`. Thus the direct averaged version improves only the explicit square penalty. It supplies no sign or paid-history estimate for the selected leading decision curvature, and does not alter the original raw optimization program.

## 6. Retained gate

The complete tails, actual source feasibility, actual prior, covariance averaging order and positive-part multiplier all remain attached to one law. A3--A15 are valid bookkeeping and algebraic reductions at that scope. A complete relative/paid-history estimate is still required before any GRC/SLC contradiction can be invoked.
