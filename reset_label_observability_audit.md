# Audit of the exact reset-label identities

CANDIDATE_VERSION: `reset_label_observability.md`, frozen Git blob
`955f6be41187618dcc24a1425aa9d038d6564c11`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction
by `/root/proof_route/refreshment_probe`, 2026-10-24. The reviewer read
the whole candidate and the applicable FA1 proof in
`finite_activity_overlap.md` (blob
`c18dc2b5c0dbafc5797d6e0d145cb578fa65863a`). The reviewer authored other
refreshment and scalar-coupling notes in this repository, but did not
author RL1–RL6. This is not formal verification or blinded expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: RL1–RL6 for the stated actual finite-rate
model on periodic position and real velocity, with a fixed upper jump
cutoff, even original increments, compact independent reset marks, a
strictly positive mixture density, and finite initial sixth velocity
moment. All identities and displayed quantitative implications were
checked. No spatial overlap, observability, infinite-activity passage,
point-start limit, or target Holder theorem is established by this audit.

VERDICT: **NO_GAP_FOUND in RL1–RL6 within their stated scope.**

ISSUES: No material repair was needed. The preliminary version
`408be2578e7221a9afb96f43697bc0060a6e0515` had `mathbb E` without its
leading backslash in RL6.4. The author repaired this typesetting error,
and the displayed expectation was rechecked in the final frozen version.

## Most fragile steps reconstructed

### RL1: actual laws, representatives, and cutoff-uniform moments

The original proposal rate Q_epsilon is finite, and the independent
reset clock has rate q. The explicit interlacing construction is
nonexplosive even though velocities are unbounded. Original accepted
increments are bounded by L and each reset mark is bounded. Original
jump gain and reset gain map Lebesgue densities to Lebesgue densities;
free transport preserves Lebesgue measure. The no-proposal component
gives the stated lower bound by the translated initial mixture density.

The second and fourth generator identities follow by binomial expansion
and cancellation of odd powers of w. For the sixth moment the original
source is 15 v^4 a_2+15 v^2 a_4+a_6, where
a_6<=2 Lambda L^(6-sigma)/(6-sigma). Reset adds q times its fixed sixth
moment minus q v^6. This gives the claimed uniform finite-time moment
bounds recursively, with no dependence on the diverging proposal rate
Q_epsilon. The exact second-moment differential inequality solves to
RL1.4.

### RL2: the finite-activity posterior identity applies

FA1 originally states positivity of the two initial densities. Its proof
only needs positivity of their mixture: the perspective Q^2/p has
partial derivatives 2Q/p and -Q^2/p^2 bounded on 0<=Q<=p. Along free
transport characteristics, both forward densities are absolutely
continuous L1 evolutions because the original and reset collision
operators are bounded on L1. Pointwise chain rules followed by Fubini
therefore give the same dissipation identity when either individual
label density vanishes. The mixture's positivity removes the perspective
singularity almost everywhere.

The full outgoing transition density is the sum of the original jump
kernel and q rho_*(u)du for reset destinations. It does not need to be
symmetric for this chain rule. The expansion gives exactly the outgoing
p-weighted squared difference in RL2.2, without an extra factor 1/2.
Both receiving laws are absolutely continuous in velocity; together
with positive mixture densities and integration in x this makes changes
on receiving Lebesgue-null sets irrelevant. The same Borel posterior
version can therefore be used throughout.

At each positive-mass fiber, integrate (b(u)-b(v))^2 against the product
of the normalized actual velocity law and rho_*. This equals the sum
of their two variances and the squared difference of their means.
Multiplication by the projected density gives RL2.3 and both inequalities
in RL2.4 exactly.

### RL3–RL5: moment defects and initial overlap

Testing each of the actual two forward equations against 1, v, and v^2
gives RL3.1. Replacing labeled moments by their definitions beta times
the corresponding unlabeled moment plus the displayed defect gives
RL3.2 as an equality of distributions; no derivative of beta is needed.
The pointwise estimates in RL3.3 are Cauchy–Schwarz in the actual
velocity measure. For example, integrating |zeta|<=sqrt(M_6 F) in
spacetime gives sqrt(integral M_6) sqrt(integral F), bounded by a constant
times sqrt((t-s)D_(s,t)/q). The other stated defects follow identically;
the xi bound uses integral rho dx=1. The smooth-case subtraction in
RL3.5 has the stated signs, including the positive u partial_x j term.

Mean posterior mass is 1/2. Conditional variance gives
integral rho beta(1-beta)=1/2-R(t)+integral F. Thus the initial-overlap
term A_0 is required for overlapping initial labels and is correctly
retained in RL5. Integrating O_t/4<=A_0+D_T+E(t)/q over I gives exactly
RL5.1. The assumed overlap and A_0<=o/8 give RL5.2 with its displayed
factor 1/8. The endpoint full-law overlap is at least
2 integral b_T(1-b_T)dP_T=2(A_0+D_T), as claimed.

### RL6: corrector, terminal posterior, and predictable brackets

With the continuous spatial lift, dXtilde=V dt. Original even finite
jumps have zero velocity drift, whereas resets have drift -qV. Hence
Z-Z_0=Xtilde-Xtilde_0+(V-V_0)/q is a martingale. Its jump squares have
rate a_2/q^2 from original jumps and (kappa_*+V^2)/q from resets. The
second-moment bound makes their integrated expectation finite, so this
is a square-integrable martingale with bracket RL6.1. Conditional
martingale isometry yields RL6.2, without a Markovian projection of Z.

For the initial binary label L and terminal posterior B, conditional
expectation gives E(L-B)^2=1/2-R(T)=A_0+D_T. Since L is measurable in
the initial filtration, U_t-L=E[B-L|F_t], proving the first RL6.3 bound.
Also U_0=E[B|F_0] is the best squared-error F_0 predictor; comparison
with L yields E(B-U_0)^2<=E(B-L)^2. Martingale isometry proves the
second RL6.3 bound. In particular the argument does not incorrectly
identify U_0 with L, or the forward posterior b_t with U_t.

The finite-proposal construction, with initial state and label in the
initial sigma-field, has no continuous martingale noise. The conditional
terminal value U has its usual pure-jump martingale representation;
along deterministic transport its finite-variation change compensates
the jump drift. Equivalently its Markov value is the bounded backward
transition expectation of B. At each actual jump its increment is that
value's post-state minus pre-state difference. Thus its predictable
cross bracket with Z is the rate integral of Delta U times Delta Z.
Pointwise Cauchy–Schwarz for that rate measure, then Cauchy–Schwarz in
time and probability, gives

\[
 \mathbb E\operatorname{Var}\langle U,Z\rangle
 \le\sqrt{\mathbb E\langle U\rangle_T\,
                 \mathbb E\langle Z\rangle_T}
 \le\sqrt{(A_0+D_T)\,\mathbb E\langle Z\rangle_T}.
\]

This is precisely RL6.4. It controls a bracket budget;
neither this identity nor the lower bracket implies a spatial-label
mixing inequality.

## Source and hypothesis checks

The applicable FA1 L1 chain-rule hypotheses were inspected rather than
inferred from its existing audit label; their extension to positive
mixtures is reconstructed above. No other delicate external theorem
application is needed. The construction, weak moment tests, moment
cutoffs, conditional expectations, and martingale identities remain
inside the finite-rate model specified by RL1. The candidate explicitly
retains the interfaces needed to remove upper/lower jump truncations
or impose bounded-base resets. Its limitation to auxiliary identities
and a conditional overlap transfer is correct.
