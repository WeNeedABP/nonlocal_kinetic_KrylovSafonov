# Independent audit of PCE36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the stated actual-count and legal receiving scope.**

Reviewed complete candidate:
`../notes/particle_post_count_embedding_and_nonlinear_receiver_completion.md`,
blob **`845df07a93d80f66e8ab847cc3ed48d95fee1a1a`**.
No edits were requested. The new weak-L1 post-count estimate, nonlinear
fixed point, optional post-value passage, uniqueness, and completed
pair source were independently reconstructed. The conditional base
count estimate and native receiving trace are declared antecedents.
My SRP adaptation convention is used as an input rather than presented
as independently re-audited work here.

## 1. The crossing atom and the conditional future count

For a starting stop S, every counted mark with post-value Z_s>r is at
or after the first open-level hit. At the hit itself a simple count has
at most one atom. Conditional P1 at that stopping time bounds all later
marks by K. Thus the expected selected count is bounded by
`(1+K)P_S(sup_[S,T] Z>r)`.

The usual open-set debut, or a limiting sequence of strict thresholds,
handles a first-hit value equal to r. The event that the hit occurs is
measurable at the stopped time, so the conditional future-count bound
can be multiplied by that event. If Z_S already exceeds r, using one
extra atom is merely an overestimate because the count interval excludes
S. Conditional Doob weak-L1 gives P3, including jumps which overshoot
the level at the very receiving mark being counted.

Layer cake integrates `min(1,x/r)` against phi'(r). Splitting at r=x
gives exactly

    I_phi(x)=phi(x)+x integral_x^infinity phi'(r)/r dr.

For phi(x)=x^b this is `x^b/(1-b)`. Hence P5 has constant
`C_b=(1+K)/(1-b)`. No first moment of the running supremum and no
pointwise bound on the singular terminal rate were used. The additional
one in 1+K is necessary for a post-value statement.

## 2. Invariant power bound and monotone construction

Assume `P<=C Z^b`, with Z>=1. Subadditivity of the b power gives

    (1+H+eta P)^b
       <=Z^b+(eta C)^b Z^(b^2)
       <=[1+(eta C)^b]Z^b.

The post-count bound therefore maps this order interval into itself
provided `C>=C_b[1+(eta C)^b]`. The explicit sufficient choices in
P7 verify the two half-budgets, and exist for every finite eta because
b<1. Starting at zero gives increasing original-adapted iterates.
Conditional monotone convergence gives the fixed-point equality at
each bounded stopping time, with a finite optional limit.

The current counted reward uses P_s, the post-value, and the operator
at s excludes the current count. Thus this is a future-receiver
equation, not an implicit equation requiring an additional current
acceptance convention. Averaging independent uniforms on the complete
original path preserves original adaptation at every iteration and at
the limit. In particular the current acceptance bit cannot bias P_s.

## 3. Cadlag version, class D, and true receiving values

The invariant bound and P5 show integrability of the full limiting
counted reward, since its summand is bounded by a fixed multiple of
Z_s^b. The count has finitely many atoms almost surely. Its accumulated
reward is consequently an adapted cadlag finite-variation process.
Subtracting it from the conditional expectation of the total reward
gives the usual cadlag conditional potential.

At every bounded stopping time, conditional monotone convergence
identifies that potential with the optional fixed-point limit. The
optional section theorem therefore supplies indistinguishable versions,
including at the counted receiving times. The later compensator must
use these actual post-values, and the candidate does so.

On bounded initial-height components the nonnegative supermartingale
Z obeys the conditional weak-L1 maximal bound. Integrating it gives
`E sup Z^b<=E Z_(s0)^b/(1-b)`. Summing the initial components establishes
the same bound under the stated sublinear entrance moment. Thus C Z^b
is dominated on the strip by an integrable random variable, and P is
class D. This passage does not assert that H itself has a global first
moment when only the b moment was assumed. It preserves the componentwise
source interpretation and gives P_T=0.

## 4. Ratio uniqueness in the declared growth class

The deterministic bound `Z<=C_0(1+H)` and b<1 imply that any candidate
with the prescribed power growth has
`1+H+eta P<=C'_P(1+H)`. Hence

    P_0=Kop(1+H)^b<=P<=C''_P P_0,

and similarly for Q. Where P_0 vanishes both candidates vanish; elsewhere
this gives a deterministic comparison P<=cQ with c>=1. Monotonicity and
homogeneity of the receiving power improve it to P<=c^b Q. Iterating
drives c^(b^n) to one. Reversing P and Q proves uniqueness. No small
linear-resolvent norm or missing contraction assumption is used.

## 5. Exact physical source and pair lower bound

The fixed-point potential is precisely the future sum of
`(1+U_post)^b`, where U=H+eta P. Its compensator therefore gives
`dU<=(A-eta B)dt+dM`, with the original decreasing/vertical components
and genuine exits retained. Independent auxiliary acceptance does not
alter the original receiving law in P10. The full physical row remains
available in any subsequent product remainder.

For the pair source, couple the two original receivers at the common u
before applying the scalar inequality. The two original post-total
heights are `Y_0+H_1` and `H_0+Y_1`; completed values dominate them.
For x,y>=0, `x^b+y^b>=(x+y)^b`. Their sum is at least
`2+S+L_native(D)`, by the actual common-u native trace. This proves
P13 without an invalid concave Jensen step or an omitted companion
height. The last weaker lower bound uses only nonnegativity and the
unchanged companion baseline.

The entrance distortion is sublinear for each fixed eta, with constants
which may grow with eta. This construction completes the receiving
POWER and does not complete the full receiving first height. Its
unthinned rate still has the relative-velocity loss of the original
midpoint channel, and its legal receiving cutoff, if any, remains.
These limitations, together with the unresolved normalized copy/tail
payment, are explicitly preserved. No target regularity conclusion is
supplied by this audit.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
