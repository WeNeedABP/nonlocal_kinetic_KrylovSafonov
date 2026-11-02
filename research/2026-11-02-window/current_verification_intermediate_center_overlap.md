# Verification of the intermediate-center overlap writeup

Date: 2026-11-02. Reviewer: /root/signed_current.
Candidate read in full: `direct_intermediate_center_overlap.md`,
frozen Git blob `997aeec6145c485b51214a164b7ac4df3ad6c462`.

Status: **NO_GAP_FOUND in IMC1--4 on direct verification.** The reviewer
suggested the density and overlap observation before this writeup, so
this is not being represented as an entirely independent discovery or
an additional independent audit of that underlying observation.

The maximizing comparison gives

    Delta z . Delta c>=[b/(a+b)]|Delta c|^2,

which proves the inverse Lipschitz constant M_1=(a+b)/b. For an input
density bounded by A, the inverse maps any receiving set E to volume
at most M_1^d|E|. Thus the pushed measure has density at most A M_1^d,
including in the presence of singular expansion of the forward map.

The displacement bound follows directly from the original winner's
penalty q|v-c|^2<=L. Both pushed uniform laws therefore have their
full mass |B_R| inside B_(R+delta). Since their maximum density is at
most M_1^d, the elementary identity min+max=rho_0+rho_1 gives exactly

    overlap>=2|B_R|-M_1^d|B_(R+delta)|.

For eta,delta/R<=1/(8d), the normalized subtracted factor is at most
exp(1/4)<3/2, proving the claimed one-half overlap. The stated choice
a=q(1+eta), b=q(1+eta)/eta preserves the original coarse coefficient
ab/(a+b)=q and yields the displayed delta.

On the common part the inverse maps genuinely reconstruct the two
coarse centers; the original velocities differ by
-(b/a)(c_0-c_1), so a common intermediary does not mean a common physical
winner. The qualification about F(t,y+t c,v) is essential: changing c
there changes the underlying physical potential and invalidates the
same-function monotonicity argument. The note explicitly keeps it.

This verification supplies no future-path comparison, original-winner
density, or common spatial overlap. The one-step pushed-law overlap is
the complete conclusion checked here.
