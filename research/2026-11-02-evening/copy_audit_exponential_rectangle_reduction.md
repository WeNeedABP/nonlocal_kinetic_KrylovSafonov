# Independent audit of the exponential rectangle reduction

Date: 2026-11-02. Auditor: `/root/copy_current`.
Verdict: **NO_GAP_FOUND** in the stated necessary-current reduction.

Read `root_exponential_rectangle_current_reduction.md` in full, frozen
Git blob `e408ab098f1cfac8f4593bb0e4ae8bb6f4011ed6` (EWR).
The audited RFX identities, PST uniform spatial trace, and MRP1's arbitrary
fixed finite horizon are the precise premises used. This is not an audit
claim of a completed target proof.

## Weight, signs, and all actual faces

For w=exp[-a(t+h)], (partial_t-partial_h)w=0 exactly. Integration by parts
therefore leaves the four displayed weighted rectangle edges and no
interior error. The boundary of a constant is zero: its two factorized
edge contributions cancel. Thus the immutable-label balance can be
rewritten with the negative boundary of the copied risk, with the exact
sign in EWR1.3.

For nonnegative J, the initial-time and upper-horizon terms are negative.
The remaining terminal-time term is at most exp(-aT)/(4a), and the positive
lower-horizon term is at most the actual spatial copied risk. PST pays
that term at h_alpha=alpha^p with physical T fixed. No exceptional-time
source trace is substituted into either ordinary face.

## Exit and deletion costs

RFX's true velocity-exit source, including its perspective removal segment
at every time atom, has absolute contribution at most delta_R at each
copied horizon. Integrating its exponential horizon weight costs at most
delta_R/a. The static information difference from deleting the actual
dead subpopulation has size at most delta_R at every t,h and is zero at
t=0. Its terminal-time, lower-horizon and upper-horizon faces each cost
at most delta_R/a. This verifies the total 4 delta_R/a bound uniformly
down to any positive h0, without an exit-velocity first moment and without
a negative power of h0.

## Initial overlap and the choice order

The two initial conditional laws have unit mass and compact support K.
For a fixed positive copied block and fixed bounded output ball, positivity
and continuity of the additive-copy density give one strictly positive
minimum m. The balanced risk density is p0 p1/[2(p0+p1)], at least m/4
when both conditional densities are at least m. Hence the weighted initial
risk block is bounded below by the claimed kappa0>0 independently of alpha
and of the physical coefficient. This is copied observation overlap only.

The risk boundary consequently gives the lower bound
kappa0-exp(-aT)/(4a)-epsilon_alpha(T). Combining it with the upper J
boundary and the exact current decomposition doubles the terminal-face
and lower-trace costs, giving EWR5.1 with the stated signs.

The order is noncircular: first the copy and initial block fix kappa0;
then one finite T is chosen to pay exp(-aT); then one finite R pays the
actual stable exit probability C T R^(-sigma); only then alpha tends to
zero. MRP1 expressly permits every fixed finite T, while its constants
and the PST constants may depend on that T. The two one-quarter choices
leave the stated liminf at least kappa0/2.

## Exact remaining obligation

The theorem forces a positive weighted observed-velocity covariance current
for any sharp failure family. It does not upper-bound that current. Its
claim concerns the combined current on one actual law, with fixed genuine
exit testing, and uses the original velocity dynamics only in the existing
interfaces. A freely chosen spatial drift, a frozen-law covariance example,
or a trace estimate alone cannot supply the missing upper bound. No time
face, copied face, source atom, or normalization change was suppressed.

## Supplement: EWR6 without a velocity exit test

Read the append-only EWR6 at final Git blob
`eef042befe06f2fde5a5e206bba7b154bb39a08b`. Verdict remains
**NO_GAP_FOUND**; EWR1--5 are unchanged. Independently audited LVM4
supplies the full-law weighted directed identity through a signed spatial
cutoff limit. Its boundary error O(Qout^(1/q-1)) is uniform in the copied
horizon and hence disappears on the finite weighted rectangle. Because
the weight satisfies (partial_t-partial_h)w=0, no bulk weight derivative
is left. There is no killed subpopulation, so neither exit nor deletion
error occurs.

The unchanged four-face signs and initial copied-risk block then give
exactly kappa0-exp(-aT)/(2a)-2 epsilon_alpha(T). One fixed finite T pays
the terminal face before alpha tends to zero, leaving liminf at least
kappa0/2. The spatial cutoff limit is taken first for each positive
h_alpha, as required by LVM. The conclusion is a necessary strictly
positive full-law signed covariance current, not global absolute
integrability or a favorable upper bound for that current.
