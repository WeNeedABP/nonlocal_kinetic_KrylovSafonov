# Independent audit: Gaussian superposition and the actual graph interface

Date: 2026-11-17 UTC. Auditor: `/root`.
Status: **NO_GAP_FOUND within the stated auxiliary scopes**.
The unrestricted classical Holder target remains open.

Frozen candidates read in full:

- GFS27 v1, `../notes/audit_pressure_gaussian_forward_superposition_by_auxiliary_restart.md`,
  blob `3b4ef79ae75379419bbe07923b4e112a526d674c`.
- GPC27 v1, `../notes/joint_current_gaussian_actual_marked_path_compactness.md`,
  blob `301bfae1437c5d54038be06fd6d1299c1e8f1605`.

For GPC, this audit chiefly covers Section 6 and its interface with
Sections 1--5. The latter sections have a separate full compactness
audit by audit_pressure, blob `ba296b697aa9cea88251fe042f67a82667d0c938`.
I nevertheless read their characteristic and limiting-law construction
before using it. This is not a substitution of a state-row projection
for the actual limiting predictable row.

## 1. Primary superposition theorem and the normalized operator

I reopened the complete primary Roeckner--Xie--Zhang source at
<https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf>, and checked
Definitions 1.1 and 1.3, the nonsymmetric growth assumptions
(1.18)--(1.19), and Theorem 1.5. The latter realizes every prescribed
continuous probability solution on the auxiliary half-line under
those growth assumptions. It does not require uniqueness or ellipticity
in every coordinate. The original unnormalized Gaussian row does not
satisfy this global growth test; GFS does not apply the theorem to it.

For the auxiliary state `(s,x,v)`, multiplication by
`h=1+exp(a|v|^2)+1/(T-s)` pays every physical characteristic. The
velocity small drift, small second moment, full large rate and full
large logarithmic tail are bounded by `C exp(a|v|^2)` before division.
The transport drift `v/h` is bounded. The auxiliary restart has rate
`r/h<=1`. Its canonical small-jump drift must have the positive
compensation correction in GFS14; it is bounded. Its large logarithmic
cost is controlled by the actual initial logarithmic spatial moment,
not by an unasserted compact initial source. The zero extension off
`0<=s<T` is Borel and satisfies the same global estimates.

The normalization identity is exact. With `f=1-s/T`,
`f'=-fr=-1/T`, so the weak physical equation gives the lower face
`-mu_0 Phi(0)` and the term `int fr mu_s Phi(s) ds`. The auxiliary
restart gives their negatives, because `int_0^T fr ds=1`.
Thus `h f mu_s ds/Z` is a finite invariant probability measure for
the auxiliary operator. The prescribed spacetime critical moment
makes Z finite. The upper time face is zero. There is no stationary
or ergodic assertion about multi-time auxiliary distributions.

## 2. Cycles do not disappear into an infinite normalized-clock stall

The physical-time coordinate between auxiliary restarts has derivative
`1/h>0` and obeys `ds/du<=T-s`. It cannot reach T in finite auxiliary
time. A compact set staying below T has bounded h; its auxiliary
occupation during one cycle is bounded by T times that bound.

If there were only finitely many restarts, every compact set would
have zero asymptotic auxiliary occupation on that event. Reverse
Fatou applied to occupation averages, whose expectations equal the
prescribed one-time stationary masses, implies that the probability
of infinitely many restarts is at least the mass of every such
compact. Compact exhaustion gives probability one. The bounded
restart rate also prevents finite-time accumulation. This establishes
both properties needed to speak of every complete subsequent cycle.

The event selecting a cycle, `its starting restart <= L`, is determined
at its start. Averaging complete future cycles with this predictable
selection preserves their stopped martingale identities. No future
duration selection, independent-cycle assumption or Markov selection
is used. The initial distribution of each counted receiver is exactly
mu_0 by its actual compensator. Dividing by `E N_L=L/Z` gives a
probability mixture.

Each inverted physical cycle ends at a time E<T. Its pre-killing path
has a left limit because the corresponding auxiliary cycle has finite
length. Its hazard is exactly r(s), hence its survival is f(s).
The complete-cycle occupation sum and the stationary auxiliary
occupation differ by the initial and terminal partial-cycle rewards,
each at most `T ||a||_infinity`. This proves the stated total variation
occupation estimate for every bounded Borel a. Weak path convergence
alone would not give that estimate.

## 3. Exact de-killing, endpoint extension, and the Borel passage

On every T'<T the density `1_{E>s}/f(s)` is a bounded true martingale.
Its only jump is the auxiliary killing jump. It changes that intensity
to zero and leaves all physical marks, their compensations, and the
kinetic drift unchanged. The de-killed laws are consistent on `[0,T)`.

GLG is used only after an actual conservative law on `[0,T']` exists.
For arbitrary initial data the reciprocal leaves the initial measure
unchanged and gives

    E exp(a|V_tau|^2) <= exp(CT) mu_0(exp(a|v|^2))

at bounded stopping times. The conditional version restarts the same
identity, with the complete predictable physical row. It does not
require a freshly sampled receiver at every conditioning time.
The resulting exit bound gives almost sure bounded velocity on
`[0,T)`. On each attained compact, canonical drift variation, small
bracket, and the number of large marks are finite up to T. Therefore
the path has a finite limit at T and extends conservatively. This
argument retains the true exit overshoot.

The Foster inequality `L_Q W<=C-cF`, with
`F=exp(2a|v|^2)<v>^(-D-sigma)`, is legitimate under localization:
the full receiving product `W(v+w)Q(dw)` cancels the Gaussian ground
on the large tail. Its expectation supplies uniform restoring
occupation. There is no use of the invalid unbounded generator
test `exp(b|v|^2)` with b>a.

For a random interval beginning at a stopping time, conditional
critical moments first give an expected W occupation of order its
length. Taking expectation then uses the bounded stopping-time
critical moment. This is the interpretation of GFS22; its displayed
bound is an unconditional expectation. It pays Aldous increments for
the truncated characteristics and excludes deterministic jump atoms.

The Borel-generator passage uses two different facts in the correct
order. Uniform restoring occupation removes the velocity tail, since
`W/F` tends to zero. On a velocity compact the fixed Borel generator
is bounded and can be approximated in L1 of the prescribed spacetime
measure by bounded continuous functions. Total variation occupation
convergence transfers each fixed approximation error to the actual
approximating laws. A bounded past-cylinder factor only multiplies
the error by its supremum. The continuous approximants pass under
weak path convergence. This proves the martingale problem for the
specified state row itself. It does not merely construct a new
conditional row. Narrow continuity and absence of fixed-time jumps
upgrade almost-everywhere marginal identification to every time.

The finite-interval construction does not claim an unspecified
infinite physical continuation. The diagonal half-line extension
requires the forward data and bounds on every finite interval, as
stated in the candidate.

## 4. True physical resets, colors, and original records

The physical flag channel is separate from the auxiliary restart.
Its residual drift subtracts exactly the canonical small compensation
of `a_* eta`, and the off-diagonal flag kernel is exactly that channel.
Using a fair initial flag makes the supplied product flag marginals
solve the forward equation. The auxiliary restart is recognizable by
its physical-time-coordinate jump to zero; time spent at s=0 is zero,
so indistinguishable restart events at that coordinate have probability
zero. De-killing removes all auxiliary restarts. The final flag jumps
have the stated constant physical-time compensator with the full eta
receiving law.

Separate normalized color curves are mixed with their original masses.
Only original records present in the input forward equation are
retained. GFS does not reconstruct a birth timestamp already mixed out.
The actual receiving compensator yields the product Palm receiver,
with incoming history conditioned and the new velocity still mixed.
No common future Markov transition function is asserted.

For GPC, the true original birth S is explicitly retained from the
beginning and physical time is S+r. Restricting the occupation to a
common physical strip removes only finitely many elapsed-time
endpoints on each path. The occupation graph must be supplied by the
separate fixed-noise/PFF argument. It is not inferred by passing a
discontinuous decoder through weak convergence.

Once the fixed Borel graph is established, Fubini gives its pathwise
almost-everywhere identity. Its indicator evaluated at `(S+r,PX_r,I)`
is predictable: X is continuous, S and I are initial records, and the
graph is Borel. The actual constant reset compensator therefore makes
its violation zero at every flagged event. X does not jump at those
events, so the same statement applies at the receiver. Optional
sampling supplies actual post-reset martingale continuations without
identifying continuations from different incoming histories.

Conditioning the retained q on physical state supplies a common
forward row only because the color is already determined by that
state on the occupation support. The actual pathwise row may retain
history. GLG must, and does, use that actual predictable row. Its
equivalent-law change preserves the fixed graph zero event, while
changing the marked reset's compensator. It does not preserve a
constant eta reset intensity under the original law.

## 5. Supported conclusion and remaining obligation

GPC supplies an actual marked path limit of native Gaussian cohorts,
including the original birth records and predictable limiting control.
GFS separately realizes a given Gaussian forward curve with its
specified Borel state row under the stated modest moment assumptions.
Both interfaces retain full physical tails and canonical drift.

Neither theorem proves that two colors on a spatial Borel graph must
communicate. Neither establishes a spatial occupation density, a normal
trace on a rough color boundary, or a closing binary current estimate.
The Gaussian law-construction interface is now supported; the spatial
communication/current obligation remains substantive.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
