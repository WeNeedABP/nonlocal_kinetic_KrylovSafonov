# Independent reconstruction of the local occupation ground-state obstruction

Date: 2026-10-29. Reviewer: /root/coupling, a distinct live agent from the
source author /root/receiver_trace. Written LLM mathematical scrutiny, not
formal verification or external expert certification.

CANDIDATE_VERSION: `trace_local_occupation_potential_obstruction.md`, Git blob
cea8adbf9181af8bf62ef55ab8eefe55a5bf572e.

SCOPE_CHECKED_AND_NOT_CHECKED: LOP1's distributional boundary signs; LOP5's
positivity from the two outer endpoint values; LOP6's ground-state identity,
coefficient interfaces, terminal integrating-factor limit and contradiction.
The existence/normalization calculations LOP2--4 were read for context but
their beta-integral constants and small-lambda matching are NOT independently
certified by this scoped review. The result is conditional on the stated
positive harmonic H and its endpoint ratio. No sigma<2 transfer, actual
occupation counterexample or exact-target implication is checked or claimed.

VERDICT: NO_GAP_FOUND in the reviewed ground-state/interface portion.

## Fragile identity reconstructed

For

    L_a phi=a phi''-(z^2/3)phi'-(z/3)phi,

write phi=H Z with L_a H=0. Expanding gives exactly

    L_a(H Z)=a H Z''+[2a H'-(z^2/3)H]Z'.

The coefficient of Z cancels because H is harmonic. Thus, with

    W=H^2 exp(-integral_0^z r^2/(3a(r))dr),

one has

    (W Z')'=W/(a H) L_a phi.

This is the claimed sign, with the positive factor W/(aH). A reversed
integrating-factor sign would invalidate the comparison, but the source's
sign is correct.

At the two piecewise-constant coefficient interfaces, a appears only in
the integral defining W and as an almost-everywhere coefficient. W is
continuous. The source's H and candidate phi are C2, so

    W Z'=exp(-integral_0^z r^2/(3a(r))dr)(H phi'-phi H')

is continuous there. Therefore its distributional derivative contains no
unrecorded point mass. No differentiation of a is used.

## Terminal limit and comparison direction

At positive infinity, a=1, H~1/z and H'=O(z^-2). The candidate tails give
phi=O(z^-1), phi'=O(z^-2), hence Z'=O(z^-1). The factor W is a fixed
constant times H^2 exp(-z^3/9) there. It follows that W Z' tends to zero,
without requiring a second derivative asymptotic for the candidate.

If L_a phi<=0, W Z' is nonincreasing and has terminal limit zero. Therefore
W Z'>=0 at every finite point, so Z is nondecreasing. With H's incoming
coefficient R=1/2 and outgoing coefficient one this gives

    c_in/R <= c_out,       hence c_in <= c_out/2.

The direction of this inequality is correct. It does not require a limit
for WZ' at negative infinity.

## Positivity of the harmonic comparison on the outer branch

The source expresses H/F0 as an affine function of F1/F0. F0>0 and the
positive Wronskian makes F1/F0 strictly increasing. The two limiting values
of H/F0 on the outer interval are R/C0>0 and its positive matching value.
An affine function whose values are positive at both endpoints is positive
on that interval, irrespective of the sign of its slope B_lambda. This
pays positivity needed to divide by H; no hidden assumption B_lambda>=0
is required.

## Hyperplane source signs and contradiction

For v>0 the transport jump in G U is

    [c_(+,out)-c_(-,in)] delta(y),

whereas for v<0 it is

    [c_(-,out)-c_(+,in)] delta(y).

Thus -G U>=delta(y) requires exactly the two inequalities in LOP1.2.
The velocity diffusion term produces no additional delta(y): it differentiates
only v, and this check is away from the phase origin v=0. Summing the two
source inequalities gives incoming_sum>=outgoing_sum+2, while the separate
ground-state comparisons give incoming_sum<=outgoing_sum/2. Nonnegativity
of the outgoing coefficients makes these incompatible.

The argument permits different profiles on the two spatial halfplanes.
The universal-coefficient premise allows the same chosen a_*(z) to be used
in each reflected chart; it is one admissible Borel coefficient on the
two halfplanes, with arbitrary admissible values on y=0. Consequently the
contradiction is not caused by an extra symmetry restriction.

ISSUES: none in this reviewed scope. The separate beta-integral/matching
review remains necessary to promote the full local obstruction. Even then,
sigma=2 remains outside the exact nonlocal target.
