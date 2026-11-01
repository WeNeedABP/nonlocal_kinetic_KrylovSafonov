# Independent audit of the conditional joint phase concentration gain

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `stable_diagnostic_conditional_phase_small_balls.md`, Git blob
`5da35b2ebf59e7b269654382dc70aa48707b8576`.
Verdict: **NO_GAP_FOUND** in CPS1--4 under the explicit CPC actual-law
and retained-clock hypotheses.

The preceding focal test ends at t-delta with coefficients (e,delta e).
Over a fixed earlier interval its operational clock is the stated
integral of (delta+u)^sigma, uniformly comparable to ell_0^(1+sigma).
CPC3 handles the local physical jump cutoff without dividing by a
possibly small terminal focal factor, so this application is uniform
as delta decreases. The fresh conditional velocity concentration uses
a different interval [t-delta,t] under its actual incoming history.
It is not inferred by conditioning terminal position.

The kinetic displacement error is at most delta times the true
remaining velocity increment supremum. Its stable upper maximal
estimate gives delta^(1+sigma) r^(-sigma). On its complementary event
the required predicted-position ball is measurable at t-delta, which
legitimates multiplication by the fresh conditional velocity bound
before taking expectation. This proves the rectangular product with
no independence of the two physical intervals.

Subtracting the known outer kinetic path before using the maximal
bound is essential and correctly done. Adding it back only translates
the terminal rectangle by retained-label-measurable constants. All
probability estimates therefore retain their uniform constants under
the indicated initial and full-clock labels.

Balancing the two powers gives exactly the displayed gamma and theta.
The required nontrivial conditional-small-ball branch has gamma<sigma
if and only if beta_x<sigma^2. The gain over beta_x is strictly positive
under this condition. Reducing an inherited exponent to enforce this
condition yields a gain over that reduced exponent, not automatically
over its original stronger value; the candidate states this limitation.

The Riesz-energy consequence follows directly by integrating the
uniform ball estimate against r^(-q-1). A full phase ball is contained
in its scalar projected rectangle, so the same exponent also bounds
full phase energy. Projection back to position or disintegration at
terminal position does not preserve the claimed gain automatically.
No phase density, arbitrary conditional-velocity trace, or resolution
of the main target follows from CPS alone.

Continuation check: CPS5 in updated blob
`12ed67b3ed4e43c5a92e3f5b16b82964b9036cc3` was also reconstructed.
Balancing gives `delta^D=r^(beta_x+sigma)s^beta_v`, with
D=1+sigma+beta_v/sigma. The nontrivial velocity branch requires
delta>s^sigma, equivalently exactly
`r^(beta_x+sigma)>s^(sigma(1+sigma))`. This condition fails for the
standard optimized RTA scales r=K^(-1), s=K^(-1/(1+sigma)). Thus that
specific substitution is unavailable; the qualification does not
exclude other uses of the proved joint bound.
