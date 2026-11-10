# Independent audit of the diluted FPR Cauchy diagnostic

Date: 2026-11-10 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in the stated frozen-prior scope.**

Exact source:
../notes/diluted_fpr_cauchy_current_with_frozen_native_deficits.md,
33a3ec774873e748fc2344ae209a381696b9b25a (DNC).

## Field, row and dilution

The central amplitude (tau/C_0)^{alpha/2}, its range, and its
Lipschitz bound give the normalized alpha/2 spatial seminorm.
The outer joins are separated from the central transition,
so their estimates need not be added on a short segment.
The specified outer alpha^2 margins and the central deficit
e ensure that the velocity perturbation leaves 0<=f<=1.

On the active supports, X=tau^2 Z-tau V lies beyond the central
transition with the correct sign. The truncated Z displacement
is O(tau^{3/2}), smaller than tau. Every velocity receiver there
remains on the same branch of H=min(f,1-f). For the selected
incoming velocities and |w|<=1/4, phi is exactly quadratic and
delta_w^2 H=(1-2I)2alpha^2 w^2/sqrt(5). Since
psi(2/sqrt(5))=2/3, the common FPR row is exactly 1 or 3 on
those small marks. Its global bounds are [1/2,7/2], and the
natural Student ratio gives the stated global quarter-ell floor.
The actual common row is defined from f, not from a hidden tag.

The active conditional deficit e is O(alpha log(C_0/tau)),
not uniformly O(alpha). Multiplication by its mass
p_tau=1/log(e/tau) is precisely what makes the GLOBAL phase
and fixed-receiver deficits O(alpha). The smooth background
has O(alpha^2) deficit. This dilution and the condition
alpha log(C_0/tau)->0 were checked explicitly.

At every incoming prior point the spatial profile is flat,
so Tf=0 there. All velocity differences come from the alpha^2
perturbation. The full curvature, bracket, drift and entropy
bounds therefore have the displayed orders, including natural
receiving tails on the compact incoming velocity support.
These are instantaneous estimates only.

## Complete signed Cauchy current

The normalized tempered ballistic copy has Cauchy scale 1/20
after division by tau^2. Adding it to the raw scales 19/20 and
39/20 gives limiting observed color scales 1 and 2.
The truncation error vanishes in total variation, and the
positive-copy relative score bounds permit the paired generator
limit on each compact output set.

For equal-mass Cauchy colors,
R(a,b)=sqrt(ab)/(2(a+b)). Direct differentiation gives
partial_a R(2,1)=-R_*/12 and partial_b R(2,1)=R_*/6.
Consequently the complete copy-minus-physical derivative is
[(3-A_0)+2(A_0-1)]R_*/12=(1+A_0)R_*/12,
equal to 11R_*/120 for A_0=1/10. This differentiation is of
the Brier perspective itself, so its negative square has
not been omitted.

After w=tau r, the full paired active integrand is dominated
by C min(r^2,1) against dr/(pi r^2). The small odd natural-row
part has its additional factor O(tau r). Compact incoming
velocities control the complete physical tail; its contribution
vanishes after the factor tau. Tightness of the rescaled active
output and its uniform relative scores justify the output
truncation as well.

The background estimate correctly uses the TOTAL posterior.
The Brier raw derivatives are bounded. Translations can be
moved onto each fixed smooth background spatial density because
the incoming row and field are independent of x on its plateau.
The even small-mark, odd small-mark and full tail actions then
have the stated L1 bounds, giving O(tau) overall. This avoids
an invalid sum of isolated-posterior currents.

The resulting normalized total current tends to the positive
Cauchy constant. The same total-posterior argument works for
the live field, since its active values tend to the bits and
the receiving cross/drift terms are explicitly smaller.

## Risk, live corrections and scope

For the risk lower bound use concavity and homogeneity.
For the upper bound use an explicit decoder on the separated
active and background regions; the tempered-copy second moment
pays the exceptional output probability by O(tau^3).
The own-field risk differs from the bit risk by at most the
global O(alpha) deficit, which is o(p_tau) on the stated diagonal.

The actual field/output jump cross is bounded by
C alpha^2[1+log(1/tau)] using the velocity first difference
and the copy score. Its actual drift pairing is O(alpha^2).
Both are negligible at the leading p_tau/tau scale.
No product-birth or BSC source statement is supplied.

DNC therefore establishes an obstruction to a pointwise current
bound based only on its frozen premises. It does not construct
one trajectory through the varying family of snapshots.
The genuine product source, positive-age constraints, fixed
future, small equation residual and time-integrated CPB fold
remain absent. DTE later excludes its single concentrated block
at native positive age and treats two canonical continuations;
ATB separately shows why those canonical short-time costs are
not universal over all adaptive extensions. These later results
do not alter the correctly limited DNC conclusion.

The source was read in full and analytically reconstructed.
No numerical computation, local execution, target counterexample
or formal verification is claimed.
