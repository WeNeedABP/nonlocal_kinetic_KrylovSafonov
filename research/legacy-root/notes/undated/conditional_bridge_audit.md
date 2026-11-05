# Independent audit of the conditional projected-occupation bridge

The final addendum below audits the revised CB7 at
`a9215b8527295624d8b2de630e715b0af747a5be` and repairs the essential-norm
qualification found in the original frozen version, within CB7's
explicit classical domain. Both frozen verdicts are retained separately.

## Frozen scope, provenance, and verdict

**CANDIDATE_VERSION:** `conditional_holder_bridge.md`, Git blob
`bd9a5c4381c11aba9d8946d177b59503d5d382a3`, complete CB1–CB6 and final status
paragraph. The current bytes matched that hash on 2026-10-23 at
14:06:13Z and 14:11:11Z. This initial report does not include an unpublished
CB7 proposal or any subsequent edits.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate worker
`/root/conditional_bridge_audit`, assigned by `/root`. The reviewer read
`SUMMARY.md` first, then the complete exact target and current checkpoint,
then the complete research procedure, candidate, and the relevant dependency
proofs. The reviewer reconstructed the calculations below independently of
the author. This worker was spawned with `fork_turns="none"`, so it began with a fresh
conversation context and then received the assignment, read the supplied
project materials, and exchanged the messages disclosed below. This is a
written LLM review, not an expert review, a blinded review guarantee, or
formal verification. A separate
micro-review of CB2 by `/root/finite_time_audit` is recorded in
`support_audit.md`; the present reviewer also reconstructed CB2 directly.

The target was read in `checkpoint.md` at blob
`5857ab9123110296fc28ca8d2cdb228634e2893d`; the procedure was read completely
at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked the additional-premise
implication from E and PO through open-set support, nearly-full-cylinder
positivity, radius decay, geometric covering, and oscillation reduction.
Checked the NB2 conditional tail iteration again at its current frozen
version, including localization and conversion to Euclidean Holder
continuity. Neither E nor PO is established by this audit. No unconditional
target theorem, counterexample to the target, or equivalence between PO and
the target is asserted.

**VERDICT: NO_GAP_FOUND for CB2–CB5 and for CB6 with a pointwise bounded
source, under the stated evolution and comparison premise E.**

**EXACT-TARGET QUALIFICATION / GAP_FOUND at the frozen CB6 source
interface:** The requested norm of h is an essential L-infinity norm. The
written inference `A[1 +/- u + epsilon_0(t+1)] >= 0` follows pointwise from
a pointwise bound on h, but only almost everywhere from the essential
bound. If E's phrase “Dynkin comparison for bounded classical
supersolutions” includes the target's almost-everywhere supersolution
convention, this issue is already part of the explicit premise. If E is
read as pointwise comparison only, the frozen text has not justified this
last application. PO concerns (t,x), so it cannot simply be used to discard
an arbitrary null set in (t,x,v). This is an unclosed interface in the
claimed exact-target conclusion, not a counterexample to that conclusion.
The author and root were informed promptly. A proposed extremal-cutoff
repair is to be reviewed separately after its text is frozen.

The report deliberately does not silently strengthen E, replace the
essential norm by a pointwise norm, or impose extra regularity on the
target's phrase “classical solution.”

## Dependencies inspected

| File | Frozen Git blob | Scope used |
|---|---|---|
| `projected_hitting.md` | `74d190becf40462d9a469b9a74a21972569cb871` | PH1–PH2, including repaired process characteristics |
| `hitting_audit.md` | `d84039e408a9d8d402c973e378b162ea3ff4d2b6` | Independent PH1–PH2 audit; DR1 is not needed here |
| `nonlocal_bridge.md` | `98b0ccf67dd52113fa215e4a5e93707b4d44edf3` | Exact OS interface and complete NB2 implication |
| `partial_audit.md` | `495158bbb82be7efbb9d3ffed321efda0d6c8710` | Earlier conditional NB2 audit and its source-convention qualification |
| `source_checks.md` | `0431ed1fe2049231618fa32c3eb9c891c7ec61e6` | S1: the PDE theorem in Imbert–Silvestre is not available for this kernel class |
| `support_audit.md` | `36ed78a5a5941e30b9e6f629a0c208dda7858951` | Separate CB2 micro-review; not a substitute for the reconstruction below |

The earlier audit of NB2 concerned a different whole-file hash. This
review therefore inspected the actual NB2 proof again rather than
assuming that the old hash certifies every current byte.

## CB1: quantifiers and the conditional nature of the result

The target permits every measurable base-point dependence and every
increment-even kernel between the fixed stable lower and upper bounds.
Its nonlocal integral is based only at interior velocities, while its
function is bounded at all velocities for admissible (t,x). None of those
quantifiers is replaced by pair symmetry or an adjoint cancellation
condition in CB1–CB6.

E is a substantive extra hypothesis. A jump compensator alone would not
exclude a continuous martingale part or an additional deterministic drift;
the candidate explicitly excludes both. It also explicitly requires
existence, nonexplosion, strong Markov restart, time reversal of the
coefficient field, and a classical stopped comparison principle. These
are not derived from formal characteristics. The backward process uses
physical time t-r and spatial drift -V, so its generator on a test
function is `-partial_t - v.grad_x + L = -A`. Therefore a pointwise
homogeneous supersolution is a supermartingale along that stopped
process, in the direction needed by all subsequent lower bounds.

PO is uniform over deterministic central starting states, admissible
coefficient fields and kernel extensions, Borel projected sets, and
translated/scaled boxes. Its scale factor is correct: a projected
time-space volume scales by `r^(sigma+d(1+sigma))`, whereas occupation
time scales by `r^sigma`. No full joint density estimate is substituted
for this premise. Uniformity over restart points is essential and is
present in the statement. The change-of-measure law constructed in CB2
does not itself have to satisfy PO.

The final constants depend on the modulus Omega. They become constants
depending only on d,s,lambda,Lambda only if that modulus is itself fixed
in terms of those parameters. The conditional conclusion states this
dependency accurately.

## CB2: finite-intensity change of measure reconstructed

Write the original jump intensity as `nu_r(dw)` and split at a fixed
positive cutoff a. Under P, evenness on each finite annulus gives the
pathwise decomposition

\[
 V_t=V_0+M_t^a+\sum_{r\le t,\ |\Delta V_r|>a}\Delta V_r,
 \qquad
 M_t^a=\int_{(0,t]\times\{|w|\le a\}}w(N-\nu).
\]

For sigma at least one this is still valid: only the small integral is
compensated, and changing from the usual unit truncation to truncation at
a adds a finite-annulus mean that vanishes by evenness. The large-jump
sum has finitely many terms on each bounded time interval. No finite
first moment of its far tail is required.

The proposed new large-jump measure q is bounded, supported away from
zero, and concentrated in finitely many separated time and mark windows.
Consequently `Y=q/nu` is a bounded predictable multiplier and can equal
zero. The likelihood in CB2.1 is the stochastic exponential of
`(Y-1)*(N-nu)` over this finite-activity region. Let N_T^a count its
original jumps. Since their original intensity is at most
`R_a=C Lambda a^(-sigma)`, exponential moments of N_T^a are bounded by
the corresponding bounded-rate counting-process estimate. For example,
the exponential counting martingale or its localized integral equation
gives

\[
 \mathbb E_P e^{cN_T^a}\le
 \exp\{R_aT(e^c-1)\},\qquad c\ge0.
\]

For all stopped versions of the likelihood,

\[
 0\le Z_{t\wedge\tau_j}
 \le e^{R_aT}\max(1,C_q)^{N_T^a}.
\]

The right side is integrable. Localization thus gives uniform
integrability and `E_P Z_T=1`, including when Y can vanish. Defining
`dQ=Z_T dP` is legitimate; equivalence in the reverse direction is not
needed.

The compensated small-jump martingale has zero quadratic covariation
with Z: the two processes have disjoint jump-size supports and neither
has a continuous covariance contribution. Product integration by parts
therefore leaves its local-martingale property unchanged under Q.
Likewise, compensated small-jump counting tests retain their original
compensator. That compensator remains a state-dependent even measure,
and its upper bound gives

\[
 \mathbb E_Q\sup_{t\le T}|M_t^a|^2
 \le C(d,\sigma)\Lambda T a^{2-\sigma}.
\]

One must not say that Q preserves the entire velocity drift in a fixed
unit-truncation convention. It generally changes that characteristic by
`integral_(a<|w|<=1) w(q-nu)`. The displayed *uncompensated* large-jump
path decomposition is the one used for the controlled path, and it
already includes precisely that change. There is no missing steering
term in the candidate's argument.

Under Q the large-jump compensator q is deterministic. The joint
exponential test for the finitely many disjoint windows gives the
generating function

\[
 \mathbb E_Q\prod_{j=1}^n z_j^{N_j}
 =\exp\left(\sum_{j=1}^n(z_j-1)\right).
\]

Thus those counts are independent Poisson variables of mean one; counts
outside the prescribed windows vanish. The event A of exactly one jump
in each window has probability `e^(-n)`. There is no assertion of
independence between A and the small-jump martingale. Choosing the cutoff
a after the path tolerance is fixed makes the Q-probability of a bad
small-jump deviation at most `e^(-n)/2`. The union bound then gives
`Q(A intersect good-small-error) >= e^(-n)/2`.

On A the likelihood is at most
`exp(R_a T) max(1,Cq)^n`. Since Q equals Z_T times P, this proves the
positive P lower bound in CB2.2. The dependence of R_a on the cutoff is
harmless: the small-error subtraction is performed under Q, where the
prescribed-count probability is independent of a. Subtracting from the
original no-large-jump probability instead would have been invalid;
that is not what the proof does.

The elementary controlled paths also have the claimed uniformity.
Choose separated initial, two equal cruise, and terminal intervals. The
average cruise velocity is determined by endpoint displacement divided
by a time bounded below. Opposite wiggles cancel in the endpoint
position. Three separated choices of wiggle amplitude leave at least
one uniformly away from the possible zero first and last jumps; the
middle jump is nonzero automatically. Compactness and open receiving
boxes permit uniformly positive time/mark tolerances. For the
large normalized stacks the ambient box is enlarged first. For the
macroscopic connection, sufficiently small starts, targets, and fixed
wiggle keep all paths within the prescribed interior balls. This proves
only accessibility of open boxes, which is exactly how CB2 is used.

## CB3: the density threshold is independent of stack height

Normalize the original cylinder to Q1. Set `a_c=1/4`,
`U=B_(a_c)`, `W=B_(a_c^(1+sigma))`, and
`T0=theta a_c^sigma`. The parameter theta is fixed sufficiently small
that PH2 makes the exit probability at most one quarter for every
central-half initial point. The backward window has top time -1/2 and
lies inside Q1.

If the missing high-set volume in Q1 is at most `mu |Q1|`, its missing
volume in this fixed window is no larger. Fubini bounds the measure of
the bad time-space projection by
`2 mu |Q1|/|U|`. Scaling PO at radius a_c bounds its occupation by

\[
 a_c^\sigma\Omega\left(
 \frac{2\mu|Q_1|/|U|}{a_c^{\sigma+d(1+\sigma)}}
 \right).
\]

As mu tends to zero this tends to zero. Choosing it at most T0/4 uses
only fixed geometry, the structural parameters, and Omega. PH1 now
gives a positive hitting probability `q T0/[2(1+q T0)]`, where
`q=lambda 2^(-d-sigma-1)|B1|a_c^(-sigma)`.

Only after this choice is m considered. From every point of the m-stack,
the backward time to -1/2 lies in `[1/2,m+1/2]`. Its endpoint parameters
form a compact family, including stack times tending down to zero.
CB2 gives a positive open-box entrance probability in an enlarged
ambient region, with a constant allowed to depend on m. Conditional
restart then uses the same PH1 estimate just obtained. Thus
`kappa_m=p_support(m) p_hit`; the threshold mu does not inherit any
m-dependence. This avoids a circular choice of m in the ink-spots
factor.

For the open high set `{g>A}`, a debut can occur at a boundary where
g equals A. Right continuity of the path and continuity of g at these
interior equation points imply the value at a non-attained debut is at
least A. The strict exit/horizon event in PH1 leaves room for that
limiting argument. Stopping at the debut therefore gives the required
lower bound; no positive stopping value is assumed without attainment
or a continuity argument.

Every other stopped value is nonnegative, including an overshooting
velocity-exit value. Spatial paths are continuous and stopped on a
compact interior boundary, so all their values are defined in the
original time-space strip. The comparison has no artificial zero
boundary condition.

## CB4: expanding boxes and polynomial radius decay

For a high-density Q_r inside Q-, CB3 with stack height one supplies a
positive entire position-velocity slice at `t0+r^sigma`. A standard box
of velocity radius r and position radius `r^(1+sigma)` is contained in
that slice. Center every subsequent box on the same characteristic of
velocity v0.

To pass from radius R to 2R, use an elapsed time `(2R)^sigma`.
After normalizing by R, the starting box, target box, and elapsed time
are fixed compact configurations with positive separation from zero
time. CB2 therefore gives a success probability pg independent of R,
the kernel, and the original small radius r. Stopped comparison yields
a factor pg in the lower bound for every point of the next slice.

Let n be the first number of doublings with
`R_n=2^n r in [rstar/2,rstar]`, taking n=0 if already in that interval.
Then

\[
 r^\sigma+\sum_{j=1}^n (2^j r)^\sigma
 \le \frac{r_*^\sigma}{1-2^{-\sigma}}.
\]

All intermediate radii, ambient support paths, and characteristic
offsets are bounded by fixed multiples of their final-scale values.
After m and the support configurations are fixed, rstar can be chosen
so that these time increments are much less than the early/late
separation, and all physical spatial/velocity enlargements lie inside
the compact comparison region. The fact that `1/(1-2^-sigma)` may be
large for small sigma is allowed: rstar depends on sigma.

The final slice time stays in a fixed neighborhood of -3/4. Every Q+
time is near zero. The final backward connection thus has elapsed time
bounded above and below by positive constants. Its receiving radius is
at least rstar/2, and its centers and velocities belong to a fixed small
compact set. A uniform pf is therefore valid. With
`p=-log(pg)/log(2)>0`,

\[
 p_f\kappa_1 p_g^n A
 =p_f\kappa_1 A(r/R_n)^p
 \ge p_f\kappa_1r_*^{-p}A r^p.
\]

This proves CB4.1 with permitted constants. It also covers n=0. Taking
the late infimum and using `inf_Q+ g<=1` gives CB4.2. There is no
uniform lower bound for hitting an arbitrarily tiny final box over a
macroscopic time being assumed here; the doubling stops at a fixed
structural radius first.

## CB5: primary geometric source and its actual application

**SOURCE_AND_HYPOTHESIS_CHECKS:** Inspected the primary
[Imbert–Silvestre text, arXiv:1608.07571v3, Section 10](https://arxiv.org/html/1608.07571v3#S10),
especially (10.1), Corollary 10.2 and Lemma 10.9. Its stack equals CB3.1.
The corollary is a statement about bounded measurable sets and requires
the stack inclusion for every sufficiently dense cylinder contained in
Q1. It imposes no PDE or kernel condition. Its conclusion has factor
`(m+1)/m`, as in CB5.1. The opposite factor in one line of its proof is
inconsistent with the displayed corollary and union-of-stacks estimate;
the candidate uses the correct displayed factor. The source's PDE
Harnack theorem has extra cancellation hypotheses and is not used.

For the present application, choose m only after mu is fixed, so that
`a_m=((m+1)/m)(1-c0 mu)<1`. Choose rstar only after m and the
support enlargements. Choose M only after kappa_m. This order of
choices is noncircular.

Apply the source statement after scaling Q- to Q1. Its two sets are
`E=Q- intersect {g>M^(k+1)}` and the bounded-region restriction of
`F={g>M^k}`. They obey `E subset F`. Every cylinder with the required
E-density has the radius bound from CB4.2, and its entire stack lies in
F by CB3 because `kappa_m M>2`. This includes cylinders whose stacks
leave Q-. The larger fixed region was chosen to contain those stacks,
so there is no missing boundary case. Within Q-, F is precisely E_k.

The radius constant can and should be chosen with slack, so that the
source's strict inequality `r<r0` follows from the derived weak radius
bound. This is an ordinary enlargement of the unspecified C0, not an
additional hypothesis.

For a direct check of the leakage size relevant here, a stack with
original radius at most r0 lies in a time layer of thickness at most
`m r0^sigma` and a spatial boundary enlargement of size at most
`C m r0^sigma`; velocities remain in the original unit ball. Once
`m r0^sigma<=1`, its union's exterior volume is at most
`C' m r0^sigma`. The eventual smallness is automatic because
`r0=C0 M^(-(k+1)/p)` and m is already fixed. It is useful to include
this condition in the finite starting-index choice. For larger
thickness the claimed recurrence is not needed; `e_k<=1` supplies
the finite initial bound. This direct calculation also prevents a
literal use of a linear boundary-volume estimate at arbitrarily large
thickness.

The resulting recurrence has
`b=M^(-sigma/p)` strictly below one:

\[
 e_{k+1}\le a_m e_k+C_1 b^k.
\]

Choose q strictly between `max(a_m,b)` and one. A constant C2 large
enough for the finite initial segment and satisfying
`C2(q-a_m)>=C1` gives `e_k<=C2 q^k` by the displayed one-line
induction. Choose k0 with `C2 q^k0<1/2`. If a supersolution is at
least one on half of Q- but has late infimum below
`cstar=(2M^k0)^(-1)`, its quotient by cstar has infimum below one
while its set above `M^k0` has measure at least one half. This contradicts
the recurrence. The strict factor two handles the weak high-set
threshold without a boundary-measure assumption.

## CB6 and NB2: what closes and what remains qualified

For a pointwise source bound `|h|<=epsilon0`, one of the signs gives
`g=1 +/- u + epsilon0(t+1)` at least one on half of Q-. It is
nonnegative for every velocity on the available time-space strip,
bounded, and a pointwise homogeneous supersolution. CB5 gives

\[
 1\pm u\ge c_* -\varepsilon_0
 \quad\hbox{on }Q^+.
\]

Choosing `epsilon0<=cstar/2` gives oscillation at most
`2-cstar/2=2(1-cstar/4)` on `Q_(rstar)`. Thus the exact geometrical
OS constants are `rho=rstar`, `delta=cstar/4`, with dependencies
only through the structural parameters and Omega.

NB2's tail induction was independently reconstructed here as follows.
Take `r=rho/2`, amplitude factor `theta=r^beta`, and beta positive and
small enough that `theta>=1-delta`, `beta<min(1,sigma)`, and the
explicit tail integral is below half the OS source tolerance. Nested
intervals of half-length `theta^k` give the normalized global velocity
envelope

\[
 |u_k(t,x,v)|\le
 2r^{-\beta}\max(1,|v|)^\beta-1.
\]

The key nesting estimate is `|m_j-m_k|<=a_j-a_k`; it applies to the
larger-scale cylinder selected by the original velocity annulus because
the time-space point is already in the smaller cylinder's projection.
For velocities outside the original unit ball, the initial full-strip
bound gives the needed replacement estimate. Thus no uncontrolled tail
is lost.

Clip u_k to [-1,1]. The clipping leaves it unchanged at equation points
in Q1. At velocity magnitude below one half, only receiving velocities
outside the unit ball change, and their distance from the base is at
least half their magnitude. The source error is therefore bounded by

\[
 2^{d+\sigma+1}\Lambda|\mathbb S^{d-1}|
 \left(\frac{r^{-\beta}}{\sigma-\beta}-\frac1\sigma\right),
\]

which tends to zero with beta. Rescale Q_(1/2) to Q1 and apply OS;
the source is further multiplied by `2^-sigma`. This closes the
nested-interval induction and gives oscillation `C R^beta` at all
smaller intrinsic radii.

At each original target point, the fixed localization radius in NB2
keeps the time above zero, the spatial tube inside B1, and the
equation velocities inside B1. The full velocity strip is still in D
because its time-space projection does not depend on the receiving
velocity. The source/amplitude normalization is uniform in the target
point. For two points at Euclidean distance ell, center the backward
cylinder at the later time; their kinetic separation is at most
`C ell^(1/(1+sigma))`. This gives exponent
`alpha=beta/(1+sigma)`, and larger pairs use the original supremum
bound. Thus the claimed exact interior domain and all tail effects are
handled once OS is supplied in the matching source convention.

The only outstanding interface identified in the frozen CB1–CB6
implication is the essential-source issue described in the verdict.
It must be discharged by a stated comparison interpretation or a
written repair before using this audit to claim the exact target
conditional theorem. Even after that repair, PO and any remaining E
premise stay unproved, so the user's full problem remains unresolved.

## Revised-candidate addendum: CB7 and the essential-norm repair

**CANDIDATE_VERSION:** First inspected CB7 at whole-file blob
`28717334d9148a9003d0e666e6f80ee8844b2ce5`. Then inspected the added
initial essential-supremum clipping paragraph and the final revised
candidate at whole-file blob
`a9215b8527295624d8b2de630e715b0af747a5be`, observed at 14:17:13Z on
2026-10-23. CB5 also now explicitly chooses the initial index so that
`m r_k^sigma<=1`. The CB2–CB4 proofs and the mathematical recurrence
are unchanged. The verdict in this addendum applies to CB7 together
with the earlier reconstructed dependencies, not to a hypothetical
unwritten extension of the word classical.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** The same independent reviewer
read the complete added proof and reconstructed its extremal selection,
error estimate, process construction, essential-norm handling and use
within the tail iteration. The proposal originated with the root
worker and was written by `/root/theorem_interface`. The reviewer did
not author that proposal, but identified the need for the initial
essential-supremum clipping clarification before the final revision.

**VERDICT: NO_GAP_FOUND in the revised conditional implication:**
Uniform PO for the class (CB7.1), independently of its cutoff delta,
implies OS and hence the target estimate **for the classical domain
explicitly stated in CB7**. In particular, continuous local C1
regularity in t,x and local C2 regularity in v suffice. More generally,
the stated local uniform absolute second-difference control suffices
with the ordinary local approximation interpretation of the jump
formula. Under this interpretation the independent evolution premise
E is removed. This is still a conditional theorem: the required
delta-independent PO is not proved.

The addendum does not assert the same conclusion for a meaning of
“classical” that permits merely conditionally convergent principal
values and no local uniform small-increment control. Such an extension
is expressly excluded from the candidate's claim. The target itself
does not give a detailed definition of classical; the usual C1/C2
interpretation is covered, while this broader interpretation would
remain a separate interface. No target hypothesis is silently narrowed.

### 1. Essential bounds of the function and source

Let M be the essential supremum of the original f on D. Interior
continuity gives `|f|<=M` at every equation point: any violation there
would persist on an open subset of positive Lebesgue measure. Thus
clipping f to [-M,M] leaves all interior values and derivatives
unchanged. The set changed by clipping is jointly null. Fubini gives
a single full-measure set of (t,x) for which the changed velocity set
is null. On every such fiber, every interior-base collision integral
is unchanged, since its altered integrand vanishes almost everywhere
in the receiving velocity. In a fixed compact interior base region,
all possibly altered velocities are uniformly separated from the
base, so no principal-value issue enters this assertion. The a.e.
equation and essential source bound therefore persist. The final
interior Holder norm is exactly the same as before clipping.

After normalization, this supplies the pointwise full-strip bound
needed by OS. For either sign,
`g=1 +/- u + H(t+1)` is nonnegative everywhere in velocity and has
`Tg-L_Kg>=0` almost everywhere, with `H=ess sup |h|`. The subsequent
argument never upgrades an arbitrary representative of h to a
pointwise bounded representative while pretending the original
pointwise equation is unchanged.

### 2. The compact velocity cutoff and continuous extremal inequality

Take chi equal to one on a neighborhood of the closed B_(3/4), zero
outside B_(9/10), and between zero and one. All stopped equation
points from CB2–CB5 are arranged strictly within B_(3/4), with
corresponding fixed interior margins in t and x. At those base
points, `G=chi g` agrees with g and its kinetic derivative, while
`G(v')<=g(v')` at every receiving velocity. Hence

\[
 L_KG\le L_Kg,\qquad
 TG\ge L_KG\ge\mathcal M^-G
 \quad\hbox{a.e. on the comparison region}.
\]

The second inequality uses the lower extremal operator, not the upper
one. This sign is essential and is correct in CB7.

For continuity of M^-G on a compact comparison region, choose a
slightly larger compact region still inside the classical domain.
For small w, a common Hessian bound gives
`|delta_w G|<=C|w|^2`; its integral against the stable measure is
finite because sigma<2. Outside that small ball,
`|delta_wG|<=4||G||infinity` supplies an integrable majorant. The
cutoff ensures that every nonzero receiving value belongs to the
region of interior continuity. The map
`a -> lambda a_+ - Lambda a_-` is Lipschitz. Dominated convergence
therefore makes M^-G continuous in all base variables. The kinetic
derivative is continuous by the classical assumption. Their
nonnegative a.e. difference is consequently nonnegative everywhere;
time endpoints are obtained by the corresponding one-sided limit.

For the stated more general domain, first split the small-increment
integral at a radius eta. Its uniform smallness controls the inner
piece. Uniform continuity on compact sets and an integrable tail
control the remaining piece. This gives the same continuity without
requiring a quadratic rate. Merely pointwise existence of the PV
would not justify this step, which is why the explicit domain caveat
matters.

### 3. Kernel selection and a vanishing error with the correct sign

The coefficient k_min equals lambda when the second difference is
nonnegative and Lambda when it is negative. It is measurable and
even in w, lies within the exact ellipticity interval, and realizes
M^-G at each comparison base. Replacing it by lambda below delta
gives

\[
 L_{k_\delta}G-\mathcal M^-G
 =\frac{\Lambda-\lambda}{2}
   \int_{|w|<\delta}(\delta_wG)_-\,
          |w|^{-d-\sigma}\,dw\ge0.
\]

The upper bound is a fixed multiple of the local Hessian norm times
`delta^(2-sigma)`. In the general stated domain, the uniform
small-increment integral replaces this power estimate. Call this
upper bound epsilon_delta. Then

\[
 (T-L_{k_\delta})G\ge-\varepsilon_\delta,
 \qquad
 (T-L_{k_\delta})[G+\varepsilon_\delta(t+1)]\ge0.
\]

The added function is constant in velocity, so its collision
operator vanishes. It is nonnegative on the full time interval in
use. No uniform derivative bound over all solutions is claimed or
needed: epsilon_delta tends to zero after this one solution and
compact comparison region have been fixed. When lambda equals
Lambda the error is identically zero, so the endpoint ellipticity
case causes no exception.

### 4. Explicit processes and comparison for the modified class

For each fixed positive delta, the additive small-jump Levy process
is well-defined by its symmetric truncated stable measure. Its
small-jump variance integral is finite, and its paths are cadlag.
The independent proposal measure outside delta has rate

\[
 R_\delta=\Lambda|\mathbb S^{d-1}|
                    \delta^{-\sigma}/\sigma<\infty.
\]

At each proposal, the current state is the pre-proposal state, and
acceptance by an independent uniform mark gives exactly the
predictable compensator in CB7.1. A rejected proposal changes no
state. The construction consists of finitely many such decisions on
each bounded time interval, interlaced with the unique additive
small-jump evolution and literal integration of V for X. It is
measurable for Borel acceptance functions. There is no fixed-point
problem involving rough state coefficients between proposals.

The resulting path is a measurable function of its initial state and
the independent driving noises, with the flow/restart property.
Their independence after stopping gives strong Markov restart for
the time-augmented process. This argument requires no Feller
regularity of the coefficient. Finite proposals and boundedness of
each cadlag small-noise path on compact time intervals give
nonexplosion. Evenness cancels the finite-annulus compensation mean,
so the standard-truncation velocity drift is zero. There is no
continuous covariance part. Backward physical time with drift -V
uses the same recursive construction. Translation, kinetic scaling
and Galilean shifts preserve the subclass, with delta replaced by
delta/r under velocity scale r.

For the compact-velocity function G and its added time constant,
the stopped Levy jump formula is legitimate. All pre-stop derivatives
are bounded on a compact classical region; the quadratic small-jump
remainder is integrable; large jumps are finite-rate and test values
are bounded. Spatial and time cutoff extensions can be made outside
the stopping region without changing the formula there. Under the
more general absolute-second-difference formulation, local
mollification followed by the uniform small-increment estimate
passes the same formula to the limit. The limit uses bounded
function values and uniformly controlled generator errors, not a
pointwise conditional-PV argument.

Thus the needed process and stopped comparison now follow for this
class without E. The proposal rate can diverge as delta tends to
zero, but the proof of CB2 support used only the structural
ellipticity bounds and its own fixed split cutoff a. Its constants,
and therefore all CB3–CB5 constants, do not depend on R_delta. The
sole uniform assertion not supplied by the construction is PO.

### 5. Limit, source convention, and use at every NB2 scale

The cutoff is one on Q- and Q+. The selected sign of u makes
G_delta at least one on half of Q-. If the same PO modulus holds
for every delta and every finite-rate coefficient, CB5 supplies
one cstar independent of delta and of this solution. At each point
of Q+,

\[
 g+\varepsilon_\delta(t+1)\ge c_*.
\]

Taking delta to zero gives g>=cstar pointwise. The small essential
source condition now yields OS exactly as in CB6. No limiting
process, convergence of martingale problems, or uniformity of
the solution-dependent Hessian bound is used.

This argument can be applied afresh at each invocation of OS in
NB2. The clipped normalized function there is unchanged on its
current equation cylinder and is therefore still classical at
every required interior point. After the extra half-scale
rescaling, the new cutoff support lies strictly within that
classical region. For each fixed iteration index, send its own
delta to zero to obtain the same OS constants; only then advance
the interval induction. No common sequence of deltas or uniform
derivative estimate over all scales is needed. The small-increment
errors do not accumulate in the tail iteration.

**Final scoped finding:** The source-interface gap in the original
frozen CB6 is repaired by CB7 in its stated classical domain, with
both function and source norms interpreted essentially. The revised
conditional theorem isolates uniform projected occupation for the
explicit finite-perturbation class as the remaining analytic
premise. It does not establish that premise or the user's
unconditional full-class Holder estimate.

