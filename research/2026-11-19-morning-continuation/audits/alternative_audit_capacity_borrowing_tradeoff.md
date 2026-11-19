# Independent audit of the complete-current capacity tradeoff

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: BCT32 version 1,
`../notes/receiving_capacity_borrowing_complete_current_tradeoff.md`,
exact Git blob `05cbe7f86b3c8ac91f23be57d4ab0b609589c82d`.

Verdict: **NO_GAP_FOUND** in the full-mark upper tradeoff, its generic
static lower calibration, and the explicitly scoped worst-weight
limitation. The complete candidate was read. Its complete STC and
ZDH sources were already read at the frozen hashes it cites. The
complete EJC source was previously independently audited here in
`alternative_audit_endogenous_combined_clock_calibration.md`, blob
`23cc8a76ddc5190b9ed36d39ba6a764b7a3f9b86`.

## 1. Exact current and scalar minimization

At a source, write `r=K'/K` temporarily. Expanding the actual
nonnegative product reserve `Phi(s r)` gives

    Res_q+L = integral mu g q [s B-A-A log s] nu.

Subtracting the endpoint action adds exactly `-b_h(B-A)`, with the
same physical receiver and the same output optimizer. This verifies
BCT5 and its sign. The endpoint first variation is integrated over
the whole true optimizer; it is not a freely chosen receiving loss.

Adding epsilon times the actual unweighted source capacity produces

    (B+epsilon)s-(A+epsilon)log s-A-epsilon-t(B-A).

Its unique minimum over positive s occurs at
`s=(A+epsilon)/(B+epsilon)` and is BCT6. The receiver in the actual
field is not replaced in the law. Taking this infimum only lowers
the numerical integrand and therefore proves BCT7. The borrowed
capacity has been used together with the original product reserve
once; no additional positive copy is counted afterward.

The final frozen version's padding clarification was read separately.
With a padded optimizer, BCT5 concerns the REAL-source endpoint and
current; additional reference/padding endpoints remain in their own
declared ledger. The real first-variation mass is at most the total
padded risk, so using that larger risk in a negative clock is valid
without discarding any additional current. This is the correct scope
of the extension and does not alter the unpadded proof.

## 2. The full small-mark bound is uniform in epsilon

The nonnegative beta convolution inherits the kernel's relative
first and second vertical derivatives. Consequently `B_+` and `B_-`
are comparable to A at normalized displacements at most one, their
individual increments are `O(A r)`, and their paired difference is
`O(A r^2)`. The first B derivative of BCT6 at B=A is `1-t`, while
its second derivative is `-(A+epsilon)/(B+epsilon)^2`.

On those comparable segments the second derivative has magnitude
at most `C/(A+epsilon)`. Thus the quadratic error is bounded by
`C A^2 r^2/(A+epsilon)<=C A r^2`. Evenness of the original row
and of the endpoint multiplier pairs the linear terms exactly.
This proves BCT9 without an inverse-epsilon cost. The stable
integral of `r^2` at zero is finite for every sigma<2, and the
physical scaling contributes `c^(-sigma)/h` as stated.

## 3. Middle and far marks retain the actual ratio structure

The endpoint ratio obeys `t_w<=kappa_0 exp(-r^a)`. At radii beyond
R_epsilon it is at most `epsilon log(1+1/epsilon)`. Concavity of
BCT6 in B reduces its minimum on `[0,1]` to B=0 or B=1. At zero,
`epsilon log(1+A/epsilon)<=A` yields the displayed bound. At one,
the expression is concave in A, equals zero at A=1, and equals
`epsilon log(1+1/epsilon)-t>=0` at A=0. It is therefore nonnegative
throughout. This checks BCT11 including the endpoint that could
otherwise generate a prior-independent negative tail.

The far radial cost is bounded by
`[1+log(1+1/epsilon)]R_epsilon^(-sigma)`, uniformly for small
epsilon because a<sigma. In the middle band the epsilon derivative
is `log v+1/v-1>=0`, so the epsilon-zero expression is a valid
lower bound. STC's global logarithmic translation comparison gives
exactly the three terms in BCT12. The first two are stable-tail
integrable because a<sigma; the remaining term is bounded by its
value at R_epsilon. This gives BCT4 with any enlarged translation
constant C_1>1. Constants include the fixed observer parameters.

Combining the bands proves the complete paired full-mark inequality.
The lower bounds are integrable at zero and infinity. At a classical
localized stage the ordinary source and product capacities have
their stipulated finite integrals. More generally the nonnegative
reserves can be retained by Fatou, with the claimed finite-capacity
scope; an uncharged absolute first difference at zero is not used.

The exact causal current contains `Res_q+L-E_b`. Hence BCT13 may
be inserted directly. If L has already been priced separately, its
STC clock is added only once. The nonnegative own-amplitude term
can be retained or dropped, as the candidate explicitly states.

## 4. Generic lower calibration includes both linked features

In the EJC family the full own receiving contrast Y has
`Y<=C|w|^2` at zero and integrable stretched-power growth at
infinity. Thus the own unweighted capacity is bounded by
`integral Y nu<=C`, using `Phi(exp(-Y))<=Y`.

The opposite feature is the actual `delta exp(Y)`. At zero its
Phi is quadratically integrable, and outside the unit mark ball
`delta Phi(exp(Y))<=delta exp(Y)<=delta/a_j`. The EJC choice of
delta makes the weighted sum of these costs at most e_R. This
proves the uniform full G bound; no opposite feature or full
receiver has been omitted.

The nonnegative product reserve scales linearly with the actual
row, so `Res_q<=1.5 Res_1` on the stated interval. EJC's positive
best gain can be discarded when obtaining that upper bound. The
endpoint dominates both this O(E) reserve and the O(sqrt(R)E)
own-amplitude term. Substituting
`epsilon_n=exp(-2R_n^a)` into a universal tradeoff consequently
forces `C(epsilon_n)>=cR_n`, since `epsilon_n/e_R->0`.

The minimal admissible constant is nonincreasing as epsilon
increases. Together with `R_(n+1)=4R_n`, this extends the lower
bound from the displayed sequence to every sufficiently small
epsilon, with another fixed constant. Thus the lower order
`[log(1/epsilon)]^(1/a)` used later is justified. Kinetic rescaling
multiplies G and all current terms by the same `h^(-1)` and does
not change the dimensionless conclusion.

## 5. The temporal limitation has exactly its stated scope

Along decreasing age the integrating factor is
`exp(c t + integral_h^T Gamma(epsilon(r))dr/r)`. If only the TOTAL
unweighted capacity is used, replacing its actual weight by its
supremum gives the candidate's constant-epsilon factor. The generic
lower clock order yields BCT18 with the correct sign.

For variable epsilon, the required uniform worst-weight smallness
implies, with `s=log(T/h)` and `u=log(1/epsilon)`,

    u(s)>=L+c integral_0^s u(r)^(1/a)dr.

The right side is absolutely continuous whenever the requirement
can hold with finite u. It dominates the positive solution of
`v'=c v^(1/a), v(0)=L`, whose finite blowup time is BCT20.
This verifies the Bihari step and the need for a superlinear power.

The obstruction concerns a generic static tradeoff combined with
ONLY the total capacity and a worst integrating-factor weight.
It does not exclude correlations of actual source work with time,
posterior loss, or observation age, or a stronger estimate restricted
to native sharp histories. EJC supplies no such native history.
The actual upper tradeoff is valid on native histories, but the note
does not claim that its total-capacity use resolves the target.
