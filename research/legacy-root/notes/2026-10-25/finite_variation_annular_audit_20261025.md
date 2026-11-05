# Whole review of the finite-variation annular obstruction

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Reviewed complete frozen candidate:
`finite_variation_annular_obstruction_20261025.md`, Git blob
`54dfcd09a6d820d3cea76063709fff7f24517c79`.

**Verdict: NO_GAP_FOUND in FVA1–FVA5 and the stated auxiliary consequence.**
The construction omits the all-scale lower ellipticity bound. It is not a
counterexample to the target and does not refute an argument using that bound
at arbitrarily small scales. This is a written mathematical review, not formal
verification or an external expert certification.

## Review provenance and scope

I read the complete candidate and reconstructed all stochastic and geometric
estimates below. I had received the author's short description before reading,
and have collaborated on other mechanisms in the same research window. I did
not write the FVA construction. No external theorem or numerical experiment is
needed for the candidate's estimates. The review covers the actual finite-
proposal construction, a common bounded initial density, the retained evenness
and upper stable bound, the persistent independent annular channel, the
vanishing expected micro variation, and projected spacetime concentration.

## A1 — The quantizer and its stopped estimates

The two intervals centered at `D,-D` have total length `4a|D|`, so FVA2.2 has
total rate `|D|^(-sigma)`. Their magnitudes lie between
`(1-a)|D|` and `(1+a)|D|`, yielding FVA2.3 with the displayed constant. The
density is even and has zero first moment. For `sigma<1`, the proposed
contraction constant tends to `2^(sigma-1)<1` as `a` tends to zero.

Relative to the previous nearest lattice point, a near-reset jump leaves
distance `|D||U|`, while the other leaves `|D||2+U|`, for uniform
`U in [-a,a]`. Replacing that old point by the new nearest point can only
reduce distance. Thus the active jump chain satisfies
`E[d_(n+1)^sigma 1_active] <= m E[d_n^sigma 1_active]`.
Summing this bound gives the expected elapsed holding time because each active
holding time has conditional mean `d_n^sigma`. It gives total variation after
using `E[|jump| | d_n] <= (1+a)d_n` and
`d_n <= (l/2)^(1-sigma)d_n^sigma`.

The positive tolerance caps the rate by `epsilon^(-sigma)`. If capture never
occurred, infinitely many active holding times would have finite sum almost
surely, since their sum has finite expectation. That contradicts the bounded
proposal rate. This supplies the almost-sure capture assertion without a
hidden explosive process.

For the local estimate, stop when the distance to the fixed nearest point is
at most epsilon or at least `Lh`. The jump-chain nonnegative supermartingale
gives the exit probability `(M/L)^sigma`. The holding-time and variation sums
use active distances below `Lh` and initial distance at most `Mh`, giving the
stated powers. The final exit overshoot is at most `(2+a)Lh`; the imposed
inequality makes the fixed target remain nearest through the stopping jump.
Setting the kernel to zero outside the active band realizes this behavior
without storing an exit flag.

## A2 — The three deterministic windows

In window 1, mean capture time is `O(k^sigma)` and mean variation through
capture is `O(k)`, uniformly over the incoming state. Thus both the fixed
window deadline and the variation threshold hold with probability tending
to one. At capture the nearest coarse lattice point W is defined for the
proof only; the process coefficients do not contain that stored label.

For window 2, `P=X+(3-t)V` has zero derivative between jumps. Under
`R(t,x,v,w)=c(t) Q_D(c(t)w)`, the change of variables `z=c(t)w` gives exactly
`Q_D(z) dz`, not a rate multiplied by c. Consequently the phase jump chain
and its holding rates are precisely the quantizer. Since `1<=c<=2`, phase
variation bounds velocity variation. Capture plus variation at most `Mh`
leaves `|V-W|<=epsilon+Mh<=2Mh` for small h. Since `h/k -> 0`, this W is still
the nearest coarse point at the start of window 3.

In window 3, the choices of L, then A, then M_3 give the three failure
probabilities at most `1/16`, uniformly over successful incoming histories.
Their union leaves success probability at least `13/16`. The local stop is
realized by the memoryless band cutoff, and the size condition
`(2+a)Lh<k/2` handles the exit jump as well. The windows are disjoint because
`Ah^sigma<1/2` for small h.

The exact identity `dP=(3-t)dV` during this final window yields a phase error
at most `A M_3 h^(1+sigma)`, in addition to the prior epsilon error. At time3,
P equals X. This proves both assertions in FVA3.3 without replacing the
actual path by a deterministic flight during the quantizing windows.

## A3 — Annular conditioning and the small spacetime set

The annular process is generated independently. Exactly one positive annular
jump during the first quarter unit of time and none otherwise through time4
has probability `(q/8) exp(-4q)`. Conditional on its full time and mark, no
annular event occurs in any micro window, and the micro proposal randomness
retains its actual state-dependent law. The quantizer estimates are uniform
in the incoming state, so conditioning does not change their bounds. This
conditioning is used only in the proof and is absent from the coefficients.

The first annular jump and all successful variation bounds keep velocity
below3 for small h, hence position in the claimed fixed compact box. The
combined event has probability bounded away from zero. On `[3,4]` there are
no micro jumps and, on this event, no annular jumps. Thus the path lies within
`C h^(1+sigma)` of one line `mh+(t-3)nk`. The number of possible pairs is
`O(1/(hk))`; taking the union of their strips gives total area
`O(h^sigma/k)=O(h^(sigma/2))`. Intersections of strips only decrease this
upper bound. Every successful path remains in that deterministic union for
the entire observation interval, proving the occupation lower bound.

The tolerance epsilon is smaller than both lattice capture bands and than
the final strip width for sufficiently small h, as needed.

## A4 — Retained process hypotheses and exact limitations

All densities are even and absolutely continuous in the jump mark. They are
piecewise constant on their moving intervals, not continuous at endpoints;
the candidate explicitly says so and assumes only measurable kernels.
Window 2 changes the stable upper constant by `c^(-sigma)<=1`. The other
windows have the original fixed upper constant, and the independent annular
channel adds another fixed constant.

Every micro jump has magnitude between a fixed multiple of epsilon and `Ck`.
Therefore a single state-independent finite proposal measure dominates all
windows at each fixed h. Thinning gives an ordinary finite-proposal process,
with no singular limiting construction or anticipative control. Moreover,

`int |w| R_h(t,x,v,w) dw <= C k^(1-sigma)`

uniformly in the base point, by the stable upper bound and the `Ck` support.
Integrating over time proves vanishing expected micro total variation even
on all failure histories. The annular part has finite first moment. Pointwise
evenness makes the compensator's first moment zero, so the finite-variation
velocity is a true integrable martingale. No hidden deterministic velocity
drift is inserted.

The common initial uniform density is fixed independently of h. The lower
bound is present on the same fixed annulus at every base point and time.
It is absent on most other increments and below the micro cutoff. That
omission is material, explicitly stated, and exactly why FVA does not settle
the original Holder problem. The reviewed conclusion is only that one
annular channel plus a small finite-variation remainder cannot replace the
all-scale lower bound in a projected uniform-integrability argument.
