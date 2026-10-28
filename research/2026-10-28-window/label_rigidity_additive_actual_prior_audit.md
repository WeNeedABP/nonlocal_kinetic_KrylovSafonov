# Fresh audit of actual-prior additive martingale replacement

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Frozen source: `reset_trace_additive_actual_prior_replacement.md`,
Git blob `99b471bb42079e2237f1b8135d831d669ea693b6`.
Status: **NO_GAP_FOUND in its stated additive, velocity-only scope.**

I read the complete AAP source and the full AMV and AMB arguments. AMV's
smooth Littlewood--Paley input has its separate primary-source audit;
the present audit reconstructs all newly added interfaces. Provenance:
I independently sent the author an annular-channel version of the
transition lower bound, and suggested the adaptive-row envelope in AAP6.
This is therefore a fresh reconstruction, not a blinded audit of AAP6.

The fixed finite uniform-ball channel is dominated by every stated
actual kernel, including after any fixed positive truncation radius.
Its sufficiently high convolution power is continuous and strictly
positive on a fundamental cube: every point in the interior sum ball
has an open positive-volume set of representing increments. Choosing
the cube strictly inside that ball and using compactness gives a uniform
positive minimum. The exactly-N compound-Poisson event gives positive
mass to this density at every fixed T>0. Convolution with an arbitrary
initial probability and the independent residual law preserves the
lower constant. Consequently actual terminal color error controls the
Haar L1 error, without any assumption on the initial marginal.

For bounded jumps, the missing full-stable tail is a finite convolution
generator. Its inverse semigroup is a well-defined signed convolution
exponential of total variation at most exp(2 q_tail s). Thus the source's
full-stable smoothing factor, signed inverse factor, and positive
residual factor have exactly the asserted bounds. Deterministic time
dependence changes only the residual probability convolution. It does
not invalidate factorization or commutation. Positive-time Fourier
sums control the stable kernel and its Hessian, so both the upper
density bound and the early-time generator-kernel L-infinity estimate
are uniform over arbitrary initial probabilities and measurable rows.

On the late half interval, the actual density upper bound pays
`E|F(V_t)| <= D_T^(1/p)||F||p`; the current actual generator can vary
measurably in time because the dyadic smooth-kernel estimate uses only
its stable upper bound and evenness. AMV's summation and packets apply
without stationarity. Combining early and late parts and substituting
the terminal lower-density estimate yields exactly
`C[e+alpha^(-1/2)e^(1/p)K^(1-1/p)]`.
For p=4/3, e=O(alpha), K=O(1), its leading power is alpha^(1/4).

AAP6 also checks. Increment-evenness gives the pointwise domination
by the positive absolute second-difference envelope before evaluation
at any adaptive history. Minkowski and Young control each dyadic
envelope using the smooth stable annular kernel's L1 and Hessian-L1
norms. The integral of their minimum is
`C 2^(j sigma) exp(-c(T-t)2^(j sigma))` for every 0<sigma<2.
Signed bounded convolution factors contribute only their stated total
variation. Therefore the same theorem permits arbitrary predictable
increment-dependent even upper-bounded comparison rows, including full
stable comparisons when the actual law has bounded jumps.

The constants may deteriorate as T decreases to zero, and the actual
future law must remain deterministic additive after any conditioning.
The field is periodic and velocity-only. These restrictions are real:
the proof does not estimate the unrestricted spatially dependent sharp
kinetic profile or a phase-dependent actual multiplier. Within its
scope the terminal error is genuinely the actual-law error; no hidden
Haar initial assumption or rare-event normalization remains.
