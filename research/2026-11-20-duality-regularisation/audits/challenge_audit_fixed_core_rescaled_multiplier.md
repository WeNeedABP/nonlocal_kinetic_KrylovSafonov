# Independent audit of FCM34: fixed-core multiplier threshold

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/duality_fixed_core_small_multiplier_bound.md`,
exact Git blob **75ce5366c717b56e11421cf8a0343d5546aae833**.
Verdict: **NO_GAP_FOUND in the stated fixed-flow dual and ordered-limit scope**.

I read the complete candidate, FHK/FUC/GST already read in full, and
reopened the exact ZBU32 formula and barrier/source sections
(blob **13364903477669cc33c67f721b252a011b191c57**).

At a live colour-i source, alpha H_i=i+(1-2i)W+G_i+E_j and
H_i<M0. Global nonnegativity of both receiving heights gives
`(1-2i)delta^2W>=-2alpha M0-delta^2(G_i+E_j)`.
ZBU4 supplies the all-mark O(alpha) absolute barrier curvature,
and the literal cutoff gives O(M_j R_j^-sigma) at the live source.
Thus M5 retains every receiving value; no receiving-core condition
is hidden.

In the exact scalar dual, testing u=0 on small marks and u=ell-k
on large marks is legitimate without requiring that trial to
satisfy the source constraint: the multiplier is still present.
After combining J_ref with that trial, the physical row is the
constant ell except on the small-mark annular piece. Its common
quadratic action after the reserved branch is nonnegative.
The remaining source term is
`tau/2 int (k-ell)b`, so its lower bound uses precisely the
negative part estimated in M5. Both its sign and the dropped
positive allowance agree with M7.

The complete small-mark envelope is
`C rho^(2-sigma) int h^(-2/sigma)M_obs dhdt`.
Since h>=h0 this is uniformly bounded by the stated fixed-band
constant. Balancing rho^(2-sigma) with
(alpha tau)rho^-sigma gives rho proportional to sqrt(alpha tau)
and the exponent 1-sigma/2. The unchanged cutoff term is
tau epsilon_j, not merely epsilon_j.

The ordered limit with alpha fixed and alpha tau bounded makes
that cutoff term uniform. It does not justify unrestricted
tau_j before taking the cutoff limit. The lower threshold
alpha tau>=c for a genuinely negative optimized value follows.
The positive-allowance upper bound correctly allows all height,
fine-band, and sink constants to depend on the allowance; varying
the allowance is not a contradiction.

No material-derivative estimate at new sources or deterministic
flights follows from this dual calculation, and none is claimed.

