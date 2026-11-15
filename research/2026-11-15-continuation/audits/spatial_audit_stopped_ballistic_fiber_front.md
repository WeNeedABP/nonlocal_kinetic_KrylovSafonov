# Independent audit: stopped ballistic-front fiber obstruction

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/alternate_stopped_ballistic_front_forbids_uniform_fiber_dispersion.md,
SFD version 1, exact Git blob 1a00a6fa40c5df27f821ec3cc1ea8b1f99b0f178.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read the whole frozen candidate and reconstructed
the stable small-ball event, killed positive-part identity, weighted-fiber
conversion, and local variance conclusion. The worker also read the exact
NLA1/NLA3 and GSM3 passages used to distinguish the current native
unstopped population. This is a written audit, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Failure of a uniform conditional slab deficit and of a positive essential
infimum of fiber variance for the specified velocity-stopped stable law.
The current native original population is not that stopped population.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope.

ISSUES:
No correction requested. For the local assertion one may fix a single
open spacetime box containing the front segment and the union of the
wedges for the small r,eta used in the variance conclusion. Translating
the source and taking a sufficiently short old observation strip puts
that entire set inside a specified interior spatial interval.

## 1. The stopped law remains an actual full-tail law

The underlying process has the full constant symmetric stable kernel.
The velocity stop is an observable stopping time of that process; it
does not remove any mark from its dynamics or replace its overshoot.
The source is the original product source even though starting velocities
outside the stopping interval contribute zero positive-time occupation.

Before the stop |V|<R, so the position is continuously transported with
bounded derivative. The killed continuity identity has the negative
measure at the true exit position. A velocity exit jump does not move X.
Both signs in SFD1 and the finite moment scope are therefore correct.

## 2. Positive mass arbitrarily close to the maximal front

For a constant stable Levy process, the disjoint small/big mark pieces
are independent. Pick a small cutoff delta so that the small compensated
martingale has maximal fluctuation less than a with probability at least
one half, using its finite variance C t delta^(2-sigma). Independently,
the finite big-mark Poisson process has no marks with a strictly positive
probability. Their intersection proves the required small-ball event
under the original complete law.

The initial uniform position and positive Student velocity density assign
positive probability to the chosen intervals near x_+ and below R. Taking
the small-ball radius smaller than both their velocity safety margins
keeps the path strictly below R and within the desired distance of
x_++Rt. Thus the claimed front mass is positive at each fixed t>0;
no uniform lower bound for that small probability is asserted or needed.

## 3. Ground conversion and support propagation

If A={V<R-r}, weighted fiber mass at least eta implies

    g_+ P(A | t,x,survival) >= E[g 1_A | t,x,survival]
       >= eta E[g | t,x,survival] >= eta g_-.

Since all surviving velocities are below R, their unweighted mean is
at most R-r eta g_-/g_+. This verifies SFD5 and shows that no weighted
mean was substituted into the ordinary continuity current.

For ell(t)=F(a)+c(t-a), the absolutely continuous chain rule gives the
positive-part drift (V-c)1_(X>ell). Killing at tau subtracts the positive
part evaluated at the true exit time and position. The initial term is
zero. All pre-exit position and velocity values lie in a bounded region
on the fixed strip, so expectations and time integrals are legitimate.
The level set X=ell causes no extra local-time term because X-ell is
absolutely continuous. This proves SFD6 with the displayed exit sign.

Under the hypothesized conditional mean bound the drift integral is
nonpositive, as is the exit term. Nonnegativity of the left side then
forces the slower support front. The original stable small-ball event
puts positive mass strictly between this front and F(t), giving the
contradiction. Hence the slab deficit fails on a positive occupation
set for every fixed r and eta, proving the essential-supremum statement.

If a fiber gives mass at least 1-eta to [R-r,R+r], its bounded surviving
velocities imply Var(V)<=E(V-R)^2<=r^2+4R^2 eta. Letting r,eta be small
gives arbitrarily small variance on positive occupation sets, with no
claim about the sizes of those sets.

## 4. Exact native-law distinction

NLA v2 at a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 states in NLA1 that
the first-source continuation contains every later jump, imposes no
receiver cutoff and conditions on no later survival. NLA9 explicitly
holds on the complete unstopped natural law; its whole-prefix change
of measure retains the original paths and paid exits. GSM v2 at
56bc611c05c4d75045a0b37a1f0ff2e354fced1a, Section 3, continues the
actual process globally after the proof stop and pays the bounded field
error by the gray/box exit probabilities. These exact passages agree
with SFD's Section 4.

Therefore the candidate correctly does not apply the ballistic-front
contradiction to the current complete M_t. Such an application would
be invalid because the conservative law has no fixed finite velocity
front. The result only rules out an unconditional uniform dispersion
assertion for arbitrary stopped populations.
