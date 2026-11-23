# Independent audit of LSR35

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Source: `../notes/communication_normal_moment_tensor_arbitrarily_rough_singular_velocity.md`,
exact Git blob **1b1720764734c38e6575a43a2183f202d4af51df**.
Verdict: **NO_GAP_FOUND in the moment-level diagnostic**.
The predecessor `4bad31664e2496d731d8eef15a2eb7ef54bb2118` is preserved;
the only change is the accurate phrase “positive semidefiniteness”.

I read the full construction and reconstructed the following points.

1. The recursive choices are compatible. With prior levels fixed,
   m_n e_n and N_n e_n tend to zero as k_n increases, while the required
   disjoint binary blocks can also be imposed. The bounds make both
   position and velocity series uniformly convergent and give x'=v.

2. Lexicographic position order is preserved at every time. A first
   differing digit has a gap at least 2e_n before the smaller tails;
   adjacent children differ by at most 7e_n. The section covers have
   total length at most C N_n sum_{j>n}m_j e_j, which tends to zero
   using N_n e_n<=2^{-n}. Thus the compact base is spacetime-null.
   The compact injective parametrization gives the stated continuous
   conditional velocity on it.

3. The disjoint binary blocks give infinitely many good cosine levels
   for almost every time. At a positive-measure time fiber of any
   candidate Lusin piece, conditional digit probabilities tend to one.
   A prefix of conditional probability greater than 3/4 must contain
   more than 3m_n/4 occupied children; an even chain then contains two
   adjacent occupied children. Their opposite signs give velocity
   difference at least a_n/2 on a good level, after the smaller tails.
   The quotient k_n^{kappa(1+1/n)-1/n} diverges for every fixed
   kappa>0. This argument concerns arbitrary positive-mass subsets,
   not merely entire cylinders or the full Cantor set.

4. The signed cumulative W_n has all complete earlier prefixes cancel.
   Alternation leaves at most one complete-child unit plus one partial
   child, so |W_n|<=2/N_n. Its distributional x derivative is precisely
   the signed pushforward s_n m_s. Consequently Q is uniformly
   convergent and bounded, although the formal acceleration series
   need not define a measure.

5. In the finite-level integration by parts, v_N is differentiated
   along the ACTUAL path with derivative v, yielding the mixed flux
   v_N v. Uniform convergence then gives the v^2 flux. Simultaneously
   D_x Q_N=-A_N m_s. These identities have the signs needed for
   Div M_s+(0,D_x Q)=0 in distributions. No separate normality of
   M_s is assumed or inferred.

6. Adding diag(epsilon,Q) Lebesgue measure yields a finite positive
   semidefinite tensor with zero interior row divergence and bounded
   velocities in its moment representation. The singular conditional
   velocity is unchanged. Extending the closed strip by zero produces
   only finite boundary traces: the singular paths and velocities are
   continuous and bounded, while Q is bounded and constant outside
   the compact singular spatial support.

The example has no prescribed stable jump generator, no native source
equation, and no actual complementary-field law. Its conclusion is
exactly that the TOTAL positive normal moment tensor and bounded phase
velocities alone do not supply a positive-mass Holder modulus for the
singular conditional velocity. It does not refute the target or any
source-specific regularity theorem.
