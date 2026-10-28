# The exact quadratic anomaly of a whole monokinetic occupation

Date: 2026-10-28. Author: /root/label_rigidity.
Status: exact identity and localization of the missing source estimate.
The conservative factor 2 was checked jointly with /root/mixed_current.

## QSA1. Moment setting

Consider the actual one-dimensional bounded-jump kinetic martingale used in
CEV/TBR, with compact initial phase support. Write its unweighted moment
measures at time t as rho_t, j_t, P_t, Q_t, of velocity degrees 0,1,2,3.
The bounded-jump moment estimates give finite integrated third moments on
each bounded time interval. The exact distributional equations are

    partial_t rho + partial_x j = 0,
    partial_t j + partial_x P = 0,
    partial_t P + partial_x Q = a,
    a_* rho <= a <= a^* rho.                              (QSA1.1)

Here all measures include dt; a is the conditional jump second-moment
source, not an additional regularity assumption. Assume for this note that
the WHOLE occupation is monokinetic: V_t=b(t,X_t), dt times P-almost surely.
This assumption is stronger than knowing a graph only on the singular part.

Convolve in x with a positive smooth Gaussian of width epsilon. Denote the
resulting densities by p,j,P,Q,a, temporarily suppressing epsilon. Then p>0.
The moment equations make the moments locally absolutely continuous in t,
so the following chain and product rules hold distributionally (and almost
everywhere for their time derivatives). Define

    u=j/p,
    pi=P-p u^2 >=0,
    J_3=Q-3uP+2p u^3.

The mass and momentum equations imply

    p (partial_t u+u partial_x u)=-partial_x pi.

Expanding the third moment as Q=p u^3+3u pi+J_3 therefore gives the exact
conservative identity

    a = partial_t pi + partial_x(u pi+J_3)
                                      +2 pi partial_x u. (QSA1.2)

In particular the coefficient is 2 after conversion to conservative form;
the equivalent material-derivative equation has 3 pi partial_x u.

## QSA2. The other terms genuinely vanish under whole monokineticity

For clarity the needed convergence can be proved without differentiating b.
At a fixed good t, observe Y_epsilon=X_t+epsilon Z with independent standard
Gaussian Z. Then u_epsilon(t,Y_epsilon)=E[V_t|Y_epsilon]. Since
V_t=b(t,X_t) and V_t is in L^3, approximation of b(t,X_t) in L^3 by bounded
continuous functions of X_t shows

    E|V_t-u_epsilon(t,Y_epsilon)|^3 ->0.                  (QSA2.1)

Indeed, replace V_t by a bounded continuous g(X_t), use g(Y_epsilon) as a
competitor, and apply conditional Jensen to pass from that competitor to
the conditional expectation. First take epsilon to zero and then the L^3
approximation error to zero. The convergence of g(Y_epsilon)-g(X_t) follows
by bounded convergence; no Lebesgue density of X_t is used.

Conditional Jensen bounds the error in (QSA2.1) by a constant times E|V_t|^3.
Thus time integration and the moment bound give, on compact time intervals,

    integral pi_epsilon dt dx ->0,
    integral |J_(3,epsilon)| dt dx ->0,
    integral |u_epsilon| pi_epsilon dt dx ->0.            (QSA2.2)

For the last assertion use Holder with exponents 3 and 3/2 on
E[|u_epsilon(Y_epsilon)| |V_t-u_epsilon(Y_epsilon)|^2],
and Jensen for E|u_epsilon(Y_epsilon)|^3. The first assertion follows from
the same conditional error estimate at exponent 2. These statements also
hold after multiplying by a compactly supported test.

Passing to the limit in (QSA1.2) gives the exact distributional anomaly

    a = distribution-limit_(epsilon downarrow 0)
                         2 pi_epsilon partial_x u_epsilon. (QSA2.3)

Thus the positive quadratic source is not removed by vanishing observed
variance. It requires a compensating blow-up of the spatial derivative of
the observed mean. This is the precise term that a source-sensitive
renormalization theorem would have to control.

## QSA3. Comparison with the convex-potential determinant

The first two equations in (QSA1.1) give an Airy potential phi with

    Hess_(t,x) phi = [[P,-j],[-j,rho]] >=0

as a matrix-valued measure. One can take the global-in-x representative
phi(t,x)=(1/2)E|x-X_t|: differentiating once in t and using the martingale
property of V for the next derivative gives the displayed entries, first
with a smooth convex approximation to the absolute value and then by
passage to the limit. It is finite, has at most linear growth in x, and its
positive Hessian makes it convex on each open convex time-space patch.
Under whole monokineticity the Hessian has rank-one
polar matrix rho*(b,-1) tensor (b,-1). For a full spacetime smoothing the
same algebra and convergence argument as above give

    det Hess phi_epsilon = p_epsilon pi_epsilon,
    2 pi_epsilon partial_x u_epsilon
      = [2 partial_x u_epsilon/p_epsilon]
                              det Hess phi_epsilon.      (QSA3.1)

Here one may use a compactly supported time mollifier and a spatial
Gaussian, on time intervals separated from the endpoints; positivity of
p is then retained and no time-boundary error enters. The L3 approximation
argument now observes the pair (t,X_t) instead of X_t at a fixed t.

The determinant measures of smooth convex approximations converge locally
to the Monge--Ampere measure of phi. This standard weak-continuity fact was
checked in the primary author manuscript of N. S. Trudinger and X.-J. Wang,
*The Monge-Ampere equation and its geometric applications*, Handbook of
Geometric Analysis I (2008), Lemma 2.2, manuscript page 11:
https://maths-people.anu.edu.au/~wang/publications/MA.pdf .
Formula (QSA3.1), however, does not
justify domination of a by that limiting measure: the multiplier is an
uncontrolled derivative with respect to cumulative mass and can diverge
as epsilon tends to zero. No bound for it follows from positivity of the
moment matrix, vanishing pi_epsilon, or the two zero-divergence equations.

There is also no mass-independent quantitative estimate a<=C*MA(phi) on
this information alone: multiplying all moment/source measures by m>0
multiplies a by m and the two-dimensional Monge--Ampere measure by m^2.
This scaling remark does not rule out a qualitative absolute-continuity
theorem under genuinely additional hypotheses.

Neither (QSA2.3) nor (QSA3.1) may be restricted to a Borel singular carrier
without a further flux-localization theorem. The whole-occupation scope is
essential, as in CEV2. The exact positive dt*rho source remains stronger
than deterministic-time branching sources, but no estimate closing that
distinction is established here.
