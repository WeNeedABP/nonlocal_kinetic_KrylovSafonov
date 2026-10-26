# Independent audit of width-uniform transverse entropy freezing

Date: 2026-10-26. Reviewer: `/root/quantitative_coupling`.
Complete source reviewed: `transverse_pair_entropy_freezing_20261026.md`,
frozen `bdefae8006082c64d0df2360a08298eb67d624e7`.
Verdict: **NO_GAP_FOUND in TPF1--4's stated auxiliary scope.**

The reviewer authored TSU, read PET completely, and independently audited
TCC. The reviewer also reconstructed the same possible square-root cross
cost while the author was preparing TPF, but did not supply its proof
text. This is a complete check with that disclosed shared direction.

For G(c,z)=F(c,z)-F(c,0,1), bounded first color derivatives give
|G|<=C(z0+1-z1), while bounded first and second color derivatives control
its jump linearization and Taylor remainder. On the spatial cutoff's
support, the tube length is C*l. The exact PET identity for B_G has
the claimed receiving collision coefficient G_c L_K f and the correct
oriented boundary signs. Its source-velocity jumps affect only z and
the velocity gate; the interior receiving field and tube endpoints do
not jump.

The boundary action is bounded by C times the transverse-clock sampling
of the source gap. TCC gives C*l*delta*log(e/delta). For the spatial-cutoff
derivative, |B_G|<=C*l*Z cancels its 1/l factor, and |Y'| is bounded on
the fixed velocity gate. A fixed smooth majorant of |chi'| is an allowed
TCC spatial cutoff, giving the same bound. This argument does not count
crossings. Initial and retained terminal products cost C*l*delta by
the full optional gap assumption, including the post-jump stopped color.
The continuous adapted BV clock weight is handled by inverse levels of
its total-variation process exactly as in PET; its contribution is
C*l*W1*delta. The original color drifts, interior PDE source, and PET
two-color Taylor remainder have the stated C*l*delta bounds.

For the added velocity gate, the FULL joint original generator of
psi(W) and its quadratic jump rate are uniformly bounded by TSU1.
The term chi*B_G*L_joint psi is bounded using the current source gap,
not by restricting to the support of psi; hence jumps entering that
support are included. At every source jump, the actual whole primitive
increment satisfies |Delta B_G|<=C*l*(|Delta z0|+|Delta z1|) wherever
chi is nonzero. The exact product cross term is Delta psi*Delta B_G.
Cauchy--Schwarz for the expected jump sums gives C*l*sqrt(delta),
because Delta z_i=Delta M_i and the original bracket budget is retained.
This remains valid for simultaneous common jumps. The whole increment
Delta B_G includes its nonlinear Taylor remainder; retaining that
remainder also in dB_G is the correct product rule, not double counting.
Bounded predictable product coefficients and the displayed brackets
justify zero expectation of the stopped martingale terms.

Summing the exact terms proves the stated signed estimate. The elementary
bound delta*log(e/delta)<=C*sqrt(delta) is valid on (0,1]. Division by
TSU's mass comparable to l yields O(sqrt(delta)) uniformly in l. The
estimate freezes endpoint colors inside a signed receiving flux; it
does not pay the remaining frozen scalar flux, receiving small-jump
energy, or a newly marked receiving value. Those limitations are stated
correctly. No repair requested.
