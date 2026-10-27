# Independent reconstruction of the two-sided classical approximation

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.

CANDIDATE_VERSION: `two_sided_classical_viscosity_approximation_20261027a.md`,
Git blob 244c51c84ec921d2d1a1f8e96b60ef8114eef889 (frozen first draft),
followed by a focused delta audit of strengthened final candidate
b142d2a4df250ef186d695f634bfac7e065d3664.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separately spawned LLM worker read
the complete candidate, JSR and SNR, and reconstructed the operator,
comparison, classical existence, and tail-clipping interfaces. This is
additional mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: TVA1--TVA7, with the compact time interval
strictly inside the original open strip and equation region. The exact
all-order target and quantitative control at a lower endpoint are not
proved by this approximation theorem.

VERDICT: NO_GAP_FOUND in the asserted approximation and fixed-order
transfer. The final candidate includes the BUC topology justification
below, the exact-source improvement, and the larger-time-slab precision.

## A1. Signs, ordered barriers, and exact coefficients

For R u(t,x,v)=u(-t,x,-v), the exact identities are
`T R=-R T` and `M^+- R=R M^+-`. Thus JSR applied to R u supplies the
smooth upper barrier inequality `T b_0-M^-b_0>=-H-tau`; applying it to
-R u supplies `T a_0-M^+a_0<=H+tau`. The subsequent constant shifts
order the barriers without changing either differential or nonlocal
operator. Their common spatial/velocity cutoff preserves order. The
operator patch on the good neighborhood alters only increments of
size at least a fixed multiple of R, with cost C M R^(-sigma).

The smooth finite-jump terms have the exact identities

    p_eta(delta)=delta beta(delta/eta),
    -p_eta(-delta)=delta beta(-delta/eta).

Only one beta can be nonzero. The candidate's realizing coefficient is
therefore increment-even and belongs to [lambda,Lambda] pointwise.
An enlarged derivative bound of p_eta does not enlarge this realizing
kernel range. Its monotonicity is sufficient for comparison.

At the lower barrier theta=1 and the source/finite remainder make the
right side at least Ta; at the upper barrier theta=0 and the right side
is at most Tb. The auxiliary A,B dominate positive residuals away from
the good neighborhood, while both vanish on the equation cylinder.
This yields barriers for ONE equation, rather than claiming that either
original envelope satisfies both inequalities.

## A2. The BUC time-continuity detail

The first draft says that the smooth coefficients have bounded jets.
That alone is insufficient to infer time continuity in BUC after
`y=x-tv`, because |v| is unbounded. In particular A and B need not have
compact velocity support: their stable-integral terms have tails.
The needed statement follows directly from their actual construction.

Let g be either patched barrier, equal to a constant c outside a fixed
compact phase set. For |v| larger than twice its velocity support, at
most one of v+j and v-j lies in that support. After changing receiver
variables, both the stable integral and the smooth finite-jump terms
are integrals over a fixed bounded receiver set against
`|v-v'|^(-d-sigma)`. Their profiles and all phase derivatives are
bounded. Therefore, for every fixed multi-index k,

    |D_(x,v)^k L_lambda g|+
    |D_(x,v)^k (P^+-L_lambda)g|
                       <=C_k (1+|v|)^(-d-sigma)

outside a fixed velocity ball, uniformly for time in I and all x.
For velocity derivatives one may differentiate the shifted profile or
the smooth tail kernel; either gives at least this decay. The hard
cutoff |j|>epsilon is identically one in these far-velocity integrals.
The x-dependent profiles vanish outside a fixed spatial compact set.

The terms Tg vanish there, so D_a,D_b approach the constant -H_tau.
Consequently A,B approach constants, and their differences from those
constants, with every fixed phase derivative, have the same tail
decay. The cutoff zeta is one outside a fixed phase compact set.

After composition with (y,v)->(y+tv,v), phase derivatives acquire only
bounded powers of t, not powers of v. First truncate |v| at a large
radius so the coefficient tails are uniformly small in the chosen
phase-derivative norm. On the remaining bounded velocity set, smooth
time dependence and compact spatial support give uniform time
continuity. This proves time continuity in BUC^k for all k. The theta
coefficients have compact phase variation and are easier. The argument
also applies if the far constants are smooth affine functions of time.

For finite-jump translations (-tj,j), time continuity of N_t on BUC^k
uses a different simple truncation: choose a large jump radius to make
the finite-intensity tail small, then use uniform continuity for the
remaining bounded j. No jump moment is required.

## A3. Mild existence, comparison, and classical regularity

The explicit Fourier multiplier defines a positive convolution
evolution S(t,s). It is a contraction on BUC and on every phase
derivative norm, commutes with those derivatives, and is strongly
continuous on BUC^k. The smooth scalar cap makes N_t globally bounded
and Lipschitz in the sup norm. Short-time Picard iteration and repeated
continuation therefore construct a unique mild solution on all of I.

For ordered U<=V, change receiving values first, keeping the central
value fixed. Both remainder integrands increase. Change the central
value afterward; its cost is at most C(V(z)-U(z)), since the remainder
has finite intensity and all scalar nonlinearities are Lipschitz on
the capped range. The source and theta contribute only another central
Lipschitz cost. Thus N_t+C Id is order preserving. The damped evolution
e^(-C(t-s))S(t,s) gives comparison, also with the smooth barriers, by
monotone Picard iteration. Hence the cap is inactive.

For each k, the nonlinear map is locally Lipschitz on BUC^k. In its
k-th phase derivative, the highest derivative of W occurs linearly
with bounded coefficients; all remaining factors involve lower
derivatives. Once those lower derivatives are bounded, the k-th norm
satisfies a linear Gronwall bound. Local BUC^k existence and that bound
continue to all of I. Uniqueness in BUC identifies these solutions for
every k. This justifies the derivative induction without assuming a
regularity theorem for the target operator.

On compact time intervals A_t is a bounded map BUC^2->BUC: the centered
small-jump difference is bounded by C|j|^2||W||_(BUC^2), and its tail by
4||W||_infinity. It is strongly continuous in t by small/large increment
truncation and dominated convergence. Since N_t(W(t)) is continuous
in BUC^2, the mild formula can be differentiated, giving
`partial_t W=A_tW+N_t(W)` in BUC. Transforming back gives a continuous
classical transport derivative, and ordinary C1 time regularity on
each bounded phase set. The initial endpoint has the appropriate
one-sided derivative; the asserted equation region is interior.

## A4. Whole-velocity clipping for Liouville

At fixed time/spatial coordinates in a radius-R kinetic box, the ancient
growth bound controls all receiving velocities by
`C(R^alpha+|v'|^alpha)`. Choose clipping height C'R^alpha so clipping
leaves every value with |v|<=2R unchanged. For base |v|<=R, altered
receivers have |j|>=R. The integral of their difference is bounded by

    C int_R^infinity (R^alpha+r^alpha)r^(-1-sigma) dr
                              <=C R^(alpha-sigma),

using alpha<sigma. Local viscosity tests are unchanged near every base
point. Thus the clipped function is a bounded continuous viscosity
sandwich with exactly the claimed source error. After dilation, the
classical estimate transferred through TVA gives oscillation
`C R^(alpha-beta)` on a fixed inner set. Strictly interior time caps
suffice and continuity supplies the terminal trace.

## A5. Independently checked proposed exact-source improvement

After choosing epsilon and eta, TVA2--TVA3 imply on the good region

    Ta-P^+a<=H+3tau,
    Tb-P^-b>=-H-3tau.

Replace a by a-4tau(t-t_0) and b by b+4tau(t-t_0). Each correction is
constant on the complete phase slice, so all centered velocity
differences, and hence P^+-a and P^+-b, are unchanged. The transport
derivatives change by -4tau and +4tau. The gap stays at least 2tau
because t>=t_0. Therefore TVA4 may use H exactly in place of H_tau.
The A,B construction and comparison still apply. The sup bound and
uniform approximation error increase by at most 4tau|I|, tending to
zero. The far constants are now affine in time; A2 already covers this.

This yields |h_n|<=H exactly on the good cylinder. In particular, for
H=0 the approximants are exactly source-free there. It is a valid
strengthening of the first draft, provided the coefficient choices and
barrier definitions are made in that stated order.

## A6. Final-version delta audit

The final candidate inserts the tail argument of A2 directly in TVA5
and implements the affine-time shifts from A5 in TVA3. The cutoff and
source definitions then use H exactly. The comparison cap, global bound,
and approximation error are updated by the same 4tau times interval
length. These changes preserve the proof and establish the strengthened
source bound, including exact zero source when H=0.

For the closed target time interval I, TVA2 now performs the construction
on a slightly larger compact interval J with I contained in its interior,
which exists by TVA1's hypotheses. The affine shifts start at J's lower
endpoint, so ordering is preserved throughout J. TVA6 restricts the
solution to I. This makes the claimed fixed open neighborhood of the
target cylinder literal and removes any reliance on solving a Cauchy
problem backward from its initial endpoint. The focused delta audit
finds no material gap in the final candidate.

## Remaining obligations

The approximation transfers any already known fixed-order classical
estimate to the bounded continuous viscosity sandwich and then to the
ancient growth Liouville statement. Together with FVO it gives openness
of the good-order set. It supplies neither a uniform exponent or
constant at a lower endpoint nor a nonlocal hitting estimate there.
The complete original target remains unresolved by this chain alone.
