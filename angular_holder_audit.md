# Audit of the radius-independent angular Holder theorem

CANDIDATE_VERSION: `angular_holder.md`, frozen Git blob
`54209e05906e058ee9f1bef5db5f7d3e871734cf`.
The complete earlier version `221d90f33646125d8535a9e4e2c7e688560658e7`
was read, and the sole scope revision in AH1 was then read and checked.
Audit date: 2026-10-23; final observed audit clock was
14:49:27Z. The research deadline is 15:11:42Z.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written mathematical
review by `/root/conditional_bridge_audit`. This worker originally started
with fresh conversation context, then read the project summary, checkpoint,
complete exact target and mandatory research procedure, and supplied the
earlier conditional-bridge review. For this review it read AH1–AH7 fully,
the scalar and angular entropy proofs and their audits, and the relevant
conditional-bridge, hitting and tail-iteration dependencies. The reviewer
communicated construction checks and a scope objection to the author while
the candidate was being prepared. A second worker independently checked
the smooth jump-process construction. This is not blinded expert review or
formal verification; it is independent mathematical checking with disclosed
interaction and prior knowledge of a dependency.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the actual partial theorem AH1.2
for every dimension d>=1 and 0<sigma=2s<2, with arbitrary measurable base
and angular dependence, increment evenness, structural two-sided bounds,
and independence of jump radius. The classical domain is explicitly local
C1 in time and position and C2 in velocity, with the stated continuous
derivatives. Exterior velocity values may be bounded measurable. The
solution and source norms are essential norms. The output is the exact
interior Euclidean Holder estimate on the domain stated in AH1.2.

The unrestricted radius-dependent target, including its cases d=2 and
d=3, is not proved by this candidate. Neither a rough-coefficient Markov
selection nor an extension to a larger classical generator domain is
claimed or certified here.

VERDICT: **NO_GAP_FOUND for AH1–AH7 at the frozen hash, within this precise
partial-theorem scope.** Its entropy premise is a proved auxiliary result
in the identified dependency, rather than an additional unproved PO
assumption. The main new construction and approximation interfaces close.

## Scope repair observed, not made silently

The initial AH1 contained an optional assertion extending the proof to
continuous kinetic derivatives with uniform absolute second-difference
control. The written stochastic chain rule was only reconstructed for the
C1/C2 domain. The reviewer and author independently identified this issue.
The final version explicitly declines the broader extension pending a
separate test-domain approximation argument. AH3–AH7 were unchanged. This
repair does not remove any hypothesis from the explicit C1/C2 theorem and
does not turn the partial theorem into a solution of the full target.

## Frozen dependencies and source interface

| Dependency | Git blob |
|---|---|
| `angular_entropy.md` | `afbb41377b07fb255b50a9f6ea2f25b41e82cfcc` |
| `angular_audit.md` | `c4560d6a4d86244798ea656d32cccffdffa9fd01` |
| `scalar_entropy.md` | `b38f928464bd6784d3904bd2f47507a0cd29cb7c` |
| `scalar_audit.md` | `95f956170395bc256ae1b9e1e54cdbbb662a7bf3` |
| `conditional_holder_bridge.md` | `2cd23572809bca17986841017590f6810fba2d10` |
| `conditional_bridge_audit.md` | `459c2645d03de762cdd828034494921b31aad6ec` |
| `support_audit.md` | `36ed78a5a5941e30b9e6f629a0c208dda7858951` |
| `projected_hitting.md` | `74d190becf40462d9a469b9a74a21972569cb871` |
| `nonlocal_bridge.md` | `98b0ccf67dd52113fa215e4a5e93707b4d44edf3` |
| `partial_audit.md` | `495158bbb82be7efbb9d3ffed321efda0d6c8710` |

The current angular proof contains only a status addition after the
independently audited AE4–AE5 proof at
`59115040b6999732677bdb9c48ba2053f3b7d46f`.

The reviewer also opened the actual primary text of Hou–Zhang,
[*Heat kernel estimates for nonlocal kinetic operators*,
arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2), assumption (1.4),
Theorem 1.1 and Remark 1.3. The constant positive reference kernel used
in AE4 satisfies their boundedness and spherical cancellation assumptions.
The matching density and derivative profiles give the required global
logarithmic gradient bound for that fixed kinetic stable density. Their
prospective variable-coefficient extension in Remark 1.2 is not used.

The Imbert–Silvestre geometric source, Corollary 10.2 of
[arXiv:1608.07571v3](https://arxiv.org/html/1608.07571v3#S10), was directly
inspected during this reviewer's preceding CB audit. Its input is a
covering statement about sets and kinetic stacks, not a regularity theorem
for the current kernels. The previous audit reconstructed its correct
stack enlargement, leakage regime and factor (m+1)/m.

## AH3: an actual process, with the exact operator

Extend the original bounded coefficient by a fixed admissible constant
outside its base domain. Convolution only in (t,x,v) suffices. Positivity
of convolution preserves lambda<=a_n<=Lambda, and it preserves evenness
in theta. Standard approximate-identity convergence holds locally in the
product of base Lebesgue measure and sphere measure. Boundedness of the
original coefficient gives bounded derivatives of every mollified field,
uniformly in theta for each fixed n. No angular regularity is needed.

Put A_n=a_n^(1/sigma). The derivative of this power on [lambda,Lambda]
is bounded, so

\[
 |rA_n(t,z,\theta)\theta-rA_n(t,z',\theta)\theta|
 \le C_n r|z-z'|.
\]

In polar coordinates the reference measure is
r^(-1-sigma)dr dtheta. Under r'=A_n r,

\[
 r^{-1-\sigma}dr=a_n(t,z,\theta)(r')^{-1-\sigma}dr'.
\]

There is no extra factor sigma. This gives exactly the claimed angular
Levy density in output velocity increments.

For reference marks r<=1, the squared Lipschitz bound is integrable since
int_0^1 r^(1-sigma)dr=1/(2-sigma). The same integral bounds the squared
coefficient itself uniformly in the state. With the globally Lipschitz
kinetic drift (v,0), compensated Poisson isometry and the maximal
inequality make the Picard map contract on sufficiently short intervals.
The interval length may depend on n, which is harmless. Concatenation
gives a unique small-noise solution for all finite times; its second
moment on each bounded interval is controlled by the linear-growth
estimate and Gronwall.

Reference marks r>1 have finite rate |S^(d-1)|/sigma. Interlacing the
small-noise solutions at those finitely many jump times produces the
full process. Each sampled radius is finite. Conditioning on, or first
truncating, these finitely many marks justifies the construction without
a false global second-moment assumption on large stable jumps. There is
no finite-time explosion.

The construction is a measurable function of initial state, clock and
Poisson noise. Pathwise uniqueness identifies its continuation after a
stopping time with the construction restarted from that state using the
future Poisson noise. Independence of the shifted noise follows first
for simple stopping times, then by dyadic approximation and finite-mark
truncation. This supplies the actual strong Markov restart used in CB.
One could also obtain it from continuous dependence after truncating
large marks, but no Feller theorem is required as an extra premise.

The compensation cutoff in reference radius and the cutoff in output
radius need not agree. Their difference is a finite integral over an
annulus bounded away from zero. Its integrand is odd in theta, while
the cutoff difference is even. It is therefore zero. Thus the process
has precisely zero velocity drift under the symmetric output convention,
the required compensator, and no continuous martingale covariance.

Stopped jump calculus for the stated test class now gives the forward
weak equation. There are no deterministic-time jumps; the uniform
stable tail estimate gives stochastic continuity, hence narrow
continuity of the one-time laws. These are actual existing weak
probability laws, exactly the premise of AE5. No assertion about a
limiting process with the rough original coefficient is needed.
For a backward path, replacing X by -X restores positive kinetic drift;
time reversal of the coefficient preserves all angular assumptions.

## Entropy dependency and its use in AH4

The angular proof needs radius independence at a specific place. For
each physical time and direction, the posterior label
S_h[(a(theta)-c)mu]/S_h mu is the same label throughout all radial
scales. Its variance R_h is bounded between m^2 and M^2 and decreases
when independent triangular smoothing noise is added.

For intrinsic short increments, the reference logarithmic gradient bound
makes nearby posterior densities comparable. The randomized two-edge
directional path is then paid for by the isotropic minimum-weight energy,
and the scalar shear path is paid for by variance dissipation. For longer
increments, the larger smoothing scale contains a fixed positive kinetic
noise component. Overlap of that component under normalized vertical
translations is bounded below on a compact set. The common-observation
inequality gives a cost bounded by C(R_h-R_(Ah)). Its exact integration is

\[
 \int_\epsilon^1(R_h-R_{Ah})\frac{dh}{h}
 =\int_\epsilon^{A\epsilon}R_h\frac{dh}{h}
  -\int_1^A R_h\frac{dh}{h}
 \le (M^2-m^2)\log A.
\]

The dyadic weights are 2^(-k sigma), so the logarithmic cost is summable.
The bound is uniform in theta; integration over the finite sphere measure
therefore closes the continuum angular error. Fixed-positive-scale L1
derivative estimates justify the directional Fubini exchanges. The
scalar commutator and characteristic chain rule avoid any first velocity
moment assumption. Entropy integration over physical time and smoothing
scale yields AE5 from arbitrary initial probability measures. These
checks agree with the full dependency audit; radius-varying labels would
not permit this single-variance argument.

Apply AE5 separately to each smooth approximant, with every deterministic
initial state and starting time. For its full joint spacetime density,

\[
 \int_E\rho_n\le M|E|+
 \frac{C_0(1+T)}{\log(1+M)}\qquad(M\ge1).
\]

The entropy constant contains no derivative of a_n. A path stopped in a
fixed velocity ball U has projected occupation of B bounded by full joint
occupation of B times U. This proves the required structural modulus.
For null B one sends M to infinity; for small positive volume one may
take M=|B|^(-1/2). The uniform deterministic-start assertion and strong
Markov restart also give its conditional version. Kinetic scaling and
Galilean translation preserve the angular class and its bounds, so this
is the exact normalized PO needed at arbitrarily small scales.

## AH4–AH5: the vanishing error is uniform enough

Fix the original test G and a compact region K containing all pre-stop
base points. Its compact velocity support and C2 regularity imply that
the radial second-difference integral H_G(theta) is uniformly bounded:
small radii cost int_0^1 r^(1-sigma)dr and large radii cost
int_1^infinity r^(-1-sigma)dr. Consequently

\[
 |(L_{a_n}-L_a)G|\le C_G\int_{\mathbb S^{d-1}}|a_n-a|\,d\theta,
\]

and e_n is uniformly bounded and tends to zero in L1(K). Splitting the
occupation density at M gives, for every permissible start and stop,

\[
 \mathbb E_n\int_0^\tau|e_n(t_r,Z_r)|dr
 \le M\|e_n\|_{L^1(K)}+
 \frac{B_G C_T}{\log(1+M)}.
\]

The order n->infinity first, M->infinity second proves a uniform error
limit. Dependence of B_G or C_G on the individual test disappears in
this limit. Reflection and the unit-Jacobian physical-time reversal
give the same assertion for backward paths. This is a strong enough
estimate for arbitrary Borel errors; weak convergence of laws would
not have sufficed and is not being substituted for it.

The essential solution norm is handled correctly. Interior continuity
forces the pointwise interior bound by the essential norm. Exterior
clipping changes only a joint null set. For almost every (t,x), Fubini
makes the changed receiving velocities a null set. On a compact interior
base-velocity region they are separated from the base, so the tail
integral is absolutely convergent and unchanged. Thus the equation
survives almost everywhere. The case of zero essential norm is immediate.

For g=1+-u+H(t+1), nonnegativity is global in receiving velocity.
At bases where chi=1,
L_a(chi g)<=L_a g, since every changed receiving value decreases.
Thus G=chi g is a supersolution almost everywhere on the comparison
region and is a legitimate global velocity test. A spatial cutoff equal
to one on a neighborhood of the stop region alters no pre-stop generator.

Each approximating process gives zero time occupation to the joint null
exceptional set. This remains true even if its initial point belongs
to that set, since the initial instant contributes zero time. Backward
jump calculus therefore gives

\[
 G(z)\ge\mathbb E_nG(Z_\tau)-\varepsilon_n(G,K),
 \qquad\varepsilon_n(G,K)\longrightarrow0.
\]

Boundedness, localization and the small-jump quadratic bound justify
optional stopping. Velocity overshoots are retained in the terminal
value, which is bounded and nonnegative. Continuous position paths
exit within the cutoff neighborhood. No artificial zero exterior
condition, discarded negative exit term, or pointwise bound on an
arbitrary source representative enters the argument.

## AH6: exact growth statements precede covering

For every approximant the CB2 support constant depends only on stable
bounds and fixed open-box geometry. PH1 plus the common projected
occupation modulus gives the same hitting probability p_m for the
original fixed open receiving set {g>A}. Neither constant depends on n.
Comparison then gives g(z)>=A p_m-epsilon_n at every stack point.
Sending n to infinity proves the exact stack inclusion for the original
function. The density threshold was chosen in a fixed early window and
remains independent of m; p_m is allowed to depend on m.

At a debut boundary, continuity gives the non-strict threshold; a small
threshold adjustment handles the other convention. The full receiving
region lies where G=g. The same limit applies to each open-box comparison
in the expanding-radius chain. At a fixed initial radius there are only
finitely many doublings. Thus its polynomial radius bound is exact before
one considers a different radius; no uniform approximation rate over an
infinite chain is required.

The geometric theorem consequently sees two exact statements about g:
smallness of high-density-cylinder radii and containment of their full
stacks in the lower superlevel set. Its hypotheses are not weakened to
statements with errors. The previously audited recurrence then gives the
half-measure lower bound c_*. Taking the appropriate sign of u and
H<=c_*/2 yields oscillation at most 2-c_*/2 on the late cylinder.
This is an actual structural one-scale estimate for the angular class.

## AH7: tail iteration and final quantifiers

Under the NB2 kinetic rescaling, an increment w becomes a positive scalar
multiple of w. Its direction is unchanged and its radial power supplies
the exact stable scaling. Galilean frame changes only the base variables.
Thus the class closes at every step of the induction.

NB2 clips exterior values of the rescaled solution; it leaves the smooth
function unchanged on the current equation cylinder. The separated
exterior tail produces the stated bounded source, with integrability
requiring beta<sigma. It does not change the angular coefficient. On each
fixed scale, AH4–AH6 remove the approximation error completely before
the next scale. No uniform Hessian bound across scales, common limiting
process, or radial truncation of the coefficient is required.

The intrinsic exponent beta can be chosen in (0,min(1,sigma)) with
structural constants. NB2's fixed target-point margins, normalization
by the solution and source essential norms, and conversion of intrinsic
distance to Euclidean distance give alpha=beta/(1+sigma). This proves
the stated estimate simultaneously for all admissible angular
coefficients and all solutions in the explicit classical domain, with
constants depending only on d,s,lambda,Lambda.

The distinction from the full target is substantive: arbitrary dependence
on jump radius is still excluded. The completed partial theorem does not
establish the full-class cases d=2 or d=3, and its successful entropy
argument does not supply the missing actual tube-density domination in
the separate Kakeya investigation.
