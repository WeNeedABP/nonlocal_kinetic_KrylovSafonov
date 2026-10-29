# Independent audit of the base-Lipschitz amplitude reduction

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in LAR's uniform-problem reduction.

Audited source: `phase_pencil_lipschitz_amplitude_reduction.md`,
Git blob `3eff0f0e04d5e4cc4e589cece157b439af17d12e`.

## A. The compact selection step

For the centered difference q_b and omega=min(|w|^2,1), the Taylor
integral formula gives both the uniform bound and uniform continuity
of q_b/omega for small w from joint continuity of the compact classical
velocity Hessian. For large w, compact velocity support and continuity
of g give uniform continuity over all receiving velocities. Thus a
single base mollification radius works simultaneously for every w.

The sign selectors attain the correct stable extremizers except where
|q_b|<=delta omega. Their operator error is therefore bounded by
delta times the finite omega-weighted stable integral. Base convolution
preserves the amplitude interval and evenness in w. Its derivatives
are bounded uniformly in w, with an individual bound allowed to
depend on the chosen smoothing radius.

The regularized selector is exactly the minimizer of

    (R-P-theta(Q-P))^2+gamma theta^2,  0<=theta<=1.

Comparison with a true distance minimizer bounds its residual by
sqrt((H+eta)^2+gamma)<=H+eta+sqrt(gamma). No ordering of the two
approximate endpoint operators is used. Continuous approximation of
theta by a clipped Lipschitz function changes the operator by at most
its uniform error times the bounded |Q-P|. The final mixture remains
even, inside [lambda,Lambda], and uniformly base-Lipschitz in w.
Extension by a base cutoff and a constant amplitude is legitimate
after constructing everything on a slightly larger neighborhood.

All continuity claims use the stated individual classical jets, not
an unprovided common derivative estimate along a failure sequence.
The original arbitrary Borel amplitude is never approximated.

## B. The cutoff has only a controlled tail cost

The kinetic rescaling must first provide a classical region containing
the rescaled B3 spatial and velocity supports. Its fixed small scale
can be chosen structurally because the original target points satisfy
|x_*|,|v_*|<1/2 and have time greater than 1/2. The Galilean displacement
over the fixed time length is bounded by |v_*|r^sigma, so it also fits
inside the original spatial margin.

At every unit equation base the cutoffs are identically one, including
their first derivatives. Consequently g=F and Tg=TF there. Changed
receiving values have |v'|>2 while the equation base has |v|<=1;
their jump distance is at least one. Integrating the original stable
upper bound over this tail gives a constant times ||F||_infinity.
No derivative of F at the cutoff transition is used. The source bound
r^sigma H+C M follows directly.

Compactly supported smooth cutoffs within the enlarged classical
region make g globally classical in phase after extension by zero.
Each time strip lies strictly inside the original classical time
interval, so its jets are individually bounded. Continuity of the
extremal operators extends an almost-everywhere sandwich to the
closed compact equation cylinder when necessary.

## C. Uniformity up to the target's upper open time edge

For reference time t_*, choosing

    T=t_*+min(r^sigma/8,(1-t_*)/2)

places its rescaled time in [7/8,1). This remains in the hypothesized
interior estimate even when t_* approaches 1. For a pair of nearby
points, taking the later time as reference puts both points below
the cylinder top; a fixed closeness threshold puts the earlier time
above the rescaled 1/2 boundary. Centering phase at that reference
point puts both phase coordinates in the rescaled half-balls. The
Galilean change has a fixed structural Euclidean Lipschitz bound.

Thus one fixed patch scale covers all sufficiently close pairs,
including pairs whose times approach 1. More distant pairs use the
uniform supremum bound. This proves the claimed complete-target
reduction with constants independent of all constructed base
Lipschitz norms.

The resulting theorem is explicitly conditional on an estimate for
base-Lipschitz amplitudes UNIFORM in those norms. It neither proves
that estimate nor preserves a special coefficient subclass such as
a prescribed focal phase. Such compatibility must be paid separately
when LAR is combined with an encoding or another reduction.
