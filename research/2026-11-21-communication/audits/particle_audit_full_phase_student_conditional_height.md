# Independent audit of FCH36

21 November 2026. Auditor: `/root/height_particles`.

Candidate read and reconstructed in full:
`../notes/root_full_phase_student_conditional_height.md`,
Git blob `af581e08058c63b7f2dfa62c56d43c74fca6cd21`.

**Verdict: NO_GAP_FOUND in the stated original-law full-phase Student
conditional estimate.** The actual range is d=1 and 1<sigma<2.
Natural-scale observation, the unchanged actual joint receiver, and
the stated whole-space/true-exit distinction remain essential.

## 1. The exponent interval and the physical mark plane

A normalized Student density in ambient dimension 2d requires m>2d.
The height Young exponent is q=1/(1-p)>1, and the physical full-tail
bound requires mq<=d+sigma. Their simultaneous feasibility is exactly

    p<(sigma-d)/(d+sigma),       sigma>d.

Since d is a positive integer and sigma<2, this is precisely the
one-dimensional supercritical-order range identified in the candidate.
No high-dimensional tail normalization is being hidden.

To verify FCH4, rotate the observation coordinates so that the mark
plane is the first d coordinates. If b^2=1+|z_perp|^2, then

    J(z)=b^(-a)j(z_parallel/b).

The mark change w=(b/l)w_tilde supplies the factor
l^sigma b^(-a-sigma). Evenness cancels the changed odd compensation;
the rescaled coefficient keeps its bounds. Dividing the resulting
d-dimensional relative bound by J gives l^sigma b^(-sigma), which
is at most l^sigma because b>=1.

The relative d-dimensional Student estimate itself is direct. For
large |u|, small marks |w|<=|u|/2 cost C j(u)|u|^(-sigma) by the
paired Hessian estimate. In the far receiving region |u+w|<=|u|/2,
the stable kernel is O(|u|^(-d-sigma)) and j is integrable because
a>d; this is bounded by Cj(u) exactly when a<=d+sigma. On the remaining
large-mark region j(u+w)<=Cj(u), and the mark tail is finite. Bounded
u is treated at a fixed splitting radius. This checks the full
positive tail, not merely a derivative bound. It applies to a=m and
a=mq under FCH1.

## 2. Transported kernel and its actual denominator

The first standardized argument of K_a is
(y-x-(t-a)v)/e. Its time derivative v/e cancels its material spatial
derivative -v/e. The velocity argument has no material derivative.
Thus the actual kinetic material derivative of K_a is zero.

The physical mark map has orthogonal columns, each of length

    epsilon^(-1)sqrt(1+((t-a)/Delta)^2),

which lies between epsilon^(-1) and sqrt(2)epsilon^(-1). The preceding
mark-plane bound therefore gives both relative estimates in FCH6.
Multiplicative normalization factors in K_a and K_a^q do not affect
these relative generator inequalities.

The physical marginal has no singular action. Conditional Dynkin and
the two-sided relative bound imply

    exp(-C(a-s)epsilon^(-sigma))K_s
       <=E[K_a|F_s]
       <=exp(C(a-s)epsilon^(-sigma))K_s.

Since Delta epsilon^(-sigma)=1, this is FCH7 with uniform constants.
The material cancellation is why no first velocity moment is needed.
Bounded kernels, their bounded derivatives at a positive scale, and
the inherited transported cutoff procedure retain the full physical
tails in this passage.

## 3. The genuine height/physical product

For r>=0 and a>0, differentiation of
a r^p-1-p(r-1) gives its maximum at r=a^(1/(1-p)). Its value is
(1-p)(a^q-1), proving FCH8 exactly.

In the joint product, multiply this scalar inequality by U^p K.
The linear height term is precisely p U^(p-1)K times the ORIGINAL
height drift. The physical linear compensation on the right matches
the product compensation because (1-p)q=1. Thus FCH9 retains the full
U^p factor and the actual correlated post-jump height; no independent
receiving height or changed physical row is introduced.

Pure vertical jumps and continuous vertical quadratic variation have
the favorable concave sign. The same is true of a nonpositive height
compensator. At an HSP singular control the physical coordinate is
fixed, so the product's singular action is K times the concave height
action, which is nonpositive on the admissible state/control graph.
This check does not require the singular activity to be path-local.

The bounded actual caps H_R preserve the source bound A and all these
signs. Product estimates are uniform in R; conditional Fatou gives
the asserted finite-height inequality. If entrance moments are not
integrable globally, one first conditions/localizes the finite
F_s-entrance data. No global entrance moment is needed for this
conditional assertion.

## 4. Gronwall, conditional version, and exact scope

Because U>=1 and p<1, the adverse source is at most pAK. FCH6 and
the upper part of FCH7 therefore give a conditional scalar Gronwall
bound

    E[U_t^p K_t|F_s]
        <=C K_s[U_s^p+A Delta].

The lower denominator from FCH7 is strictly positive at every output.
At terminal time K_t is exactly the density kernel for the stated
joint Student observation. Their ratio proves FCH3.

Positive-scale Student kernels have bounded relative derivatives. On
compact output sets they are comparable to a fixed output kernel,
so the finite numerator estimate also supplies continuous density
representatives by dominated convergence. Equivalently the conclusion
can be retained almost everywhere in the conditional-density version.
Mixing different entrance data must keep their actual posterior weights,
as the candidate states.

The proof loses its uniform clock if elapsed physical time is fixed
while the observation widths go to zero. Its Student observer is not
the SFC stable copy, and it proves no posterior substitution, exact
position trace, conditional rank statement, or source-current payment
at arbitrary ages. The stated limitations accurately describe the
surviving result.

