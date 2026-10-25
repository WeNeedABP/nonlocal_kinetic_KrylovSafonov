# Full-law pair dispersion strictly above the quadratic power

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary candidate, author checked; separate review
pending.** This is a spatially localized time-integrated moment, not an
endpoint moment of the full stable velocity law.

Dependencies: the actual stopped inverse moment in
`sublinear_velocity_barrier_20261025.md`, frozen
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`, separately checked in its audit;
and the actual-pair calculus of OPI/FDC. Root and the OPI author were
informed before this extension was written.

## SPD1 — Statement and the endpoint exponent

Fix d=1, 1<sigma<2, and any beta with

    1<beta<sigma,             P=1+beta in (2,1+sigma).

Let (X,V),(Y,W) be independent actual kinetic processes with dX=Vdt,
dY=Wdt, nonexplosive cadlag pure-jump velocities, zero compensated drift
under symmetric truncation, and predictable increment-even compensators
between lambda and Lambda times |w|^(-1-sigma)dw dt. Their initial
velocities are bounded. Coefficients may depend measurably on their own
full histories. Let tau<=T be any additional common stop.

For every smooth nonnegative even spatial probability density phi_delta,

    E integral_0^tau phi_delta(X_t-Y_t)|V_t-W_t|^P dt
                              <=C(1+T),                 (SPD1.1)

with C depending on sigma,lambda,Lambda,beta and the initial velocity
bound, but not on delta, the shape of phi_delta, or coefficient regularity.
The theorem assumes the existing actual process and its stopped weak
formula. No rough martingale-problem existence theorem is added.

Only beta-th endpoint moments are required, and beta<sigma. No P-th
endpoint moment is asserted; it would generally be false for the full
un-killed stable law.

## SPD2 — The odd power is convex and the collision sign reverses

For 0<epsilon<=1 put

    h_epsilon(a)=a(a^2+epsilon^2)^((beta-1)/2).

Then

    h'_epsilon(a)=(epsilon^2+beta a^2)
                         (a^2+epsilon^2)^((beta-3)/2)>0,
    h''_epsilon(a)=(beta-1)a(a^2+epsilon^2)^((beta-5)/2)
                         (3epsilon^2+beta a^2)>0  (a>0).

The function is odd and strictly convex on the positive half-line.
For a>0 and every w!=0,

    delta_w^2 h_epsilon(a)>0.                            (SPD2.1)

For 0<w<a this is convexity. For w>=a, oddness gives the difference
h(w+a)-h(w-a), and increasing increments of a convex function bound it
below by h(2a)-h(0)>2h(a). Evenness in w completes the proof.

For any even coefficient ell<=k<=L, therefore,

    L_k h_epsilon(a)=sgn(a)q_(k,epsilon)(a),
    0<=q_(k,epsilon)(a)
      <=C L |a|(|a|+epsilon)^(beta-sigma-1)
      <=C L(|a|+epsilon)^(-(sigma-beta)).                 (SPD2.2)

The symmetric integral is absolutely convergent: beta<sigma controls the
large increments and smoothness controls the small ones. For completeness,
the quantitative bound follows by scaling epsilon to one. At small a,
differentiation at zero gives

    q'_(1,1)(0)=integral[h'_1(w)-h'_1(0)]|w|^(-1-sigma)dw,

which is finite and positive. Its integrand is O(w^2) near zero; at infinity
h'_1(w)=O(1+|w|^(beta-1)), which is integrable against the displayed kernel.
Uniform derivative domination near a=0 gives q_(1,1)(a)<=Ca on [0,1].
For |a|>=epsilon, scale by |a|. On |w|/|a|<=1/2 use the uniform Hessian
bound away from zero; on the complement use C(1+|w/a|^beta). This gives
q<=C|a|^(beta-sigma). The increment sign compares variable k directly with
its upper constant, without pair symmetry or coefficient differentiation.
A matching lower bound follows by the same fixed annulus, but is not
needed for SPD1.

## SPD3 — The signed charge is integrable for every beta>1

Put D=X-Y, A=V-W and

    Theta_delta(z)=integral_0^z phi_delta(y)dy,
    |Theta_delta|<=1/2.

The difference compensator has even coefficient between 2lambda and
2Lambda. By SVB, its actual stopped inverse occupation is bounded at an
exponent kappa_0>sigma-1. Since beta>1,

    0<sigma-beta<sigma-1<kappa_0.

Consequently SPD2.2 and the actual inverse-moment estimate give

    E integral_0^tau q_(t,epsilon)(A_t)dt<=C(1+T),        (SPD3.1)

uniformly in epsilon. The strict exponent margin holds for every finite
ellipticity contrast. There is no requirement that the two marginal
kernels coincide.

Stopped Dynkin for Theta_delta(D)h_epsilon(A) gives

    E integral_0^tau phi_delta(D_t)
            A_t^2(A_t^2+epsilon^2)^((beta-1)/2)dt
      =E[Theta_delta(D_tau)h_epsilon(A_tau)]
         -E[Theta_delta(D_0)h_epsilon(A_0)]
         -E integral_0^tau Theta_delta(D_t)
                        sgn(A_t)q_(t,epsilon)(A_t)dt.    (SPD3.2)

The last sign is the opposite of the concave-power OPI formula. Its
absolute value, rather than a favorable sign, is bounded by SPD3.1.
For epsilon<=1,

    |h_epsilon(a)|<=C(1+|a|^beta).

Choose a Lyapunov exponent strictly between beta and sigma. Its stopped
moment bound supplies uniform integrability for the endpoint expressions
under velocity localization, including every exit overshoot. For fixed
epsilon the collision integrand is bounded. The nonnegative transport
integrals pass monotonically as velocity stopping balls increase. These
facts justify the unlocalized identity and bound its right side uniformly
in epsilon by C(1+T).

Finally epsilon down to zero makes the transport integrand converge to
phi_delta(D)|A|^(1+beta). Since beta>1 it decreases, rather than increases,
with decreasing epsilon. Fatou's lemma suffices for the asserted upper
bound; alternatively its epsilon=1 integral is already finite and gives
dominated convergence. This proves SPD1.1 without a P-th endpoint moment.

## SPD4 — Surviving laws and the actual conditional moment weight

If mu_t is a surviving law under any stopping/killing rule applied to one
actual process, independent copies and the common first-killing stop give

    integral_0^T double_integral phi_delta(x-y)|v-w|^P
                  dmu_t(x,v)dmu_t(y,w)dt<=C(1+T).        (SPD4.1)

Use the full compensator before the stopping event and retain its endpoint
jump. This includes first-large-jump killing without assigning the full
lower bound to the retained truncated generator.

For the spatial posterior P_(delta,t,x) and its mean u_delta, Jensen gives
the following bound using an independent copy W' of the SAME posterior:

    E_(delta,t,x)|W-u_delta|^P
       <=E_(delta,t,x) E_(delta,t,x)|W-W'|^P.

At an original state (x,v) there is the simpler exact relation

    integral phi_delta(x-y)|v-w|^P dmu_t(y,w)
       =m_delta(t,x) E_(delta,t,x)|v-W|^P.                (SPD4.2)

Thus SPD4.1 directly controls the original-path density-weighted quantity
on the right of SPD4.2. It is not an unweighted global P-th moment, nor
is it automatically the spatial-Lebesgue integral
integral m_delta E_delta|V-b|^P dx used in CDE2. The density and observation
weights must be retained in any transfer.

On a high-core Gaussian posterior, a finite conditional P>2 moment does
supply the local estimate

    E_delta|V-b|^2
       <=C r^2 d+C(E_delta|V-b|^P)^(2/P)d^(1-2/P),
    d=1-q.

Choosing epsilon<1-2/P leaves a positive deficit power in the singular
core-entropy covariance estimate. SPD provides a new full-law weighted
input for attempting that transfer. It does not, by itself, resolve the
Gaussian observation-weight mismatch or the zero-smoothing trace problem.

## Exact scope

The positive result is a uniform actual pair dispersion moment at every
power 2<P<1+sigma in d=1 and sigma>1, with arbitrary measurable full-class
kernels. Above-quadratic endpoint velocity moments are neither used nor
claimed. No projected uniform integrability, center-entry recursion,
zero-variance entropy trace, or target Holder estimate follows here.
