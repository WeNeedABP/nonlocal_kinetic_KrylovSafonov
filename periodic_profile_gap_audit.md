# Independent audit of the periodic-profile gap with temporal loss

## CANDIDATE_VERSION

Complete PPG1–PPG5 and the stated consequences in
`periodic_profile_gap.md`, frozen Git blob
`2f22434c107fdb73bd34dd657238fc926a60e77a`.

The author supplied this final freeze and confirmed no further edits
during review. The workspace identity and all load-bearing dependency
identities below were verified. No mathematical source was edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not the author of this candidate or its
SOM dependency. The reviewer reloaded SUMMARY and the exact target,
read complete PPG1–PPG5 and SOM1–SOM3, and reconstructed complete
ST2–ST4 and EP1 at the listed versions. It had previously reviewed
related profile barriers, actual cutoff processes and coupling results.
The root's SOM review and project discussion were visible; this is not
a blinded or fresh-context review.

A child reviewer separately read and reconstructed complete PPG1–PPG5,
with particular attention to contacts, stopped losses, the growing
comparison box, common-phase waiting, polynomial steering and the
optimization. It reported NO_GAP_FOUND at the same frozen version and
confirmed that no constant requires a positive lower period bound. It
inherited this task context; no blinded check is claimed. These are
written LLM checks, not formal verification or external expert
certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The complete quantitative estimate is checked in one spatial and one
velocity dimension, for every fixed 0<sigma<2 and ellipticity interval.
U is globally bounded by one, globally classical in the stated local
sense, and periodic with any 0<P<=P_max. The extremal defect may hold
essentially almost everywhere. Its temporal derivative norm L is
required only on the displayed origin box; no quantitative spatial or
velocity derivative bound is assumed.

The conclusion retains exactly the factor
`(1+L)^(1-vartheta)`, with
`vartheta=beta/[beta+2(1+sigma)m]` and
`m=2+sigma(3+2sigma)`. Constants may depend on K and the finite upper
period bound P_max, but not on a positive lower period bound, kernel
cutoff, derivative norms other than the displayed L, or support size.

The single-harmonic consequence permits arbitrary bounded classical
complex amplitudes F, including variable amplitude without a unit
plateau. It has the stated frequency loss and is uniform on fixed
nonzero bounded frequency bands. No uniform result as the period tends
to infinity, no removal of the temporal derivative loss, and no
unrestricted kinetic Holder theorem is certified.

## VERDICT

**NO_GAP_FOUND** in complete frozen PPG1–PPG5 and the stated harmonic
and temporal-derivative consequences.

## ISSUES

No material mathematical gap located. The proof uses a uniform modulus
only at the equilibrium origin, confines the whole waiting paths, and
stops each marginal at its own exit. Its comparison box is allowed to
grow before the test-dependent cutoff is chosen, while the expected
loss constant remains independent of that box. These details discharge
the main potential localization and phase-alignment issues.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. SOM's origin estimate has the required uniform drift interface

For `B_epsilon=(V+a epsilon X)partial_X+b epsilon V partial_V`,
with epsilon in [0,1] and a-b=1, the position response to a velocity
mark is

    g_epsilon(s)
      =[exp(-a epsilon s)-exp(-b epsilon s)]/epsilon,

with value -s at epsilon=0. Its integral representation is negative
uniformly on fixed positive time windows. Choose the ratio of the two
steering marks first, their common amplitude small second, and the
initial box and mark/time windows last. These choices give strict
crossing margins while keeping all skeletons inside the fixed square.
The small-noise OU convolution is uniformly controlled because the
drift matrices range over a compact family.

The same independent-proposal/conditional-small-martingale construction
as ST2 gives a positive-probability crossing. Its spatial speed is at
most `(a+1)/2`, so the one-dimensional coarea and stopped landing count
in ST3 give a fixed-set hitting bound with changed structural constants.
No endpoint density or arbitrary moving-set assertion enters here.

At comparison bases the velocity cutoff chi equals one and chi'=0.
Both drift terms therefore act on `G=chi(1 +/- u)` exactly as on
`1 +/- u`; exterior receiving values only decrease its collision term.
The minimizing-kernel cutoff error is the same local second-derivative
error as in ST3. Compact velocity support makes the required extremal
expression continuous, so essential inequalities give pointwise stopped
comparison for the selected actual finite-remainder process. This proves
one uniform stationary oscillation improvement for all epsilon in [0,1].

Origin kinetic scaling sends

    r^sigma B_epsilon ->
      W partial_Y+epsilon r^sigma(aY partial_Y+bW partial_W)
      =B_(epsilon r^sigma).

The rescaled drift thus stays in the same family. Subtracting the
oscillation centers creates no drift source. ST4's nested intervals
give the full receiving-velocity growth envelope, not just an interior
bound. Clipping outside |V|<=1 costs a tail proportional to
`q^(-beta)/(sigma-beta)-1/sigma`, tending to zero with beta, while
beta<sigma pays the source scaling. The extra radius-1/2 rescaling
reduces epsilon again. This reconstructs complete SOM1–SOM3 at the
needed origin-centered scope; no nonzero-velocity translation of
stationarity or ST5 parabolic theorem is used.

### 2. The slice modulus and global contacts have different roles

For the globally classical bounded periodic U, transport and the
extremals are continuous by the local-Hessian/annulus/bounded-tail
splitting. Thus the essential defect extends pointwise. Continuity of
U_q and compactness of the phase circle and closed unit box also make
L finite and give its pointwise bound there.

At each fixed phase the stationary error is e+L. Applying the just
reconstructed SOM estimate gives
`osc_(C_r) U(q,.)<=C(1+L+e)r^beta`, uniformly in q. It is used only to
compare the two eventual endpoints near the origin at the same phase.

For `Phi=(1+|X+V|^2+|V|^2)^(p/2)`, p<min(1,sigma), the drift
diagonalizes and gives `B Phi>=c Phi-C`; its centered collision
differences are bounded by `C min(|w|^2,|w|^p)`. Hence
`(-B+L_k)Phi<=C_1-c_0 Phi` for every admissible kernel.

The proper penalties `W_+=U-ePhi`, `W_-=-U-ePhi` attain global maxima
on the phase circle times full space. Their phase derivatives vanish
at these contacts. At the upper contact, the extremal inequality and
global second-difference comparison give
`e B Phi<=M^+U+e<=e M^+Phi+e`; the lower contact follows by replacing
U by -U. Both contact states lie in one structural compact, independent
of L, e, P and all derivative bounds. The contact-value difference is
at least the desired compact oscillation minus `2e sup_K Phi`.

### 3. The cutoff and stopped losses remain controlled on growing boxes

ER1's endpoint interpolation realizes the projection of U_q+BU onto
the extremal interval with a measurable, even, phase-periodic kernel.
Its decreasing phase clock has generator `-partial_q-B+L_k` and
residual bounded by e. This is one actual coefficient for the ensuing
path comparisons; no phase envelope is treated as a two-sided
stationary solution.

Choose a finite comparison box only after its eventual steering radius
has been fixed. Extend the coefficient by lambda outside the box, and
replace small increments by lambda. The phase circle and a compact
velocity margin give a finite local Hessian bound for this individual
U. A sufficiently small zeta makes the collision error at most e on
all comparison bases, uniformly in phase. The cutoff may depend on U,
e and the growing box; the constants in the probabilistic estimates do
not depend on that choice.

The resulting path law is the full additive lambda-stable OU process
plus bounded-rate accepted residual proposals. Before its own exit,
`|G_zeta U|<=2e`. For either penalized function,

    G_zeta W_+ = G_zeta U-e A_zeta Phi >=-Ce,
    G_zeta W_- =-G_zeta U-e A_zeta Phi >=-Ce.

Only the global upper bound on A_zeta Phi is used, so C does not grow
with the comparison radius. From a global contact every stopped loss
is nonnegative, including when a velocity jump overshoots the box.
Dynkin up to a duration bounded by P_max+1 yields its expected loss at
most `C(P_max+1)e`.

For rigor at overshoots, choose a second exponent between p and
min(1,sigma). Its same Lyapunov estimate bounds the higher moment at
bounded localized stops. This makes the p-growth penalty uniformly
integrable; U is bounded. Localize first and then remove the auxiliary
stops. Only the designated comparison-domain stop is retained. This
does not require a global Hessian bound or a rough-process limit.

### 4. Waiting aligns phases without paying a small-radius probability

Take representatives q_+,q_- in [0,P). Under the decreasing clock,
waiting for d_+=q_+ and d_-=q_- brings both phases exactly to zero.
These deterministic durations are at most P_max. The two paths may
have different elapsed durations; only their genuine marginal laws
are needed for their separate stopped Dynkin estimates.

Uniform stable upper-bound moments and the linear OU convolution give
a maximal moment on the entire waiting interval from the compact
contact set. A fixed rectangle K_1 can therefore make each whole
waiting path remain inside it with probability at least 3/4. A union
bound gives joint success probability at least one half. This is a
whole-path assertion, so it also prevents premature exit from any
later comparison box containing K_1. It does not confuse endpoint
tightness with confinement.

These moment bounds are uniform over every admissible coefficient,
so K_1 can be chosen before the comparison radius and the profile's
cutoff. Conditioning on the two waiting histories gives the original
future laws from their endpoints, both now at the same phase.

### 5. Polynomial support has the stated exponent with the full baseline

For the d=1 EP1 construction at duration T_eta=c_0 eta^sigma,
the two fixed separated time windows have area of order T_eta^2.
The two-mark control matrix has determinant comparable to T_eta, so
the preimage of the terminal ball has area at least
`c eta^2 T_eta^(-1)` and both marks are at most C/T_eta.

Removing either mark interval |w_i|<=c_1 eta discards at most
`C c_1 eta^2`; since T_eta<=1, choosing c_1 small leaves a fixed
fraction of the preimage. On the retained set the two Levy densities
have product at least `c T_eta^(2+2sigma)`. Requiring the two
guaranteed accepted proposals and no others above c_1 eta therefore
has probability at least

    c exp(-C T_eta eta^(-sigma))
          eta^2 T_eta^(3+2sigma)
      = c eta^[2+sigma(3+2sigma)].

This reconstructs m exactly. The original EP1 deleted the smallest
jumps; here their full lambda baseline is retained. After conditioning
on all large proposals, its small additive driver is still independent,
and the additional small accepted proposals remain predictable. Their
combined conditional maximal second moment is at most
`C Lambda T_eta eta^(2-sigma)=C eta^2`. Choosing c_0 small pays the
terminal-ball margin with conditional probability at least one half.
No power changes, and all constants are independent of zeta below the
EP1 threshold.

The two separately run steering paths succeed with conditional
probability at least `c eta^(2m)`. Their entire successful paths stay
inside a ball of radius C/T_eta. With `eta=c_* r^(1+sigma)`, their
endpoints lie in C_r, and the joint success probability is at least
`c r^M_*`, where `M_*=2(1+sigma)m`.

Choose the comparison box to contain that path ball, K_1 and the
contact compact with a margin, and only then choose zeta. On success
neither path exits and both terminal phases are `-T_eta mod P`.
This remains exact when T_eta spans many short periods: only the
common duration and periodic coefficient are used, not a lower bound
on P. Support estimates tolerate arbitrary measurable time variation.

### 6. Expected loss and the slice modulus close the power estimate

Stop each marginal at its own waiting-plus-steering duration or its
own earlier domain exit. Both penalized losses are nonnegative
everywhere and their sum has expectation at most Ce. On the joint
success event, their terminal phases agree and their endpoints belong
to C_r. The slice modulus and compact-contact comparison therefore
give the lower bound

    nu-C_K e-C(1+L)r^beta

for that sum; positive terminal Phi terms are simply discarded.
Here e<=1 has been used to absorb 1+L+e into a constant times 1+L.

If e is at least a fixed K-dependent multiple of nu, the desired
estimate follows from e<=e^vartheta and 1+L>=1. Otherwise choose
`r=c[nu/(1+L)]^(1/beta)`. Since nu<=2, a fixed sufficiently small c
enforces R_0, EP1, T_eta<=1 and ball-containment constraints, and makes
the slice error at most nu/4. Reducing the preceding e/nu threshold
similarly pays the contact penalty. Thus

    Ce >= c nu r^M_*
        =c nu^(1+M_*/beta)(1+L)^(-M_*/beta).

Solving gives exactly PPG1.2 with
`vartheta=beta/(beta+M_*)`. The zero-oscillation case is immediate.
For e>=1 use boundedness, and for e=0 apply the positive-error proof
with arbitrary errors tending to zero while this fixed profile's L
remains finite. No zero cutoff error is assumed.

For the harmonic consequence, L<=omega and P=2pi/omega. If
omega>=omega_min>0, the period upper bound is uniform. The oscillation
over a full period and K is exactly twice sup_K|F|, including variable
complex amplitude. This proves the stated frequency-dependent power
gap. Rearranging PPG1.2 gives PPG1.4 with exponent beta/M_* on the
inverse defect; the temporal derivative loss is not removed.

## SOURCE_AND_HYPOTHESIS_CHECKS

The following identities were verified directly in the workspace:

| Source | Blob | Used scope |
| --- | --- | --- |
| `stationary_ou_modulus.md` | `ddeef3ed6c1fed91ff93bebe571678a75192d6f9` | Complete SOM1–SOM3, independently reconstructed above |
| `stationary_holder.md` | `6284deb73f74ef832b40ac7e9d3773ce692776c7` | Complete ST2–ST4 crossing, fixed-set hitting, cutoff comparison and tail induction; ST5 is not used |
| `evolving_profile_probe.md` | `b17369df0bf529857f873a6aa6822b0b2318f08a` | Complete EP1 and its explicitly rechecked full-baseline extension |
| `extremal_reduction.md` | `7e2fd2691c69902a83d580e20c1d26a18b3b8de1` | ER1 measurable pointwise realization |

The earlier root SOM review was read for provenance and comparison;
its verdict was not substituted for reconstructing the changed drift
and scaling. No external parabolic regularity theorem, arbitrary-center
OU modulus, selected temporal envelope regularity, or target Holder
estimate is a premise.
