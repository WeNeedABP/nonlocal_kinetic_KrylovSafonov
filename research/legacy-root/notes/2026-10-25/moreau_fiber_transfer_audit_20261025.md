# Review of near-maximum envelope transfer

Date: 25 October 2026. Reviewer: root.

CANDIDATE_VERSION: Complete MFT1--MFT4 in
`moreau_fiber_transfer_20261025.md`, frozen Git blob
`833af9c4019291a409edf89d863ac371e9d983e5`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Whole-source reconstruction by root,
a different agent from the author, with shared derivation context. Root
requested a same-center velocity transfer, received progress messages,
and previously reconstructed the MCB/SMB matrix identities. This is not
fresh-context independence or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The averaged and pointwise velocity-center
transfer, its equation-based near-maximum estimate, essential-source
repair and all stated limitations. No original-function spatial modulus
or full-target theorem is covered.

VERDICT: **NO_GAP_FOUND in the complete stated auxiliary result.**

At a near-maximum contact, the original value is at least 1-eta and
the full penalty is at most eta. The mirror receiver is at most one,
which proves MFT2.4 with its exact 2eta loss. Using the receiver V+e
for the center v+e leaves omega unchanged and changes xi to xi-tau e.
The inverse spatial block scales as k^(-1-sigma), while
|tau|<=sqrt(2eta) k^(sigma/2). Hence the norm of this cost displacement
is at most C sqrt(eta)|e|/sqrt(k). Its cross term with the original
penalty vector and its squared term are both O_R(eta). No spatial
regularity of the original f is substituted at a different fiber.

Removing the stable weight from the negative-collision integral on
B_(R sqrt(k)) costs at most (R sqrt(k))^(d+sigma). Dividing by that
ball's volume gives precisely k^(sigma/2)N, up to constants. This
proves the averaged envelope-deficit estimate.

For an arbitrary nearby center, differentiating the explicit penalty
in its velocity gives grad_v W=tau p_x+p_v. The contact cost bound
by D=1-W implies |p_v|<=C sqrt(D)/sqrt(k) and
|tau p_x|<=C D/sqrt(k). Since 0<=D<=1, the square-root gradient
estimate follows. The localized envelope is Lipschitz; applying the
chain rule to sqrt(D+delta), then passing delta down to zero, proves
the asserted Lipschitz bound on sqrt(D). A point with deficit m in
the inner ball therefore gives deficit at least m/4 on a ball of
radius c_R sqrt(mk) contained in the outer ball. Its contribution
to the normalized integral is c_R m^(1+d/2), producing the exponent
2/(d+2). The zero-deficit case follows by continuity.

The positive centered difference at the original contact is bounded
by min(C|e|^2/k,2eta). Direct radial integration gives the stated
C eta^(1-sigma/2) normalized positive collision, valid for every
sigma in (0,2). The exact transport contact identity and penalty
bound give C(sqrt(eta)+eta). For the far tail, the upper bound on
each receiver gives C Lambda r0^(-sigma)(1-f) rather than a fixed
amplitude error. The local truncated extremal and this continuous
tail bound extend the almost-everywhere inequality to the contact.
Combining these estimates proves MFT3.1 and MFT3.6 without an
unjustified pointwise evaluation of the essential source norm.

All nearby envelope contacts and the truncated receiver balls must
remain in the specified compact classical region; this is explicitly
part of the statement and is obtained by reducing the upper scale.
The result controls W at its original spacetime center. It does not
control f there or make upper and lower contact images coincide.
That distinction, and the transition-hiding diagnostic, are correctly
retained. No external regularity theorem is used.
