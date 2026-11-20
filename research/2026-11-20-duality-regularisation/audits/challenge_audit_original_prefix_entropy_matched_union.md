# Independent audit of the matched-union original-prefix entropy bound

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/mollification_original_prefix_entropy_from_matched_union_value.md`,
exact Git blob **4203c1cd4fdad49c601ca9c97866974e2b79ced2** (OPE34).
The complete candidate was read, and its TDM/CTR growth and comparison
proofs were rechecked for the compact-removal step. UJT, SHS, FEC and
SCV were fully read/audited in this run. UET34
**3f7eab01e1a0b6343ca928ed6cf3340c9c2e1bcb**, independently audited at
**e531faa4b39f9b8c2763d987a60743a97c34b698**, supplies the explicitly
retained full-horizon SAME-test gap premise in the ordered native family.

**Verdict: NO_GAP_FOUND in the declared time-averaged, fixed-alpha then
native-box, original-prefix and SAME-observation scope.** The result is
an upper bound; no entropy-production lower bound is proved by it.

## 1. The trace floor survives compact removal with a uniform constant

In TDM, the only term surviving BOTH the j limit and the fixed-alpha
phase-displacement limit is the difference of the bounded ORIGINAL
sources, at most 2 A_hat tau times a bounded time factor. It is
independent of the starting compact. Compact-dependent factors occur
in displacement powers or in true-exit/dilation remainders; those are
removed before enlarging the compact. The BV/finite-net step in CTR
introduces no additional quantitative error: the fixed compact averages
converge strongly. Thus its surviving O(tau) floor is indeed uniform in
the compact used for the subsequent tail removal.

SHS gives an integrated P moment of the actual sources. A bounded
original-row prefix preserves this integrated moment, including its
path supremum. This proves P2; it is not a pointwise-time moment claim.
The full native bound alpha H<=C(1+|z|)^(2alpha), together with
-tau chi F<=psi<=C, gives P4 exactly. The tau P part is bounded by its
ENTIRE moment and remains O(tau); it is not claimed to be uniformly
integrable at infinity. Since 2alpha<beta_P, the remaining two tails
vanish after the prescribed j-first passage. This proves P5 for both
the actual and shifted original-prefix endpoint carriers.

The identical moment bound pays the true prefix overshoot. Its H term
vanishes like R_j^(2alpha-beta_P) at fixed alpha, and its P term costs
O(tau). Lost masses vanish on the fixed interior time intervals, so the
bounded scalar a_i mass corrections vanish as well. This verifies P6
without a receiving-to-sender substitution.

## 2. The two finite backward formulas have the stated signs

For a finite comparison value, actual verification is equality with
drift -g-S_N. Reference continuation is an admissible comparison and
therefore gives the dynamic inequality. Subtracting from the SAME live
sender gives exactly P7: actual endpoint minus prefix endpoint, plus
actual slack, plus prefix exit price, MINUS actual exit price. The last
one is favourable because F and tau are nonnegative.

The actual policy is the finite state-only realization. Thus continuing
it from mu(t) gives its true mu(t+s), and Fubini pays the time-integrated
slack by h||eta|| Delta. The comparison class can contain both that
actual finite row and the bounded original annular reference. Passing
N in the values uses their common integrable negative bound and bounded
upper value, with the actual/reference physical carriers unchanged.
No union martingale or future-conditioned clock law is inserted.

## 3. The source difference cancels at finite time, without derivatives

The future actual tests are admissible upper bounds for the prefix
entropy and Euler tests for the actual future entropy. Expanding g in
P7 leaves the bounded original A difference, with cost O(tau h), and
tau times the full height difference. Original-prefix Dynkin gives
the upper bound H(t)+Cs for its live receiving height; its nonnegative
true exit height is retained before using that inequality.

After smooth time weighting, the H difference is exactly

    int H(r) int_0^h [eta(r)-eta(r-s)]ds dr.

The bound by h^2||eta'||(d+1)/2 is therefore valid even if H has no
time regularity. There is no derivative of f, A, the actual row, or
the scalar time level. Dividing by h gives precisely

    C_eta[tau/h+tau h(d+1)+tau+Delta].

With h=d^(-1/2), tau=O(alpha), d=alpha^(-kappa), this is
O(alpha^(1-kappa/2))+Delta. It is o(alpha^2 d^2) for kappa>2/3,
with Delta chosen to the stated accuracy. All h choices occur at fixed
alpha before the native limits, so no unproved uniform fine-scale
trace convergence is used.

## 4. Exact remaining obligation

P9 compares the ORIGINAL bounded-row prefix with the actual future pair
under the SAME full-phase observation at that future time. It is not
an erased-time or spatial-only observation and is not a changed-row
communication estimate. A positive lower bound for this precise entropy
difference remains unproved. The common time level is not discarded;
the source-matched difference removes it through the two actual backward
formulas and the legitimate trace comparison. This is a substantive
finite interface, but not a resolution of the Hölder target.
