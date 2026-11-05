# Audit of the all-dimensional finite convex-cover profile gap

## CANDIDATE_VERSION

Complete `convex_cover_profile_gap.md`, CCG1–CCG5 and scope paragraph,
Git blob `3dc46f03ba9424e07ee94af4bd3d3de58ced2dcc`.
The frozen source was verified before review and was not edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the entire candidate and reconstructed the
all-dimensional generator estimates, finite geometric configuration,
actual support/holding events, phase synchronization, and final
expected-energy argument. The author is `/root/counterexample_probe`.
The reviewer has extensive earlier repository context and reviewed the
related FHG/PVG contact arguments and actual cutoff support mechanism.
The proposed geometric mechanism was supplied before review. This is
not a blinded review, formal verification, or expert certification.

A child reviewer read the same complete frozen source and independently
reconstructed all CCG1–CCG5, reporting NO_GAP_FOUND. Its check explicitly
covered the finite geometry, all-dimensional endpoint block, removal
of near-zero marks, phase synchronization, holding events, and final
expected-energy comparison. It inherited the task and prior repository
context; no blinded review is claimed. Its complete result was received
before this report was frozen.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: every fixed spatial dimension d>=1, `0<sigma<2`, fixed
positive ellipticity interval, every fixed finite cover bound N,
periods `0<P<=P_max`, globally bounded real classical profiles with
the stated continuous local derivatives, and the global essential
extremal sandwich. Every phase superlevel set of the specified
receiving-velocity average g inside the fixed spatial ball is assumed
to be a union of at most N convex subsets of that ball.

The conclusion is the stated power estimate
`osc_(q,K)(U)^2<=C_(K,N,P_max,d,sigma,lambda,Lambda)e`.
It includes d=2,3 and arbitrary temporal complexity. No uniform
constant as N or d increases is claimed. The condition is on g itself;
no preservation of convexity or quasiconcavity by velocity averaging
is assumed. There is no result for arbitrary spatial superlevel sets,
no projected-occupation theorem, and no resolution of the full
time-dependent kinetic Hölder target.

## VERDICT

**NO_GAP_FOUND** in the entire frozen CCG1–CCG5 scope.

## ISSUES

No material mathematical issue found. The number of low balls and
independent copies can be very large, and the common success
probability very small. Both remain finite/positive for the fixed
theorem parameters, exactly as required for the asserted constant.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. All-dimensional contacts and stopped energy

Local continuous velocity Hessians, bounded annular integrands, and
bounded tails extend the essential extremal sandwich pointwise.
Scalar convex interpolation of the upper/lower even bang-bang
coefficients is Borel and realizes the closest point of the extremal
interval. Thus `|(-partial_q-B+L_k)U|<=e` without a Fourier or
autonomous-realization requirement.

With `Y=X+V`, the identity `a=b+1` diagonalizes the drift:
`B=aY dot grad_Y+bV dot grad_V`. For
`Phi=(1+|Y|^2+|V|^2)^(p/2)`, `0<p<min(1,sigma)`, it gives
`B Phi>=pb Phi-pb`. The global Hessian is bounded and Phi is
globally p-Hölder. A velocity jump changes both Y and V by w,
so the uniform collision bound follows by integrating `C|w|^2`
near zero and `C|w|^p` at infinity against the d-dimensional
stable measure. Hence `A Phi<=C-c Phi` in every dimension.

The two penalized global contacts exist by properness and phase
periodicity. At a contact the first derivatives vanish and all
velocity increments decrease the penalized function, so its
generator is nonpositive. Its lower bound `ec Phi-Ce` places
both contact bases in a fixed compact set. Global maximality
also gives the claimed compact-oscillation comparison.

Choose the comparison region before replacing the small increments
by lambda. The collision replacement error is bounded by
`C_U zeta^(2-sigma)` on its compact phase/base domain. The actual
process therefore has source at most 2e before exit and retains
the full lambda-stable baseline.

At an upper contact, the stopped quantity `Y_t=c_+-U_t`
satisfies `Y_t>=-e Phi(Z_t)`, `|Y_t|<=2`, and
`|E Y_t|<=2et`. The stopped Lyapunov bound then gives
`E Y_t^2<=2 E Y_t+4 E(Y_t)_-<=C_T e`.
The exact carré-du-champ identity has no missing factor:

`A(c_+-U)^2=Gamma(U)-2(c_+-U)A U`.

Dynkin yields the energy budget and Doob yields the maximal
deviation budget. The same proof applies to -U. The exit jump
is included. Choosing `p<p'<min(1,sigma)` gives uniform
integrability of the penalty at stopping: small increments have
bounded quadratic variation, while the larger-jump Poisson
process has finite p' moment. Linear OU convolution preserves
the finite-horizon bounds. No first stable velocity moment is
used. All arguments and constants extend directly to d dimensions.

At bounded base velocity, integrate the full lower stable kernel
over the receiving ball J. Since `|v'-V|<=R+1`, Jensen gives
`Gamma>=c_R |g(q,X)-U(q,X,V)|^2`. Small receiving increments
are included because the cutoff retains lambda below zeta.

### 2. The finite configuration and robustness

Let `H=Nd+1` and use scaled moment-curve points with parameters
`t_i=rho 2^(i-H)`. The Vandermonde determinant makes every
`d+1` high points affinely independent. The first coordinate
of the barycenter of a `(d+1)`-subset is a fixed multiple of
its sum of distinct powers of two, so different subsets have
different barycenters.

No barycenter equals a high point. Such equality in the first
coordinate would require
`sum_(i in S)2^i=(d+1)2^j`. The left side has exactly d+1
binary one digits. The right side has `popcount(d+1)<d+1`,
since d+1>=2. Multiplication by a power of two does not change
the digit count. Thus all high and low centers are distinct,
including in dimension one.

For each subset, the barycenter has all barycentric coordinates
equal to `1/(d+1)`. The vertex-difference matrix is invertible,
and barycentric coordinates vary continuously with both vertices
and the receiving point in a neighborhood of this configuration.
Choose a radius so small that all coordinates remain positive
for every allowed vertex perturbation and every receiving point
in the corresponding low ball. There are only finitely many
subsets; the minimum permissible radius is positive. Decrease
it further for disjointness and the boundary margin in Omega.
This proves CCG3.1 uniformly for every permitted perturbation,
not only for the centers.

Now assign each selected high point to one of at most N convex
pieces covering it. Since `H=Nd+1`, a piece contains at least
d+1 high points. It therefore contains their convex hull and,
by the robust inclusion, the entire associated low ball. It
cannot exclude the selected low point in that ball. Pieces
may overlap or be neither open nor closed; neither affects
this deterministic argument. No measurable choice of pieces
as phase varies is required.

### 3. All-dimensional actual support with possible zero solved marks

Fix two distinct jump times in a fixed steering duration. If u
is the remaining duration after a velocity jump, its OU response
is `(e^(-au)-e^(-bu), e^(-bu))` in position and velocity,
because `a-b=1`. The scalar endpoint block for two remaining
durations u_1,u_2 has determinant

`e^(-b(u_1+u_2)) [e^(-u_1)-e^(-u_2)]`,

which is nonzero. In d dimensions this block is tensored with
the identity. Therefore the preimage of each fixed open endpoint
neighborhood has positive 2d-dimensional volume, uniformly over
initial points in a compact set. The corresponding centers of
the mark preimages and their paths are uniformly bounded.

A solved mark can be zero. This does not force a zero jump or
destroy a uniform support bound: remove the sets `|w_1|<=r`
and `|w_2|<=r` from a slightly smaller open target preimage.
Their removed volume is at most `C r^d` times the bounded
projection volume. The preimage volume has a positive uniform
lower bound, so a sufficiently small fixed r retains a fixed
fraction, simultaneously for the compact family of starts and
the finite family of targets. On the remaining bounded mark
set, the product of guaranteed-lambda jump densities has a
positive uniform lower bound. Small time windows preserve the
strict endpoint margin by continuity of the endpoint map.

Require those guaranteed marks and no other proposals above r.
Conditionally on the complete independent large-proposal
configuration, the smaller accepted even increments remain a
martingale with expected quadratic variation at most
`C Lambda T_s r^(2-sigma)`. Their linear OU convolution has a
corresponding maximal second-moment bound. Choose r sufficiently
small compared with the target margin, giving conditional
small-noise probability at least one half. The finite prescribed
configuration has positive probability. This proves uniform
actual support without a terminal-density assertion or
regularity of the coefficient.

### 4. Waiting, holding, phase alignment, and order of choices

Each contact phase can be brought to q_0 by a deterministic
waiting time in `[0,P)`. For all such times, the Lyapunov
stopping bound places the entire waiting path in one large
compact with probability at least one half, since `P<=P_max`.
The conditional steering probability is uniform over all its
possible endpoints. The common steering duration therefore
brings every copy to a smaller neighborhood of its assigned
center, with velocity near zero.

The deterministic OU flow starting there remains in its marked
spatial ball for a sufficiently small common hold duration:
the centers form a finite bounded set, and the initial spatial
and velocity margins are fixed. Excluding larger jumps and
keeping the smaller martingale convolution below those margins
gives a uniform positive conditional holding probability.
Multiplication of these stagewise lower bounds gives p_*>0
for each copy. This uses uniform conditional probabilities,
not independence of successive stages.

The comparison rectangle includes the entire waiting compact
and every steering/holding skeleton and its allowed margins.
All these choices are independent of U's oscillation and
derivatives. The microscopic cutoff is chosen last. Global
coefficient extension by lambda is compatible with the uniform
support and Lyapunov estimates, so there is no circular choice
of confinement and coefficient.

Copies use independent drivers. Hence their success events
have joint probability at least p_* to the power M. During
their final relative hold interval their phases are exactly
`q_0-T_s-t mod P`. Their elapsed times can differ by the
waiting durations; the proof never equates those elapsed times.
Every elapsed time is bounded by `P_max+T_s+T_h`, so one
fixed unconditional contact-energy bound applies to all copies.

### 5. Pointwise geometric contradiction and unconditional expectations

In the nontrivial error range, `Delta=c_+-c_->=nu/2>0`.
If every high error relative to c_+ and every low error relative
to c_- were smaller than Delta/4 at one common hold time,
then all high positions would be in the common-phase midpoint
superlevel set and every low position outside it. The finite
convex-cover lemma forbids this. At each hold time on joint
success, the sum of squared errors is consequently at least
`Delta^2/16`. Integration and joint success probability give
the lower bound `T_h p_*^M Delta^2/16` in expectation.

For each summand on the other side, drop the other copies'
success indicators. On its own success event the copy stays
inside the comparison region. The receiving-ball lower bound
controls `|g-U|^2` by Gamma, and the stopped maximal estimate
controls `|U-c_label|^2`. Extend its nonnegative integrals to
the full bounded stopped horizon. Each unconditional expectation
is at most Ce; summing gives CMe. This step changes no
compensator and assumes no conditional energy identity.

It follows that `Delta^2<=Ce`. The contact comparison and the
trivial range `e>=c_K nu`, using `nu<=2`, give the stated
power bound. For e=0 use arbitrary positive error parameters
and let them decrease; all geometric and support constants
stay fixed. Constants may deteriorate with N, d and P_max,
as the source explicitly permits.

## SOURCE_AND_HYPOTHESIS_CHECKS

The core proof is self-contained; the all-dimensional algebra,
Lyapunov estimates, moment bounds, robust geometry, and support
construction were reconstructed above. Related previously
reviewed sources are `finite_harmonic_gap.md`
`c87e9c45d3ef9e5573bce4729663128de0555998`,
`harmonic_energy_gap.md` `d69e84bccf91096ae165d9d20d87ef871b98af1d`,
and `temporal_profile_probe.md`
`b3f822bbc2b38a37beda157ed6cca444e0ae7c24`.
No external geometric or regularity theorem is needed.
The unchanged exact research target remains unresolved because
it supplies neither the convex-cover hypothesis nor the global
periodic OU-profile setting.
