# Independent audit of fresh-clock entropy contraction

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_fresh_clock_entropy_contraction.md`,
blob `ade8b5e364f4a01eca8ff45fbfe1075f993d5b32`.
Verdict: PASS for the specified label-invariant physical payoff,
subject to the notation clarifications below. No endpoint-conditioned
or clock-built-observation contraction is certified.

The substantive input is the same-law interior Palm comparison.
Future B increments have deterministic intensity and are independent
of the complete current original/A history. Conditioning the other
future B points therefore does not change the incoming history law.
After supplying the complete original/A posthistory, a fresh B label
cannot affect the physical payoff or future controls. Relabeling the
inserted B point as REST compares the post/pre values of the SAME
conditional posterior martingale. The inherited fresh-seed identity
pays the required conditional versions on the joint Campbell measure.

Joint convexity of Psi(x,y)=x log(x/y)-x+y gives the stated
add-one bound after common averaging. Integrating j<=c r changes
the B Palm energy into at most c times the actual REST jump energy.
The latter is bounded by the full entropy still hidden after the
clock, by the jump Ito formula for the bounded positive posterior
martingale. Possible continuous energy and non-REST jump energies
are nonnegative and may be discarded. Consequently

    D_C(g)<=c[Ent_s(F)-Ent_C(g)].

I checked the primary source directly: Liming Wu, *A new modified
logarithmic Sobolev inequality for Poisson point processes and several
applications*, PTRF 118 (2000), 427--438, Theorem 1.1, equation (1.2),
printed p.430, publisher PDF
https://link.springer.com/content/pdf/10.1007/PL00008749.pdf .
Its integrand is exactly Phi(g+)-Phi(g)-Phi'(g)(g+-g), namely
Psi(g+,g), in the orientation used by FCE. Its sigma-finite
Poisson-space setting covers the clock after finite-band approximation.
Thus Ent_C(g)<=D_C(g), giving the strict coefficient c/(1+c).
The variance argument is the corresponding posterior quadratic-energy
identity and Poisson Poincare inequality. The constant-row exponential
payoff calculation indeed gives equality in the entropy ratio, and
bounded truncations preserve the sharpness conclusion.

Two literal clarifications should be made when rewriting the source.
If C is the FULL clock with marks z=(u,q,w), write g(C+delta_z)
in FCE4 and fix w in its Palm comparison. If C retains only (u,q),
average w with J(dw|q), as the displayed text currently does. Either
proof is valid, and coarsening the full clock decreases entropy; the
two conventions should not be mixed in one formula. Also, if F uses
independent auxiliary randomness, that variable must belong to the
terminal revealed history (or the initial enlarged history) for the
statement M_T^C=F to be literal.

The contraction does not bound Ent(E[F|Y,C])-Ent(E[F|Y]) for a
terminal endpoint Y. Such conditioning changes the clock reference
law. A Gaussian observation constructed from C also violates the
payoff's label-invariance hypothesis. These are substantive limits:
the valid marginal-clock contraction cannot be inserted as a strict
coefficient in the physical entropy balance without a new identity.
