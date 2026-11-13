# Root audit: local count tilts and pointwise critical-age fidelity

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: LCT v1, notes/local_count_tilts_and_pointwise_critical_source_fidelity.md.
Exact source blob: 78fe9efaf48416da618348d26535321e1beffd5a.
Verdict: NO_GAP_FOUND in the same-field pointwise fidelity and future
potential bounds. No instantaneous-work or posterior-refit bound is
certified.

## 1. Local likelihood and control chronology

I read the complete source against SAC, PCB, NLA/NGB and NKT. The tilt
multiplies the WHOLE reserved original-even channel on one past window.
Its amplitude fits the fixed original-even margin. Its natural total
intensity is at most C kappa, so choosing
gamma-1=delta_0/max(1,kappa h) bounds the compensator exponent by a
structural constant. The true likelihood therefore dominates
gamma^(N(J)) with a uniform constant. This uses the whole-channel
count in the likelihood, not an illegal isolated tilt of only its
natural non-even half.

The window is deterministic given the original observed birth S and
ends before the observation time. For color zero the optimal Bellman
control starts only after that time; the past tilt and future feedback
do not consume their margins simultaneously. The policy is tag-blind.
For color one the baseline continuation and V_n>=U suffice. Uniform
controlled reward fidelity applies to both separately. Thus the SAME
baseline V_n and U have the exponentially weighted error bound.
Local-uniform convergence passes it to the same F under an integrable
weight; no value is recomputed on the tilted law.

## 2. Normalized windows and the seeded shot weight

The elementary exponential-versus-polynomial inequality gives all
fixed powers of 1+N(J)/(1+kappa h). Dividing the past into h-length
windows and summing their geometric coefficients gives the displayed
1+(kappa h)^-1 factor for the first power. Convexity of a weighted
sum gives 1+(kappa h)^-p for higher powers. The seed is bounded by
one and is included.

Hence at kappa h>=c0 the pointwise-in-age recent field error is
C_(c0)d_j, uniformly in scale and age. This is an aggregate estimate
over the true source family, not a conditional estimate on each birth
fiber. Later reset times are not revealed to the observation.

## 3. Conditional future work

At each classical cutoff the exact future Hamiltonian potential is
V_n-U. The lower Hamiltonian bound, conditional Fatou and then
annulus exhaustion pay the full D_gF future integral by C(F-U).
This passage supplies no limiting instantaneous J.

The centered square G_n=V_n-AI, with terminal zero, gives the future
full bracket bound by 2(V_n-U)+2|U-AI|. The binary future-reward identity
justifies the latter term even after reward has begun, using remaining
mass A. Fatou passes the full bracket to F.

The limiting compensator's conditional future mean is exactly F-U.
NKT's pre-reward kinetic variation is bounded by that compensator plus
the absolute paired-generator integral, so its conditional future
potential is also paid. Multiplying these pointwise potential bounds
by the actual shot weight uses the already established field estimate.

These are future integrals conditional on the present state. They
do not bound instantaneous curvature, bracket or variation densities.
The observation-prior refit and source-minus-square gate remain open,
and a moving parameter family still has its own derivative terms.
