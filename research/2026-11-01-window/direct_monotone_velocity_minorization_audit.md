# Audit of the autonomous strictly monotone transport minorization

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact source: `direct_monotone_velocity_transport_minorization.md`,
blob `89b6457d195c721340777721cac27fac35bf3935`.
Verdict: PASS at its constant-Levy-center, autonomous-transport scope.

The finite uniform mark density is bounded by the stable density even
at its outer support, and its rate is exactly c_sigma R^(-sigma).
The independent Levy decomposition is genuine. The residual upper
maximal estimate follows uniformly in R from its dominated Levy
measure, so the residual bound M can be chosen before the mark support.
The specified two-band Poisson probability has no missing factorial.

After imposing the final velocity, the remaining spatial equation is
strictly increasing in the first mark. Its derivative is precisely
the integral of g' between the two jump times, with lower bound
kappa T/3. Evaluating the spatial expression at first mark zero and
using |g(v)|<=|v|+r gives uniform inverse bounds depending only on
the listed compact sets and parameters. They are independent of R,
so choosing the mark support afterward is noncircular.

The full two-mark map is a global C1 diffeomorphism: the final velocity
first fixes the sum of the marks, and the strictly increasing spatial
equation fixes each separately. Cancellation of the post-second-jump
derivatives gives exactly the stated positive determinant. The product
uniform mark density is 1/(4R^2), and the upper Jacobian bound KT gives
the lower conditional density 1/(4R^2 KT). Averaging the independent
macro event and the residual good event yields c_Q=p_R/(8R^2 KT).

Only a density component is asserted, so no unwarranted full-law
absolute continuity conclusion appears. The proof depends essentially
on independence of the residual future path from the selected marks,
which is valid for the constant Levy decomposition and generally
false for state-dependent adapted residual rows. The source preserves
that boundary and does not promote this proper-class result to the
authoritative arbitrary-row problem.
