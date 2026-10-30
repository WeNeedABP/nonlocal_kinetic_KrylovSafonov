# Independent audit of recent coverage on the retained source set

Date: 2026-10-30. Auditor: /root/age_entropy.
Audited file: geometry_recent_coverage_on_retained_source_set.md.
Frozen Git blob: 13693866263f70adaa413cbc21f8f6d9e14ed5f1.
Conclusion: NO_GAP_FOUND in RSC1--RSC5. The conclusion is qualitative
spacetime equivalence for each fixed age; it is not a quantitative
source trace or a current-divergence theorem.

## 1. Predictable occupation and actual small jumps

For a Borel physical base set S, the process 1_S(t,X_t) is predictable:
X is continuous and adapted, and deterministic Borel time sets belong
to the predictable sigma field. Thus it is legitimate in the actual
jump compensator, even though the event of having positive occupation
in a whole interval also depends on the future of its left endpoint.

On any fixed rational interval the annular count J_epsilon has the
stated compensator C_epsilon, with lower bound a constant times
epsilon^(-sigma) times S occupation, and deterministic upper bound
C epsilon^(-sigma) times interval length. The L2 count identity gives

    E|epsilon^sigma(J_epsilon-C_epsilon)|^2
        <=C epsilon^sigma.

A geometric epsilon sequence is summable on the right. Chebyshev for
each rational positive tolerance and Borel--Cantelli therefore give
epsilon^sigma(J_epsilon-C_epsilon)->0 almost surely. On a path with
positive S occupation the scaled compensator stays bounded below by a
strictly positive path-dependent number, so J_epsilon diverges. The
countable rational-interval intersection and rational subinterval
argument correctly yield the stated pathwise property for all open
intervals with positive S occupation.

## 2. The left-time density and fresh-mark steps

The one-sided Lebesgue density theorem applies separately to each
measurable path time set {t:(t,X_t) in S}. At a density point, every
past interval of positive length contains a positive amount of S time:
for a large interval use any smaller interval on which density is
already positive. Fubini then gives the claim at dt times Q-almost every
current S observation. No assertion at every deterministic time follows
or is required.

Conditional on the original unmarked path AND its original predictable
control, the marking probabilities p_u are deterministic and the new
seeds are independent. The underlying path is not allowed to depend on
these auxiliary seeds; the statement keeps that condition. Compensation
gives E sum p_u=qT, hence sum p_u<infinity almost surely. Consequently
every product product_(r<u)(1-p_r/2) is strictly positive, including
when there are infinitely many original small jumps before u.

The conditional expected retained birth sum is exactly

    (1/2) sum 1_S(u,X_u) p_u product_(r<u)(1-p_r/2).

There is at least one positive summand at each current S point covered
by the preceding two steps. This proves a strictly positive conditional
weight, even though the actual selected count can be zero on an
individual marked realization of that same original path. Confusing
those two statements would incorrectly reject the argument.

## 3. Measure and conditional-law conclusions

Multiplying the positive conditional weight by an arbitrary nonnegative
test supported on the lift of S proves rho|S<<nu_h^S|S. The pathwise
upper bound C^S<=1 proves the reverse domination nu_h^S<=rho/h.
The fixed comparison rho<=mu<=2rho and projection preserve equivalence.
The retained source is equivalent to the old base measure on S, so the
result supplies a recent conditional law at source-almost every base
point, for each fixed h.

In d=1 a nonzero affine hyperplane carrying a nonzero velocity measure
is a single point. Old and recent conditional probabilities on S are
therefore the same delta mass, and their common velocity convolutions
are identical. This repairs the potential zero-recent-mass ambiguity
in a_R=b_R for the actual retained GMS source. A finite-activity waiting
atom would fail the infinite-jump step and does not contradict it.

No lower rate for the density, no source-to-recent entropy bound, no
identity of history-conditioned collision rows, and no permission to
restrict the kinetic equations to S has been derived. Those limitations
in the written result are necessary and have been retained.
