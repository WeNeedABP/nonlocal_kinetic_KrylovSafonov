# Independent audit of the frequency-uniform single-harmonic gap

## CANDIDATE_VERSION

Complete HEG1–HEG5 in `harmonic_energy_gap.md`, frozen Git blob
`d69e84bccf91096ae165d9d20d87ef871b98af1d`.

The workspace identity was verified before review. No mathematical
source was edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

The principal reviewer is the separate `/root/profile_reviewer` worker,
not the author of this candidate. It read the complete frozen proof
and reconstructed the convex realization, stopped energy and
martingale budgets, support event, inverse-time calculation and final
quantifiers. It had previously reviewed related OU barriers, support
constructions and profile probes; prior project messages were visible.
No fresh-context or blinded review is claimed.

The separate `/root/theorem_interface` worker read and reconstructed
complete frozen HEG1–HEG5 and reported NO_GAP_FOUND. Its provenance
includes a pre-freeze discussion of the proposed mechanism and an
inverse-time geometry check supplied to the author; that involvement
is disclosed rather than described as a blind review.

A child reviewer also read and reconstructed the complete frozen
proof, with particular attention to the energy/coarea mechanism and
complex selection, and reported NO_GAP_FOUND. It inherited this task
context; no blinded check is claimed. These are written LLM checks,
not formal verification or external expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The theorem is checked in one spatial and one velocity dimension, for
every fixed 0<sigma<2 and 0<lambda<=Lambda. F is globally bounded by
one and has the stated local classical regularity. Its one real
harmonic `Re(exp(i omega q)F)` satisfies the global full-class extremal
sandwich, essentially almost everywhere, at some omega>0.

For each compact K the conclusion is exactly

    sup_K |F|^2 <= C_K e/min(omega^2,1),

with no high-frequency, phase-space derivative, support-size or cutoff
dependence in C_K. Equivalently it gives a square-root defect bound
uniformly on every half-line omega>=omega_min>0. Arbitrary complex
amplitude modulation is allowed; no unit-modulus plateau is needed.

This is not a theorem for general periodic profiles or their individual
Fourier coefficients, for multiple harmonics, or for d>=2. It does not
give the original time-dependent Holder estimate, general projected
occupation, or an all-horizon kinetic coupling.

## VERDICT

**NO_GAP_FOUND** in the complete frozen HEG1–HEG5, with the scope above.

## ISSUES

No material mathematical gap located. The same autonomous complex
kernel is realized using all phase directions; the real energy term is
retained. The successful-path restriction is applied only after
unconditional energy and martingale estimates have been proved. The
opposite crossings force a varying inverse-time gap, so high-frequency
phase resonance cannot invalidate the final lower bound.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. All phase projections give Euclidean distance to one convex set

At a fixed base the symmetric difference of F is absolutely integrable
against the stable measure: local C2 regularity handles small marks,
and boundedness handles large marks. The coefficient interval,
including its evenness condition, is weak-star compact relative to the
finite measure `|delta_w^2 F|nu(dw)`. Its vector integral is a continuous
linear map into the complex plane. Thus C_z is compact and convex.

Its support function in direction exp(i theta) is exactly the upper
extremal of `Re(exp(-i theta)F)`. For the target
`h=BF+i omega F`, HEG1.1 supplies

    Re(exp(-i theta)h) <= support_(C_z)(theta)+e

in every direction, because omega q runs through every angle. If h
lies outside C_z, use the unit vector from its Euclidean projection
onto C_z to h. The support inequality in that direction bounds its
distance by e. This proves HEG2.1; it is not only a bound on two
coordinate projections.

For every rational angle, the displayed centered-difference bang-bang
kernel is Borel and even and attains that support direction. Their
closed convex hull is C_z: approximate any direction by rational
directions and use boundedness of C_z to pass their supporting values.
Finite rational convex combinations form a countable dense set of
integral values. Each associated kernel and integral is measurable in
the base. Since e>0 and the distance is at most e, a candidate within
2e always exists. Taking the first such candidate is measurable and
produces one autonomous coefficient in the original interval.

The essential-error formulation is used only after extending the
continuous extremal expressions and classical transport pointwise.
Continuity follows from local uniform Hessian bounds, annular
dominated convergence and the globally bounded tail. Thus no phase
choice evaluates a merely essential inequality on an uncontrolled
exceptional set.

### 2. A global energy contact is compact independently of frequency

The complex jump identity has the exact normalization

    A|F|^2 = 2 Re(conj(F) AF)+Gamma_k(F),
    Gamma_k(F)=integral |F(v+w)-F(v)|^2 k nu(dw).

There is no factor one half in Gamma. The first-order OU drift obeys
the ordinary product rule, and the term i omega F has zero real
pairing with F. The realized residual has modulus at most 2e, so
`A|F|^2>=Gamma_k(F)-4e`.

For fixed p in (0,min(1,sigma)), Phi has the global Lyapunov bound
`A Phi<=C_0-c_0 Phi`. In the coordinates (X+V,V), B is diagonal; its
positive radial drift gives the coercive term. The centered collision
differences of Phi are bounded by
`C min(|w|^2,|w|^p)`, integrable in both regimes.

The proper penalty `W=|F|^2-ePhi` attains its maximum. At that point
its transport gradient vanishes and every velocity second difference
is nonpositive, so AW<=0 for the realized kernel. On the other hand,

    AW >= Gamma_k(F)-(4+C_0)e+e c_0 Phi.

The nonnegativity of Gamma puts the maximizing state in a fixed
compact K_0. This compact is independent of omega, F and e. Comparing
W there with its values on K gives
`|F(z_*)|^2>=sup_K|F|^2-e sup_K Phi`. The phase-space derivative
norms of F do not enter either estimate.

### 3. The actual cutoff preserves a stopped total-energy budget

The controlled path geometry below fixes a comparison rectangle
independently of frequency. Extending the coefficient by lambda
outside that rectangle does not alter the generator at its interior
bases. A sufficiently small physical cutoff zeta changes L F there
by at most e, by a local C2 bound times zeta^(2-sigma). This choice
may depend on the individual F and e, but none of the later constants
does. The actual coefficient retains lambda below zeta, rather than
deleting small jumps.

The actual process is full additive stable OU noise plus accepted
finite residual proposals. Before its own exit it satisfies
`A_zeta F=i omega F+R_zeta`, with |R_zeta|<=3e, and

    A_zeta W >= Gamma_zeta(F)-Ce.

Starting at the global W maximum, the terminal stopped W value is
always no greater than its initial value. Dynkin at T wedge tau_R
therefore gives

    E integral_0^(T wedge tau_R) Gamma_zeta(F)(Z_s)ds <= CeT.

The exit jump is included; no terminal loss is set to zero. Choosing
a moment exponent strictly between p and min(1,sigma) gives uniform
integrability of the p-growth penalty at localized overshoots. F is
bounded. This justifies localization and its removal without requiring
a global derivative bound on F. On the retained comparison rectangle
the pointwise jump energy is locally bounded, so the preliminary
stopped formulas are integrable.

For `exp(-i omega(t wedge tau_R))F(Z_(t wedge tau_R))`, the drift is
the rotated residual and the jump squares are unchanged. Its complex
martingale consequently has expected quadratic variation bounded by
the same CeT. Doob's L2 inequality and the drift bound 3eT give
`E sup_(t<=T)|E_t|^2<=C(eT+e^2T^2)`. Deterministic rotation has unit
modulus, and its derivative cancels the i omega F term exactly. No
frequency factor is lost in this budget.

### 4. The two monotone passages survive the actual small noise

From every point of the compact K_0, fixed-time two-jump OU support
reaches a sufficiently small neighborhood of (-2ell,-1), with positive
probability and with paths inside a fixed rectangle. The control
matrix is invertible at two distinct jump times; compact starts and
an open target give uniform finite mark and path bounds. This is an
open-ball support assertion only.

For the following stage, start from the target center and let
t=ell s. Before the prescribed +2 velocity flip near s=6, the
normalized position converges uniformly as ell decreases to
`-2+s`; after the flip it converges to `10-s`. The corresponding
velocities converge to -1 and +1. Thus the first window
[ell/2,5ell] covers I=[-ell,ell] left to right, and the second window
[13ell/2,12ell] covers it right to left, with positive endpoint
margins and spatial speeds uniformly away from zero. Choose ell,
the initial neighborhood, and the flip mark/time windows once and
structurally. The flip window is disjoint from both crossing windows.

Require the guaranteed accepted large proposal and no other proposal
above a sufficiently small fixed threshold. Conditional on the whole
large proposal configuration, the independent small drivers retain
predictable even acceptance, hence form a compensated martingale with
conditional maximal second moment at most
`C Lambda T r^(2-sigma)`. Its linear OU convolution has controlled
supremum in both coordinates. Choose r so that with conditional
probability at least one half these errors are smaller than the
crossing and speed margins. In particular
`X'=-(aX+V)` retains its sign and lower absolute bound almost
everywhere throughout each crossing window, despite velocity jumps.

The positive large-event probability is multiplied by this conditional
success probability, not reduced by an unconditional error. Restart
after the first support stage gives the full event E with probability
at least p_E>0. The horizon, rectangle, interval and speed constants
are all fixed independently of F, omega and the sufficiently small
cutoff. Variation of the prescribed flip time is handled by a family
of skeletons; no false uniform velocity closeness across different
flip times is required.

### 5. Energy is transferred to the successful passages unconditionally

For |V|<R, the full lower kernel bound gives

    Gamma_zeta(F)(X,V)
      >= lambda(R+1)^(-1-sigma)
           integral_(-1)^1 |F(X,v')-F(X,V)|^2dv'
      >= c_R |g(X)-F(X,V)|^2,

where `g(x)=(1/2)integral_(-1)^1 F(x,v')dv'`. This uses the retained
small-jump lower bound as well as the large marks. No density or
regularity of a conditional return-velocity law is assumed.

On E there is no exit before T. The sum of the two passage integrals
of |g(X_t)-F(Z_t)|^2 is bounded by the full nonnegative energy
integral. The difference from exp(i omega t)F(z_*) is bounded by the
maximal martingale error, multiplied by the fixed total duration.
Taking expectations and using e<=1 proves HEG5.2. These estimates
are unconditional; multiplying a nonnegative path integral by 1_E
can only decrease it. No jump-compensator identity is asserted under
conditioning on the future success event.

### 6. Opposite inverse crossing times force a uniform phase mismatch

On E, the speed bounds imply that each restricted passage is a
strictly monotone bi-Lipschitz map onto I. Its inverse is absolutely
continuous. Almost everywhere the forward inverse derivative is in
[1/D_0,1/d_0] and the reverse one is in
[-1/d_0,-1/D_0]. Therefore

    H=t_2-t_1,
    -2/d_0 <= H' <= -2/D_0.

Changing variables from time to x on both passages costs at most
D_0 in the lower bound. For any complex g(x), the elementary
two-point inequality
`|g-z_1|^2+|g-z_2|^2>=(1/2)|z_1-z_2|^2`
then yields HEG5.3 with factor |F(z_*)|^2.

The map H is itself bi-Lipschitz and decreasing. Its image has length
at least `L_0=2|I|/D_0`, while `dx/dh>=d_0/2`. For any interval J
of this fixed length, direct integration and optimization over its
center give

    integral_J |1-exp(i omega h)|^2 dh
      >= 2L_0-4|sin(omega L_0/2)|/omega
      =2L_0[1-|sin u|/u],  u=omega L_0/2.

Taylor's bound for 0<u<=1 gives a constant times u^2. On [1,pi],
sin(u)/u decreases; beyond pi, |sin u|/u<=1/pi. Thus the bracket
is bounded below by `c min(u^2,1)` for every u>0. Since L_0 is fixed
and positive, the resulting spatial integral is bounded below by
`c min(omega^2,1)`, uniformly for every successful path. Its interval
may have a path-dependent location, which the minimization already
covers. High-frequency resonances cannot make this integral vanish.

Combining that lower bound with P(E)>=p_E and HEG5.2 gives
`e>=c min(omega^2,1)|F(z_*)|^2`. Contact comparison now proves
HEG1.2, including the case where e is already a fixed multiple of
sup_K|F|^2. For e>=1 use boundedness. For e=0 use every positive
error and the corresponding admissible cutoff, then send that error
to zero. No exact zero truncation error is assumed.

## SOURCE_AND_HYPOTHESIS_CHECKS

The load-bearing convex selection, energy identity and inverse-time
integral are all supplied and reconstructed directly above. The OU
Lyapunov and open-ball support mechanisms agree with the previously
reviewed SCG2 and TP3 constructions; they require only local classical
tests, increment evenness, fixed full ellipticity and the actual
finite-remainder process. No stationary Holder estimate, temporal
derivative estimate, projected occupation theorem or full-target
regularity is used as a premise.

The related workspace sources were verified at the following identities:

| Source | Blob | Restricted use |
| --- | --- | --- |
| `stationary_crossing_gap.md` | `fc8c32f0e09710a61a838c2486fe350408dd276f` | SCG2 Lyapunov and higher-moment calculation; the present proof does not use its fixed-set hitting theorem |
| `temporal_profile_probe.md` | `b3f822bbc2b38a37beda157ed6cca444e0ae7c24` | TP3 OU two-jump support geometry and conditional small-noise mechanism |
| `same_kernel_coupling_bridge.md` | `8534bd3914824215dbe715243d7f41e839c21089` | SK2 actual full-baseline finite-remainder construction; no hypothetical coupling premise |

The one-dimensional geometry and single-harmonic support-function
reduction are both essential. The proof does not apply the extremal
sandwich separately to Fourier coefficients of an arbitrary periodic
profile. All stated high-frequency uniformity is confined to the
actual single-harmonic hypothesis.
