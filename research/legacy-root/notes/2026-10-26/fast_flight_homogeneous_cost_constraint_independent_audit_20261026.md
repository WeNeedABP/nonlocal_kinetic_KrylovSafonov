# Independent audit of the fast-flight homogeneous-cost constraint

Date: 2026-10-26. Reviewer: `/root/quantitative_coupling`.
Complete candidate and the final scope correction reviewed:
`fast_flight_homogeneous_cost_constraint_20261026.md`, final frozen
`61e8b44521c5aa54e25304dd850e405a3310dfbc`.
Verdict: **NO_GAP_FOUND in the stated necessary-condition scope.**

The reviewer did not propose or write the candidate. The reviewer
requested one correction to its initial formulation: anisotropic
positive homogeneity alone allows distinct profiles on Y>0 and Y<0.
The author now defines psi(z)=F(1,-z) and uses the representation only
on Y>0, precisely the branch used by the proof. No reflection symmetry
of the cost is needed or silently added in the final statement.

FHC1 correctly applies the stable maximal estimate to EACH original
marginal. Splitting at a fixed velocity threshold, evenness removes the
annular compensation drift; large jumps are paid by their original
rate and the small compensated part by its quadratic maximal inequality.
The difference bound follows by a union bound, without asserting joint
increment symmetry. On the stronger event controlling both individual
increments, W remains at least (1-epsilon)Cr until the stated horizon.
Since Y is continuous and Y'=-W, it reaches zero by
r^sigma/[(1-epsilon)C], with the displayed lower terminal W. Substituting
that horizon in the maximal bound gives the correct
epsilon^(-sigma) C^(-1-sigma) error. Taking r small after C,epsilon
keeps the event inside an admitted physical region. Retained exits on
the complementary paths do not spoil the lower bound because F>=0.

FHC2 uses the ASSUMED global stopped-supermartingale property through
the position crossing, not VCB's local cone inequality. At that crossing
the axis normalization gives F>=((1-epsilon)Cr)^beta. Taking expectation
and discarding the nonnegative complementary cost yields FHC2.1 after
division by r^beta. Its probabilistic argument is valid for arbitrary
admitted original couplings with the stated marginal bounds.

For FHC3, (1-epsilon)^beta>=1-2 beta epsilon holds for beta in (0,1]
and epsilon<=1/2. Substitution
epsilon=D beta^(-1/(1+sigma))/C makes BOTH losses constant multiples of
beta^(sigma/(1+sigma))/C. The displayed lower threshold on C ensures
the required epsilon range. When the final right side is positive,
multiplication of the two nonnegative factors and dropping the positive
cross term is justified; when it is nonpositive, positivity of the cost
suffices. The inward scale C comparable to beta^(-1/sigma) eventually
satisfies the threshold, and the error power is exactly
sigma/(1+sigma)+1/sigma. A relative well depth O(beta^kappa) therefore
contradicts the necessary lower bound, as asserted.

This excludes that particular exponent-dependent deep well under the
global stopped property. It does not exclude shallow or differently
scaled wells, other cost classes, or a global coupling construction by
another argument. The stated distinction from VCB and from the earlier
short inward-flight calculation is mathematically appropriate.
