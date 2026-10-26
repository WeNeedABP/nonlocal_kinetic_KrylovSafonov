# Audit of sharp annular-spectrum amplitude suppression

Date: 2026-10-26. Reviewer: `/root/independent_route`.

CANDIDATE_VERSION: `annular_spatial_spectrum_20261026.md`, complete
ASS1--9, initial Git blob `3635220bd0d78b3eb4457451ad5645af5ae67e50`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate research worker in this run.
I did not author the spectral theorem, the single-mode argument, or its
primary regularity source. I read the entire frozen candidate, checked
the sharpness construction FTA5 directly, and independently opened the
primary Chang Lara--Davila PDF. I reconstructed the weighted maximum,
cutoff, source normalization, low patch, conditional support event and
stopped contradiction. This is written model scrutiny, not formal
verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: The precise periodic finite-polynomial
statement ASS1.1--2, with arbitrary finite mode count and a fixed annular
ratio B. This permits the full target kernel class but adds a hypothesis
on the solution. It is not a theorem for filtered pieces of an arbitrary
solution and is not the unrestricted target. The separate whole-space
extension sentence in the initial version is discussed below.

VERDICT: **NO_GAP_FOUND** for the stated periodic finite-polynomial
theorem and its sharp exponent. The extra whole-space extension is
**UNVERIFIED** by this proof and is excluded from this verdict.

ISSUES: ASS1's initial extra assertion that the same proof applies directly
to general bounded whole-space annular-spectrum functions needs another
argument or removal. The present maximum uses a compact period cell to
obtain continuity of m(t,v), attainment in x, and uniform classical test
bounds across all spatial positions. Those steps do not follow directly
from bounded whole-space spectrum and local classical regularity. This
does not affect the periodic theorem. The author was notified during
review; any revised version is recorded in an addendum below.

## 1. Primary regularity input and application

SOURCE_AND_HYPOTHESIS_CHECKS: Independently inspected
<https://arxiv.org/pdf/1109.3247>, version 2 dated 16 May 2012, Section
2.3 on printed page 5, the weighted-time topology in Section 2.2, and
Theorem 5.1 on printed pages 26--27. The theorem accepts the two
parabolic viscosity extremal inequalities on B_2 times (-1,0], with
bounded source, local supremum and continuous weighted L1 tail. It
returns an interior spatial Holder estimate including the final time.
Its even kernel interval is [(2-sigma)/Lambda_p,(2-sigma)Lambda_p]
times the stable power. Taking

    Lambda_p=max{1,Lambda/(2-sigma),(2-sigma)/lambda}

contains the target interval; the wider upper/lower extremals preserve
the required inequality directions. Choose its order threshold sigma/2.
The time shift from [-3,-2] to [-1,0] is exact. For each fixed y, the
compactly supported classical u_n is continuous in weighted L1 by
dominated convergence; its global bound gives a uniform weighted norm.
The bounded w dot grad_y u_n is part of the source. Classical
inequalities imply the required viscosity inequalities by positivity
of the kernels at contacts. No coefficient continuity or narrower kernel
regularity class is being imported. This verifies the claimed uniform
velocity estimate at time -2.

## 2. Spectral localization and the low point

The spatial Bernstein estimate follows directly by choosing a Schwartz
convolution whose transform is one on the frequency ball of radius B.
For a finite trigonometric polynomial the convolution identity is checked
term by term; its derivative is bounded by the L1 norm of the Schwartz
derivative times the global supremum. No constant depends on period or
mode count. The convention with frequencies 2pi n/P is preserved by
the physical scaling r^(1+sigma)=K^(-1).

For the nonnegative low-frequency test phi, squaring the inverse transform
of a real even compact Fourier bump gives a nonnegative Schwartz function.
Its normalized integral is one and its Fourier support is below 1/2.
It annihilates every frequency in the annulus [1,B]. If u>1/4 throughout
the stated ball while |u|<=5/4 globally, the convolution at its center
is bounded below by (1/4)(7/8)-(5/4)(1/8)=1/16, a contradiction.
Thus the low point is at a uniformly bounded spatial distance, independent
of the period. The uniform spatial gradient and the verified velocity
Holder estimate extend it to a fixed open position/velocity patch.

## 3. Periodic extension and essential bounds

The fundamental cube has circumradius at most 1/2, strictly inside B_1.
Since the polynomial and its local derivatives are periodic, its
coefficient-free extremal inequalities extend from this cube to every
spatial translate. The original kernel need not be periodic. Fubini
handles the almost-everywhere source inequalities on the cube and its
countably many translates.

Interior continuity gives the essential amplitude bound pointwise in
the classical region. Exterior clipping can break the annular spectrum
on exceptional exterior fibers, but this is harmless here: the subsequent
velocity cutoff uses only receiving velocities strictly inside the
original classical region, where the original polynomial is unchanged.
The exterior values are used only for the separated-tail estimate and
can be clipped there as described. No frequency assertion for clipped
exterior fibers is needed.

For the finite polynomial, the global spatial supremum at an interior
(t,v) is a maximum over one compact cell, and depends continuously on
(t,v). The bound m<=1 makes t(1-|v|)^sigma m tend uniformly to zero at
the initial time and velocity boundary. The weighted maximum is therefore
attained at an interior velocity and positive time below the chosen cap.

## 4. Weighted maximum and distant velocity cutoff

MOST_FRAGILE_STEP_RECONSTRUCTED: Write A=t d^sigma b and e=r^sigma/A.
The assumed failure gives e->0. Since d,b,t<=1,

    r^sigma/t=e d^sigma b<=e,
    r^sigma/b=e t d^sigma<=e.

With eta=e^(1/(2sigma)), rho=eta d and R_n=rho/r,

    R_n^sigma=1/(sqrt(e) t b)->infinity.

Thus the rescaled interval [-3,0] lies at positive original times, and
the velocity cutoff remains in an interior physical ball about v_n.
Weighted maximality gives the precise factor
(1-3e)^(-1)(1-eta)^(-sigma), which tends to one. This is a global bound
for u_n, even though the uncut rescaled g_n may have supremum 1/b.

At a fixed source radius R, the cutoff is eventually one on B_(2R).
The removed receiving values are then separated by a constant multiple
of R_n from the source. Their contribution to either extremal comparison
has size at most

    C/(b R_n^sigma)=C r^sigma/(b rho^sigma)
                   =C sqrt(e) t<=C sqrt(e).

The scaled original source is at most r^sigma/b<=e. Both errors vanish
with structural constants. After cutoff every receiving value is from
the original classical interior. Compact derivative bounds and dominated
convergence make the extremal operators continuous; the almost-everywhere
inequalities therefore extend to every rescaled source point. For each
fixed n, periodicity gives the uniform bounds in y needed later to choose
a single microscopic replacement parameter. No uniform-in-n Hessian
bound is asserted.

## 5. Actual support with all small jumps retained

The three ideal increments are b, c-b and -c, with b=L e_1 and
c=-b-2y_*. Their magnitudes lie in one compact annulus bounded away from
zero uniformly for |y_*|<=R_phi. The ideal velocity is b for duration
1/2 and c for duration 1/2, so backward integrated displacement is
-(b+c)/2=y_* and final velocity is zero. Small fixed windows for the
three times and marks preserve strict terminal margins; one fixed large
velocity ball contains the entire ideal path and these perturbations.

For a cutoff smaller than r_0, resplit the actual construction into upper
Poisson proposals above r_0, and the independent driving measures below
r_0. Require exactly the three prescribed large proposals, acceptance
marks no larger than lambda/Lambda, and no other large proposal before
time two. This has a structural positive probability, uniform in the
smaller microscopic cutoff and the measurable coefficient. Each prescribed
proposal is accepted for every current state.

Conditioning on the COMPLETE large proposal configuration fixes those
future deterministic update times but reveals no small driving noise.
The small acceptance rule remains predictable in the resulting small-noise
filtration. Evenness cancels its annular compensation drift at every
state, including after the fixed large updates. Its conditional bracket
is bounded by C Lambda r_0^(2-sigma), so Doob's inequality makes the
entire small velocity perturbation, and hence its position integral,
fit the margins with probability at least 1/2 for sufficiently small
fixed r_0. This does not discard any small jumps or condition on a
future accepted-jump event. Multiplying the two probabilities proves
the required uniform positive support probability.

## 6. Selected-kernel comparison and sharpness

Choosing Lambda on positive centered second differences and lambda on
negative ones realizes the upper extremal. It is an even Borel coefficient.
Replacing it below a sufficiently small zeta_n by lambda leaves the
original ellipticity constants and changes its action on this individual
classical test uniformly by at most 1/n on the comparison region. The
full additive stable baseline plus finite residual proposals gives the
actual process. The backwards generator inequality has the correct sign:
partial_s u+w dot grad_y u<=L u+E implies
(-partial_s-w dot grad_y+L)u>=-E. Thus the stopped formula gives the
displayed upper bound for the initial value one.

The test has compact velocity support and global periodic spatial
derivative bounds for each n. Exit overshoots retain their actual test
value. There is no spatial exit because the extremal inequalities have
already been extended periodically. On the support event the endpoint
lies in the low patch and the velocity path never reaches the stopping
radius. Elsewhere the global upper bound 1+omega_n applies. The final
strict contradiction follows from fixed p_*>0 and errors tending to zero.

FTA5's sharp example is checked directly: take
f_K=K^(-sigma/(1+sigma)) cos(Kx_1) psi(v K^(1/(1+sigma)))
with fixed compact smooth psi(0)=1 and the constant lambda-stable kernel.
Both transport and collision sources are uniformly bounded by scaling.
Choose P=2pi/K (and large K), so the example satisfies the periodic
annular hypothesis with modes plus/minus e_1 and B>=1. Its value at v=0
is exactly K^(-sigma/(1+sigma)); hence no larger uniform amplitude power
can hold. This sharpness does not refute a smaller target Holder exponent.

The commutator warning in ASS9 is correct: multiplying an arbitrary
solution by a spatial Fourier filter does not preserve these extremal
inequalities, since coefficient variation has no spatial modulus and
the small velocity-increment integral is not bounded by the amplitude
alone. The reviewed result remains a proper solution-spectrum subclass.

## Addendum: revised scope and spectral representative repair

ADDITIONAL_CANDIDATE_VERSION: revised complete source Git blob
`dfbb04e4c6c83538cfbe0b783270757d72ee10a2`, inspected after the initial
review above.

ADDITIONAL_VERDICT: **NO_GAP_FOUND** in the complete revised statement
and proof. ASS1 now expressly excludes the unproved nonperiodic extension.
The only scope issue identified above has therefore been removed.

The revised representative repair sets all Fourier coefficients to zero
on the exceptional exterior (t,v) set. For almost every (t,v), spatial
continuity of the polynomial and the essential bound give the amplitude
bound at every x; its failure set is therefore null in (t,v). Zeroing
that entire exceptional fiber preserves the finite annular spectrum and
periodicity. Interior fibers are unchanged by their classical continuity.
Fubini again preserves the collision equation at almost every source,
so this clarification is valid and stronger than the ordinary clipping
repair discussed in the initial review. The correction from periods to
phases in the Galilean rescaling is also accurate; spatial periods remain
fixed for each rescaled polynomial. The main derivations and primary-source
hypothesis checks above apply without change.
