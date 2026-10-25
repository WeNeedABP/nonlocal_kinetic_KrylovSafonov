# Whole-note audit of the linear small-clock baseline bridge

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for LTB1--7 in their stated auxiliary scope.
This is an independent LLM mathematical review, not formal verification
or external expert certification. Projected spatial uniform integrability
and the original unrestricted Holder estimate remain unresolved.

## LTA1. Frozen sources and provenance

I read the whole candidate `linear_tail_baseline_bridge_20261025b.md`,
Git blob `7aa3f460d998b45104addb522d2fe085391c19ee`. I also read and
independently audited its entire dependency TTC1--7 in
`tail_transport_coupling_20261025b.md`, blob
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`; that review is
`tail_transport_coupling_audit_20261025b.md`, blob
`e771cc99a587661a58a302eee1c1335393f34a98`.

The exact original target in checkpoint.md was read in the earlier FRS
audit. The small-clock linear-baseline idea was described by the author
before the present candidate was read. I reconstructed the actual
baseline/interlacing construction, density argument, and conditional
product structure independently. I sent one explanatory comment about
conditioning on the full finite large-clock schedule in LTB4; no candidate
change was needed for the verdict. I did not modify the candidate.

## LTA2. LTB1: an actual process, not just a formal generator

The proposed slope b=lambda^(1/sigma) lies between TTC's l and L, since
`l=b lambda/Lambda<=b` and
`L=Lambda^(1/sigma)Lambda/lambda>=b`. For q<a the joint increment is a
centered normal vector with covariance b^2 q I_N. Its mixture is a valid
additive Levy measure. In fact its full second moment is finite:

    integral |J|^2 M_small(dJ)
      =c_sigma N b^2 integral_0^a q^(-sigma/2)dq<infinity.

The baseline has zero symmetric drift and a cadlag nonexplosive version.
Its characteristic exponent has no Gaussian part; it is the additive
pure-jump process defined by this mixture.

The q>=a events have finite state-independent rate. Start with the
additive baseline, evolve kinetic positions by integrating velocities,
and perform the state-dependent tail-map update at each successive large
clock event. Each update uses only the pre-event state and independent
fresh marks. This finite recursion constructs the process for Borel state
rules without needing continuity of those rules. Every finite-horizon
sample path stays finite: the baseline is bounded on that horizon and
there are only finitely many finite updates. Bounded smooth-test Dynkin
formulas follow from the additive Levy formula plus these finite updates.

No absolute first moment of the Levy measure near zero is needed. The
zero drift assertion is with the usual symmetric compensation, as the
candidate states. This construction repairs the pure finite-clock
model's no-jump atom without pretending to construct the unmodified
measurable target kernel directly.

## LTA3. LTB2--3: exact scalar kernels and consistency

For k=(1+sigma)/2, substitution u=r^2/(2q) in the Gaussian mixture gives
`j_a(r)/j(r)=F_sigma(r^2/(2a))`. The tail-map contribution is consequently
the first term of LTB2.1. Scaling the linear map by b gives full marginal
density b^sigma j(w)=lambda j(w), so its q<a portion is exactly the
second term of LTB2.1. The displayed scalar kernel is therefore correct.

Its upper bound is at most `(Lambda+lambda)j<=2Lambda j`. If
`|w|<=b sqrt(a)`, the second term is at least
`lambda[1-F_sigma(1/2)]j`. If `|w|>=b sqrt(a)`, tail comparison implies
`|T_i^(-1)(w)|>=|w|/Lambda^(1/sigma)`, so the first term has the lower
bound in LTB2.2. Both constants are positive and independent of a and of
the state. The candidate correctly allows the structural ellipticity
constants to change.

Only q<a differs from the prescribed target generator. At fixed q,
centered Taylor expansion bounds the two relevant averaged increments by
their respective second moments b^2q and L^2q. Integrating q^(-sigma/2)
gives LTB3.1, uniformly in the state and without comparing coefficients
at different states. For locally C2 classical tests, take a fixed smaller
velocity neighborhood, use the local second derivative there, and bound
the complementary Gaussian tail using the bounded exterior values.
This proves the asserted compact-uniform error tending to zero.

These are actual approximating generators and a direct classical-test
consistency statement. Passing a merely measurable generator through a
weak limit is not used or required for this particular interface.

## LTA4. LTB4: kinetic density and essential-source admissibility

The full q mixture has scalar exponent a positive constant times
`|eta|^sigma`. Deleting q>=a changes that exponent by at most
`c_sigma integral_a^infinity q^(-1-sigma/2)dq`. This proves LTB4.1.
For an additive kinetic increment the joint characteristic exponent is

    integral_0^t psi_a(eta+r xi)dr.

After r=t u, the compactness argument on
`|A|^sigma+|B|^sigma=1` proves LTB4.2: a nonzero affine function cannot
vanish almost everywhere on [0,1]. It is valid for all 0<sigma<2 and
also for vector A,B in the N-coordinate version. Therefore the absolute
characteristic function is bounded by a finite a,t-dependent multiple of

    exp(-c[t|eta|^sigma+t^(1+sigma)|xi|^sigma]).

It is integrable against every polynomial. Fourier inversion gives a
bounded C-infinity kinetic density at every positive elapsed time. The
constant need not be uniform in a or in very short elapsed times.

To make the last-large-event argument fully explicit, condition first
on the complete finite q>=a clock schedule up to a fixed t. Its last
event time s<t is then deterministic under the conditioning; if there
is no event use s=0. Also condition on the state/history through s.
The baseline increments on (s,t] are independent of this history and
of the large-clock schedule. With no further large update, the final
state is a deterministic kinetic shift plus an additive kinetic increment
of positive duration t-s. Its conditional law has a density. Integrating
these conditional laws proves fixed-t absolute continuity from every
initial law. This is the content of the candidate's last-event argument;
it does not require treating a last-event time as a stopping time.

Fubini gives spacetime occupation absolute continuity. A stopped or
killed occupation measure is dominated by the unrestricted nonnegative
occupation measure, so it has the same null-set property. This justifies
the claimed qualitative essential-source admissibility. It is not a
uniform modulus over small sets, and it is not a claim about arbitrary
stopping-time terminal densities.

## LTA5. LTB5: uniform all-power inverse moments and crossing storage

At every q, the frozen map is either the original T_i or b times the
identity, and in both cases its derivative lies in [l,L]. Every step of
the TTC heat-martingale calculation therefore applies with the same
constants, now over the entire q range. The annulus
`[R_epsilon^2/N,2R_epsilon^2/N]` is always present, irrespective of a.
This proves LTB5.1 for every epsilon>0 with no Na restriction.

For each fixed epsilon the test is bounded and its jump generator is
well defined and bounded uniformly over the state. Actual-process
Dynkin and Jensen give the scalar inverse-moment differential inequality.
Monotone convergence as epsilon decreases proves LTB5.2 at every positive
deterministic time, uniformly in a and the initial law.

The same scale-by-scale argument also supplies the TTC5 angular generator
bound, because the beta+2 interpolation supermartingale remains valid.
The nonnegative storage, exact negative kinetic crossing derivative,
localization, and common stopping argument are unchanged. At fixed a,
one may now send epsilon to zero in both favorable nonnegative integrals.
The zero-spread set has zero time-probability measure by the inverse
moment estimate; the regularized trace has numerator zero there. No
terminal stopping-time moment or velocity moment is introduced.

These results concern the simultaneous-jump coupling. They do not transfer
to an unconditionally independent product law merely because the scalar
generators are the same.

## LTA6. LTB6: conditional iid with infinitely many small clock events

There is a particularly direct realization of the candidate's series.
Given the common q clock define

    S_small(t)=sum_{event time<=t, q<a} q.

On every bounded interval this is finite almost surely, since
`integral_0^a q nu(dq)<infinity`. Take independent standard Brownian
motions W_i, independent of the clock and initial states. The coordinate
baselines may be realized as

    L_i(t)=b W_i(S_small(t)).

Conditional on the entire clock, these are independent identically
distributed paths and their jump increments have the required independent
Gaussian laws with variances b^2q. Equivalently, the Gaussian mark series
converges conditionally in L2; Doob's inequality controls the uniform
finite-horizon error of small-q tails by a constant times their summed q
mass. This gives the same cadlag baseline construction even where the
series is not absolutely summable.

There are only finitely many q>=a updates. Conditional on the clock, each
coordinate path is obtained by the same own-state recursion using its
own iid initial state, independent baseline path, and independent large
Gaussian marks. Thus the complete paths are conditionally iid. This
uses independence of the fresh driving noise from the initial states,
as in the explicit marked-process construction.

The conditional-product identity and Jensen inequality TTC6.1 now apply
directly to these actual processes and give LTB6.1. Full-configuration
coefficient rules or arbitrary common killing would lose this inference;
the candidate explicitly excludes them from the conditional-iid claim.
Identical own-path cemetery killing preserves it.

## LTA7. Scope of the verdict

The baseline repair supplies actual globally defined approximants with
structural scalar ellipticity, direct classical-test consistency,
qualitative spacetime absolute continuity, and uniform unregularized
all-power inverse-spread/crossing bounds for the chosen joint coupling.
It also preserves the required own-state conditional-iid Jensen relation.
These claims are supported by the constructions and calculations above.

No all-particle spatial-cluster estimate at the required exponent has
been derived here. Qualitative absolute continuity and arbitrary inverse
velocity-spread powers do not themselves provide a uniform projected
occupation modulus or the original Holder conclusion. LTB7 retains that
central obligation explicitly, so the stated auxiliary scope is sound.
