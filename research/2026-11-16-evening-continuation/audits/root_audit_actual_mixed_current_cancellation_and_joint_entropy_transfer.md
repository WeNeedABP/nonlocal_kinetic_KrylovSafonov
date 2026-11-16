# Review of actual mixed-current cancellation and joint-entropy transfer

Date: 2026-11-16 UTC. Reviewer: `/root`.

Complete frozen sources reviewed:

- APC v1, `challenge_actual_product_birth_mixed_current_cancellation.md`,
  `1f81c87bb7bae344c38c064ce73ea683d9b23600`.
- JET v1, `challenge_joint_entropy_uniform_native_weak_transfer.md`,
  `e589ce2c243e2e7949ea9ba8f6a1624530b08c91`.

Verdict: **NO_GAP_FOUND in the actual-law cancellation calibration and
the fixed-smooth-entropy, complete-current weak transfer.** Neither is
a native source-current closure or a counterexample to the target.

## APC: product birth and nonzero cancellation at positive age

The constant full stable row contains the finite product receiving
subchannel g(v)r(z)dz after the stated structural choice of epsilon_0.
Indeed |z-v|/(<z><v>)<=2. The complete physical row is unchanged and
remains even; the marked product component need not itself be even.
Its conservative ground component is the constant-rate eta reset and
its raw endpoint-weight potential is a_*-g(v), as recorded.

In the free normalized observation Z+V=0, the weighted conditional
receiver is P_a(v)eta(v)/p_a and the bit is 1_{v<0}. Thus the two
covariances divided by p are -M_a/2 and c_a. Differentiating the color
integral on z>0 places the derivative on eta, and differentiating the
beta integral places it on P_a. This proves the displayed positive
U_a,B_a without differentiating the color boundary.

As a decreases to zero, M_a is of order sqrt(a), c_a of order a,
B_a tends to one and U_a=O(sqrt(a)); hence the mixed bracket is
negative. As a tends to infinity, sqrt(a)p_a tends to P(0), the
finite first moment of the DOUBLE Student receiver controls M_a,c_a,
U_a tends to eta(0), and B_a<=C/sqrt(a). The bracket is then positive.
All four positive factors are bounded below on the selected compact
parameter interval. The intermediate value argument has strict
nonzero components, not just a vanishing trivial limit.

The passage to the actual full stable process is valid. Its integrated
position and terminal velocity increments scale jointly as h^(1/sigma)
after the stated position normalization; they are never made independent.
For F=1,beta,v,v beta, gF and the derivatives needed in APC11 are
bounded. The initial r is smooth with bounded derivatives. The moment
and first normalized spatial-derivative errors are therefore bounded
by a constant times an expectation of min(1,noise size), which tends
to zero without any stable first moment. This proves the required
uniform C1 convergence on the compact parameter range. The denominator
stays positive near the observation point. Strict endpoint signs and
component signs survive at ONE fixed positive h and positive blur;
continuity in a gives exact cancellation there.

The narrow smooth birth-time mixture has ages uniformly near h, with
the explicit 1/c and derivative 1/c factors. The same bounded-moment
argument gives local parameter continuity, preserving the construction.
Uniform continuity on the compact a range then supplies one fixed
spacetime test rectangle. Its positive smooth test gives the claimed
exact signed pairing by another intermediate value argument. The
source correctly does not claim cancellation of the whole weak norm.

Finally, the entropy Hessian necessarily contracts the symmetric
transport matrix. At the cancellation point it has one negative and
one positive diagonal entry. The determinant identity in APC6 is
correct. Convexity cannot give a universal sign or delete only one
mixed entry. This remains a calibration without native vanishing
fidelity or work, as APC explicitly states.

## JET: exact complete chain and full-tail comparison

For the vector Z=(A,beta), both choices A=U and A=I have zero
conservative natural drift in their first coordinate. The second
coordinate has drift L^g beta. Applying the weighted chain rule to
eta(Z), subtracting p eta(m), and subtracting the centered flux leaves
exactly J^T D^2 eta(m) partial_x m. The potential is V_g D_eta(Z|m),
and the other source terms are those in JET5. This derivation retains
the canonical natural drift and requires fixed observation scale.

Changing U to I perturbs the means and defects by C_eta times the
ordinary observed |U-I|. For the flux, the compact-velocity part costs
R delta and the tail costs R^(-sigma), using the ORIGINAL cohort mass
and |v|g(v)<=C R^(-sigma). Optimization gives the stated
delta^(sigma/(1+sigma)) power. No velocity moment is imported.

The full Bregman comparison is the key new point. Taylor's integral
formula for two starting points differing by (U-I,0) and two increments
differing by (Delta U,0) gives

    C_eta[(Delta U)^2+|Delta U||Delta beta|
                              +|U-I||Delta beta|^2].

The Hessian difference is controlled by the FIXED C3 norm, and the
bounded beta increment absorbs its additional |Delta U||Delta beta|^2
term. This is valid on every physical mark. Its three integrated
costs are respectively W, C sqrt(W), and C delta, using the uniform
grounded beta bracket. The non-Bregman sources cost C_eta delta.

Testing the difference of the complete entropy identities against
the prescribed fixed C_c^1 class proves JET11. No posterior multiplier
has been applied to a previously established distributional bound.
For eta depending only on u the mixed beta terms vanish, verifying
the improved W rather than sqrt(W) dependence.

The external source formula is the incoming Bregman defect. Its
comparison has both the true incoming |U-I| term and A_src d_epsilon/p.
The latter is not paid by ordinary fidelity; it remains explicit.
Atomic birth times need their own temporal faces. Thus the after-birth
strip premise and the fixed C3 entropy class are essential.

BWT/BPA and NLA provide the same-law ground and native work interfaces.
Their established scope, full tails and limiting order are retained.
The present review does not turn fixed smooth entropies into a uniform
bound for singular logarithmic scores, absolute currents, a separate
mixed summand, or the native noisy spatial decoder increment.
