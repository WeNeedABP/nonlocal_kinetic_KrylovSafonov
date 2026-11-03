# Audit of the finite-source weighted cemetery chart

Date: 2026-11-03. Auditor: `/root`.
Source: `entropy_finite_source_cemetery_chart.md`, blob
`e05bec448a782fb86581c9003fc9c993991c57ca`.
Verdict: **NO_GAP_FOUND in FSC1--8, with its explicit abstract data and
inherited FPE scope**. The trace worker independently audited the same
source. This constructs a lift in its own chart, not the old TEC chart.

The forward q^- and backward q^+ affine cemetery measures have source
-q, including the right-trace signs at interior time atoms. Thus the
completed positive law has exactly constant mass and momentum source
b-Mq. All auxiliary velocities and positions stay bounded on the fixed
time interval. The beta correction then makes the full distributional
hinge Hessian positive semidefinite, with its extra time-diagonal measure
between zero and 2 beta(dt)dx. The mass source is canceled before taking
this Hessian; no derivative of a finite source is passed off as a measure.

The active-active Hessian product uses the SAME positive weighted law
in both factors. Its symmetrization has only the threshold-straddling
and explicit quadratic terms, both paid by the assumed positive pair
pressure. This does not cancel EMD's extra tag difference in the old
unweighted chart.

For the active-cemetery term, the moving-CDF test gives exactly

    integral g(x-line(t))(M rho-j)
       = initial CDF mass - terminal CDF mass + integral G q.

The left side is nonnegative because M>R, and the right side is at most
m_0+|q|. Domination by complete lines from |q| and Tonelli then give
the displayed uniform mixed mass. Backward filling is an explicit
positive measure construction, not a change of the actual physical
law or an illicit future compensator.

The atom correction is paid after synchronized observation by its
time marginal times a bounded total active mass. Fixing spatial scale
before decreasing time scale pays the remaining products. Convexity,
bounded gradients, normal-current compactness and the convex-resolvent
homotopy argument give the claimed finite lift and physical pushback
on compact charts, with every supplied physical boundary retained.

I also checked the FPE specialization algebra. The bounded tests chi_R
and v chi_R give the two finite sources with the exact spacetime-cutoff
terms. Differentiating the composed hinge source gives the stated
threshold current and its signed phase/source boundary. For small
velocity marks, integrating the distributional second derivative of
chi_R(v)(a-v)_+ over a bounded threshold interval is uniformly bounded;
the triangular second-difference kernel therefore supplies C|w|^2.
For large marks the bounded compactly supported hinge supplies C.
This proves the all-order integrated generator payment in FSC14.
The BB' pair pressure uses the existing FPE/WCP temporal-supremum and
tube moments in THEIR stated scope, rather than an arbitrary weighted
law assertion.

An old-chart transfer still requires proof. Positivity and a Loewner
comparison alone do not control the Euclidean derivative of a
transition between noncommuting convex-gradient maps. The old TEC
pair identities, a source-history restriction with finite boundary,
and the source-sensitive tangency or signed communication conclusion
are not supplied by this own-chart normality result.
