# Independent audit of the freely transported fan endpoint counterexample

Date: 2026-11-18 UTC. Reviewer: /root/communication.
Source: FVK31 v1,
\`notes/alternative_velocity_marginal_endpoint_counterexample.md\`,
Git blob \`9682b58c2b28279eb5a478b70cda357ca2b556e7\`.

**Verdict: NO_GAP_FOUND in the stated artificial-source vector endpoint
counterexample.** The source is not an original stable-comparable
occupation. This audit does not establish a target counterexample.

## Reconstructed calculations

Write the initial coordinates as \(a=X_0\) and \(z=V_0-X_0\).
Free transport gives \(X_t=(1+t)a+tz\), \(V_t=a+z\), with Jacobian
one. This proves the probability normalization, the transport equation,
the two compact marginal formulas, and
\[
 \widehat f_\delta(t,\xi,\eta)
 =\widehat\rho((1+t)\xi+\eta)\widehat g(\delta(t\xi+\eta)).
\]
The source multiplier is exactly \(\cos(n_j a)\), so it shifts only
the first Fourier argument. In the forward kinetic Duhamel formula,
the source point is \((t-s,\xi,\eta+s\xi)\). Both factors are independent
of \(s\), with arguments \((1+t)\xi+\eta\pm n_j\) and
\(\delta(t\xi+\eta)\). Thus FVK10 retains the full receiving-velocity
semigroup and has the stated \(1/(4\pi)\) normalization.

For a positive-frequency peak put
\[
 q=(1+t)\xi-n_j,\qquad M_j=n_j^{1/(1+\sigma)},\qquad
 s=M_j^{-\sigma}\tau,\quad w=M_j^{-1}b.
\]
For bounded \(q,\eta\) and \(t\in[1,2]\),
\(\xi/M_j^{1+\sigma}\to(1+t)^{-1}\) uniformly. The scaled damping
is the integral of
\(\lvert\eta/M_j+\tau\xi/M_j^{1+\sigma}\rvert^\sigma\).
Its large-\(\tau\) tail is uniformly integrable because the limiting
frequency stays in \([1/3,1/2]\). The annular mark integral is finite.
This proves the uniform kernel limit FVK12. The negative peak gives
the same limit by evenness.

The uniform bound FVK7, inherited from the separately audited KWC31
operator calculation, majorizes each translated output Fourier peak
by FVK14. Weighted Schwartz decay makes that majorant an \(L^2(dq)\)
function. Truncating \(\eta\), then \(q\), and then taking the compact
limit proves uniform-in-\(t\) convergence in \(L^2_x\); no frequency
line trace is used. Choosing \(\delta n_{J+m-1}\to0\) for each finite
block removes the second source factor. The remaining \(\eta\)
convolution is exactly \(\widehat{\psi\rho}\). Fourier inversion and
\(q=(1+t)\xi\pm n_j\) give the factor \(1/(1+t)\) and the cosine at
\(n_jx/(1+t)\) in FVK13.

On the fan region the coefficient is bounded above and below by
positive constants independent of \(m\). Changing variables
\(y=x/(1+t)\) has a uniformly bounded positive Jacobian. KWC31's
integer lacunary second and fourth moments therefore give a
\(\sqrt m\) level on fixed positive spacetime measure. The selected
\(L^2\) error of the finite sum removes a vanishing part of that set.
This proves FVK15 while the common source mass is exactly \(H\).

## Actual-law distinction

For an original admissible velocity law,
\[
 d[X_t-(1+t)V_t]=-(1+t)\,dV_t
\]
with the full compensated convention inherited from that law. The
transformed jump row remains even, and its ellipticity is multiplied
by the deterministic factor \((1+t)^\sigma\). The positive barrier
calculation of BCP30 therefore applies to this forecast coordinate.
Over a fixed positive time interval its conditional small-ball bound
is \(C\delta^\kappa\), uniformly in the entrance state. Consequently
the unit-mass \(\delta\)-fan is incompatible with an original full
jump law. The note preserves this distinction explicitly.

## Scope and dependencies

The full FVK31 source was read. KWC31's annular kernel bound and
lacunary fourth-moment calculation were reconstructed in the
reviewer's earlier frozen audit
\`communication_audit_projected_vector_weak_endpoint.md\`
(blob \`3ebbe0dbdff62cbd652e520d02617b73367382c6\`).
The all-order positive barrier is BCP30, blob
\`bbb9892c9fa91b8730486da840ca9c2b5a4d92d5\`, previously read in full.
No actual-law inner-tail convergence or native profile conclusion
is included in this verdict.

