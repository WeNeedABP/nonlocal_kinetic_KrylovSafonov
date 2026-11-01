# Independent reconstruction of the singular-receiver bounds

Date: 2026-11-01. Reviewer: `/root`, separate from the author.
CANDIDATE_VERSION: `lower_activity_singular_receiver_gauges.md`,
sections SRG1--6 as read on this date; final source hash recorded in
the current source index. LRC's actual-law definitions are retained.
REVIEW_MODE: written mathematical reconstruction, not formal verification.
VERDICT: NO_GAP_FOUND in the ordinary-law, all-mark auxiliary statements.

## Scope

Checked: admissibility of each finite receiver; the predictable killing
lower bound; negative-moment exponents; the leading coefficient under
the receiving-source measure; spatial-observation uniformity; the
arbitrarily slow gauge and its quantifier order. Not checked or claimed:
the full-clock-labeled current bound, a transverse-only numerator,
strict entropy absorption, or the original Holder estimate.

## Reconstructed calculation

The crucial cancellation is exact: multiplying the thinning probability
`p_t(w)=q Gamma(w)|w|^(d+sigma)/k_t(w)` by the actual jump intensity
gives `q Gamma(w)dw`. Therefore on any ball where `z p_t<=1`,

    psi_t(z)>= (qz/2) Gamma(ball).

It remains valid for arbitrary history dependence of k. For the power
receiver, annular integration gives theta=sigma/(sigma+beta); the block
killing bound and Mellin integral give `J_h^(-p)` at scale h^(-p/theta).
Dividing the fresh conditional recent weight by h gives exactly
h^(-p beta/sigma). The Holder step may use a slightly larger exponent
pa<theta, preserving the displayed power after its a-th root.

For the log-integrable receiver, the chosen radius
`r_z=R0 z^(-2/sigma)` guarantees `zp_t<=1` for large z. Its receiver
mass is bounded below by c(log z)^(-beta), giving
psi_t(z)>=c z/(log z)^beta. Split Mellin at
`z_h=K h^(-1)log(e/h)^beta`. The lower integral costs z_h^p; the tail
costs h^(-1) z_h^(p-1)(log z_h)^beta=O(z_h^p), for p<1.
The resulting recent inverse moment is log(e/h)^(beta p).

For the general receiver, differentiating its cumulative mass gives

    Gamma(r)=sigma/(2 surface(S^(d-1)))
             r^(-d) y scriptL'(y)/scriptL(y)^2,
    y=(R0/r)^(sigma/2).

The bound on y scriptL'/scriptL makes Gamma(r)r^(d+sigma) bounded,
so a fixed admissible q exists. Its total mass is one, because
scriptL(1)=1 and scriptL tends to infinity. At r_z the cumulative
mass is exactly 1/scriptL(z), yielding the asserted killing symbol.
The inverse scale z_h/scriptL(z_h)=K/h is unique at small h, since
the logarithmic derivative of its left side is at least 3/4.
For any pa<1, choose eta<1-pa after increasing z_h; integration of
z^(pa-2)scriptL(z) above z_h is bounded by
scriptL(z_h)z_h^(pa-1)/(1-pa-eta). This reconstructs SRG18 including
the fresh-product Holder step.

## Source coefficient and observation removal

The leading factor is the SOURCE MASS L, not C_R times the old mass.
For any r>0, log_-r <=p^(-1)log(1+r^(-p)). Jensen under S/L,
together with S<=C_R m_S and the inverse-moment estimate C A(h)^p,
gives L log A(h)+O(1), when A(h)>=1. This also handles ratios >1
without dropping a positive part incorrectly. The perspective
`a r^(-p)` is convex, so common convolution does not increase its
integral. Splitting the blurred denominator into m_S and its complement
then costs only L log(C_R mass(m)/L). At fixed h, a smaller inverse
power gives uniform integrability of the negative logarithm; the
complement term has exponential tails because S_e<=C_R (m_S)_e.
All source integrals must remain on h<t<T or a fixed interior band.
The exponentially discounted cohort dominates e^(-1) times the last-h
rectangular cohort, so its inverse moments and source logarithms inherit
these bounds with fixed constants.

## Quantifiers in the arbitrarily slow claim

Given g(h) increasing to infinity as h decreases, choose the receiver
after g and before h tends to zero. A smooth logarithmic gauge with
vanishing logarithmic slope can be placed below
sqrt(g(z^(-1/2))). Since scriptL(z)<=z^(1/4), the identity defining
z_h implies h<=z_h^(-1/2) eventually. The direction of monotonicity is
then g(h)>=g(z_h^(-1/2)), so log scriptL(z_h)<=sqrt(g(h))=o(g(h)).
This is a valid selectable family of receivers. It is not a bound by
the entropy divergence of that receiver's own newly created cohort
unless a separate comparison fixes that divergence first.

The full-clock observation can reveal the thinning labels, and a fixed
transverse cutoff removes the small marks used in the killing estimate.
Neither limitation is repaired by the proof above. The distinct two-channel
comparison is not covered by this audit and needs its own reconstruction.
