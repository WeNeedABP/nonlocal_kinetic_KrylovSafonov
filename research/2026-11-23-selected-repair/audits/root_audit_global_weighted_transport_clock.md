# Independent reconstruction of the global weighted transport clock

Date: 23 November 2026. Reviewer: /root.
CANDIDATE_VERSION: GTC37, notes/potential_global_weighted_transport_clock.md, Git blob 83a3e72394cc11b5dd58f8b8d8cd2961c6f4639e.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent source, independently reconstructed by the root agent. The root did not author GTC37; the root suggested considering the critical truncated clock after this proof direction began.
VERDICT: **NO_GAP_FOUND at the stated actual-law, spatially weighted occupation scope.**

## Scope checked and source identities

I read the complete GTC37 candidate, the complete inherited BRC36 proof (616ab8553e696b62425563e66f8bc9717fc017f1) and its audit (18786ce0cf0225a39c3fe1e7847c599dc2d6c717), and the complete TPD26 proof (6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630) and audit (721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46). I also reconstructed GWC37 (3ae3cb0cb90d78b5b8f84a64a04b5e801043bc72) used in the final gray-weighting implication.

The conclusion is a uniform conditional time-integral bound for the actual relative kinetic process and every fixed p>1. It requires the full predictable increment-even stable row, positive structural ellipticity, actual transport Y'=W, and no additional physical velocity drift or continuous martingale. It does not apply automatically to posterior-resampled pairs, a changed kinetic coordinate, or a source-dependent weighted law.

## 1. Tube constants and complete receiving marks

The normalized-time transformation preserves the actual row bounds: with h=T-t, w=h^(1/sigma)zeta and dt=h d tau, the stable compensator contributes h h^(-1)=1. The deterministic drifts are exactly (1+1/sigma)X+V and V/sigma.

For phi_L=L phi_1(x/L), its range is O(L), while its derivative is O(1). Taking r_L=c_0 L with c_0>=8(1+1/sigma) lets v chi_L dominate the position drift on |v|>=r_L. On smaller velocities the adverse position term is O(L). The other transport term is bounded by C L <v/r_L>^(-sigma), because |u|(1+u^2)^(-3/2) decays quadratically and sigma<2.

The projected full stable generator of chi_L is bounded by
C r_L^(-sigma)<v/r_L>^(-sigma). Multiplication by phi_L costs C L r_L^(-sigma)<=C L for L>=1. The inherited proof pairs small marks and integrates all larger incoming and outgoing marks. No velocity first moment is required. Coordinate projection preserves increment evenness by reflecting the whole original mark, rather than assuming separate coordinate symmetry.

The bounded corrector has endpoint cost O(L), and TPD's projected soft clock costs O(1+log L). Therefore the derived tube bound C L(1+log L) tracks every growing-L factor. True localization exit values are bounded by the same corrector norm. Fatou and monotone convergence remove the phase stop and terminal-age floor using the integrable negative soft term.

## 2. Dyadic summation and complementary cone

On 2^n<=1+|X|<2^(n+1), the high-speed condition |V|>=2C_*(1+|X|) implies |V|>=C_*L_n with L_n=2^(n+1). The spatial weight is at most 2^(-pn). Conditional Tonelli and the tube estimate give the summable series
sum_n 2^(-(p-1)n)(1+n), exactly for p>1.

On the complementary cone, 1+|X|>=c(1+|V|), including the bounded-|V| region after a fixed adjustment of c. Thus |V|(1+|X|)^(-p)<=C<V>^(-(p-1)). A single velocity coordinate dominates this inverse weight from above.

For every r>0 choose a TPD power b_0 strictly below both r and the available concentration exponent. The dyadic soft-ball sum is then bounded by
C min(1,[(T-t)/(t-S)]^(b_0/sigma)).
With u=(t-S)/(T-S), the conditional future integral has no dependence on T-S or the starting phase. It is integrable at u=0 by the minimum with one and at u=1 by the strictly positive power b_0/sigma. The terminal is fixed and known at the stopping base; no future chosen center or endpoint is inserted.

These calculations prove the stated full-phase clock without presuming a velocity or phase density.

## 3. Uniform p=1 obstruction

The additive stable example keeps one fixed ellipticity tuple while its starting phase depends on M. A stable cadlag path is bounded on [0,1] almost surely, so a fixed K has the claimed positive bounded-path probability. On that event and h>=2K/M, |W|>=M/2 and |Y|<=3Mh/2. Since h^(1+1/sigma)<=h<=Mh, the exact p=1 clock is at least 1/(5h). Multiplying by probability at least one half gives the logarithmic divergence in M.

The example refutes a uniform-in-starting-phase clock bound at p=1 (and hence at p<1). It has no bearing by itself on the classical Holder target or on restricted bounded starting phases.

## 4. Actual pair and gray weighting

Two independent particles under the one fixed RTO feedback have relative row q(Z^0,w)+q(Z^1,-w), hence bounds 2a,2b and evenness. The feedback law is fixed before taking the two copies; no shared-label or posterior conditioning is introduced. PGC supplies the nonnegative pooled gray-height supermartingale in the same joint filtration. GWC's first-crossing proof then legitimately combines the conditional clock bound with that height process and yields the stated log(H)/H factor.

The final conditional future potential is defined for the actual clock and has bounded class-D version. The candidate does not add it to an already fixed field or silently change the optimizer; it records that such a potential exists.

## 5. Remaining obligations

No bound of selected repair by this clock has been established. In particular a Gaussian posterior pair at each time is not thereby an independent actual pair, and a future ballistic separation has a different jump/transport identity. The exact posterior normalization and current domination remain open. The written reconstruction verifies this auxiliary occupation theorem, not a complete proof of the unrestricted target.

