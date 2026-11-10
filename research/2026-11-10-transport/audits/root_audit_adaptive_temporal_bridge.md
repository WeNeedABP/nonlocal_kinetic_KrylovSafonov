# Independent audit of the adaptive short-time bridge

Date: 2026-11-10 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in the stated actual short-horizon scope.**

Exact source reviewed:
../notes/adaptive_temporal_bridge_and_paid_large_velocity_transport.md,
Git blob 623312c6bb0bf48c287845dcfa4021af76c008e1 (ATB).
The root read the complete source and reconstructed its deterministic
geometry, actual work estimates, count products and native diagonal.

The conclusion is limited to a horizon h_tau=sqrt(8tau) tending to
zero from the specified DNC frozen initial prior. It is not a fixed
structural-horizon native construction.

## 1. The rotation keeps the actual good paths on flat field values

For the unsmoothed angle, the asserted trigonometric margin reduces
to (1-2x/pi)cos x+sin x>=1 on [0,pi/2]. Dividing by cos x away
from the endpoint reduces it to the chord upper bound for tan on
[0,pi/4]. The stated uniform angle perturbation changes the
expression by at most .02. Smooth endpoint flattening within that
tolerance is possible while retaining the symmetry.

On the active free path, the rotating linear coordinate therefore
has sign opposite to V_0 and magnitude at least .98tau|V_0|,
up to the explicitly smaller O(tau^{3/2}) initial error. If the
actual velocity stays within 1/100 of V_0, the additional errors
are bounded by the displayed constant times tau/100. Since the
two initial velocity supports are separated from zero, the
coordinate remains beyond the transition's half-width.

After the rotation, d(t) can be chosen smooth with bounded first
derivative and the stated lower and upper bounds: turn on its
slope 1/4 over a sufficiently short fixed multiple of tau.
The active good-path distance from zero is at least
.94t-1.25tau, which already exceeds d(t)/2 at t=2tau and
thereafter has a larger slope. The reversed spatial field thus
retains the same bit. Background good paths remain near their
distant initial supports.

The spatial and velocity cutoffs are identically one on the
active good paths and identically inactive on the background
good paths. The field's classical transport derivative vanishes
on both classes.

## 2. Exact initial field, range and normalized spatial modulus

At t=0 the central replacement agrees exactly with DNC's spatial
profile wherever the spatial cutoff is nonzero. The initial
field therefore is exactly the chosen member of the DNC family.
Increasing C_0 once is a permitted fixed choice in that family;
it is not a parameter depending on a later native limit.

The modified central field is a convex combination of values
in [e,1-e]. The original outer margins leave room for the same
alpha^2 velocity perturbation. This proves the full global
range [0,1].

All modified spatial derivatives lie in the central region and
have Lipschitz bound C a/tau, while the total central range is a.
The amplitude a=(tau/C_0)^{alpha/2} therefore gives the normalized
alpha/2 seminorm. The fixed outer joins are separated from this
region by more than one. Short increments cannot add both
transition estimates; long increments use the full range bound.
The velocity perturbation is constant in x. This reconstructs
the normalization for every time and every velocity.

The first two velocity derivatives are uniformly bounded:
|B(t)|/tau<=1 during rotation, and the rotated profile has no
velocity dependence afterward. The cutoffs have fixed derivative
bounds. Consequently the full stable curvature, jump square and
even-row generator are bounded pointwise, including all tails.

## 3. Actual compact transport work

The original stable maximal estimate applies uniformly to every
admissible common predictable even row, and gives P(E_t^c)<=Ct.
No field-dependent coefficient derivative is required.

The exact transport decomposition in ATB11 has two compact
terms bounded by C/(t+tau). Both vanish on E_t. During rotation,
the spatial cutoff bounds |x| by Ctau, which pays A'(t)x/tau.
After rotation, the width bounds and the support of S' pay the
same derivative. The cutoff derivative is of the same size.
Integrating their expectations gives
C integral_0^h t/(t+tau) dt<=Ch.

The remaining b' term separates into a bounded compact-velocity
outer-join contribution and the nonnegative large-velocity
quantity |v|(1-chi_v)|b'|. The latter cannot be paid by a first
moment of the original Cauchy velocity; the source does not
make that invalid substitution.

## 4. The bounded adjoint test pays large velocities

Because b is decreasing on the entire line and
psi(v)=sgn(v)(1-chi_v(v)),
the bounded smooth test Phi=b psi satisfies
T Phi=-|v|(1-chi_v)|b'|.
Its full collision generator is b L_q psi, uniformly bounded
for every admissible original even row.

The initial test is zero. A nonzero terminal test requires a
fixed-size velocity departure from the initial compact supports,
so its expected absolute value is O(t). The same maximal-event
bound applies to localized stopping times before t. Bounded
Dynkin and the nonnegative sign of the transport integral
therefore give ATB15 by Fatou, retaining actual exit overshoots
from the localization. No unproved ballistic receiver measure
or unbounded terminal moment is used.

For the counted version, the N Phi product has the literal
postjump Phi at a marked event. It is bounded, so the source
term costs Ct. The terminal product is bounded by Cauchy-Schwarz
using E N_t^2<=Ct and the same O(t) departure event, giving Ct.
The N L_q Phi term is O(t^2). This independently reconstructs
the counted large-velocity estimate.

## 5. Fidelity, receiving work and change of law

On good active paths the deficit is e+O(alpha^2), multiplied by
active mass p_tau. DNC's dilution gives p_tau e<=C alpha.
On good background paths the deficit is O(alpha^2); bad paths
cost Ct. This proves the uniform phase fidelity.

The spatial receiving error is only integrated in time in the
asserted package. Its bound by the horizon h is valid for every
fixed probability receiver and requires no claim of pointwise
small receiving error through the rotating layer. The same
bounded-count estimates give its counted version.

The native original marked count has bounded intensity and
starts at zero. Its conditional first moment is Ct for every
initial phase, and its second moment is Ct on this short
interval. These facts justify all counted good/bad path splits;
independence of count, tag and trajectory is not assumed.

The per-state natural-Doob likelihood is bounded uniformly
because the incoming velocities lie in one fixed compact set.
It transfers the stated nonnegative path work without turning
the initial correlated prior into a product birth. The actual
natural row also has bounded small-mark coefficients, an O(w)
odd part, and a uniformly bounded full large-mark rate, so the
pointwise velocity-derivative bounds pay its own drift and
bracket.

The crude entropy estimate is h/alpha. On the explicit diagonal
tau=exp(-alpha^{-1/2}), h<=alpha^2 for small alpha, while
p_tau is asymptotic to alpha^{1/2}. All asserted short-prefix
errors are therefore O(alpha), and p_tau/alpha tends to infinity.

## 6. What this rules out

DTE's static and free-transport continuations remain valid
separate lower-bound calculations. ATB proves that their
order-p_tau short-window costs are not universal over arbitrary
time-dependent extensions satisfying only the listed work and
fidelity conditions. The field can pass through a brief velocity
encoding layer and return to a reversed spatial encoding.

The construction does not supply a fixed structural future,
the original small equation residual at every phase point,
the full ancient spacetime modulus, or a positive-age native
realization of the DNC prior. Its role is to isolate which
stronger chronological premises a closing proof must actually
use. It neither refutes the target nor invalidates DTE's
precisely stated canonical-continuation conclusions.

Exact DNC source 33a3ec774873e748fc2344ae209a381696b9b25a was
read in full for the initial margins, monotonicity, velocities,
dilution and selector conventions. The current-window GSR,
CPB, DTE and original maximal-estimate conventions were retained.
The proof above is an analytic reconstruction from immutable
connector reads; no local execution or numerical test is claimed.
