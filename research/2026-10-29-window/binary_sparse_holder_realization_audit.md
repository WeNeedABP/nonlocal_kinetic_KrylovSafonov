# Independent audit of SCH's original-classical and outer-tag interfaces

Date: 2026-10-29. Reviewer: /root/binary_current.
Candidate: trace_sparse_spectrum_holder_class.md (SCH),
58f34d7791c9500987326f5bbebd7ad78efa8765.

**Verdict: NO_GAP_FOUND in SCH2 and SCH5--6 at the stated inherited
interfaces**, conditional on BCS and the conditional-L2 communication
argument SCH3--4. The parent reviewer is independently checking those
analytic and communication inputs. This note does not independently
claim the entire SCH theorem or the unrestricted target.

I read SCH in full and reconstructed the original-coefficient cutoff
and law passages. Sources checked at their exact versions:

- OCM, ../2026-10-28-window/original_classical_row_budget_martingale_realization.md,
  068d2fd8522ac6671baa878b2fabea2983697aa6. Its original-test, finite-proposal,
  source, moment, martingale and clipping arguments were read in full;
  its extra row-budget closure is not used by SCH.
- STF, ../../same_time_sharp_failure_profiles_20261027a.md,
  13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43, read in full at its saved
  blowup-interface scope. Its upstream NLB/FVO/ZEP machinery is inherited.
- STE, ../../sharp_temporal_extension_of_same_time_profiles_20261027a.md,
  a1de247bcedcfc1a67087f94cacc7252ab3a76b2, especially the exact
  1+O(alpha) temporal prefactor and STE6's two-anchor range.
- DSC, ../../direct_same_time_contact_overlap_reduction_20261027a.md,
  05030514477db8193b9b0181d14d1831ad114ec6, DSC1--3. Its controlled-contact
  input NPC is inherited. DSC4--5's later selected-law construction is
  not used to realize SCH's original coefficient class.
- CWH, ../2026-10-28-window/entropy_approximation_channel_window_holder.md,
  18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04, especially CWH3.
- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25, for the retained-control
  martingale-problem convention and possible continuous part of M.
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06, and its independent parent
  audit root_original_tag_and_first_source_audit.md,
  0cd3015dd5d722ef678782951e6be0758ffca49e.

## 1. The global Fourier hypothesis survives the actual normalizations

The kinetic/Galilean coordinate change sends (n,m) to
(r^(1+sigma)n,r m), with the remaining time-dependent factor of unit
modulus. Hence it preserves Fourier total variation, replaces kappa
by r^(1+sigma)kappa, and leaves the balanced-digit constraint unchanged.
The phase factors preserve the Hermitian reality condition. Position
reflection reverses n, preserving its digit cost. Mark evenness is
unaffected. These facts justify use of the SAME uniform BCS constants
on the normalized ORIGINAL failure coefficients.

The supplied global extension is essential. Multiplying a coefficient
by the indicator of a large phase cylinder, or repairing it to a constant
on an arbitrary bad-base set, could introduce arbitrary new spatial
frequencies. SCH explicitly does neither. It keeps the global Fourier
extension on every phase base and changes only the compact classical
test outside the comparison region. This is the correct departure from
OCM4's more general base-extension procedure.

## 2. The small-mark cutoff retains both the class and a literal law

At each fixed original classical index j, the compact test g_j has finite
individual second velocity derivatives. Replacing k_j by a0 on |w|<delta
therefore changes its generator by at most

    C ||D_v^2 g_j||_infinity delta^(2-sigma).

The odd linear part cancels by increment symmetry. Choosing delta_j
using this individual Hessian is legitimate; no uniform Hessian bound
or sharp modulus of g_j is needed. Setting Gamma_(t,w)=0 on those mark
rows retains the full Fourier TV and spatial-support assumptions exactly.
The bounds a0-epsilon and a0+epsilon are unchanged.

The resulting process is genuinely constructed by an independent
a0-stable small-jump component and finitely many independent proposals
above delta_j. Acceptance uses the actual state-dependent original
coefficient. Increment evenness removes the finite compensating drift
from proposal marks below size one. No phase convolution, coefficient
averaging, or unconstrained Pucci selector enters this law.

For every positive deterministic duration h, the small-jump free kinetic
characteristic has the stated bound

    exp(C h delta_j^(-sigma))
        exp(-c int_0^h |eta+s xi|^sigma ds).

The integral is a positive homogeneous function of degree sigma in
(xi,eta), positive on its Euclidean unit sphere; consequently every
polynomial Fourier moment is integrable. This gives the required smooth
free phase density. Conditional on the finite proposal clocks and the
history at the final proposal before a deterministic t, the remaining
interval has strictly positive length and only fresh additive noise.
The proposal clocks are independent of that fresh noise. Mixing these
densities proves phase absolute continuity, also with either initial
tag retained. Thus joint time/phase exceptional sets of the original
equation or extension agreement have zero occupation by Fubini. No
coefficient repair on those sets is required.

## 3. Test localization and the inner limit retain the exact field

On the growing inner cylinder g_j=u_j. OCM3 pays its modified receivers
by C R_j^(alpha-sigma)+e_j, using the original full receiving strip.
The transport derivatives of the phase cutoffs vanish on that cylinder.
Together with the original source and microscopic cutoff, the live drift
is bounded by a quantity tending to zero at fixed alpha.

Stopping the TEST at the cylinder exit retains its actual overshoot;
the conservative process itself continues under its stated original
cutoff coefficient. Uniform stable beta moments pay the exit probability
and the polynomial growth of g_j. The condition 4alpha<beta gives square
uniform integrability, sufficient to pass the stopped martingale and
bounded past tests retaining I and the relaxed control history.

The exact limit is M_t=u(-t,Z_t), not a mollified profile. Retained
bounded controls yield an actual stable compensator with the same
ellipticity interval and zero symmetric drift. The uniform small-jump
second-moment bound excludes a Brownian velocity covariance. This does
not exclude a continuous martingale component of M, which is retained
in the energy and clipping calculations.

The Fourier representation of the relaxed control need not survive.
SCH uses the BCS occupation bound on every prelimit ORIGINAL cutoff law
and passes that bound, via SCH3, to the fixed-alpha law. This is the
correct order and avoids inferring any spectral property after projection.

## 4. The outer small-alpha step matches OLU's exact hypotheses

STF supplies a fixed-alpha sharp same-time field before any alpha limit.
DSC3 supplies the common compact receiver law at two spatial anchors
whose separation is bounded below structurally. STE6 supplies the
O(alpha) overshoot and O(alpha^2) squared overshoot after the spare
beta moment is used. OCM9 then gives the full original martingale
energy, original jump energy, clipped BV source, and tag deficit,
all of order alpha with constants uniform for the allowed small-alpha
range. None of these constants involves the individual Hessian or
finite proposal rate.

These are precisely the inputs to OLU. Its cap counts recorded receiver
events without suppressing them; its fixed spatial observation scale
passes through the joint tagged path/control limit before tending to
zero. Therefore its conclusion I=chi(t,X_t) for dt times law-almost
every point applies to the outer sequence in SCH6 with the original
stable interval. A second application of the separately proved SCH3
closure supplies the conditional spatial L2 property of that limit.

Thus SCH5--6 reduce the proper-class theorem to the BCS estimate and
SCH4 communication with no new original-coefficient realization gap.
The supplied global extension, sparse spatial digit bound, and Fourier
TV bound remain additional hypotheses throughout; arbitrary original
measurable kernels are not included by this audit.
