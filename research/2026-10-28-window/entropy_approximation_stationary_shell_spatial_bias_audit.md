# Reconstruction audit of the nonperturbative stationary-shell Fourier bound

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `entropy_approximation_stationary_shell_spatial_bias.md`
(SSB1--SSB6), source blob `b151c68e8e1aaf0a2dbcb1852a820458c1cbf5cd`.
This incorporates the final C_b^2 wording clarification, inspected by the
reviewer; no mathematical argument changed.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct reconstruction of the invariant-law
moment and small-ball bounds, bounded backward Poisson test, shell transform,
endpoint/variation estimates, infinite-shell interchange and conclusion.
The reviewer independently supplied the monotone-g proof now credited in
SSB4. That portion is therefore author-assisted construction followed by
rechecking, not a fresh independent verification of a wholly unseen argument.
The other portions were checked separately from the author's derivation.
No formal verifier or outside peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: the actual stationary, explicitly OU-confined
law in one velocity dimension, 1<sigma<2, with each coefficient constant in
the increment variable on its designated disjoint shell. The proof requires
neither a density nor an analytic stationary perturbation family. It does
not cover arbitrary increment dependence, remove confinement, establish
spatial absolute continuity, or solve the original zero-drift target.

VERDICT: NO_GAP_FOUND in that scope.

ISSUES: no material issue. The final source now explicitly uses C_b^2
velocity tests for the uniform small-shell estimate in SSB5. For an arbitrary
bounded smooth function with unbounded second derivative the same convergence
is only initially local in v; the theorem's actual Poisson test has the
needed global derivative bounds.

MOST_FRAGILE_STEP_RECONSTRUCTED: the upper endpoint of the transformed
clock integral is singular, so the uniform integration-by-parts estimate
is asserted only for sufficiently large matched m. The monotone-g argument
gives both an integrable derivative and a zero endpoint trace there. Smaller
m are handled only in the final expectation estimate by a larger constant.

SOURCE_AND_HYPOTHESIS_CHECKS: all quantitative steps below are derived from
the displayed actual-law characteristics and explicit baseline OU generator.
No external regularity, invariant-density existence, Markov uniqueness or
stationary differentiability theorem is invoked. Existence of the stationary
actual law is a hypothesis, not a result of the note.

## 1. The bounded concave truncations establish the first moment without circularity

For F(v)=sqrt(1+v^2), its second derivative is bounded and its Lipschitz
constant is one. Pairing increments bounds its stable generator by

    C Lambda [integral_(|w|<=1)|w|^2 nu(dw)
                           +integral_(|w|>1)|w| nu(dw)]<infinity.

The large-increment integral is finite exactly because sigma>1. The OU
drift obeys `-gamma v F'<=-gamma F+gamma`.

For each finite R, theta_R(F) is constant outside a compact velocity set
and is a legitimate bounded smooth stationary test. Its transport derivative
is zero. Concavity gives the tangent-line inequality separately for both
receivers v+w and v-w, hence

    A theta_R(F)<=theta_R'(F) A F
                <=theta_R'(F)(C-gamma F).

Its stationary integral is zero. Therefore
`gamma integral theta_R'(F)F dmu<=C`. Since theta_R'=1 on F<=R, the
truncated first moments are uniformly bounded and monotone convergence of
`F 1_(F<=R)` proves the full first-moment bound. A first moment was not
needed to use the bounded truncations: their drift is supported in a compact
velocity set and their jump generator is bounded for each fixed R.

## 2. The unbounded convex small-ball test is then admissible

For F_r(v)=sqrt(v^2+r^2), convexity makes every centered difference
nonnegative. If |v|<=r and 4r<=|w|<=8r, the sum of the two receiving
absolute values is 2|w|, whereas `2F_r(v)<=2sqrt(2)r`. Thus the centered
difference is bounded below by a fixed positive multiple of r. Integrating
this annulus against the stable lower bound gives

    L_K F_r(v)>=c lambda r^(1-sigma)1_(|v|<=r).

For fixed r the entire generator is finite and uniformly bounded in v:
use the second derivative bound 1/r at small increments and the Lipschitz
bound at large increments. The jump martingale for increments of F_r has
a square-integrable small-jump part and an integrable absolute large-jump
part. Its OU drift is bounded in absolute value by gamma|V|, now integrable
under stationarity. Consequently localized Ito identities pass to expectation
and yield

    integral L_K F_r dmu
       =gamma integral v^2/sqrt(v^2+r^2)dmu
       <=gamma integral |v|dmu.

This proves `mu{|v|<=r}<=C r^(sigma-1)` without a second moment or density.
There is no unaccounted contribution from nonlocal receiving velocities.

## 3. The Poisson test solves the exact baseline equation and belongs to the domain

Let `c_t=(1-exp(-gamma t))/gamma` and
`psi_t=exp(i n x+i n c_t v-D_n(t))`. Direct differentiation gives

    partial_t psi_t
      =[i n exp(-gamma t)v-a(n c_t)^sigma]psi_t
      =A_0 psi_t.

The equality uses `1-gamma c_t=exp(-gamma t)` and the stable Fourier
multiplier. The time integral defining Phi_n converges because D_n grows
linearly with a positive rate at large t. Since c_t is bounded, all needed
x and v derivatives can be taken under the integral and are globally bounded
for each fixed n. Integrating the displayed identity, including its minus
sign in Phi_n, gives `A_0 Phi_n=exp(i n x)` exactly.

The individual transport and OU terms can grow linearly in v, but their
combination with the baseline collision term is already the bounded function
exp(i n x). For the actual generator the additional shell sum is bounded as
shown in Section 6. Thus Ito can be localized before taking expectation:
Phi_n is bounded, its full generator is bounded, and the conservative cadlag
process exits compact velocity sets only at stopping times tending to
infinity. Dominated convergence passes the stopped identities to any fixed
physical time. This proves the stationary test identity without silently
assuming a domain theorem for an unbounded transport operator.

For the shell operator, its Fourier multiplier is -Q_m and Phi_n has an
overall minus sign. Their product gives the POSITIVE clock amplitude in
`L_m Phi_n=exp(i n x)H_(m,n)(v)`, as written in SSB3.2.

## 4. The unmatched-shell sup bounds are uniform for integer n>=1

On a fixed short interval, c_t is comparable to t and
`D_n(t)>=c n^sigma t^(sigma+1)`. On the remaining interval, D_n has a
positive linear growth rate comparable to n^sigma, with constants depending
on a,gamma,sigma. Substitution in the short-time integrals gives

    integral exp(-D_n)dt<=C n^(-sigma/(sigma+1)),
    integral (n c_t)^2 exp(-D_n)dt
                                      <=C n^((2-sigma)/(sigma+1)).

The large-time tails satisfy the same bounds for n>=1; the exponential
factor at the end of the short interval pays any remaining polynomial.
The restriction n>=1 is relevant and is supplied by the nonzero integer
frequencies on the torus.

Using separately `Q_m<=C m^sigma` and
`Q_m(eta)<=C m^(sigma-2)eta^2` proves the two bounds in SSB3.3, with
h=n^(1/(sigma+1)). No actual coefficient or invariant-measure regularity
is used in these baseline estimates.

## 5. Matched shells have a uniform oscillatory envelope, including endpoint control

For n=kappa m^(sigma+1), change variable eta=n c_t=mz. Since
`deta/dt=n-gamma eta`, the Jacobian and Q_m factors give exactly

    f_m(z)=Q(z)E_m(z)/(kappa-epsilon_m z),
    epsilon_m=gamma m^(-sigma),
    E_m(z)=exp[-a integral_0^z u^sigma/(kappa-epsilon_m u)du].

There is no missing power of m. Its upper endpoint is
`z_*=kappa/epsilon_m`, which corresponds to infinite backward clock time.

For epsilon_m<=min(a/2,kappa_0/2), put d=kappa-epsilon_m z and g=E_m/d.
On [0,1] the denominator is uniformly positive, so f_m and f_m' have
uniform bounds. On [1,z_*),

    E_m'=-a z^sigma g,
    g'=(epsilon_m-a z^sigma)E_m/d^2<0,
    integral_1^(z_*)g<=1/a.

Consequently

    integral_1^(z_*) |(Qg)'|
       <=||Q'||_infinity/a+||Q||_infinity g(1).

Both Q and Q' are bounded because their defining increment annulus is
compact and away from zero. Moreover
`g'/g<=[-a z^sigma/(2d)]`; its integral diverges negatively at z_*,
so g and f_m have zero upper traces. The lower trace is zero because
Q(0)=0. The L1 norm follows from

    Q(z)<=c_sigma z^sigma,
    integral f_m<=a_0^(-1) integral(-E_m')<=a_0^(-1).

Thus f_m belongs uniformly to W^(1,1) with zero endpoint values. Integration
by parts is legitimate and yields

    |H_(m,n)(v)|<=C min(1,1/(m|v|))

for sufficiently large m. This is not asserted for all small m: near the
upper endpoint the amplitude can otherwise have an integrable power
singularity and fail to have an L1 derivative. The candidate explicitly
uses only the sup bound for those finitely many small scales.

Let alpha=sigma-1 in (0,1). On |v|<=1/m the small-ball estimate costs
C m^(-alpha). On the dyadic annulus
`2^k/m<|v|<=2^(k+1)/m<=1`, the envelope costs at most 2^(-k) and the
mass at most `C(2^(k+1)/m)^alpha`. The sum is bounded by C m^(-alpha)
because alpha<1. Outside |v|<=1 the envelope costs at most C/m.
This proves the matched-shell expectation estimate. Increasing its constant
handles m below the structural threshold, using the sup bound; it does not
retroactively assert the small-m pointwise oscillatory estimate.

## 6. The infinite shell sum and actual stationary identity are justified

Every coefficient b_k depends only on the source state (x,v), not on the
increment inside E_k. Thus it factors outside L_(m_k)Phi_n. This structural
factorization is essential for the cancellation in Section 5; it would fail
for an arbitrary multiplier varying with w within the shell.

The shells are disjoint. Since Phi_n has bounded second derivatives,

    sum_k |L_(m_k)Phi_n(x,v)|
       <=(1/2) integral_union |delta_w Phi_n(x,v)|nu(dw)
       <=C_n

uniformly in (x,v), by the quadratic small-increment and bounded large-tail
estimates. Hence multiplication by uniformly bounded b_k, summation,
stationary expectation and passage through a local Ito identity are valid.
The ratio bounds in Section 4 give a second uniform summability proof under
the stated geometric separation.

The full generator is therefore precisely

    A Phi_n=exp(i n x)+sum_k b_k(x,v)exp(i n x)H_(m_k,n)(v),

a bounded function. Stationarity gives SSB5.1 with its stated minus sign.
No approximate process or limit of invariant laws is substituted for the
assumed actual stationary law.

At n=n_j, h_j is comparable to m_j. Use the matched expectation bound for
k=j, the `(m_k/h_j)^sigma` bound for k<j and the
`(h_j/m_k)^(2-sigma)` bound for k>j. Multiplication by B proves SSB1.3.
Replacing n_j by 2n_j only changes the fixed kappa interval. For a sequence
with m_(j+1)/m_j tending to infinity, the prior ratio sum is controlled by
the immediately preceding ratio to power sigma and the later sum by the
immediately following ratio to power 2-sigma, using the geometric separation
for the remaining tails. Both tend to zero.

## 7. Exact conclusion and limitations

The bound is nonperturbative and applies to a fixed bounded coefficient
amplitude. It rules out a uniformly nonzero spatial Fourier expectation at
the chosen kinetic-scale frequencies in this superlacunary shell model.
In particular it addresses the proposed order-one paired-frequency bias
without any uniform Taylor-expansion remainder.

Fourier decay along these frequencies does not imply spatial absolute
continuity or exclude every singular Riesz-type measure. The law is explicitly
OU-confined, the shell factorization is restrictive, and the first-moment
method uses sigma>1. These remain real scope restrictions. No conclusion
about the general unconfined LSP law or the complete saved target follows.
