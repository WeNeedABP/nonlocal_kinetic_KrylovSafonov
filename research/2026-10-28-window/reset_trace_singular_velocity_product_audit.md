# Independent audit of singular-velocity product response

Date: 2026-10-28. Reviewer: `/root/reset_trace`. Frozen source:
`counterexample_probe_singular_velocity_product_response.md`, blob
`974affb81d0c0193b63a2ccf0ba760b80d53f37b`.

Verdict: **NO_GAP_FOUND for the stated product-source estimate and the
two stationary-marginal checks**. The underlying nonkinetic stationary
construction is an inherited separately audited input. I additionally
read the complete VS1--VS3 barrier proof needed here. No correlated
actual-law response estimate follows from this audit.

The free backward profile rescales with h=|n|^(1/(sigma+1)) to h^-sigma
times the one-sided Fourier transform of
`[cos(kappa z)-1] exp[-a z^(sigma+1)/(sigma+1)]`. Its L1 and derivative
L1 bounds are respectively C min(kappa^2,1) and
C min(kappa^2,|kappa|). The integrand vanishes at both boundary points,
so one integration by parts is valid for every sigma>0. These bounds
give the profile envelope in SVP2.3, uniformly even when e dot w is
very small. For h<=m both costs are bounded by C(h/m)^2; for h>=m
the derivative cost is at most Ch/m and the direct cost at most C.
Thus the slab localization scale is min(h,m). Temporal frequency
changes only the slab center, so the all-center premise is necessary.

Squaring that profile and using the uniform slab bound gives
`C min(h,m)^-epsilon`: dyadic annuli contribute a geometric series
with ratio 2^-(2-epsilon), and distances above one contribute at most
min(h,m)^-2. Optimization over h>=1 gives exactly
`m^-min(epsilon/2,2-sigma)` after shell integration. The equality of
the two powers causes no sum and no logarithm. The torus lower
frequency bound |n|>=1 is retained and the zero mode vanishes.

The Fourier argument is legitimate with singular mu. It uses Parseval
in time and position in the Hilbert space L2(mu), and pairs each
coefficient with a uniformly bounded L2(mu) profile. It does not take
a Fourier-ray trace of an arbitrary singular measure or replace mu
by a density. Minkowski and the shell mass C m^sigma yield SVP1.2.
Finite time/space Fourier approximations converge both in L2 of the
fixed product reference and in its L1 norm; TSR's measure-source L1
endpoint ensures agreement with the causal operator on bounded sources.

For the circle source check, the wrapped comparable even kernel has
a real-increment representation obtained by multiplying the real
stable density by the bounded even periodic ratio of the circle kernel
to the wrapped stable density. The positive-power barrier from VS1
therefore applies before periodization. A periodic cutoff differs from
that power only at a fixed receiving distance from a base near its
center; the generator error is uniformly bounded because p<sigma.
Away from the center, local derivatives are uniformly bounded and
far increments have finite rate. This proves the global lower bound
`c r^-epsilon 1_(dist<=r)-C`. The bounded smooth test is valid in the
actual stationary martingale law, so stationarity gives the uniform
center interval-mass estimate. Representatives on a fixed real cell
inherit it. This use of a circle measure as a product-source marginal
does not assert a real kinetic realization of that circle process.

For the real OU check at sigma>1, let Phi(v)=sqrt(1+|v|^2).
Its collision generator is bounded above uniformly and its OU drift
is at most C-gamma Phi. Apply bounded increasing concave truncations
theta_n(Phi), with theta_n' tending to one, before taking stationary
expectations. Concavity gives
`A theta_n(Phi)<=theta_n'(Phi)(C-gamma Phi)`; Fatou yields finite
E Phi without assuming that moment initially. This argument also works
for an actual predictable kernel with a stationary velocity marginal,
by integrating the martingale identity over a fixed time interval.

For F_r(v)=sqrt(r^2+(e dot v-b)^2), convexity makes every centered
collision contribution nonnegative. Projected marks of size comparable
to r give the stated c r^(1-sigma) slab lower bound. Its stationary
identity is legitimate after the first-moment step: take bounded
theta_n(F_r) with |theta_n'|<=1 and |theta_n''|<=C/n. Their Lipschitz
and Hessian bounds give a uniform integrable collision bound for fixed
r, while their OU drifts are dominated by gamma|V|. Dominated
convergence then gives the unbounded F_r identity. The right side is
bounded by gamma E|V| independently of the slab center b, proving
epsilon=sigma-1 uniformly in direction and center.

All resulting response estimates still require a FIXED product
reference dt dx mu(dv). A slab bound for the global velocity marginal
of a correlated kinetic occupation does not supply that Parseval
structure. The free forcing response also remains distinct from a
nonlinear response about an arbitrary rough old generator. The source
states these limitations explicitly, and makes no claim resolving the
exact Holder target.
