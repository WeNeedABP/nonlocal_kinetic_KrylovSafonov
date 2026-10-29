# Independent audit of the velocity-contact projected ABP countertest

Date: 2026-10-29. Auditor: `/root`.

Source: `coupling_velocity_contact_abp_obstruction.md`, Git blob
`851f90dde9e46e2445e625e5118e1fe98ebcd57b` (VCA1--4).
I also read the complete KABP source at Git blob
`6d530444482eacf598b0fe22195f4840d23d2feb`, including the exact
height window and centered gap, rather than using its summary.

Verdict: **NO_GAP_FOUND in the stated contact-packet obstruction**.
It excludes an inference from the velocity-only upper-contact
inequalities, not an estimate retaining the full PDE.

## Reconstruction

Convolving the tent with the symmetric width-epsilon mollifier
leaves it exactly affine on epsilon<=|v|<=1-epsilon, with slopes
of magnitude one. Its central value is between 1-epsilon and one,
and its outer corner region has height at most 2epsilon. The
chosen normalization therefore gives supremum exactly one while
preserving smoothness and all boundary conditions.

In the precise window F>6|p|, the bound F<=A+2|p| gives |p|<A/4.
Every point in an affine tent region has its strict derivative
directed toward the central interval. In the outer corner region,
the candidate value is at most 2A epsilon+(A/4)(1+epsilon), which
is strictly less than A(1-epsilon) for epsilon<=1/8. Beyond the
support it is at most 2|p|<A/2. Thus every maximizer lies in
[-epsilon,epsilon]. This is proved before imposing an upper test;
KABP's differentiable upper-contact argument then supplies uniqueness
and the envelope derivatives where needed.

At those velocities the n-sized spatial derivative is multiplied
by |v_*|<=1/(8n), so the transport term stays bounded. The global
centered second difference of the mollified tent is bounded by
C min(w^2/epsilon,|w|,1). Splitting the stable integral at epsilon
and one gives, respectively, bounded, logarithmic, and
epsilon^(1-sigma) costs in the three order ranges. These estimates
hold for any fixed admissible even row with its upper stable bound.

The source C B_sigma(n)chi(nx) consequently pays the full original
equation at every relevant contact. At such a contact the centered
gap is nonnegative for all marks exactly as in KABP1, including its
outer-tail term. The KABP1 and KABP2 inequalities therefore follow
with their full gap, not after dropping it. The projected source
support has measure O(1/n), which proves the displayed Lp norms.

For sigma<=1 these norms tend to zero for every fixed finite p,
while the supremum remains one. For sigma>1 the same conclusion
holds precisely when p<1/(sigma-1). No endpoint conclusion is
claimed. At a fixed nonzero velocity away from the tent corners,
the collision integral is uniformly bounded but the transport
term is c n at a positive spatial slope, whereas B_sigma(n)=o(n).
Thus the full subsolution inequality fails there, as the source
explicitly records. The discarded noncontact information is
essential; this is not a classical target counterexample.
