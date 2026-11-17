# Independent audit of all affine moments and noisy absolute transport

Date: 2026-11-17 UTC. Auditor: /root/challenge_geometry.
Candidate: APD26 version 1, exact blob
9464fb2371314312b9edce900137198606291906.
Intended path:
notes/root_all_affine_moments_and_noisy_absolute_transport.md.

Verdict: **NO_GAP_FOUND** in the all-positive-p affine-moment theorem
and the fixed-noise absolute-transport corollary at their stated scope.

I read the complete frozen APD proof and independently reconstructed
its p-dependent arguments. KCS26 and MAL26 were separately audited
by this auditor. Their finite-jump decomposition and actual-event
arguments are inherited inputs here. I also fetched and read the
COMPLETE FVC source 51672f7ed7c6f88610ddb4c0b660290f45356397, including
its exact-X versus blurred-fiber distinction. The author's claimed
provenance and remaining limitation match that source.

## 1. No hidden convexity requirement for 0<p<1

For any radius-r/4 ball and unit direction e, the Lebesgue fraction
where |e.u-a|<delta r is at most C_d delta, uniformly over the
affine center a and the ball center. Choose fixed delta so this
fraction is at most one half. The remaining positive fraction
contributes at least c_p r^(d+p) to the affine-p integral.
Multiplying by |xi|^p proves APD5 for every fixed p>0.

The same argument works for the radial annulus r<|w|<2r with its
reference stable weight. After rescaling, that measure has a
projection density bounded by a structural constant; a sufficiently
thin slab has at most half its mass. The complement yields
c_p r^(p-sigma)|xi|^p uniformly over v_s and the intercept.
This proves APD10 even when p<1. Neither argument invokes Jensen
or convexity of the p-th power.

## 2. Full receiver-hole argument and suffix transfer

The KCS outward-shifted balls remain outside the receiving hole and
satisfy rho(u')>=c rho(u) on each ball. Ground, original-row and
Student-likelihood ratios are uniform under the two scale inequalities.
The exact same Tonelli/overlap calculation as for squares gives

    int rho |xi.u-a|^p >= c_p r^p|xi|^p int rho.

All terms are nonnegative, so the calculation is valid when an
affine-p integral is infinite. No receiving tail has been removed.

On the good suffix the pointwise nonnegative lower bound is
(|xi.u-a|-delta r|xi|)_+^p. It is legitimate to lower-bound the
kernel, killing and good-event probability against this expression.
The elementary inequality used afterwards,

    (|z|-e)_+^p >= 2^(-p)|z|^p-e^p,

holds for every p>0: when |z|>=2e the first term alone is bounded
by the left side, and when |z|<2e the displayed right side is
nonpositive. Thus delta can be chosen small relative to the fixed
p-dependent receiver constant, followed by the required c_t.
These choices may depend on p, as the theorem expressly permits.

The terminal component mass has the same upper bound by its baseline
receiving mass as in KCS. The result is APD8 for the entire last->r
component. For finite full loss L_p and xi!=0, inclusion of that
component in the actual law gives APD9 with the SAME affine center.
If the full loss is infinite, the final lower bound already holds,
so no subtraction of two infinite quantities is needed.

## 3. Annular event losses retain the exact actual chronology

For an exact one-annular-jump event, the two good small segments
make terminal position differ from the SAME parent's free-flight
position by O(hr). The parent velocity cancels, and the second
scale inequality pays the Student output comparison.

The actual q and ground ratio are only bounded below against the
nonnegative positive-part integrand. They need not be symmetric in
the receiving variable. The reference annular affine-p estimate
from Section 1, minus its delta^p error, remains positive after
choosing delta sufficiently small. Good-prefix mass, killed suffix
probability and the middle-third time interval then give

    L_Er,p,parent >= c_p h r^(p-sigma)|xi|^p K_free.

The no-large output from that same parent is bounded above by
C K_free. Integrating against precisely mu_(t-h) proves APD11.
This is a positive submeasure of the ONE actual path law, not a
comparison among independently resampled parent laws.

## 4. Scale sum and all three moment regimes

The ratio-eight windows satisfy both required scale inequalities.
The event disjointness from MAL remains independent of the loss
being measured: a larger-radius event occurs strictly later in
its shorter window and would add a second forbidden >r_j jump
to the smaller-radius event's longer window.

Consequently the nonnegative affine-p losses sum to at most L_p.
Substitution of APD9 gives

    [1+C_p epsilon sum r_j^(-1-sigma)]L_p
       >=c_p epsilon |xi|^p m sum r_j^(p-1-sigma).

The cancellation of p from the coefficient on the LEFT is correct:
r_j^(p-1-sigma) divided by r_j^p equals r_j^(-1-sigma).
That coefficient is uniformly bounded because
epsilon r_min^(-1-sigma)=1. It is simply moved left; no unstated
smallness is required.

For the right-hand sum:

- p<1+sigma: the finest radii dominate, giving
  epsilon r_min^(p-1-sigma)=epsilon^(p/(1+sigma)).
- p=1+sigma: every summand is epsilon, and the number of scales
  is comparable to log(1/epsilon).
- p>1+sigma: the fixed coarsest radii dominate, giving epsilon.

This proves precisely APD1--2. For xi=0 the assertion is trivial.
The Student output mass is strictly positive at every y, so division
is legitimate. The proof requires no global actual p-th moment for
the lower bound itself. A finite actual p-th moment, when available,
makes every posterior affine moment finite because the kernel is
bounded. The extended-integral formulation is therefore correctly
scoped rather than an implicit moment assumption.

For p=2 the three regimes agree exactly with MAL. For p=1,
1<1+sigma for every sigma>0, so the exponent is always
1/(1+sigma). Infimizing over affine centers gives APD3.
NML's eta-born first moment is indeed available without a lift:
d+2sigma>1 for every d>=1 and sigma>0.

## 5. Exact augmented-law absolute transport

The proof realizes a SINGLE independent Student random vector Z,
keeps it fixed in physical time, and defines Y_t=X_t+epsilon Z.
This is important: it gives the stated one-time noisy observations
while retaining the exact pathwise derivative Y'=V. It does not
create a Markov velocity row depending only on Y, and the candidate
does not claim one.

For C^1 theta, the ordinary chain rule along the absolutely continuous
X path gives

    d theta(t,Y_t)/dt=partial_t theta+V_t.grad theta

for almost every physical time. A velocity jump leaves X and Y
unchanged. The full velocity jump generator and its canonical drift
therefore annihilate theta(t,Y), considered on the augmented state
space. There is no missing receiving difference.

At fixed t and y, APD3 applies to xi=grad theta(t,y) and
a=-partial_t theta(t,y), including their full output dependence.
Integration gives APD13. A finite first moment justifies a finite
left side for the usual bounded/compact smooth tests; if either
nonnegative integral is infinite, the inequality retains its
extended meaning. Integrating over the buffered time strip uses
Tonelli and introduces no time derivative of the fixed noise scale.

This exactly instantiates FVC's conditional absolute-dispersion
algebra on the AUGMENTED noisy observation. The FVC source explicitly
distinguishes that object from the exact-X conditional fiber.
APD retains the distinction: it supplies neither an exact-X coercivity
constant nor a paid literal-source trace for a merely value-close
common classifier. A time-varying epsilon would produce an extra
term and is outside this corollary.

## 6. Color and target scope

Original birth-measurable color sublaws inherit the same constants
by homogeneity and the unchanged subsequent row. Conditioning on
future reward events is expressly excluded. No live harmonic-error
weighted law is substituted for an immutable-color law.

The result is a substantive positive-noise affine-moment statement.
Its constants are not uniform in p, and the theorem does not allow
p to drift with epsilon without further estimates. Its p=1 transport
inequality is exact but still requires control of the absolute
transport of the actual noisy common field before it can enter
native communication. The source/current obligation and full
Holder target remain open, as stated.

Final verdict: NO_GAP_FOUND in APD26 v1 at the exact scope above.
No mathematical or wording correction is requested.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.
