# Whole audit of terminal spatial uniform integrability for one phase

**CANDIDATE_VERSION:** Complete `affine_phase_terminal_spatial_ui.md`,
APT1–APT4, frozen Git blob
`dbcf69f20219b9e8b8d600dc0fae00cbe2e813c9`. No source edit was made.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** The profile_reviewer worker read
and reconstructed the complete frozen APT source and its complete
all-dimensional APOD dependency. It also read the APOD audit and
reread the full FC5 vector-coupling extension. The unchanged scalar
APO, SHF, SCP, and TVB inputs had just been reviewed in the whole AHP
audit, with their hashes checked again here. The author of APT and
APOD is proof_route. Before receiving the frozen APT source, this
reviewer identified the need to justify a terminal crossing trace
rather than restrict an a.e. occupation density to a fixed-time line.
The author then supplied the already written right-time-averaging
argument in the frozen file. This prior mechanism discussion is
disclosed; this is a separate whole reconstruction, not a blind
review or formal verification.

The child worker `potential_static_check` separately read and
reconstructed complete APT1–APT4 and APOD1–APOD4 at the same frozen
hashes and reported NO_GAP_FOUND. It independently checked the
triangular extension, joint density, physical-clock occupation,
every-terminal-time averaging, last-window localization and parameter
order. It inherited project and dependency context and was told the
right-average mechanism in its assignment; this is additional complete
scrutiny with that provenance, not a blind review. It edited no files.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Every spatial dimension, every
`0<sigma<2` and fixed `0<lambda<=Lambda`, one fixed normalized affine
spacetime phase `at+b dot x`, and exactly the custom dyadic-small-jump
cutoff laws constructed in APOD. The estimate concerns terminal
spatial measures killed on exit from a fixed bounded spatial-velocity
domain, for all deterministic elapsed times `T0<=T<=1`. Its modulus
is uniform in cutoff, phase covector, logarithmic offset, coefficient,
starting time, and starting state in that domain. Dependence on T0
and the fixed domain is retained. No power modulus, uniform spatial
L-infinity bound for the full terminal family, uniform joint endpoint
density, arbitrary two-variable spacetime coefficient, or rough
limiting process is claimed. This is not an unrestricted-target
regularity result.

**VERDICT: NO_GAP_FOUND** in complete APT1–APT4 and the load-bearing
APOD interfaces.

**ISSUES:** No mathematical issue requiring a source repair was found.
Strict terminal survival and continuation of the actual law past the
observation time are essential to APT2.4; both are explicit. The
all-dimensional comparison exit is also essential, because the
triangular transport extension agrees with the actual transport only
while the perpendicular velocities remain bounded. The source
retains that exit throughout.

## Most fragile step reconstructed: every deterministic terminal time

In a fixed good band, let q denote its increasing phase clock and z
the full d-dimensional transverse coordinate. APOD provides the joint
killed endpoint kernel at each positive q, with density h_q and
projected bound `integral h_q(z,v)dv<=C_J q^(-Q_d)`, where
`Q_d=d(1+sigma)/sigma`. Killing includes both the velocity band and
the original comparison-domain exit. This killed law is a submeasure
of the extended Fourier law and hence retains its marginal bound.

A jointly measurable version of h is obtained from the Radon–Nikodym
derivative of the integrated kernel. The bound only needs to hold for
almost every `(q,z)`, since the next step is an occupation identity.
On every surviving path,

    dt = dq/|a+B V1|,                 q >= d_J t.

The affine map from `(q,z)` to elapsed physical time and position has
absolute Jacobian one. The physical occupation measure therefore has
joint density `h_q(z,v)/|a+Bv1|` on its surviving support. The pathwise
clock inequality transfers to that measure's support. Integrating in
v and using `|a+Bv1|>=d_J` gives

    rho_occupation(t,x) <= C_J d_J^(-1-Q_d) t^(-Q_d)

for almost every `(t,x)`. Translation by the initial phase and the
initial time changes no Jacobian or density constant.

This estimate alone would not justify evaluating a selected density
version on the line `t=T`. Instead, for a nonnegative continuous
compactly supported spatial g, each sample path satisfies

    1_{T<sigma_J} g(X_T)
      = lim_{h down to 0} (1/h) integral_T^(T+h)
                              1_{t<sigma_J} g(X_t) dt.

If `sigma_J>T`, strict survival persists on a path-dependent right
neighborhood and X is continuous there. If `sigma_J=T` or is smaller,
both sides are zero. Thus there is no boundary-time assumption on
the distribution of sigma_J. The averages are bounded by `||g||_inf`.
Bounded convergence, Tonelli, and the a.e. occupation bound give

    E[1_{T<sigma_J}g(X_T)]
       <= C_J d_J^(-1-Q_d) T^(-Q_d) integral g.

The actual law is defined past T with no artificial killing at T,
so the right average is legitimate even when T is the largest
observation time. Domination on nonnegative continuous compact tests
then gives domination of the terminal Radon measure on every Borel
set. This proves APT2.5 for every positive deterministic T, from every
initial state inside the band. It needs no physical-time joint
endpoint density or regularity of a0.

## Last-window reduction and uniform terminal exclusions

Let `s=T-h` with `h<=T0/2`, and let I be a band trimmed by distance
eta. On the good event in APT3.1,

    |V1,t-V1,T| <= |V_t-V_s|+|V_T-V_s| <= eta/2

throughout `[s,T]`. Since the terminal first velocity is at least
eta from the complement of J, every velocity in that window lies
strictly inside J. In particular the actual state at s lies inside
J, and strict survival through T in the original domain gives
strict survival through the two-exit band problem during this window.

The probability of violating the displayed maximal bound is at most
`C h eta^(-sigma)`, conditionally from the actual state at s. To
reconstruct this, split jumps at a fixed fraction of eta. The large
jump compensator costs `C Lambda h eta^(-sigma)`. The remaining
centered vector martingale has expected bracket at most
`C Lambda h eta^(2-sigma)`, and Doob's inequality gives the same
probability scale. Increment evenness removes every finite-annulus
drift. The globally extended law permits this estimate without
conditioning on later survival or on the endpoint velocity.

On the complementary good event, apply APT2.5 over duration h after
the genuine strong Markov restart at time s. The full conditional
band-survival event can replace the more restricted good event for
an upper bound. Multiplying by survival up to s and integrating
over the possibly singular incoming state law gives APT3.3. The
proof does not condition the dynamics backward from V_T or assume
independence of the incoming state.

The terminal velocity slab estimate uses the fixed actual constants
`lambda/2,Lambda`. Uniformly for `T>=T0`, it gives
`C_T0 epsilon^(sigma alpha)` for any deterministic scalar velocity
slab center. On terminal survival the velocities have size at most
R. If the resonance strip meets that region, the unit-covector
condition implies

    1 <= |a|+B <= r+(R+1)B,

so `B>=3/[4(R+1)]` for `r<=1/4`. Its velocity width is O_R(r).
Otherwise the resonance event is empty. This handles B approaching
zero without a nonstructural lower bound on B.

Away from resonance only `N_r<=C(1+|log r|)` geometric bands meet
the terminal velocity region. Their full denominator range is in
`[r/2,2(1+R)]`, uniformly over the logarithmic offset. Removing
eta-layers at their endpoints costs `C_T0 N_r eta^kappa`. Exact
endpoint hyperplanes have zero terminal mass by the same slab
bound, so open versus closed layer conventions do not leave an
uncontrolled set.

Each remaining inner band has the uniform band-density constant
provided by APOD, and summing APT3.3 gives exactly APT4.2. The
parameter order is valid: first r pays resonance; then eta pays
the finitely many boundary layers; then h pays the forward maximal
error and is chosen at most T0/2; finally receiving volume pays
`N_r C_r h^(-Q_d)|E|`. The cutoff coefficient and actual law remain
fixed throughout. Taking the infimum of these increasing affine
volume bounds and the bound one gives a nondecreasing vanishing
modulus. For `b=0`, the constant-small-jump homogeneous Fourier
estimate gives the stronger stated density bound directly.

The resulting uniform small-set estimate is precisely uniform
integrability of this family of terminal spatial densities. Each
measure has mass at most one, and the zero-volume case gives
absolute continuity. No uniform bound on the complete joint law
or on the full spatial density is inferred from the bandwise bound.

## The all-dimensional dependency reconstructed

The actual stable-vector/finite-proposal construction and positive
clock of scalar APO extend verbatim. The baseline a0 stays in
`[lambda/2,lambda]`; the residual acceptance threshold is nonnegative
and bounded. It follows from the explicit recursion, rather than a
limit or a martingale-problem uniqueness premise, that the law has
the asserted characteristics and actual strong Markov restarts.

For a global bi-Lipschitz homeomorphism F in APOD2, the steering
points `F^(-1)(F(v0)+/-pi e)` exist and their displacements have the
uniform bounds `pi/M<=|A_pm|<=pi/m`. The same two jumps give the exact
opposite accumulated vector phases. The conditioned small-noise
argument uses the vector martingale bracket, and FC5 supplies
Euclidean meeting and maximum estimates with deterministic common
additive excess kept synchronous. Equality of the terminal velocities
therefore cancels every bounded complex terminal test. Rescaling F
preserves both bi-Lipschitz constants exactly. Fourier inversion
gives exponent Q_d, and the unchanged disintegration/last-proposed-
time argument gives joint density. These steps use no velocity
first moment.

The specific global extension in APOD3 was checked directly. The
first component is strictly monotone and onto with absolute slope
between `D_J^(-2)` and `d_J^(-2)`. The constant continuation of
`q0=1/|a+Bv1|` is bounded and Lipschitz. Each perpendicular component

    v_j + (q0(v1)-1) chi(v_j)

has, for fixed v1, derivative between
`min(1,D_J^(-1))` and `max(1,d_J^(-1))`, and is onto because it
differs from v_j by a bounded function. Solve the first component
for v1, then each perpendicular component. The inequalities in
APOD3.4 give a global inverse Lipschitz constant, not merely a
nonzero local Jacobian. Direct component bounds give the forward
Lipschitz constant. Neither bound depends on the length or location
of a band when B is small.

This extension equals the true rotated drift only while
`v1 in J` and `|v_j|<=R` for j>=2. Killing at both the band exit
and the original domain exit preserves this equality. Until those
exits the band-clock ratio to operational time is the exact constant
`1/c_J`, so the killed law agrees with the constructed Fourier law.
The density bound is inherited by submeasure domination. APT retains
both exits and thus uses exactly the scope that this argument proves.

The remaining APOD occupation proof also checks: first-component
excursions are controlled by the vector small-jump bracket; scalar
velocity slabs control resonance and band boundaries; the full
transverse density integrates over the entire rotated spacetime
volume; countable band excursions give qualitative joint occupation
AC. The unit-Jacobian map and the positive physical-clock weight used
anew in APT2 are exactly those of this construction.

## Source and hypothesis checks

The actual bytes were checked against these Git blobs:

| Dependency | Frozen blob | Interface |
| --- | --- | --- |
| affine_phase_occupation_all_dimensions.md | e7a88741b6391056a79111948bcbe9cafe9cc1c4 | Whole APOD1–APOD4 reconstructed |
| affine_phase_occupation_all_dimensions_audit.md | abfe405c531b11cc48cf560e50499221f6bd9f06 | Prior whole review, with shared derivation disclosed |
| affine_phase_occupation.md | 71593f11664fcca8abe8ee32dc977b33d26ca108 | Whole scalar actual-law, Fourier and band construction just reviewed |
| spatially_homogeneous_fourier.md | e9de79a9fab9997e16dfa03e76c0e0ac93eed51e | Fourier cancellation and homogeneous special case |
| scalar_coupling_probe.md | 45292c4a2feb92d0188446803beb88193493c48b | Explicit coupling and common additive excess |
| focusing_coupling_probe.md | d23a8fa861a6001693c303b3f300c2a46d23c454 | FC5 vector construction and norm estimates |
| terminal_velocity_barrier.md | 46ebd30b42b974c06cb65a1b933ec09c62d2e3bf | TVB1–TVB2 actual-law terminal slabs |

The source is a one-phase proper-subclass result for a specifically
constructed cutoff family. The full-class focusing examples have
different coefficient dependence, and this verdict neither contradicts
them nor resolves the unrestricted target. Section 9 of the research
procedure is unchanged at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.
