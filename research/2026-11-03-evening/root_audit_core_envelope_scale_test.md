# Independent audit of the core-envelope and terminal scale tests

Date: 2026-11-04. Auditor: `/root`.

Full source read: `defect_core_envelope_and_terminal_scale_test.md`
(CET), exact Git blob `096e1227999a1fa86d073ea0c1f56f464cb31d3b`.
The full FCS, OJC, OAI and HOC arguments were also read in this window.

Verdict: **NO_GAP_FOUND for the stated limitations of the available
estimates.** These are not lower bounds on the actual unknown errors.

For the outgoing scale, r^sigma<=h gives
r^sigma(h+r^sigma)^sigma<=2^sigma h^(1+sigma). The inherited displayed
trace modulus decays logarithmically in h, so that upper allowance
cannot prove a fidelity smaller than this polynomial component. It
does not follow that the true fidelity is logarithmically large. At
fixed width the quoted upper bound remains nonzero as alpha tends
to zero; this likewise does not preclude a stronger future estimate.

For the envelopes, rewriting the shifted quadratic as a quadratic in
the receiving point shows U^+ + |v|^2/(2 epsilon) convex and
U^- - |v|^2/(2 epsilon) concave. Their centered-difference bounds have
exactly the signs needed for the low and high tags respectively.
Integrating |w|^2/epsilon over |w|<=r gives C r^(2-sigma)/epsilon.

The two functions are ordered, U^+>=U^-, so their opposite endpoint
losses sum to at least one on a common component. The note correctly
does not declare the use of distinct profiles intrinsically fatal.
The missing input is instead their simultaneous fidelity under one
common law: the known tagwise source bounds do not bound each
profile's response on the other tag's occupation, as required by the
uncolored Jensen transfer. A small uniform difference of two profiles
alone does not bound their absolute generator-response difference.

The scalar maximization is exact. Differentiating a^alpha-a^2/(2epsilon)
gives a=(alpha epsilon)^(1/(2-alpha)), and the maximum is
(1-alpha/2)(alpha epsilon)^(alpha/(2-alpha)). Requiring this displayed
allowance to be below a fixed number less than one forces epsilon
at most a polynomial prefactor times exp(-c/alpha). If alpha=o(r^p),
then r is larger than a polynomial alpha scale. Consequently the
separate semiconvexity allowance r^(2-sigma)/epsilon cannot be shown
small by those two uniform estimates. The source carefully avoids
claiming that either upper bound is attained by the actual profile.

Finally the fixed-position velocity shift has transport derivative
TU(t,x,v+y)-y dot D_xU(t,x,v+y), whereas the Galilean shift
U(t,x+(t-t0)y,v+y) cancels that particular error. The latter observation
does not establish a common absolute-source estimate or license a
transfer between different actual laws. Thus CET records a concrete
failed uniform-envelope route and the precise stronger input it would
need, while leaving the unrestricted target unresolved.
