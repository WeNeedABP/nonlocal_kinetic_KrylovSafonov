# Uniform negative curvature credit from original small tails

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: exact auxiliary estimate. `/root/assignment_coupling`
independently checked the arithmetic and marginal feasibility in the
research conversation; a separate full-file audit is not asserted.

Use the hypotheses and truncated positive-tail inverses x_i(q) of
`truncated_small_tail_quantile_bound_20261026b.md` (TSQ). Suppose

    g''(z)<=-m<0 for every z in [W-2epsilon,W+2epsilon].

Couple the ORIGINAL small tails by opposite signs: the joint marks are
(x_0(q),-x_1(q)) and (-x_0(q),x_1(q)), each at dq intensity. The two
coordinate marginals are exactly the given even small tails. The
relative mark magnitude s(q)=x_0(q)+x_1(q) is at most 2epsilon, so

    Delta_(s(q)) g(W)<=-m s(q)^2.

The original stable LOWER bound gives

    s(q)>=2(epsilon^(-sigma)+sigma q/a)^(-1/sigma).

Therefore the complete small-tail action has the uniform upper bound

    integral_0^infinity Delta_(s(q))g(W)dq
      <= -4 a m epsilon^(2-sigma)/(2-sigma).      (TRC1)

Indeed, the substitution u=epsilon^(-sigma)+sigma q/a gives

    integral_0^infinity
       (epsilon^(-sigma)+sigma q/a)^(-2/sigma)dq
       =a epsilon^(2-sigma)/(2-sigma).

Multiplying a lower bound for the squared mark by the negative number
-m reverses the inequality in precisely the direction used in TRC1.
The action is integrable because each inverse is square integrable in
q, as established in TSQ. Finite original-kernel cutoffs and the SCI
additive baseline are handled by the same dominated-convergence
argument; this introduces no new rough-kernel process assumption.

The smaller of TRC1 and any valid TSQ synchronous upper bound is an
upper bound for a selected admissible small-tail control. Only one
control is used, so there is no double spending. Both combine with an
arbitrary exact finite-annulus coupling and retained large-tail channel.
The negative sign is useful in physical-bin diagnostics, where replacing
all omitted microscopic jumps by an absolute upper error can otherwise
lose available curvature credit.
