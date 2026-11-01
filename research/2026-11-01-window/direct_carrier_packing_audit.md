# Independent reconstruction of the actual carrier packing inequality

Date: 2026-11-01. Reviewer: `/root/direct_route`.

CANDIDATE_VERSION: CPK in `carrier_packing_dynamic_roughness.md`, Git blob
`a65d3428db8f15d79d22bf1f7a71acc778d20b2e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate agent reconstruction from the
written statement and proof. The exact original target in
`../../launch_message.txt` and PSH's actual-law premises were read. This
is mathematical review, not a formal proof certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: CPK1--CPK15, including the predictable incoming
trace, original postjump maximal bound, sign-invariant hyperplane comparison,
cross-shell packing, Palm normalization and limiting quantifiers. This review
does not establish the hyperplane carrier from the original PDE and does not
prove a roughness upper bound or the exact Holder estimate.

VERDICT: NO_GAP_FOUND.

## 1. The pre-jump trace is a legitimate use of compensation

The deterministic Borel map `(t,x)->1_E(t,x)(n(t,x),c(t,x))`, evaluated at
the continuous adapted X, is predictable. V_- is predictable. Since V and
V_- differ at countably many path times, CPK1 implies that the expectation
of the time integral of the nonnegative pre-jump defect indicator is zero.
On each fixed mark annulus its compensator is bounded by a deterministic
constant times that integral. Thus its actual jump count is zero almost
surely. A countable annular cover gives the assertion simultaneously at all
actual nonzero jumps with base in E. Neither the post-jump graph identity
nor a deterministic all-time graph trace is inferred.

## 2. The fragile residual comparison reconstructed

At a j-trigger tau, the incoming residual vanishes and the trigger mark
has transverse component at least r_j/2. Consequently

    |n_tau.V_tau-c_tau| >= r_j/2,    |V_tau|<=B+1.

Suppose a later trigger u is at most h_j later, the velocity stays within
r_j/8 of V_tau, and the quotient plane distance is at most r_j/8. Choose
the simultaneous sign of `(n_u,c_u)` realizing that quotient distance.
Then the triangle inequality gives

    |n_u.V_(u-)-c_u|
      >= |n_tau.V_tau-c_tau|
         -|V_(u-)-V_tau|
         -(B+1)|n_u-n_tau|-|c_u-c_tau|
      >= r_j/4.

Changing the orientation does not alter whether the residual is zero.
This contradicts the simultaneous pre-jump trace from section 1. The
normal-change term multiplies V_tau, not the potentially unknown incoming
velocity at u; the stated B+1 coefficient is therefore sufficient.

## 3. Cross-scale packing and the actual Palm average

Every successful interval excludes EVERY later trigger until its right
endpoint, not just triggers in its own shell. All its left endpoints belong
to the one countable union of actual trigger times. Thus distinct successful
half-open intervals are disjoint. The statement remains true for infinitely
many shells by finite subfamilies followed by monotone convergence.

For each fixed shell, enumerate its finitely many trigger stopping times.
The conditional maximal inequality at each such time gives a failure
probability at most C_0 a. Summing by Tonelli and conditioning first at
the trigger gives the same bound for the normalized Palm average. Future
roughness D is never used as a predictable test in this step.

The expectation of each shell count is between
`a_0 r_j^(-sigma) M_B` and `a_1 r_j^(-sigma) M_B`. Multiplication by
`h_j=a r_j^sigma` cancels the scale exactly. The packing inequality becomes

    a a_0 M_B sum_j [1-C_0 a-d_j]_+ <= T.

Since M_B>0, the nonnegative summands form a finite series and tend to zero.
For every epsilon>0, eventually `d_j>=1-C_0 a-epsilon`; this proves the
claimed liminf over all shells, rather than only a Cesaro bound. The finite
number of shells omitted to ensure h_j<=eta is immaterial.

## 4. Scope and a useful refinement

The deterministic-modulus corollary keeps a spacetime modulus and does not
claim the stronger inherited spatial-only threshold. The main conclusion
is a necessary actual-law roughness property of a hypothetical carrier.
It is not a contradiction by itself.

There is a stronger formulation of the roughness event using positive
physical-time occupation of the changed planes. A continuous-compensator
clock lemma justifies it even though the zero-occupation event is future
measurable. The proof is in
`direct_carrier_occupation_clock.md`; it changes neither the constants nor
the established CPK conclusion. It also explains exactly why no lower bound
on the AMOUNT of postjump return occupation has yet been obtained.
