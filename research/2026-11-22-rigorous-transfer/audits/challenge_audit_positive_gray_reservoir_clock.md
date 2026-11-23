# Audit of the positive-gray-reservoir entropy-clock countertest

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Exact source: `../notes/root_positive_gray_reservoir_clock_countertest.md`,
Git blob **7abbf7586522f9c0f9b2cbf8a0b65e1390ce664a**.
Verdict: **NO_GAP_FOUND in the stated abstract complementary-cap scope**.
This is not a native zero-birth or original-target counterexample.

## 1. Full-row bump construction

For a smooth nonnegative compact bump, Ppsi and Npsi are continuous
by the common small-mark C2 and large-mark bounded majorants. At every
point of the compact boundary of its positive ball, psi=0, all paired
increments are nonnegative, and a positive-measure receiving set enters
the positive interior. Hence Ppsi>0, Npsi=0 there. With delta<a, the
lower extremal expression `(a-delta)Ppsi-(b+delta)Npsi` is strictly
positive in a neighborhood of that boundary. Outside the positive
support it is nonnegative. Its negative part is therefore contained
in a compact subset where psi has a positive minimum. One finite K
proves G3 for both translated bumps and every allowed source row.
This argument includes the full stable tail and does not require
smoothness or receiver symmetry of that row.

The strict condition delta<a is an admissible parameter choice for
the stated countertest. No endpoint claim delta=a is needed for it.

## 2. Cap source, inactive sources, and actual laws

At a fixed x the spatial cutoff is a nonnegative scalar factor in
the velocity operator and in J. The time derivative contributes
K times the bump, so G3 leaves only
`m exp(Kt) psi_i(v) v.grad chi(x/R)/R`. The velocity factor is
bounded on the fixed bump support. Thus G6 holds with a constant
independent of R, and multiplication by -H gives precisely G2
with `C_R/H=epsilon_R=O(1/R)`.

At a source where u_i=0, all its first material derivatives vanish
by nonnegativity and smoothness. Every paired receiving difference
is nonnegative, so `L_q u_i>=a J u_i`; this verifies the stronger
inactive-cap inequality without a source error. The two caps are
complementary at every source and receiver, their active closures
are compact for every finite R, and their velocity separation is
uniform in R and time.

Since the source inequality holds for every q in [a,b], the constant
a-stable kinetic law is already a literal conservative common-law
realization. It also remains valid for a DCC finite-annular selector
with its exact full stable background. The proof does not infer a
law from a merely formal generator or omit a true exit receiver.

## 3. Coarse overlap, fine face, and quantifiers

At the two initial atoms, the own weight is m^k and the other is
zero. The expression G8 therefore has exactly the factor m^(2c)
when k=c/p. Its integral is strictly positive for a nondegenerate
Gaussian and finite by Holder. None of its ingredients depends on
R.

The fixed positive gap between the two compact velocity supports
implies the fixed-stage Gaussian fine-face estimate used in VPC.
Any bounded free-transport coordinate change preserves a positive
gap. Letting p decrease only logarithmically leaves
`p(t)/lambda_max(Gamma(t,T))` larger than every logarithmic scale,
so the resulting entropy tends to zero faster than every power.
The exact favorable VPC parameter derivative is applicable on each
closed subinterval away from T; no uniform terminal bound for k is
assumed.

If the unrestricted G1 held with one Gamma independent of p, k and
the classical stage, its integrating-factor consequence is G9.
The covariance, time window and power schedule are fixed before
R grows. The positive left side stays fixed while epsilon_R tends
to zero. This is a contradiction at finite stages, without a limit
of laws or an interchange of singular currents.

## 4. Precise conclusion

The initial gray reservoir is exactly H(1-m), and its normalized
size does not tend to zero. The correct pooled-height ledger keeps
that term and is fully consistent with the example. Thus the
countertest excludes a source-only current/copy bound inferred
from G2 for arbitrary complementary caps. It does not exclude a
bound with a gray-height correction or one proved using the exact
native zero-birth source history. The stated distinction is
essential and is preserved throughout the source.
