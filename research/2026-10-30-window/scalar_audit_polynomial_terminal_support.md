# Independent audit of polynomial terminal phase-box support

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Candidate: cutoff_polynomial_terminal_open_box_support.md (PBO),
5a4e26fed64c027d13b836fd7901e6fb7791f7cf.
Verdict: NO_GAP_FOUND in PBO1--PBO6 at its GLOBAL actual-law scope.
This is written reconstruction, not formal verification.

The full candidate was read. The earlier CEG finite-rate support proof
and inherited SA/OCG/SLR sources were previously read in full. I had
also reconstructed the short-final-interval scaling independently after
the author's initial proposal.

## PBA1. Skeleton and parameter reconstruction

Starting at the retained compact phase (x_0,v_0), the three stated
increments give successive velocities

    4(Y-x_0)/h-v_0,       -4Y/h-B_0,       B_0.

The successive positions at the second and third nominal jump times
are Y and -hB_0/4, and the final position is exactly zero. The waypoint
Y=10(R+1)e gives lower as well as upper bounds comparable to 1/h for
every required jump, uniformly over the compact starting phases.

A time perturbation of order h r changes position by order r, because
the cruise velocity is order 1/h. Mark perturbations of order r change
terminal velocity by order r and position by order h r. The displayed
time-window width h r and mark-ball radius r are therefore the correct
scales; the time windows are not allowed to have width merely r.

The original conditional stable maximal estimate gives a compact phase
event of probability at least 3/4 before the short steering interval.
This step uses bounded-jump quadratic variation and a large-jump count,
not a full velocity moment.

## PBA2. Conditional tilt and exact dynamics

For h=eta r^sigma and epsilon=kappa r, the integrated original
large-jump rate is O(eta kappa^(-sigma)), independent of r. The even
auxiliary intensity has integrated mass one per window, with equal
positive and negative mark-ball probabilities. Thus the exact desired
three-sign event has probability e^(-3)/8 under the tilted law.

The likelihood is a true conditional mean-one martingale by the same
finite-rate bounded-ratio argument as SA/CEG. To view it as one global
density, it may be left equal to one off the retained compact event;
that event belongs to the initial sigma field of the short interval.
All bounds used on the compact event are uniform.

The small compensated martingale retains its compensator, because
its marks and the likelihood marks are disjoint. Its maximal second
moment is C eta kappa^(2-sigma)r^2. Choosing eta small therefore pays
a fixed fraction of the tilted desired-event probability. No
independence between that event and the small martingale is required.

Both original and auxiliary large-mark rows are even. Their finite
annular compensation drift vanishes, so the uncompensated impulse
skeleton is exactly the stated velocity decomposition. This remains
valid at sigma<=1 without a large-tail first moment.

## PBA3. Polynomial likelihood cost and scope

On every steering ball, the original jump density is bounded below
by c h^(d+sigma), since the mark size is comparable to 1/h. The
auxiliary density is bounded by C h^(-1)r^(-d-1). Hence each of the
three likelihood factors is at most

    C h^(-(d+sigma+1))r^(-d-1)
      =C r^(-[sigma(d+sigma+1)+d+1]).

The exponential compensator factor is bounded independently of r.
This reconstructs the displayed exponent

    Q=3[sigma(d+sigma+1)+d+1].

The conditional escape estimate in PBO6 follows by inserting
r(H)=c_0(1+H)^(-(1+sigma)) into the CEG normalized off-graph box.
It gives polynomial dependence on the finite critical Holder constant,
but does not supply a rate of terminal-event martingale convergence.

The successful paths have velocity of order r^(-sigma). Their use
cannot be restricted silently to a fixed live velocity cylinder.
The source explicitly retains the global actual-law hypothesis.
The open-box lower bound also does not imply a minorization for
arbitrary Borel terminal sets, phase density, or spatial-tag exclusion.

Final source recheck: 5df855a7c457bcaa7dc56f69e56139f3951b4044.
The appended SBR inheritance credit changes no mathematical statement
or proof audited above. The arbitrary predictable-law terminal-box
scope remains distinct from the cited scalar-baseline steering result.

