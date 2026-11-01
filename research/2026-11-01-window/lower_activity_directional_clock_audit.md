# Independent reconstruction of the directional Gaussian clock

Date: 2026-11-01. Reviewer: `/root/lower_activity`.
CANDIDATE_VERSION: `root_directional_gaussian_clock.md`, DGC1--3.
REVIEW_MODE: independent written reconstruction; not formal verification.
VERDICT: NO_GAP_FOUND in the representation of an already existing
pure-jump actual law and its finite-clock compensator consequences.
Not checked: a kinetic heat comparison, scalar HSR coercivity, or the
original Holder estimate.

For alpha=sigma/2, substitution u=r^2/(2q) gives

    integral q^(-1-alpha)gamma_q(r)dq
      =2^alpha Gamma(alpha+1/2)/sqrt(pi) |r|^(-1-sigma).

Integrating signed r and probability surface measure counts each polar
increment twice. Thus the factor omega_d/(2c_sigma) in DGC1 is exactly
correct, including d=1 with S^0 of total surface area two.

For a fixed actual incoming history and direction, integrating the
bounded even multiplier k(r theta) against gamma_Q gives an average a
in [lambda,Lambda]. Its normalized endpoint is centered and has second
moment at most (Lambda/lambda)Q. The tail integral of a(u)u^(-1-alpha)
is continuous strictly decreasing from infinity to zero. Its inverse
therefore exists, is measurable via rational comparisons, and obeys
the stated lambda^(1/alpha)q and Lambda^(1/alpha)q bounds.

The pushforward follows from equality of tails, not differentiation of
the measurable multiplier. Combining it with the endpoint tilt recovers
the original row exactly. The centered smooth-test error near q=0 is
bounded by C q times the velocity Hessian, so its clock integral is finite
because alpha<1. Large-q treatment uses bounded tests rather than an
unavailable full stable second moment.

For marking an existing law, the pre-transport joint intensity in (Q,w)
contains k(w)gamma_Q(r)Q^(-1-alpha). Dividing by its physical-w marginal
c_sigma k(w)|r|^(-1-sigma) cancels k(w). The conditional Q law can thus
be attached by fresh nonanticipating marks, after choosing the two polar
representations equally. The predictable tail transport then gives the
deterministic (theta,q) clock compensator and the stated actual endpoint
kernel. This preserves the physical path; it is not a new weak existence
argument.

On each finite clock set, the compensated marked counting exponentials
are true martingales with deterministic compensator. Their conditional
Laplace functionals identify the Poisson increments relative to the
enlarged causal filtration. Countable exhaustion extends the clock
projection to its sigma-finite intensity. This does not make endpoint
innovations independent of earlier physical histories.

The final scope distinction is necessary: scalar Gaussian heat acts
along one selected phase direction, whereas a terminal atom pulled back
to an earlier time acts along a tilted direction and a different two-time
population. The representation proves neither their entropy comparison
nor a uniform infinite-product likelihood bound.
