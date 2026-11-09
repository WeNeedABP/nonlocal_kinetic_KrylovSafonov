# Root audit of the periodic actual-source resolvent test

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: PSR, `notes/periodic_actual_source_second_resolvent_test.md`,
blob `8f917f560f1fcf41b868c7738746a5b7e46fce31`.

Verdict: **CHECKED as a uniform smooth copied-test obstruction on genuine
kinetic source laws.** The current optimal posterior and the native
folded-field package are not covered by this verdict.

For `A=-(-Delta)^(sigma/2)` on the periodic velocity coordinate,
`T=q^(-1)-A` is positive self-adjoint. Writing `u=T^(-1)1` gives
`Rq=u` and `mean(Ru)=mean(u^2/q)`. Pairing the defining equation
with `u` yields `mean((R-Id)Rq)=mean(uAu)<0`. Strictness follows
because a constant `u` would force `q` constant. Thus the sign does
not depend on the displayed small-amplitude expansion or on numerical
quadrature.

The physical normalization `h=e^sigma/c_sigma` makes the Bloch
resolvent exactly `(Id-q A_delta)^(-1)`, where `delta=e xi`.
The identity `(R_delta-Id)1=-|delta|^sigma R_delta q` and one further
resolvent application prove PSR10. Positivity of `q^(-1)-A_delta`
and its Fourier elliptic estimate give uniform inverse bounds and
the stated periodic `L^2` convergence. This works also for orders
at or below one. Transport vanishes on the chosen velocity-only
test; the underlying process still has `X'=V` and its full jump tail.

The product receiver permits the exact periodization in PSR11. The
translated Riemann-sum error is bounded by `C e ||f'||_1`, uniformly
in the periodic coordinate; uniform `L^2` control of the microfactor
therefore suffices. The positive Fourier transform of the Student
receiver follows from its positive Gaussian-mixture representation.
A smooth compact receiver works at a sufficiently small nonzero
frequency by continuity of its Fourier transform at zero.

The fixed compact incoming multiplier is a genuine subkernel for all
rows. Its original first-event survival is retained. The stable upper
maximal bound and the finite source rate give a positive birth mass on
one fixed strip. Consequently the nonzero velocity average survives
integration against the ACTUAL birth intensity, without needing that
intensity to converge.

For the complete cap, exponential and gamma-two survival probabilities
bound precisely the omitted uncapped contributions. Both vanish after
division by `h` on a buffered strip. With a smooth interior time cutoff,
the first Taylor term is `2h chi' R_h^2(R_h-Id)phi`; the bounded Bloch
resolvent gives `(R_h-Id)phi=O(h)`. The second Taylor remainder is
also `O(h^2)`. Thus the effect persists away from every source endpoint.

There is also a useful signed corollary. The COMPLETE resolvent and
the copy preserve constants, so replacing `psi` by `1-psi` reverses
`B(R_h-Id)^2 C psi/h` exactly. Both tests are bounded smooth squared
losses for the constant tag with their specified nonoptimal estimators.
Either sign is therefore possible in that generic test class; a
one-sided repair cannot follow merely from smoothness and source-time
regularity. No such corollary is asserted for the current Bayes loss.
