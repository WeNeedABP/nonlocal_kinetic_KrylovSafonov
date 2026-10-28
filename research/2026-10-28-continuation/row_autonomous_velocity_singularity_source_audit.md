# Independent audit of autonomous velocity singularity with smooth space

Date: 2026-10-28. Auditor: /root/source_geometry.
Reviewed source: `row_autonomous_velocity_singularity_smooth_space.md`,
Git blob `5f78f1e140f75db3cb166590e10f0c04935012a6`.
Verdict: **NO_GAP_FOUND** in AVS1--4.

## 1. Actual-law input and independent position sampling

The full SSP source was reread. Disjoint smooth shells retain the
stable bounds, and the same resonance proof audited in HPS applies
with its strictly positive constant Q_psi(1). The finite-shell additive
stable baseline plus finite nonnegative continuous-rate correction
does realize actual paths. Uniform smooth-test generator tails and
stable tightness provide the stated limit for any fixed smooth compact
initial velocity law. This input concerns the velocity process itself.

Sampling X_0 independently of the entire velocity path and adjoining
it to the filtration does not change velocity characteristics.
Pathwise integration of cadlag V gives a continuous AC X and literal
X'=V, so the resulting coefficient is precisely k(V_(t-),w).
There is no focal change of variables or hidden time dependence.
The initial phase law is exactly the smooth product h(x)g(v).

## 2. Pure phase singularity and uniformly smooth spatial density

The null spacetime-velocity carrier supplied by HPS/SSP remains null
under periodic lifting. Its product with the position line is phase
null after countably exhausting x by bounded intervals. The entire
occupation is carried by this set, so the conclusion is pure
singularity, not only a positive singular component.

Conditioning on the entire V path gives X_t=X_0+A_t, with X_0 still
independent and of density h. Thus rho(t,x)=E h(x-A_t) is exact.
Every spatial derivative passes under expectation by the uniform
bounded derivative of h. Continuity of A and bounded convergence
give joint continuity in t,x. Since integral rho dx=1 and
rho<=||h||_infinity, the claimed finite-horizon Lp bound follows for
every finite p>=1. No moment of V or A is needed for these statements.

## 3. The receiver is an original smooth source

The proposed smooth nonzero J can be chosen on any fixed bounded
annulus and thinned from the original jumps, since J is below the
stable lower bound. The acceptance ratio lies in [0,1]; independent
marking changes no original path law. Its compensator is J(w)dw dt.

Compensation, independence of X_0, and u=V_(t-)+w give exactly

    r(t,x,u)=E[h(x-A_t)J(u-V_(t-))].

All mixed spatial/velocity derivatives are bounded as stated; their
existence follows by dominated differentiation. Its total mass is q
at each time. The receiver measure is therefore fully phase AC even
though the occupation is purely singular.

The expected marked jump count landing on the null occupation carrier
equals its AC receiver mass there and is zero. On the other hand,
the original path occupation lies in that carrier almost surely, so
any restriction to a later random time interval also lies there.
This is compatible with right continuity because the carrier is not
asserted closed. It is a concrete failure of nonzero phase-AC future
component propagation from an original AC receiver.

## 4. Scope

The example works for all stable orders and every strict ellipticity
contrast; equality lambda=Lambda is excluded. Smoothness is only
off the jump diagonal, with no uniform derivative control as w tends
to zero. It supplies no spatial immutable label and does not refute
the original classical Holder target. Its smooth spatial density is
consistent with every stated spatial-density exclusion criterion.
