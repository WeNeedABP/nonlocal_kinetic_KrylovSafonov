# Audit of terminal barriers around rough dissipative graphs

## CANDIDATE_VERSION

Complete `dissipative_graph_barrier.md`, DGB1–DGB5,
Git blob `811d39ec094a2097fe4477a1fdc1a8189072afea`.
The frozen source was read in full and verified before review.

Dependencies checked:

| Source | Git blob | Use |
|---|---|---|
| `terminal_velocity_barrier.md` | `46ebd30b42b974c06cb65a1b933ec09c62d2e3bf` | TVB1 scalar antecedent and TVB5 transport orientation |
| `terminal_affine_barrier.md` | `6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9` | Positive-time spatial non-atomicity |

The all-dimensional radial barrier and vector Burgers argument were
reconstructed directly rather than inferred from the scalar theorem.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The author is `/root/counterexample_probe`. Before the candidate was
written, the author proposed the one-dimensional decreasing-terminal-
graph mechanism; the reviewer checked its orientation, approximation,
and use of spatial non-atomicity, and supplied that feedback. The
reviewer then read and reconstructed the entire frozen expanded
candidate, including the new all-dimensional portions. This prior
mechanism discussion is disclosed; the review is not blinded.

The reviewer has extensive repository context and previously reviewed
TVB and TAB. A child reviewer prechecked the one-dimensional mechanism
and then read and reconstructed the complete expanded DGB1–DGB5,
reporting NO_GAP_FOUND. It separately checked the radial estimates,
nonsymmetric resolvent bound, global inverse for unbounded fields,
localization, both approximation arguments, and temporal integration.
It inherited repository/task context and received the main reviewer's
findings during its check; no blinded review is claimed. These are
written LLM checks, not formal verification or expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: actual globally defined full-stable-baseline finite-remainder
kinetic processes with forward transport `dX=V dt`, every fixed
d>=1, `0<sigma<2`, and ellipticity interval. The kernel may depend
arbitrarily on all permitted variables and its physical cutoff is
absent from the constants.

Receiving graphs covered are:

- Smooth or continuous global vector fields g satisfying
  `(g(x)-g(y)) dot (x-y)<=L|x-y|^2`, with fixed L>=0,
  in any dimension.
- In d=1, finite-valued Borel g for which `g(x)-Lx` is
  nonincreasing, without continuity or a variation bound.
- Jointly Borel time-dependent receiving functions whose slices
  belong to those classes with the same L, with no time regularity.

The terminal estimate uses effective duration T for L=0 and
`min(T,1/(2L))` for L>0. Its constants are independent of the size
of g, negative symmetric derivative, skew derivative, higher
derivatives, or a modulus of continuity. The occupation, killing,
and stated backward-orientation consequences are checked.

No arbitrary measurable vector-field extension, identification of
MI's conditional mean with this graph class, limiting rough-process
construction, arbitrary-set projected occupation, or Hölder target
result is asserted. In particular arbitrary nondecreasing Borel
graphs in forward transport are not included.

## VERDICT

**NO_GAP_FOUND** in the complete frozen DGB1–DGB5 scope.

## ISSUES

No material mathematical issue found. The continuous all-dimensional
case and the possibly discontinuous one-dimensional case have
different hypotheses and approximation arguments, correctly
separated in the source. Spatial non-atomicity is only used for
the countable discontinuity set in the latter case.

Minor reference locator: the source's opening citation to TAB5.1 for
spatial non-atomicity points to clock equivalence; the immediately
following spatial slab formula TAB5.2 supplies the stated conclusion.
The entire TAB dependency was available and checked, so this is not
a mathematical gap.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The full-dimensional radial barrier

For `psi(z)=(1+|z|^2)^(-beta/2)` with beta=1/2, the
tangential Hessian eigenvalue is
`-beta(1+|z|^2)^(-beta/2-1)` and the radial eigenvalue is
`beta[(1+beta)|z|^2-1](1+|z|^2)^(-beta/2-2)`.
Both are negative on the stated ball of radius 3/10.
For a core base |z|<=1/10, increments of length at most
2|z| stay in that concavity ball. Larger increments have both
receiving radii at least |z| by the triangle inequality. Thus
every centered difference is nonpositive. The fixed annulus
`1<=|w|<=2` gives a uniformly strictly negative contribution,
yielding `M_d^+ psi<=-c_(d,sigma)lambda`.

The global relative difference bound follows from the bounded
relative Hessian on unit neighborhoods and the tail convolution.
For A=|z|>4, the only potentially large receiving contribution
has `|z+w|<=A/2`, where the kernel is at most
`C A^(-d-sigma)`. Integrating psi there gives
`C A^(d-beta)` because beta<d. Their product is
`C A^(-beta-sigma)<=C psi(z)`. The other regions are
directly comparable to psi(z). This verifies DGB1.3 in every
integer dimension, including d=1.

The radial dilation term is positive away from the core.
Choosing R and then alpha in the stated order makes the exact
scaled supersolution bracket nonnegative. The choice
`C_0=1/psi(e/R)<2` dominates the velocity-ball indicator at
auxiliary time zero. This construction permits decreasing alpha
and needs neither angular regularity nor base-variable regularity
of the coefficient.

### 2. Vector Burgers drift and the one-sided matrix sign

The vector Burgers equation is `U_t+DU U=0`. Along the
forward kinetic transport, relative velocity `Y=V-U(t,X)`
therefore has deterministic drift `-DU Y`. Its velocity jumps
are exactly the original increments w, so its bounded test
collision term has the original full stable comparison bounds.

The radial derivative has the form `grad psi=-c(z)z` with
c(z)>=0. Thus

`((DU-L_0 I)z) dot grad psi
 =-c(z) z dot (DU-L_0 I)z >=0`

whenever the symmetric part of DU is at most L_0 I. The skew
part cancels in the quadratic form. Substitution of
`q'=1+sigma L_0 q` and `A'/A=-alpha/q` gives precisely
DGB2.3. Consequently the backward-remaining-time test has
nonpositive actual drift.

The stated solutions for q and A follow because
`b_L'(h)=exp(-sigma Lh)` and
`1/q=b_L'/(r^sigma+b_L)`. Applying stopped Dynkin to
real bounded radial tests and retaining nonnegative terminal
values proves DGB2.2. Compact localization deals with arbitrarily
large local derivatives; a Fatou argument keeps only paths
surviving in the U-domain. It neither assigns a fictitious zero
value to an overshoot nor requires an overshoot moment.

### 3. Global inverse map for smooth unbounded terminal data

For `F_tau=Id-tau g`, the one-sided Lipschitz inequality gives

`(F_tau(x)-F_tau(y)) dot (x-y)
 >=(1-tau L)|x-y|^2`.

On the selected last window, this constant is at least one half
when L>0 and at least one when L=0. Thus F_tau is injective
and its norm tends to infinity with |x|, by comparison with
F_tau(0). It is proper. For smooth g, the symmetric part of
`I-tau Dg` has the same positive lower bound, so the derivative
is invertible everywhere. The image is open by local inversion
and closed by properness, and hence is all of the connected
space R^d. This proves global surjectivity without a growth
bound on g or a monotone-map structure theorem.

The inverse is smooth in space and locally in the time parameter
on the specified interval. At the terminal endpoint the same
local implicit-function argument supplies the needed one-sided
regularity, or one may stop short of that endpoint and pass by
continuity. No globally defined extension beyond the terminal
time is needed.

Set `U(T-tau,F_tau(xi))=g(xi)`. Differentiating the inverse
relation gives the Burgers equation and
`DU=A(I-tau A)^(-1)` for `A=Dg(xi)`.

### 4. The nonsymmetric resolvent bound

Let `z=(I-tau A)y`. If the symmetric part of A is at most
zero, then

`z dot Ay=y dot Ay-tau|Ay|^2<=0`,

so the symmetric part of DU is nonpositive. For L>0, direct
expansion gives

`[L/(1-tau L)]|z|^2-z dot Ay
 =[L|y|^2-(1+tau L)y dot Ay+tau|Ay|^2]/(1-tau L)`.

Write `Ay=Ly+b`; the one-sided bound says `y dot b<=0`.
The numerator becomes
`-(1-tau L)y dot b+tau|b|^2>=0`.
Therefore `sym DU<=L/(1-tau L) I<=2L I` on the
selected window, regardless of the negative or skew parts of A.
The calculation is valid for arbitrary nonsymmetric A satisfying
the symmetric upper bound; no diagonalization of A is assumed.

Condition at the start of the last window. DGB2 applies uniformly
over that random starting state with L_0=0 or 2L. In the latter
case `2Lh<=1`, so
`b_(2L)(h)=integral_0^h exp(-2sigma Lu)du>=e^(-sigma)h`.
Absorbing this structural factor proves DGB3.3 with no constant
depending on g's derivatives or size.

### 5. Continuous fields and Borel one-dimensional graphs

For continuous global g, compactly supported nonnegative
mollification is well defined by local boundedness, even when g
has unbounded growth. Integrating the original difference inequality
for `g(x-z)-g(y-z)` preserves exactly the same L. The smooth
approximants converge locally uniformly. Applying the preceding
uniform estimate and using an enlarged radius r'>r gives the
limit estimate by Fatou, followed by r' decreasing to r. Since
X_T is finite almost surely, local uniform convergence suffices;
no moment or global uniform convergence is used.

In d=1, `f=g-Lx` is finite-valued and nonincreasing, hence
locally bounded with a countable discontinuity set. Clipping f
to [-n,n] and then positive compact mollification preserves
monotonicity and produces bounded smooth f_n. The functions
`g_n=Lx+f_n` satisfy the same upper one-sided bound and
converge at every continuity point of g. TAB's spatial terminal
slab estimate makes `P(X_T=a)=0` for every point a when T>0.
Thus the countable exceptional set is avoided almost surely,
and the same enlarged-radius Fatou passage proves DGB3.3.

This includes decreasing singular Cantor-type functions and
downward jumps. For forward transport, the relevant sign is the
upper bound on the symmetric derivative, so arbitrary increasing
Borel graphs cannot be substituted. For backward transport,
replacing V by -V replaces the receiving graph by -g and gives
the corresponding lower one-sided bound exactly.

### 6. Arbitrary receiving-time dependence and final scope

For each fixed terminal time, construct the auxiliary Burgers
field from that time slice alone. The prescribed receiving
function itself need satisfy no time equation. The pointwise
terminal probability estimate depends only on the common L,
so no measurable choice of the auxiliary extensions across
terminal times is needed for integration.

With `h(t)=t` for L=0 and `min(t,1/(2L))` otherwise,
`h(t)^(-alpha)<=t^(-alpha)+(2L)^alpha`. Since alpha<1,
Tonelli and integration give

`C r^(sigma alpha)[T^(1-alpha)+L^alpha T]`.

Combining with the trivial T bound proves DGB5.1. Joint Borel
measurability of g and the actual process makes the occupation
indicator measurable. Killed events and stopped occupation are
dominated by those of the stated global process. All constants
remain uniform in the physical cutoff.

The argument supplies graph nonconcentration under a substantial
one-sided geometric condition, but the measurable conditional
mean in MI is not known to have that condition or any controlled
decomposition into such fields. Neither the singular-part
restriction blocked by KT nor arbitrary projected occupation
is asserted as a consequence.

## SOURCE_AND_HYPOTHESIS_CHECKS

TVB5 was reread in full and its forward/backward signs were
reconstructed before reviewing the new candidate. The radial and
vector extensions in DGB were then proved directly in this review.
TAB's frozen whole-proof audit is
`terminal_affine_barrier_audit.md`, blob
`529d2f51b0a15b689ec3491a262a765b19c80666`; only its pure
spatial non-atomicity is used to remove the countable discontinuity
set. No external monotone-operator, regularity, or process existence
theorem is invoked. The original exact target remains unresolved.

## Addendum — DGB6: Borel OSL fields in every dimension

### CANDIDATE_VERSION

Complete current source `dissipative_graph_barrier.md`, Git blob
`db1b2bd726171010b898ce166a739f418e6f3bbf`. The bytes preceding
the new `DGB6` heading have Git blob
`811d39ec094a2097fe4477a1fdc1a8189072afea`, exactly the candidate
reviewed above. This prefix identity was verified directly.
The previous audit before this addendum had blob
`07a1f03f588ecd0e3d9f69953015c9ef3a3d05e2`.

### REVIEW_MODE_AND_ACTUAL_PROVENANCE

The main reviewer proposed the DGB6 extension after completing the
earlier audit, including its finite-anchor local-boundedness proof
and the use of qualitative actual endpoint absolute continuity.
Root approved the extension, and `/root/counterexample_probe`
wrote and froze the new section. The main reviewer then checked
the complete append, the unchanged-prefix interface, and the
exact SK2/TR3 dependency. Thus the main review of DGB6 is a
shared-derivation reconstruction, not an independent or blinded
review of a mechanism unseen during development.

A child reviewer separately challenged the proposed argument and
then read the complete frozen append and the complete SK/TR
dependency sources, reconstructing the load-bearing SK2/TR3
passages and every DGB6 step. It reported NO_GAP_FOUND and
independently verified the old-prefix identity. It had received
the proposed anchor/absolute-continuity mechanism before the
append was written; this is a separately checked shared derivation,
not a fresh independent discovery or blinded review. No formal
or external expert certification is claimed.

### SCOPE_CHECKED_AND_NOT_CHECKED

DGB3.3 and DGB5.1 now extend in every d>=1 to finite-valued Borel
receiving fields satisfying the same global one-sided Lipschitz
inequality with fixed L. Joint Borel measurability is retained for
the receiving-time version. The actual finite-cutoff process class,
constants, effective time window, and forward orientation are
unchanged.

Continuity is removed from the receiving field. The global OSL
hypothesis is not removed. Qualitative absolute continuity is used
for each actual cutoff law separately; neither a uniform density
bound nor absolute continuity of a rough limiting process is
asserted or needed.

### VERDICT

**NO_GAP_FOUND** in DGB6 and its interfaces with the complete,
unchanged DGB1–DGB5 proof. The combined current source has been
reviewed in the two explicitly separated scopes and provenances.

### ISSUES

No material issue found. In the no-proposal case the last proposed
time is taken to be the initial time, as explicitly specified in
SK2/TR3. This yields the same positive-length final additive interval.
No last-accepted-jump conditioning is substituted.

### MOST_FRAGILE_STEP_RECONSTRUCTED

**Finite-valued OSL fields are locally bounded.** Put f=Lx-g;
then f is monotone. Fix `x in B_r(x0)` and
`R=2r sqrt(d)`. Choose a coordinate i whose absolute value
in f(x) is largest, and the anchor
`y=x0+R sign(f_i(x))e_i`. Since
`|f_i(x)|>=|f(x)|/sqrt(d)`,

`f(x) dot (y-x)
 >=[R/sqrt(d)-r]|f(x)|=r|f(x)|`.

Monotonicity also gives
`f(x) dot (y-x)<=f(y) dot (y-x)<=M(R+r)`, where
M is the maximum of the norms of the finitely many anchor
values. These values are finite by hypothesis. The claimed
bound `|f(x)|<=M(2sqrt(d)+1)` follows; f(x)=0 is
immediate. Thus g is bounded on each compact ball and is
locally integrable. The bound need not be uniform over g,
and no such bound enters the final estimate.

**Mollification preserves the exact structure.** A positive
compact approximate identity gives globally defined smooth
g_n. Integrate the OSL inequality for `g(x-z)-g(y-z)`
against that kernel to obtain exactly the same L for every
g_n. Local integrability gives convergence to g at Lebesgue
points, hence outside one spatial null set. The smooth
theorem permits unbounded g_n and arbitrary derivative sizes,
so no new growth or regularity hypothesis is required.

**Actual endpoint absolute continuity is sufficient.** For a
fixed positive physical cutoff, split the actual law into the
full additive lambda-stable velocity driver and independent
finite residual proposals with uniform acceptance marks.
Condition on the entire proposal configuration up to the fixed
terminal time T. Its last proposed time q is less than T
almost surely, with q=0 when there are no proposals. Given
this configuration, the state after q is measurable using
only the stable path through q. No acceptance decision uses
future stable increments. After q there are no more proposals,
so the remaining integrated stable noise is independent of
that state.

For every fixed remaining duration h=T-q>0, its joint
position/velocity characteristic exponent is

`lambda c_(d,sigma) integral_0^h |eta+(h-u)xi|^sigma du`.

On the unit sphere in `(xi,eta)` this continuous integral has
a positive minimum: zero would force its affine vector inside
the integral to vanish identically, which would force both
covectors to be zero. Homogeneity therefore gives a positive
multiple of `|(xi,eta)|^sigma`, with a constant allowed to
depend on h. The characteristic function is integrable and
Fourier inversion supplies a full phase-space density. Mixture
over the post-q state and then the proposal configuration
preserves absolute continuity. Its spatial marginal is therefore
absolutely continuous as well.

This is the last **proposed** time argument. Conditioning on
the last accepted time would depend on future states and would
not justify the same independence. Nothing bounds the density
uniformly as h tends to zero or as the physical cutoff changes.

**Order of approximation and uniform constants.** Fix one actual
cutoff law first. Its endpoint X_T avoids the spatial null set
where g_n fails to converge, so `g_n(X_T)->g(X_T)` almost
surely. For r'>r, the r-tube event for g is contained in the
eventual lower limit of the r'-tube events for g_n. Fatou and
then r' decreasing to r pass DGB3.3. The smooth bound's
constants did not depend on n or on the actual cutoff, so the
result after this per-law limit has the same uniform constants.
No exchange of a weak-process limit with the graph approximation
has been made.

Apply this terminal estimate separately to each receiving-time
slice. The joint Borel tube indicator is measurable, and the
right side depends only on the common L, so Tonelli gives
DGB5.1 unchanged. No measurable choice of an auxiliary Burgers
extension across terminal times is needed.

### SOURCE_AND_HYPOTHESIS_CHECKS

The exact additional sources were read at verified versions:

| Source | Git blob | Checked passage |
|---|---|---|
| `same_kernel_coupling_bridge.md` | `8534bd3914824215dbe715243d7f41e839c21089` | Complete SK2 actual construction and endpoint/occupation absolute continuity |
| `time_dependent_reference_holder.md` | `637abb483ddb16c1a524b6b7055de737e41ed35e` | TR2 additive/proposal setup and complete TR3 last-proposed-time independence |

The full-contrast assertion uses SK2's full lambda baseline;
no small-contrast theorem from the surrounding TR discussion
is imported. The new section uses only qualitative actual
endpoint absolute continuity, proved directly above. The
original unrestricted target remains unresolved.
