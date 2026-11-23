# Independent audit of common-receiver far-mark coercivity

Date: 23 November 2026 UTC. Auditor: `/root/established_results`.
Target: FRC37, `notes/root_common_receiver_far_mark_coercivity.md`.
Exact target Git blob: **6a2f9bca23de9099d295d95ea9cb92e644246ce6**.

## Verdict

**NO_GAP_FOUND** in the one-sided completed receiving identity,
unequal-row comparison, far-receiver rate and stated localized
complete-current application. This audit does not certify payment
of the complementary near-receiver current or the removed observer
copy. The exact rate is |v_0-v_1|^(-sigma), as the target states.

The complete target was read. The auditor previously derived and
communicated its unweighted paired scalar inequality; the root's
unequal-density comparison and exact localization were checked
independently here. HCC37 `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`,
HPE37 `988fa0496328671ae425faede1f9ee56f8c767c1`, and HPS37
`bac7fefd83b3fa8a13a56a05e444b2670198c4dc` were read in full,
as were the underlying NCF receiving-barrier source and its audit.

## Exact checks

For a positive sender hinge p_i, the identity
h_i(receiver)-h_i(sender)=L(p_i-x_i') gives F3 directly.
Its receiving Gaussian ratio is the true ratio in the same physical
chart; the old output decision remains fixed. A receiver's other
hinge contributes an additional nonnegative square, so retaining
only the sender's own-cap term gives a valid lower bound for the
full current even if the receiving cap changes. The actual source
derivative remains exactly -2p_i/L.

Nonnegative heights and theta in [-1,1] imply x_i'<=2 and t_i>=-4.
In the sum t_0+t_1 the old decision cancels, and the two positive
Gaussian receiving terms can be dropped only with their favorable
sign, giving F5. There is no comparison of the two Gaussian ratios.

Under a k<=A_i<=b C_n k, each summand satisfies
A_i t_i>=a k t_i-(b C_n-a)k(t_i)_-. Since each negative part is
at most four, the lower bound before dropping its harmless term
is exactly

    k[(2a/L)(h_0+h_1)-8b C_n+a(m+4)].

This verifies F7 and its constants. The stated deliberately strong
threshold B0>=8(b/a)C_n L then yields F9 without relying on a
sign for either individual slot.

On |u-v_0|>=2|v_0-v_1|, the two distances have ratio between 1/3
and 3. Thus min_i |u-v_i|^(-d-sigma) has the asserted comparison
constant and its integral is comparable to D_v^(-sigma). The
separate D_v=0 prescription uses a declared positive lower radius;
it does not insert an infinite rate into a finite-current estimate.
At a common receiving velocity the kinetic distance in NCF reduces
to the spatial difference to the power 1/(1+sigma), and the common
nonnegative buffer improves the native cap barrier. Hence F11
is used with the correct native distance and H clipping.

## Domain and allocation checks

The exact old-pair marginals justify the one-slot current identity
before localization. A pair-dependent common receiver region then
partitions that same integral; its complement is a real signed
remainder and must be kept. The target requires finite physical
cutoffs and finite-rate pair sets before any limit, so it does not
claim an uncompensated one-sided small-mark integral for sigma>=1.

For an excess row alone, both offsets must belong to the controlled
annulus and an actual positive lower excess bound is required. A
generic nonnegative excess supplies no such bound. Likewise the
full-row positive contribution cannot also be counted as an untouched
constant joint floor. The target explicitly retains both restrictions.

Finally D_v^(-sigma) need not dominate kappa^sigma on a large relative-
velocity packet. Replacing it by the observer clock, discarding the
near complement, or treating the lemma as a copy estimate would be
an unsupported strengthening, and none is asserted in FRC37.
