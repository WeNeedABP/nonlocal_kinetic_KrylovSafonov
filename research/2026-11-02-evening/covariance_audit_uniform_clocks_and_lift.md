# Independent audit of normalized clocks, phase splitting and the lift calibration

Date: 2 November 2026. Reviewer: `/root/covariance_tests`.

CANDIDATE_VERSIONS:

- `entropy_uniform_normalized_clocks_and_phase_split.md`,
  `7db234b38106f9b63e3518cd2e4763be7ec3e024` (UNC).
- `entropy_normal_subcurrent_lift_obstruction.md`,
  `6651dd5699df07b4519ad08b5c4da6ad0c9d48aa` (NSL).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by a
separate worker. The complete notes and the relevant exact RBE/FPE/ASP/JRS
source identities were read. No formal verification or whole-target audit.

VERDICT: NO_GAP_FOUND in the explicitly stated auxiliary scopes.

## UNC: the uniform estimates reconstructed

All estimates use the same inherited actual source and future filtration.
The normalized tag is dominated by the single reverse martingale
B_t=E[N_T|G_t]. Its terminal value in reverse time is N_T, because the
future filtration at physical time zero includes the genuine future source
marks. Doob therefore bounds every normalized-tag supremum moment uniformly
in h. The common-filtration qualification is essential and explicitly kept.

For the ordinary projected clock, cap a_h at n and multiply its genuine
history tag by c_n/a_h. The future tail of the capped projected clock is
G_t-measurable. Conditional expectation transfers its Stieltjes integral
exactly to the capped history clock, whose total mass is at most N_T.
The substitution int p(C_T-C_t)^(p-1)dC_t=C_T^p and Holder then yield
E C_T^p<=p^p E N_T^p, uniformly in the cap and h. There is no independent-
source or pressure-clock substitution in this step.

The normalized reverse decomposition has positive drift A_h, martingale
K_h, and the complete negative count jump. Its martingale supremum is
bounded by two normalized posterior suprema plus the projected clock and
N_T. Thus K_h has every uniform Lp bound and its bracket every required
moment. For F_h(y)=h psi(y/h)/L_h, F_h'<=1+y and F_h<=y(1+y); the
curvature is not claimed uniform. Reverse Ito keeps the complete source
jump. Dropping only nonpositive drift/initial terms and applying martingale
quadratic estimates yields every uniform moment of h R_all/L_h. JRS then
makes each fixed physical-band contribution vanish in L1; interpolation
with the uniform higher moments gives all finite Lp. No small-band limit
is interchanged with h->0.

## UNC: full-phase splitting and its limits

FPE4--5, with the source remainder put back into R_all, gives exactly the
source term h^(-1)log(1+g_h) beta and death term
-h^(-1)a_h log(1+a_h) mu. The physical POSTphase convention agrees with
FPE's forward-left/backward-right product. Multiplication by h/L_h leaves
Ehat_h in the death term up to the nonnegative error
[a_h-log(1+a_h)]/L_h, whose integral tends to zero by the ordinary recent
mass bound. Generator/transport test terms have an extra h and vanish;
ordinary endpoint faces are likewise O(h).

The explicit shot-noise bound pays uniform entropy mass. The source
logarithm satisfies ell_h<=1+log(1+Q)/L_h, so it is uniformly integrable
and every weak-L1 limit lies between zero and one. Positivity and weak
compactness then give Ehat+Rhat=q beta as a FULL phase measure identity.
No assertion that graph-supported prelimit entropy remains on a fixed
Borel graph is made. Such an assertion would be invalid; the note correctly
retains this as a missing step. Even Ehat=0 would pay only the leading
logarithm, not the full additive-constant gate.

## NSL: elementary counterexample reconstructed

The two causal Lipschitz curves (t,+/-phi(t)) have finite normal acyclic
currents. Multiplying their sum by one-half on the coincident initial
portion and by the indicator of the upper branch afterward gives the
single Lipschitz upper-envelope current, hence a normal positive subcurrent.
The old lifts put the two branches at y=+1 and y=-1; projection preserves
their masses and has no cancellation of old orientations.

At each zero t_n=1/2+1/(n pi), the inherited multiplier jumps by one on
each separated lifted branch. Tests supported near y=1 and prescribed on
any finite set of the crossing points give boundary variation at least N
for every N inside a fixed compact neighborhood of the interior accumulation
point. Hence that inherited lift is not locally normal. A possible different
normal lift is neither excluded nor needed by this calibration. Positivity
and acyclicity alone do not pay fiber-separated boundary cancellation.

SCOPE_CHECKED_AND_NOT_CHECKED: UNC inherits scalar bounded-jump whole-graph
law, source chronology and moment/trace premises. NSL is an elementary
geometric counterexample, not a kinetic law. Neither note proves a favorable
actual source dimension, continuous limiting clock, inverse-Minty mass
estimate, or the unrestricted Holder target.

