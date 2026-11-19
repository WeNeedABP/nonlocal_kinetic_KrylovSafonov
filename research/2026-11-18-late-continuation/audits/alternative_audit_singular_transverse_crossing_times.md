# Independent audit of singular actual transverse crossing times

Date: 18 November 2026 UTC. Reviewer: `/root/alternative`.
Candidate: TCS31 v1,
`notes/communication_singular_transverse_crossing_times.md`,
blob `7f2a9dfd13b21a6fe7b9cc474b0b7ceca1974c8a`.

Applicability update: I checked the narrow version-2 correction at
`d50046ea64d7bc0a0215c92f3780d1c4554818f6`. It explicitly writes
the increasing full-history sigma fields `mathcal G_n=mathcal F_(T_n)`
and distinguishes them from the scalar forecast `F_(T_n)`. This is
exactly the filtration reconstructed below; no other mathematical
statement changed. The same verdict applies to version 2. The initial
audit bytes are retained in the versions directory.

**Verdict: NO_GAP_FOUND** in the stated auxiliary construction. For each
stable order, one chosen fixed positive ellipticity ratio admits an
actual even full-row law with a positive retained transverse first-crossing
time measure carried by a set of packing dimension less than one.
The same smooth initial-position source and fixed tuple admit genuine
finite-band crossing-time densities which are not uniformly integrable.
No classical native field, complementary native colors, or target
counterexample is supplied or certified.

I read the complete candidate, LVC29
`geometry_low_dimension_ordinary_velocity_and_focal_carriers.md`
(`c95a619e834cacec42042ac15f4505fac8e18587`), its matching audit
(`42f7a9a53d82c38252f3303a9c393a7f9269c615`), and previously read the
complete OST refresh-clock proof. The points below were reconstructed
directly, including the changes from a linear forecast to a hitting-time
forecast.

## Actual nonlinear increments and full row costs

For F=t+R/v and R=-X, the kinetic material derivative is exactly zero.
With u=Rw/(r v^2) and e=rv/R, the two actual scaled changes are
-u/(1+eu) and u/(1-eu). Their distance from the ideal opposite changes
is O(e u^2), not an unrecorded drift. The uniformly p-Hölder digit
potential therefore changes by at most C e^p z^(2p) on the selected
relative annulus. The ideal negative margin is c z^p, so one fixed
small e_* preserves it at every z>=2f, including nearest-lattice ties.
The condition R>=Kr makes this uniform and keeps the actual receivers
inside the cutoff's constant velocity core.

The selected mark intervals have size comparable to r_n/R and a lower
radius comparable to f r_n/R. Their disjointness follows from fA tending
to infinity. Thus the sum of continuous nonnegative multipliers is at
most one at every sender and the full row remains between the same
lambda and one. Every multiplier is even in the original mark w.

The baseline split gives lambda (R/r_n)^sigma f^(p-sigma). The finer
marks cost (R/r_n)^sigma f^(p-2)A^(-(2-sigma)), and the coarser ones
cost (R/r_n)^sigma(fA)^(-sigma). Each is an integral over an entire
mark region, so there is no hidden number-of-bands factor. The extra
R/r_n term in the second velocity derivative is absorbed by the
displayed squared term because R/r_n is bounded below and f<1.
The bounded full receiving tail is included. The two strict inequalities
for c make the finer and coarser costs o(f^p); subsequently one fixed
lambda>0 pays the baseline. The resulting Lyapunov constants can be
chosen independently of n and of the later initial digit cutoff.

## Own retention and the position-clock relaxation

The retention J is nonincreasing and nonnegative. At a simultaneous
velocity/retention jump, its product increment is at most J times the
full actual increment of the nonnegative Phi_n, evaluated with the
pre-jump J. The extra receiving term has the favorable sign. Its
continuous finite-variation loss is favorable as well. This does not
condition the generator on a future quiet event.

Before the true wide exit, the position distance is a strictly increasing
adapted clock. Where J>0 its speed is between 3/4 and 5/4. Dividing the
full generator by that speed gives the negative coefficient in TCS25
with the correct direction; the positive error uses J_current<=J_start.
Killing at the actual wide exit only removes nonnegative weighted mass.
The integrating-factor estimate is valid in the clock stopped at the
two remaining-distance levels.

The integral between s_n=K_0 r_n^(sigma/(1+sigma)) and e_n=2Kr_n is
exactly [K_0^(1+sigma)-(2K)^(1+sigma)r_n]/(1+sigma). Thus a fixed K_0
pays the initial Lyapunov value at all sufficiently late digits. The
remaining true forecast error from e_n to the crossing costs
r_n^(-p)e_n^(p(1+1/sigma))=C r_n^(p/sigma), which can then be made
at most f^p by discarding finitely many initial digits. The terminal
own-weight comparison is in the original conditional law throughout.

## Terminal digits, conditional correlations, and dimension

At an earlier remaining-distance level R, the actual crossing or wide
exit occurs within 2R. The maximal stable increment estimate gives both
the accepted forecast moment and the loss of the Lipschitz running-max
weight. The latter loss is needed in the cross-digit approximation;
it is not omitted from TCS31.

The conditional histories at the increasing distance-level stopping
times are nested. The approximation J_(T_n)g_i(F_(T_n)) is measurable
in the later history, so its centered version pairs to zero with D_n.
The remaining error is geometric in n-i: the forecast term gives
(r_n/r_i)^b, and the retention term gives
A^(-n b/(1+sigma)), bounded by the displayed geometric estimate.
Consequently the Cesaro variance is O(1/N). Squares, Borel--Cantelli,
and bounded interpolation give the almost-sure frequency statement.

On a retained path T_n increases to the first crossing. The continuous
position crossing is predictable, and an absolutely continuous jump
compensator has no velocity jump there. Hence J_(T_n) tends to Y.
Dividing the limiting inequality by positive Y leaves the same delta;
there is no unpaid factor 1/Y in the bad-digit frequency.

A good digit permits at most 6gA+4 next symbols. The binomial entropy
count, with any delta'>delta, bounds every eventual-threshold piece's
upper box dimension by TCS34. Countable stability of packing dimension
then applies. All constants used in delta=C A^(-cp/2) can be fixed
before taking A large; the subsequent K_0 only changes the finite
starting threshold and correlation constants. The dimension choice is
therefore not circular.

## Exact law, crossing convergence, and finite-density approximations

At finite N the nonnegative residual has a globally bounded rate and
continuous sender dependence. Interlacing with the entire lambda-stable
baseline is a genuine realization. Uniform stable characteristics give
tightness. Away from X=0 the omitted compact-test generator is bounded
by C_epsilon r_N^(2-sigma). In a strip around X=0, a fixed OST refresh
partition bounds the time with active positive velocities by C_H epsilon.
This is the actual positive-band coarea estimate, with finite expected
block count; no phase density is assumed.

For passage to the limit, one can use a continuous enlargement of both
the spatial strip and active velocity band. The same fixed-refresh
argument applies to this slightly enlarged positive band. The fixed
finite generators are continuous; their uniform approximations away
from the strip and the occupation error identify the limiting Borel
generator in integrated martingale identities. The common small-mark
second-moment bound rules out a spurious diffusion. This also explains
why the apparent accumulation at X=0 does not create an unproved
martingale-selection premise.

The upper row bound and sufficiently small r0 give probability at least
3/4 of staying within 1/8 of velocity one through time 3r0. Such a path
crosses before 2r0 and has Y=1. Positive-weight crossings always lie
in a common compact interval inside (0,3r0), with a uniform positive
speed. Under joint Skorokhod convergence, the corresponding positions
converge uniformly. On a positive retained limit path, crossing time
and running-max weight are continuous functionals because of this
transversality and absence of a velocity jump at crossing. Conversely,
a subsequence with weights bounded below forces a transverse retained
limit crossing; this proves convergence also at a zero-weight limit.

For finite N the residual is confined to a finite annulus away from
zero. Its bounded finite-rate likelihood relative to the additive
lambda-stable law is valid, with no drift correction because the row
difference is even. The interlacing construction yields that same law.
Under the additive law, the smooth initial distance is independent of
the velocity path. Coarea in this distance gives an absolutely continuous
retained crossing-time law; arbitrary own retention between zero and
one only lowers its density bound. Path-law absolute continuity transfers
absolute continuity to each finite-N law. The positive singular weak
limit then rules out uniform integrability of their densities.

One notation clarification was sent to the author: use
`mathcal G_n=mathcal F_(T_n)` for the stopping histories, since the plain
letter F already denotes the nonlinear forecast. This does not affect
the proof or its quantified conclusion.
