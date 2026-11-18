# Audit of the power-weighted bit and spatial covariance interfaces

Date: 2026-11-18 UTC. Reviewer: /root.

Exact sources read completely:

- NWM31 v1, `notes/native_power_source_weighted_bit_transfer.md`, blob
  `77184c92f9ec892109f0d6d02dad40fe85767b7f`.
- NVD31 v1, `notes/native_velocity_receiving_spatial_covariance.md`, blob
  `de5cf1d6db48b46dd2d807d38bf1e5f4b926fad6`.
- NPC31 v1, `notes/native_actual_field_variance_commutator.md`, blob
  `14beb3d52f07254e7574970e5fa957355868ac2f`.

**Verdict: NO_GAP_FOUND at the stated auxiliary scopes.** These are
actual-law replacements and identities, not a sign estimate for NPR27.
This written review is not formal verification. The load-bearing CPB,
DFB/NFC, TKH, NPR, NPT and NDT sources were read at the exact versions
identified by the notes during this run; NPR's full receiving and
source ledger was separately reconstructed in the root NPR audit.

## 1. Literal stopping and the compensator in NWM

The submartingale is held at its genuine receiving value. Premature
killing at zero would invalidate the optional-sampling argument and is
not used. At each classical stage the compensator is continuous: jump
compensators have a time-density, and the possible retained Tanaka
corner term is continuous. The moment argument is made before taking
the classical limit, so it does not presume continuity of a limiting
Doob--Meyer measure.

Optional sampling gives the conditional remaining compensator budget
at every stopping time. Ordered integration against the continuous
increasing compensator, localized at a level first, then proves the
factorial conditional moment bound by induction. The second moment and
bounded feature justify square integrability of the feature martingale;
Ito's identity then gives its bracket bound without circularity.

The source error is Cauchy applied to the actual maximal clipped-field
error and the compensator second moment. The jump product is Cauchy
on the two genuine predictable brackets, with every receiving mark
retained. The finite-variation product term includes the predictable
cross bracket. Its total variation is O(sqrt(epsilon)); the square
identity for the bounded product gives the displayed product-bracket
estimate. All bounds are independent of the large parameter k.

For the observed populations, evenness pays the physical row by the
second difference of the observer. The feature cross is bounded by
sqrt(a_h(t)/r), whose integral is at most sqrt(log(H/r_f)) since the
actual integrated bracket is bounded. The feature source has mass at
most one. The remaining shape and physical terms have total variation
O(log(H/r_f)); literal losses add their actual feature mass. Quotient
variation is weighted by the same P, with exact finite-loss secants.

The optional own-error stop is explicitly priced by epsilon/g^2 and
its true receiver, not by a fictitious bounded receiving error. On its
live part, the moving-posterior error is bounded by g times the proved
weighted variation. The other terms follow from the actual product
drift/bracket and the observer's O(1/r) tests. Thus the stated error
vanishes on a polynomial floor with 0<eta<1/2. No sign of the main
posterior derivative follows from this replacement.

## 2. Full velocity receivers in NVD

The TKH marginal's pointwise tail bound follows from its relative
gradient bound and exponential moment by integration on fixed-radius
balls. Rescaling gives g_r(w)<=C r |w|^(-d-sigma), globally away from
zero. Integrating out the spatial observer coordinate therefore gives
the full receiving-field square error <=C r a_f(t). The physical lower
row bound is used in the correct direction, and the receiver can lie
outside the current box because the actual classical field is global
in velocity at that stage.

The immutable-bit replacement first pairs w and -w; it uses a second
output difference and costs alpha/r, not a divergent first-difference
integral when sigma>=1. The independent small-mark bound follows from
relative derivatives of the positive convolved colored numerators and
posterior. Both factors are O(eta), giving delta^(2-sigma)/r. The
remaining marks have total intensity C delta^(-sigma)/r. Cauchy with
the receiving-field square error then gives exactly
delta^(-sigma) sqrt(a_f(t)/r). Integrating uses the actual native
bracket and a logarithmic age factor. Choosing the stated logarithmic
delta makes all three terms vanish in the declared order of limits.

The resulting covariance retains the original row at its original
sender. Only the field's velocity argument is replaced. The conditional
tower identity isolates the latent spatial coordinate but supplies
neither spatial regularity nor a new occupation law. NPR's retained
square and curvature have not been spent in this argument.

## 3. The exact variance primitive in NPC

The actual-field conditional variance differs from binary Brier risk
by the proved same-law L1 fidelity error. Its first variation is the
nonnegative bounded squared prediction error, so it has the claimed
literal-receipt bound. The moving-posterior derivative cancels because
the conditional mean is U/P; this is an envelope identity, not a
smallness claim for an unweighted time derivative.

For the full product expansion, write a=f-v(y). Then
delta[h a^2]=a^2 delta h+h'[2a delta f+(delta f)^2].
Combining this with the G product gives all three lines of NPC6.
In particular, h' is retained in the observer cross. The first two
lines are paid by the true clipped drift/bracket and the feature
bracket. The last line's linear part is bounded by
sqrt(a_f(t)/r), and its quadratic part by the clipped bracket.
The total remainder therefore vanishes at every fixed polynomial
floor without introducing an own-error stop.

The frozen-current algebra still yields the same covariance commutator
with the actual field. For a general scalar convex primitive, the
first variation is its Bregman divergence and its first output
derivative is -Phi''(v)(f-v). Thus a universal algebraic cancellation
of this coefficient-covariance term by choosing only Phi would force
Phi to be affine, in which case the Jensen gap vanishes. This narrow
observation does not exclude a field-specific inequality or a more
general variational functional.

The sources correctly avoid importing NPR's binary likelihood-ratio
bound into continuous interior labels, where the squared prediction
error can vanish. NPC is an equivalent exact interface, not an extra
positive reservoir. The spatial covariance and the unrestricted target
remain unresolved.
