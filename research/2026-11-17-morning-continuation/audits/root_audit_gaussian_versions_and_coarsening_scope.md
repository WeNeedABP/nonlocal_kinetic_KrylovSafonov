# Version reconciliation: Gaussian endpoint, small marks, and coarsening scope

Date: 2026-11-17 UTC. Reviewer: `/root`.

The following complete current sources were read:

- GEL27 v2, `notes/joint_current_gaussian_endpoint_upgrade_and_linear_affine_clock.md`,
  blob `486f6907661add1641c6785cfb8a856c9f8c3af7`.
- GSP27 v2, `notes/alternative_gaussian_small_mark_power_remainder_and_scale_potential.md`,
  blob `094d26f47151a5b4b26024487a78dfb04cc01000`.
- IPC27-A, `notes/audit_pressure_positive_coarsening_statistical_domination.md`,
  blob `393646f16ed846a8368048f286ccc1fd7d8222c1`.

**Verdict: NO_GAP_FOUND at their declared scopes.** Earlier frozen versions
and their independent reviews remain preserved. This review binds the
current bytes and checks the added statements rather than silently
carrying an old hash onto a new source.

## GEL27 v2

The bounded cutoff has a transition of width 1/R, and the full original
generator of its product with g is bounded by
`C R^2 exp(-aR^2)`. Conjugation retains the full negative restoring
term. Its expectation obeys the stated scalar ODE, giving the
deterministic-time tail with exponent 2a and every strictly smaller
endpoint exponential moment. This does not legalize the unbounded
generator test at exponent greater than a and does not extend that
endpoint result to arbitrary stopping times.

The anchored conditional bound uses Holder between the stronger
ENDPOINT exponential and the existing polynomial path-supremum
moments. The short last-reset proof then uses the actual copied
density's logarithmic time derivative. A window of size
`epsilon/sqrt(ell)` has uniformly comparable incoming and final
density, and the fresh compact receiver's suffix moves position by
at most a constant times epsilon. Compensation therefore gives the
claimed full-V covariance floor at every output and for each original
color. No birth location, reset receiver, or source time is refitted.

Weighted covariance interpolation keeps `b^T W b` before applying
that floor. The strict exponential gap is needed to absorb the
velocity polynomial, and theta remains strictly greater than 1/2.
This gives the displayed linear risk clock at each positive width.

The v2 extension is exactly the independently reviewed faster
schedule: its first summand pays the pressure work, and its second
makes the remaining physical coefficient divided by z' integrable
as `ell^-2`. It works in every fixed observed dimension. It only
shortens the physical duration, which can remain inside the existing
buffer. The exact Student cost is still `nu(z1-z0)`, and translated
starting times are required when using a time-integrated fine bound.
Thus neither the positive-width differential identity nor its time
faces have been extended to a zero-width operation.

## GSP27 v2

The fourth-order centered remainder is an explicit divergence. A
wider Gaussian controls its third-derivative vector. The exact
same-prior Gaussian quotient bounds the resulting weighted square,
and the Gaussian-mixture Hessian bound pays the Fisher factor. One
integration by parts supplies the stated p-1. This factor does not
follow merely from zero total mass. The full finite-tail power
inequality keeps original sender evenness; it makes no receiving
symmetry substitution.

The weighted future covariance differentiates only at its lower
endpoint and has the displayed inverse factor. When the Gaussian
amplitude is chosen small enough to leave positive local diffusion,
the Taylor remainder has coefficient `delta^sigma/r`, as stated.
The normalized retained matrix nevertheless changes with lag.

The shell calibration uses a single bounded even row and distinct
integer velocity frequencies. Fourier orthogonality gives a fixed
positive potential decrease on each disjoint scale interval. Its
Euclidean localization uses the positive full heat dissipation, not
a sign claim for a restricted potential difference. All smoothed
absolute powers remain bounded. This invalidates the proposed static
one-edge telescope, and only that inference; the prior need not be
an actual stationary kinetic law for this static countertest.

The spatial projection retains its additional velocity current when
terminal time varies. The v2 change correctly credits the inherited
Gaussian Fisher and square-domination mechanisms. It does not claim
those as new theorems or a full-phase density bound.

## IPC27-A

The full-line kernel domination follows separately in the core and
the tail, with power beta-1. Evaluating the SAME candidate under the
coarse kernel before optimization proves the decision-loss comparison.
The lower Brier inequality is the genuine nested-noise data-processing
inequality. The two separated atoms give the matching fine Student
power, while a fixed compact coarsening gives nonzero overlap. The
sharpness is a birth experiment with an actual available full law,
not a positive-age native counterexample.

Accordingly the positive-risk conclusions of IPC/GIC are valid but
weaker than this statistical comparison. Their exact signed and
integrated-current estimates remain valid. Navigation must retain
this distinction and must not advertise their positive coarsening
as new dynamical communication.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
