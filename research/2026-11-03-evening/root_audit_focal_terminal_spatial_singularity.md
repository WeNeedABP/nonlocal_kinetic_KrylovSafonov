# Independent reconstruction of the focal spatial terminal example

Date: 3 November 2026. Auditor: /root.
Source: comm_focal_terminal_spatial_singularity.md,
Git blob cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a.
Disposition: NO_GAP_FOUND for the stated auxiliary assertion, conditional
on the explicitly cited and separately audited RLO construction. This is
not formal verification and does not resolve the target.

## Input and deterministic horizon

RLO supplies two real-line martingale laws with one periodic Borel full
stable row, a common Haar initial source and disjoint null occupation
carriers. Fubini gives a common full-measure set of deterministic times
Q at which both corresponding terminal carrier assertions hold. Choosing
Q in the displayed positive interval is legitimate. No continuity of
membership in a null carrier is invoked. Absolute continuity in ordinary
time of the jump compensator gives no jump at the selected deterministic
Q, by applying the compensator identity to marks exceeding 1/n and then
taking their countable union.

The bounded time-zero tilt P psi(Y_0) has mean one and preserves each
localized martingale identity. It only asserts absolute continuity, not
equivalence. Adding an independent compactly supported smooth A is a
valid initial enlargement. The map (Y_0,A) to (Y_0-T A,A) has determinant
one and gives exactly the same smooth compact phase density in both laws.

## Actual kinetic transformation

On a buffered interval h=T-t is bounded away from zero. With q'=h^sigma
and dV=h^(-1)dY_q, the product rule for X=Y_q-hV gives dX=V dt, including
cancellation of every jump. The full transformed density is

    h^sigma khat(Y_-,h w)|h w|^(-1-sigma) h dw dt
           =khat(X+hV_-,h w)|w|^(-1-sigma)dw dt.

Thus the original ellipticity constants and increment evenness are
unchanged. The source-row expression is common to both laws. All finite
annulus changes of truncation have zero odd integral, so no unrecorded
velocity drift appears. The transport sign and initial phase are correct.

## Terminal extension

For any buffered s<t, the large-mark probability is at most
C(t-s)a^(-sigma). The complementary compensated martingale has bracket
at most C(t-s)a^(2-sigma); Doob gives the same maximal probability. This
argument uses the actual predictable row and remains conditional on its
full incoming filtration. It does not require an independent residual.

Taking the supremum over t<T and dyadic s approaching T, with thresholds
epsilon_n^kappa and kappa<1/sigma, gives summable bad probabilities. The
entire terminal tail oscillation tends to zero almost surely. This proves
a finite V_T and not merely tightness of separate terminal values. The
cadlag extension is bounded pathwise on the compact interval. Since
Y_(q(t)) tends to Y_Q and hV_t tends to zero, X_T=Y_Q. Passing the ordinary
integral of V to the limit shows X_T is the true transported coordinate.

The source was clarified during review to use bounded-C2 VELOCITY tests,
whose jump generators are uniformly bounded, and compactly supported C2
PHASE tests, whose transport term has the finite bound sup|v partial_x phi|.
Arbitrary bounded-C2 phase tests need not have bounded transport generator.
With the stated test classes, bounded terminal tests and dominated time
integrals pass every martingale identity to T. A constant stable row may
be appended afterward without altering the time-T identity.

The kinetic normalization to T=1 uses velocity scale T^(1/sigma) and
position scale T^(1+1/sigma). Its time/mark Jacobians cancel exactly, so
the fixed lambda,Lambda tuple and singularity are preserved.

## Scope checked

The example disproves a generic spatial terminal density or universal
terminal Lebesgue Lp bound for ALL compatible kinetic martingale laws,
even with the same smooth initial phase density. It does not prove
singular ordinary-time X occupation. A separately sampled continuous
inspection time misses this single focal time almost surely. The two
identical initial phase distributions cannot be opposite initial values
of one deterministic classical profile. No implication to a fixed-tuple
failure of the requested classical-solution Holder estimate is asserted.
