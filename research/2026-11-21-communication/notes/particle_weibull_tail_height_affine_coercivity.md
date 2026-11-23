# WTA36 — An exact tail-weight conjugate with positive affine original-row cost

21 November 2026. Author: `/root/height_particles`.
**Auxiliary original-law theorem; independent audit requested.**

This is a new choice of height weight and an exact calculation of its
all-receiver conjugate. The affine integral is positive for the ENTIRE
original increment-even stable row, at a contrast-dependent exponent.
The weight also has a small actual Hellinger reserve. A nonaffine
observer, its kinetic clock, and a native communication conclusion are
not proved in this note.

## 1. Choice of power for the fixed original row class

Fix d>=1, 0<sigma<2, and 0<lambda<=Lambda. For 0<q<min(sigma,1) put

    F_q(r)=(1+r)^q+(1-r)_+^q-2,
    P_q=integral_0^infinity (F_q(r))_+ r^(-1-sigma) dr,
    N_q=integral_0^infinity (F_q(r))_- r^(-1-sigma) dr.       (W1)

Both integrals are finite. Near zero the paired difference is O(r^2),
and the positive tail has growth r^q. One can choose

    sigma/2<q<min(sigma,1),
    c_*=lambda P_q-Lambda N_q>0.                          (W2)

Here is an elementary proof, including sigma=1. If sigma>1, let q
increase to 1. On a fixed interval near zero the second derivatives
are uniformly bounded. Away from zero, C(1+r) is an integrable
dominating numerator against r^(-1-sigma). Hence

    N_q -> 0,
    P_q -> integral_1^infinity (r-1)r^(-1-sigma)dr
         =1/[sigma(sigma-1)]>0.                         (W3)

If 0<sigma<=1, let q increase to sigma from below. Restrict q to a
compact positive lower interval. The negative part is uniformly
integrable: it is O(r^2) near zero, bounded away from zero, and zero
once r is sufficiently large. For one sufficiently large R, uniform
over these q,

    F_q(r)>=(1/2)r^q,       r>=R.

Thus P_q diverges as q increases to sigma, while N_q remains bounded.
This proves W2 for every fixed contrast. Fix such a q, and set p=1/q.
All constants below may depend on this fixed choice, hence only on
the structural tuple after a choice rule is fixed.

## 2. The tail-integral weight and its actual reserve

For epsilon>0 define

    u=1+epsilon H,
    T_p(u)=integral_u^infinity exp(-r^p)dr,
    g(H)=T_p(u)/T_p(1),
    ell(H)=sqrt(g(H)),
    kappa(u)=exp(-u^p)/T_p(u),
    b(H)=-g'(H)/g(H)=epsilon kappa(u).                    (W4)

Let E denote an independent exponential random variable of mean 1.
The change of variable s=r^p gives the exact identity

    T_p(u)=exp(-u^p) E[(u^p+E)^(q-1)]/p.                  (W5)

Since x^(q-1) is decreasing and convex,

    p u^(p-1)<=kappa(u)<=p(u^p+1)^(1-q)
                         <=p 2^(1-q)u^(p-1).            (W6)

Both g and its square root are convex decreasing. Indeed,

    g g''/(g')^2
      =p u^(p-1)exp(u^p)T_p(u)
      =E[(1+E/u^p)^(q-1)]
      >=(1+u^(-p))^(q-1)>=2^(q-1)>1/2.                  (W7)

Consequently, with c_p=exp(-1)/T_p(1),

    0<=-g'(H)<=c_p epsilon,
    0<=1-g(H)<=c_p epsilon H,
    D_g(H,H'):=g(H')-g(H)-g'(H)(H'-H)
       >=[ell(H')-ell(H)]^2,       H,H'>=0.              (W8)

The last assertion follows from

    D_g=[ell(H')-ell(H)]^2
       +2ell(H)[ell(H')-ell(H)-ell'(H)(H'-H)].

The continuous quadratic-variation coefficient obeys
g''/2>=(ell')^2 as well.

Use now one genuine HSP35 v2 cohort of original mass m on [s,T], with
actual nonnegative height, E H_s finite, and original optional source

    E[H_tau | F_eta]<=H_eta+A E[tau-eta | F_eta],
    B_H=E H_s+A m(T-s).                                  (W9)

Expectations include cohort mass. The physical path, its full even
stable row, true joint receiving heights, and singular vertical
activity are unchanged. The convex chain calculation reads weakly

    dg=local martingale-A b(H)g(H)dt+dR_g,
    dR_g>=0,
    E R_g([s,T])<=c_p epsilon B_H.                       (W10)

In particular the sum of the actual physical jump squares
[ell(H_t)-ell(H_(t-))]^2 has expectation at most c_p epsilon B_H.

For the HSP implementation one first uses its bounded height
coordinates H_R=RH/(R+H). Their ordinary drift is at most A, and
their singular drift is nonpositive with no physical action. The
convex decreasing chain functions have the required favorable signs
at every admissible state/control; no claim that singular activity
is supported on the current state is needed. The functions g(H_R),
ell(H_R), and -g'(H_R) converge uniformly on H>=0 to the displayed
functions: restrict to compact heights, then use the uniformly small
tails and monotonicity. Pass nonnegative debits by Fatou and the
bounded source by bounded convergence. This proves W10 for the
actual limiting height. It does not assert uniform integrability of
finite-stage receiving heights.

The same bound gives E[1-g(H_t)]<=c_p epsilon B_H. For any fixed
probability observation kernel, the Brier overlap D has first
variations in [0,1], so weighting the original populations by g
decreases their overlap by at most c_p epsilon B_H. HCA36's full
original-row cross absorption therefore applies with this small
actual square-root reserve. As in HCA36, an independent age average
with weight h^(-beta) is paid for beta<1; one fixed terminal diagonal
does not follow from that average.

## 3. Exact minimization over every true receiving height

For a real log multiplier z define

    f_H(z)=inf_(Y>=0)
       {exp(z)g(Y)/g(H)-1+b(H)(Y-H)}.                     (W11)

The original receiving constraint Y>=0 remains in the infimum.
Put

    psi(a)=(a_+^q-1)_+,
    r(a)=1+psi(a)=max(1,a_+^q),
    G(a)=E psi(a+E).                                      (W12)

Integration by parts for a>=1, and the exponential memoryless
identity for a<1, give globally

    G(a)=r(a)-1+exp(a)T_p(r(a)).                           (W13)

The derivative of the expression in W11 vanishes exactly when
(1+epsilon Y)^p=u^p+z, if this is at least 1. Otherwise its minimum
is attained at the true boundary Y=0. Thus the unique minimizer is

    1+epsilon Y=r(u^p+z),

and substitution into W11, using W13, proves the exact formula

    f_H(z)=kappa(u)[G(u^p+z)-G(u^p)]
          =kappa(u) E[psi(u^p+z+E)-psi(u^p+E)].            (W14)

This identity includes the boundary branch; it is not a large-height
asymptotic. In particular f_H(0)=0, f_H'(0)=1, and

    f_H(z)>=-1-b(H)H,
    f_H(-a)>=-p a,                 a>=0,
    0<=f_H(a)<=a,                  a>=0.                  (W15)

For the second inequality, y>=1 and a>=0 imply

    psi(y)-psi(y-a)
      <=y^q-(y-a)_+^q<=a y^(q-1).

The last scalar inequality follows from
1-(1-t)^q<=t for 0<=t<=1, and is immediate for t>=1.
Average at y=u^p+E and use kappa(u)E y^(q-1)=p from W5.
For the last inequality in W15 use concavity of y^q on y>=1:
psi(y+a)-psi(y)<=(q a)y^(q-1).

The function f_H is increasing and continuously differentiable.
From W13,

    G'(a)=exp(a)T_p(r(a)),
    0<=G'(a)<=exp(1)T_p(1),
    0<=f_H'(z)<=exp(1)T_p(1)kappa(u).                   (W16)

Below a=1 the displayed derivative increases; above 1 it decreases
because T_p(a^q)<q a^(q-1)exp(-a). Hence its maximum is exactly at
1. The second derivative may jump there, but is locally bounded.
This gives ordinary paired principal-value integrability near zero
for each finite H. The positive far tail is O_H(1+z_+^q), and the
negative part has the finite floor in W15.

## 4. Positive affine cost for every original even row

Let k(w)=k(-w) be any measurable row satisfying lambda<=k<=Lambda.
It may depend on all other physical, hidden, and predictable variables.
For every finite H>=0 and every vector zeta in R^d,

    PV integral_R^d f_H(zeta.w) k(w)|w|^(-d-sigma)dw
       >=c |zeta|^sigma u^(p(1-sigma)).                  (W17)

No density, row continuity, source-receiver symmetry, or changed law
is assumed. To prove this, first fix y>=1. Write

    psi(a)=a_+^q+R(a),
    R(a)=-min(a_+^q,1).

At the sender y, R(y)=-1 is the global minimum of R. Its two receiving
differences are nonnegative. Therefore the paired increment of psi
dominates that of a_+^q pointwise. The even-row lower bound and polar
coordinates yield

    (1/2) integral_R^d
      [psi(y+zeta.w)+psi(y-zeta.w)-2psi(y)]
           k(w)|w|^(-d-sigma)dw
       >=c_(d,sigma)c_* |zeta|^sigma y^(q-sigma),
    c_(d,sigma)=(1/2)integral_(S^(d-1)) |theta_1|^sigma dtheta.
                                                               (W18)

Here W2 pays the negative part of the power with Lambda and its
positive part with lambda. The row is not replaced by a constant
row: W18 holds pointwise for every admissible original row.

The expectation in W14 can be interchanged with this FULL paired
integral. For completeness, the negative part of the power pair has
integral at most C y^(q-sigma)<=C. The extra nonnegative truncated
floor has, after the scalar projection, the integral

    integral_(y-1)^infinity
       [1-(y-r)_+^q] r^(-1-sigma)dr.                    (W19)

For y near 1 this is bounded by C times

    1,                         sigma<1;
    1+log_+(1/(y-1)),           sigma=1;
    1+(y-1)^(1-sigma),          sigma>1.

Indeed, on y-1<r<1/2 the numerator is at most C[r-(y-1)]<=Cr;
outside that range the tail is uniformly integrable. For y bounded
away from 1 the same integral is uniformly bounded. Since
y=u^p+E and y-1>=E, all these bounds are integrable against the
exponential law precisely because sigma<2. The positive power part
is integrable by q<sigma. Thus both signs justify Fubini; the event
y=1 has zero exponential probability even when H=0.

Multiply W18 by kappa(u), average, and use convexity of
y^(q-sigma), whose exponent is negative:

    kappa(u) E[(u^p+E)^(q-sigma)]
      >=p u^(p-1)(u^p+1)^(q-sigma)
      >=c u^(p(1-sigma)).                               (W20)

This proves W17. The exponent degrades at large height when sigma>1;
it is retained explicitly.

## 5. Source clock and native fine tail of the same weight

Let Q(H)=-log g(H). The elementary tail upper bound

    T_p(u)<=(1/p)u^(1-p)exp(-u^p)

and W6 imply

    u^p<=C_p[1+Q(H)],
    b(H)<=C_p epsilon[1+Q(H)]^(1-q).                    (W21)

For the actual g-weighted Brier first variation beta_i, put
w_i=g(H)beta_i, so 0<=w_i<=g(H), and sum_i integral w_i=D on an
unweighted probability-kernel base of total mass m. The function

    w -> w[1+log(1/w)]^(1-q)

is concave on (0,1]. Its second derivative is
-r w^(-1)L^(r-2)[L+1-r], where r=1-q and L=1+log(1/w).
Euler homogeneity and Jensen therefore give the actual source bound

    A sum_i integral b(H)g(H)beta_i
       <=C_p epsilon A D[1+log(m/D)]^(1-q).             (W22)

At D=0 use the continuous extension. The source in the live balance
has this negative sign and is not a constant multiple of D.

Under an explicitly supplied native low-height spatial separation
dist(K_0(M),K_1(M))>=c exp(-CM), and an observation with uniformly
stretched-exponential tails at width e, a nearest-low-height-set
classifier gives D(e)<=m g(kappa_0 log(1/e)) plus a superpolynomial
noise term, for any fixed C kappa_0<1. Since

    g(H)<=C_p exp[-(1+epsilon H)^p],
    p>1,

the height part also has every fixed power of e for fixed epsilon.
This statement retains exactly those native/observer hypotheses.
For a Student or stable observer, its actual polynomial noise term
remains and must be separately accounted for.

## 6. Scope and next executable comparison

W17 is an affine log-observation estimate. A genuine observer has
curvature, kinetic material derivatives, and copy/covariance clocks.
None disappears from W17. In particular, a Gaussian dilation has
quadratic scores, while its positive affine stable cost has degree
sigma<2; the large-score comparison is not automatic.

The next concrete calculation is an inequality for
z(w)>=zeta.w-c|w|^2 with explicit dependence on c, H, and zeta,
followed by the complete kinetic log derivative of a declared
observer. Any final use must retain original receiver heights,
native constants, source/exit terms, and the actual law.

## Exact provenance

- QHC30, `research/2026-11-18-afternoon-continuation/notes/forecast_quadratic_exponential_height_receiving_conjugate.md`,
  blob `891b775225ae9baefb3890fc871068566fa76a0b`, supplies the earlier
  general receiving-conjugate and convex-root perspective. Its
  quadratic exponent has an unfavorable affine-pair defect; the
  exact tail-integral weight and W14/W17 are new here.
- HSP35 v2, blob `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with
  matching root audit `4b7feb677d0406be381122d05ae460d3480e22d3`.
- HCA36, `current_exponential_hellinger_cross_absorption.md`, blob
  `884b35e112e123bba6aae47ea8edf5cbb479d22c`, and independent audit
  `../audits/particle_audit_exponential_hellinger_cross_absorption.md`,
  blob `8737ab4152727601312a69dc9cdba5eaeb7fa4f1`.
- QHR36, `particle_quadratic_height_weight_small_actual_reserve.md`,
  blob `330de3c09a48bbb0174555c257082fe85b960786`, is the immediately
  preceding small-reserve/source calculation for a quadratic weight.
- `/root/contact_current` independently reconstructed W14 and the
  P_q/N_q exponent choice before this version was frozen. That
  discussion is provenance, not yet an audit of these exact bytes.

