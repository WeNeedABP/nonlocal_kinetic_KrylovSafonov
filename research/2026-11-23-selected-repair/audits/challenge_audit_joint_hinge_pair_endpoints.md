# Independent audit of HPE37: balanced hinge pair and native endpoints

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/root_joint_hinge_pair_and_native_endpoints.md`,
exact Git blob `988fa0496328671ae425faede1f9ee56f8c767c1`.
Verdict: **NO_GAP_FOUND in the stated decision, exact pair/source
interfaces and native coarse/fine estimates**. No current is closed.

I read the complete candidate and HSL37. I re-read the complete NCF35
source and its exact audit in this research window and independently
derived/audited the earlier actual-posterior noise bounds in NSC,
LCF and FBO. The original fields and the independent observer are
retained in this audit.

## Unique bounded decision

Since H+u>2L, the wrong hinge is zero over the ENTIRE decision
interval [-1,1], and the sum of the two positive hinges is at most
two at every phase. The displayed height and decision derivatives
therefore have their stated signs and bounds.

For theta<=0, the color-zero set h_0<L contributes a derivative
slope at least twice its positive kernel mass. For theta>=0 the
color-one set does the same. Integrating across zero gives H4,
without requiring a pointwise second derivative at a threshold.
The derivatives at -1 and 1 have strict opposite signs. Thus the
decision is unique and interior, and the two FIRST hinge masses
balance. Their common value A is positive: both could not vanish
while the two low-height populations retain positive mass.

## Exact pair and source marginals

Integrating either slot of H6 cancels its denominator A and gives
exactly k P_i mu dy for the other slot. Consequently the pair mass
is int A<=m, because 2A=int k(P_0+P_1)dmu<=2 int k dmu at each output.
On positive pairs the decision signs cancel in P_0+P_1, yielding
2-(h_0+h_1)/L, which is positive and at most two.

Multiplying by this margin and using the two exact marginals gives
H8, including its normalization. Applying the same marginals to
J_0(z_0)+J_1(z_1) proves H9 with factor 2delta_src/L. This is a
source weight identity, not a posterior action or dynamical pair
claim. The warning about additional noise factors is appropriate.

## Coarse comparison and the full native fine face

For x in [0,2] and d>=0, x^2-(x-d)_+^2 is between zero and 4d.
Taking x=1 plus/minus theta and d=(D+u)/L proves the sourcewise
zero-height comparison, while the inactive hinge stays zero.
The zero-height minimum is four times the literal binary Brier
risk. Taking the two separate infima yields H10. The future-buffer
cost is part of that comparison, not an omitted source.

Each positive pair has both corresponding original caps active,
and its original height sum is below 2L. NCF therefore gives exactly
H11. Using separate bounds h_i<2L would lose a factor two; the
source correctly uses the stronger paired sum.

Each one-slot marginal is bounded by 2mu K. Cauchy--Schwarz therefore
gives a uniform exponential moment for both squared Gaussian noises,
without posterior independence or an inverse A estimate. Conditional
on the observer this bound is uniform; CFC then includes its scaled
capped variance Q_N in the same exponential moment. The native
kinetic distance bound and exponential Markov give H12 with
C_2=2/b_*. The pair margin is at most two, so it introduces only a
structural factor. Positivity at every positive covariance follows
from the preserved two feature masses and the unique decision.

All constants apart from the explicit fixed-L separation are uniform
in H and the later classical stage. No active-label approximation or
independent physical pair enters the fine face. The source does not
infer a pure decision reserve from joint convexity. No correction
to the frozen candidate is requested.
