# Audit of terminal affine-phase barriers

## CANDIDATE_VERSION

Complete `terminal_affine_barrier.md`, TAB1–TAB6 and exact limitation,
Git blob `6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`.
Load-bearing scalar source: TVB1 in `terminal_velocity_barrier.md`,
current blob `46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`.
Both identities were verified. The complete TVB1 derivation was reread
and reconstructed; later TVB5–TVB6 are not needed by this proof.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the entire frozen TAB candidate and reconstructed
the scalar barrier, all-dimensional projection, degenerate clock,
localization, explicit constants, and all corollaries. The author is
`/root/counterexample_probe`. The reviewer previously reviewed the
TVB1–TVB4 prefix and has extensive repository context. The proposed
affine test was supplied before review. This is not a blinded review,
formal verification, or external expert certification.

A child reviewer read the whole frozen TAB source and current TVB
source, independently rederived TVB1, and reconstructed all TAB1–TAB6.
It reported NO_GAP_FOUND, explicitly checking projection, the zero
coefficient case, clock signs, localization, norm constants, and both
occupation time powers. It inherited repository/task context and
received the main reviewer's findings during its check; no blinded
review is claimed. Its full result was received before this report
was frozen.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: all fixed d>=1, `0<sigma<2`, fixed positive ellipticity
interval, and actual kinetic processes with exact transport
`dX=V dt`, zero velocity drift under symmetric compensation, and
the displayed increment-even comparable jump kernel. The concrete
existence class has a full lambda-stable baseline and a finite
residual above a positive microscopic cutoff. Constants are uniform
in that cutoff, arbitrary base/time/increment coefficient dependence,
starting point and time, terminal deterministic covectors, center,
and positive radius.

The main conclusion is the deterministic affine-phase terminal slab
bound with clock `q_T(xi,eta)=integral_0^T |eta+u xi|^sigma du`.
Also checked are the killed-survival version, clock norm equivalence,
pure spatial slabs, deterministic affine velocity graphs, and the
stated deterministic Borel moving-tube occupation consequences.

No closed Markov property of the projection, rough limiting-process
existence theorem, arbitrary-set receiving-density estimate, uniform
integrability, projected occupation modulus, or Hölder target result
is asserted. The extension to any other process remains conditional
on the specified bounded-test Dynkin formula.

## VERDICT

**NO_GAP_FOUND** in the complete frozen TAB1–TAB6 scope.

## ISSUES

No material issue found. The spatial moving-tube formula TAB6.1 has
time power `1-alpha(1+sigma)`. Integrating the affine velocity-graph
bound TAB5.3 instead gives the natural bound

`C min{T, r^(sigma alpha) T^(1-alpha)}`.

The source's statement that TAB5.3 likewise permits deterministic
Borel A(t),b(t) is valid. It should not be read as asserting the
spatial time power for velocity-graph tubes for arbitrary T; the
source supplies no such equality of time powers.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The scalar barrier has the required global sign

For `psi(z)=(1+z^2)^(-1/4)`, write beta=1/2. Its second derivative
is

`beta[(1+beta)z^2-1](1+z^2)^(-beta/2-2)`.

If `|z|<=1/10` and `|w|<=2|z|`, the entire difference interval
lies inside `[-3/10,3/10]`, where this derivative is negative.
If `|w|>=2|z|`, both receiving absolute coordinates are at least
|z|, so monotonicity in absolute value gives the same nonpositive
second difference. On `1<=|w|<=2` it is uniformly strictly
negative. Thus `M^+ psi<=-c_sigma ell` throughout the core.

Globally, the absolute centered-difference integral is bounded by
`C_sigma psi(z)`. For increments below one, the local Hessian is
bounded by a constant times psi at the base. For larger increments
and `A=|z|>4`, split at A/2. Receiving points away from the origin
have psi bounded by `C psi(z)`. For receiving points near the
origin the remaining integral is bounded by

`C A^(-1-sigma) integral_(|u|<=A/2) psi(u) du
 <= C A^(-beta-sigma) <= C psi(z)`.

The bound uses beta<1, as chosen. The compact base region is
immediate. Therefore `M^+ psi<=C_sigma L psi` globally.

Outside the core,
`-(z/sigma)psi'(z)>=d_0 psi(z)` with d_0>0. First choose
R so that `C_sigma L R^(-sigma)<=d_0/4`, and then choose
alpha below `d_0/4` and `c_sigma ell R^(-sigma)/2` as well
as 1/2. The bracket

`-alpha psi-(z/sigma)psi'-R^(-sigma)M^+psi`

is nonnegative both in the core and outside. Differentiation and
stable scaling give exactly the supersolution in TAB2, with
remaining-time power `r^sigma+tau`. Choosing
`C_0=1/psi(1/R)<2` makes its initial value dominate the slab
indicator. Reducing alpha preserves the bracket inequality, which
justifies the later integrability restriction. No kernel regularity
is used in this construction.

### 2. Projection and drift cancellation, including a zero coefficient

Fix terminal covectors xi,eta and horizon T, and put
`ell(u)=eta+(T-u)xi`. For
`Y_u=xi dot X_(s+u)+ell(u) dot V_(s+u)`,
the kinetic transport and the derivative of ell cancel exactly:
`xi dot V+ell' dot V=0`.

If `ell!=0`, write an increment as
`w=(z/|ell|) ell/|ell|+y`, with y perpendicular to ell.
The Jacobian in the scalar coordinate is `1/|ell|`.
Integrating the isotropic comparison kernel in y gives

`c_(d,sigma) |ell|^sigma |z|^(-1-sigma)`.

The projected actual coefficient has the same upper/lower
bounds. Changing both z and y to their negatives uses precisely
increment-evenness and proves the projected kernel is even.
Centered differences are absolutely integrable near zero by the
bounded Hessian, and at infinity by boundedness, so Fubini is
legitimate. This proves the pointwise extremal inequality TAB3.2
at each original state. No assertion about a Markov generator
depending only on Y has been made or used.

When ell=0, every velocity increment of the test is zero. Both
the actual collision term and its proposed upper bound vanish.
Symmetric compensation creates no additional drift under the
linear projection; any change of symmetric truncation has zero
odd integral. The centered-difference calculation avoids even
needing to select a new projected truncation convention.

### 3. Remaining clock and bounded-test localization

The deterministic clock
`Q(u)=integral_u^T |ell(z)|^sigma dz`
is C1 for every positive sigma, with derivative
`Q'=-|ell|^sigma`, even where ell vanishes. For

`F(u,x,v)=U_r(Q(u), xi dot x+ell(u) dot v-c)`,

the combined time/transport derivative is exactly
`-|ell|^sigma partial_tau U_r`. Adding the collision upper
bound gives
`|ell|^sigma[-partial_tau U_r+M^+ U_r]<=0`.
There is no division by |ell| and no singular inverse time
change at a vanishing clock rate. The identically zero covector
case is also covered, with constant Q=0.

The test F is bounded. For fixed r, covectors, and horizon its
velocity derivatives and collision term are bounded uniformly
over phase space. Its separate time and transport derivatives
can contain unbounded v, but these cancel before expectation.
First stopping on compact phase-space regions therefore makes
the local Dynkin calculation legitimate. Actual velocity paths
are càdlàg and bounded on each finite sample horizon, and their
position integrals are also bounded there. The compact exit
stops eventually exceed the horizon pathwise. Bounded
convergence removes them, with no expected first velocity
moment. Equivalently the bounded nonnegative local
supermartingale gives the required expectation inequality.

At terminal time Q(T)=0 and the test dominates the desired
indicator. Its initial value is bounded by
`C_0[r^sigma/(r^sigma+Q(0))]^alpha`, and substitution of
`T-u` identifies Q(0) with q_T. Additional stopping at a
killing time leaves a nonnegative discarded exit value and
gives precisely the survival-restricted version.

### 4. The clock norm constants work for every positive sigma

The power triangle inequality gives the upper constant
`C_sigma=max{1,2^(sigma-1)}` after integration. For the lower
bound put `A=|eta|` and `B=T|xi|`.

If `A>=2B`, every integrand is at least `(A/2)^sigma`;
the proposed c_sigma is smaller than the resulting comparison
constant for `T(A^sigma+B^sigma)`.

Otherwise, for xi nonzero, project onto its direction. The
scalar integral `integral_0^T |a+u|^sigma du` is minimized
at `a=-T/2`. This remains true for sigma<1: its derivative
in a is `|a+T|^sigma-|a|^sigma`, negative to the left of
-T/2 and positive to the right. The minimum is
`T^(1+sigma)/[2^sigma(1+sigma)]`.
Since `A^sigma+B^sigma<=(2^sigma+1)B^sigma`, the stated

`c_sigma=[2^sigma(1+sigma)(2^sigma+1)]^(-1)`

follows. The xi=0 case is direct. Thus no invalid convexity
argument for powers below one is hidden in TAB5.1.

For a unit spatial covector and zero velocity covector the
clock is exactly `T^(1+sigma)/(1+sigma)`. For the affine
velocity graph use `eta=e`, `xi=-A^T e`, and `c=e dot b`.
The clock is at least `c_sigma T` because |eta|=1,
independently of the matrix and translation. This is a
deterministic affine test, not substitution of an uncontrolled
random center into a velocity-only estimate.

### 5. Occupation exponents and null families

Reduce alpha until `beta=alpha(1+sigma)<1`. The spatial
terminal bound is at most
`C min{1,r^(sigma alpha)t^(-beta)}` in elapsed time t.
Let `t_0=r^(sigma/(1+sigma))`, up to an immaterial structural
factor. If `T>=t_0`, integration gives
`C r^(sigma alpha) T^(1-beta)`; the initial contribution t_0
is bounded by this same quantity. If `T<t_0`, the trivial
bound T is the smaller displayed term. This proves the exact
minimum in TAB6.1 for all finite horizons, and for T<=1
it implies `C r^(sigma alpha)`.

Deterministic Borel directions and centers are fixed separately
at each terminal time. Tonelli applies to the resulting
measurable occupation indicator; no derivatives of those
functions occur. A spatial ball about a deterministic Borel
vector curve is contained in one fixed-direction slab, so the
same bound applies. Stopped occupation is smaller.

For deterministic affine velocity graphs, applying TAB5.3
separately in time yields
`C min{T,r^(sigma alpha)T^(1-alpha)}` instead. Arbitrarily
large or rapidly varying deterministic A(t),b(t) are allowed
because the terminal bound is uniform in them.

A proper affine phase hyperplane has a nonzero covector pair,
so q_T>0 for positive T and the terminal mass tends to zero
as r decreases to zero. For the stated deterministic moving
families, this conclusion holds at each positive time and
Tonelli gives zero expected occupation. No uniform positive
lower bound on a nonzero moving coefficient is needed for
this qualitative conclusion. The identically zero covector
case describes the entire space or the empty set, not a
proper hyperplane, and is correctly treated as trivial in
TAB1.

## SOURCE_AND_HYPOTHESIS_CHECKS

TVB1 was reconstructed in full above against the current verified
source. Its previously reviewed TVB1–TVB4 prefix has blob
`4cebc4e2f9960f0110a8a9d7d3a7a65ba4abbe32`; the subsequent
TVB extensions are not premises of TAB. All new affine and
clock arguments are contained in the frozen TAB candidate.
The estimate is uniform over the full coefficient class within
the stated actual-process/Dynkin scope. Slab nonconcentration
does not imply arbitrary-set absolute continuity or projected
uniform integrability, so the full research target remains open.
