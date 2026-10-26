# A fixed-population kinetic Green potential and projected occupation powers

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary candidate, author checked; independent review
pending. This is an actual-process occupation theorem in its stated
coupling scope, not a proof of projected uniform integrability.

Dependencies are the actual all-q directional-tail construction LTA in
`linear_tail_all_dimensions_20261025b.md`, its frozen-direction heat
interpolation TAD, and the global phase-area estimate GPA in
`global_phase_area_barrier_20261025b.md`. The computations needed below
are repeated. The new ingredient is a Green potential integrated along
future free transport, rather than another terminal determinant moment.

## KGP1. Scope, parameters, and the Green kernel

Let d>=1, 0<sigma<2. Consider an existing nonexplosive actual LTA
simultaneous directional-tail population of N particles. Write its RAW
coordinate states as (x_i,v_i), with x_i'=v_i. Write (X_i,V_i) for
the CENTERED population states, obtained by subtracting the respective
population means, so X_i'=V_i also. Set

    A=|X|^2, B=|V|^2, C=X dot V, Delta=AB-C^2.

At a frozen directional event (theta,q), the private scalar marks have
the TAD continuous interpolation dM_i=a_i dB_i with
ell sqrt(q)<=a_i<=L sqrt(q), where 0<ell<=L are structural. The
underlying stable clock has all q>0. The coefficient maps may depend
predictably on the entire population for the joint-process assertions.
One-time iid marginal transfer below separately requires own-coordinate
coefficient rules and iid initial states.

Fix p>=2 and an integer N with

    ell^2(N-1)>=2(p+2)L^2,
    ell^2(N-2)>=2(p+1)L^2.                         (KGP1.1)

The second condition is GPA's condition at beta=p-1. No integrality
condition on p or beta is needed for the joint GPA estimate. Write

    b=2+2/sigma, a=2/b=sigma/(1+sigma),
    D_h=r^2+|X+hV|^2+kappa h^b,
    K_h=D_h^(-p/2),
    U_r(X,V)=integral_0^infinity K_h(X,V)dh, r>0. (KGP1.2)

Choose kappa>0 sufficiently small, structurally in p,N and the slope
bounds, as specified below. Since p>a,

    0<=U_r<=integral_0^infinity(r^2+kappa h^b)^(-p/2)dh
                                      =C r^(a-p). (KGP1.3)

The integration parameter h is future free-flight time. It is not an
actual random clock and is not a changing population selection rule.
For negative physical transport, replace X+hV by X-hV throughout;
all conclusions are identical.

## KGP2. Frozen-direction collision and exact transport cancellation

Fix h>0, and put Y=X+hV. Let P remove the block mean. Under a
frozen-direction mark, Y changes by h P(M_i theta)_i. The uncentered
velocity covariance D=diag_i(a_i^2 theta theta^T) satisfies

    tr(PD)>=ell^2 q(N-1),
    Y^T D Y<=L^2q |Y|^2.

Differentiating K_h in V gives the interpolation drift bound

    (1/2)tr(D D_V^2K_h)
      <=-(p/2)h^2q [ell^2(N-1)-(p+2)L^2]D_h^(-(p+2)/2).
                                                               (KGP2.1)

The regularizing terms in D_h are constant during this interpolation.
Also E D_h(V+M(u)theta)<=D_h(V)+N L^2h^2qu. Integrating KGP2.1
in u, using Jensen on the negative power, and retaining the clock
annulus q in [D_h/(Nh^2),2D_h/(Nh^2)] gives, exactly as in GPA2,

    L_joint K_h<=-c_(p,d) N^(sigma/2)
                              h^sigma D_h^(-sigma/2)K_h.       (KGP2.2)

Every other q scale is nonpositive by KGP2.1. The all-q actual
construction is essential: the retained annulus is present at every
state and every h>0. This is not an independent-coordinate jump
generator inequality.

For the physical transport T=sum V_i dot partial_(X_i), direct
differentiation gives

    T K_h=partial_h K_h+(pb/2)kappa h^(b-1)D_h^(-1)K_h.
                                                               (KGP2.3)

Since D_h>=kappa h^b and b sigma/2=1+sigma,

    kappa h^(b-1)D_h^(-1)
                   <=kappa^(sigma/2)h^sigma D_h^(-sigma/2).

Choose kappa so that (pb/2)kappa^(sigma/2)
<=c_(p,d)N^(sigma/2)/2. Thus, with G=T+L_joint,

    G K_h<=partial_hK_h
              -(c_(p,d)/2)N^(sigma/2)
                                h^sigma D_h^(-sigma/2)K_h.     (KGP2.4)

Integrating h, the endpoint at infinity vanishes and K_0=(r^2+A)^(-p/2).
It follows that

    G U_r<=-(r^2+A)^(-p/2).                         (KGP2.5)

This is a genuine Green inequality with a position-only occupation
source. The high-velocity free-flight exit and the low-velocity stable
collision exit enter the same pointwise calculation.

## KGP3. Analytic and stopped-Dynkin justification

For each fixed r>0, U_r is bounded and has bounded velocity derivatives
through order two. Differentiate under the integral: the global Hessian
bound is C h^2(r^2+kappa h^b)^(-(p+2)/2), integrable both near zero
and infinity because p>a and b>3. The first derivative and the spatial
derivatives are handled by the corresponding smaller powers of h.

The potentially unbounded factor V in T U_r is dealt with by KGP2.3,
not by separately bounding V and partial_X U_r. In fact the integrated
positive term there is at most

    (pb/2)kappa integral_0^infinity
               h^(b-1)(r^2+kappa h^b)^(-p/2-1)dh=r^(-p).

Together with the h endpoints this bounds T U_r globally by 2r^(-p)
in absolute value. For the jump interchange, the bounded Hessian and
bounded-function estimates for the heat interpolation, split at its
natural q scale, give

    |L_joint K_h|<=C N^(sigma/2)h^sigma
                               (r^2+kappa h^b)^(-(p+sigma)/2).

The right side is integrable in h and its integral is C r^(-p).
One can first truncate the q clock, interchange finite integrals, then
use these absolute estimates. Thus KGP2.5 and bounded-test Dynkin
are justified for each actual LTA approximation, with constants
independent of its approximation parameter.

For deterministic t_*>0, a bounded stopping time tau>=t_*, and an
event E in F_(t_*), apply Dynkin from t_* with indicator 1_E and
discard the nonnegative stopped terminal value. This gives

    E[1_E integral_(t_*)^tau (r^2+A_t)^(-p/2)dt]
                                     <=E[1_E U_r(X_(t_*),V_(t_*))].
                                                               (KGP3.1)

The same formula applies to a possibly earlier killing time by taking
E={tau_kill>t_*} and stopping at min(tau_kill,T) on that event.
The exit jump's receiving value causes no difficulty: U_r is globally
bounded and nonnegative, including at arbitrary velocity overshoots.
No survivor normalization or conditional iid assertion at a joint
stopping time is used.

## KGP4. Positive-age occupation and the exact velocity cost

For p>1, B>0 and Delta>0, dropping the nonnegative kappa term and
extending the free-flight integral to the whole line gives

    U_0:=lim_(r downarrow0)U_r
      <=integral_R [B(h+C/B)^2+Delta/B]^(-p/2)dh
       =c_p B^((p-2)/2)Delta^(-(p-1)/2),            (KGP4.1)

where c_p=integral_R(1+y^2)^(-p/2)dy. In particular c_2=pi and

    U_0<=pi Delta^(-1/2)                  when p=2. (KGP4.2)

GPA4 at beta=p-1 gives

    E Delta_(t_*)^(-(p-1)/2)
                 <=C t_*^(-(p-1)(1+2/sigma)).       (KGP4.3)

It excludes Delta=0 almost surely at the deterministic positive age.
Consequently, for p=2 and ANY bounded tau>=t_*, KGP3 and monotone
convergence prove the moment-free full-population estimate

    E integral_(t_*)^tau A_t^(-1)dt
                               <=C t_*^(-1-2/sigma).          (KGP4.4)

No velocity support or initial velocity moment is required for KGP4.4.
For p>2, let tau_kill be a stopping rule such that, on
{tau_kill>t_*}, all the uncentered velocities at t_* have norm at
most R. Then B_(t_*)<=N R^2. Hence, for finite T>t_*,

    E integral_(t_*)^T 1_(t<tau_kill) A_t^(-p/2)dt
       <=C_(p,N) R^(p-2)t_*^(-(p-1)(1+2/sigma)).    (KGP4.5)

For example, kill on the first exit of ANY coordinate velocity from
B_R, possibly together with additional position or time exits. The
velocity bound is used only at the starting age on the event all
coordinates are still alive. The proof does not delete the original
jumps or impose compact support on a later unrestricted law. Ordinary
stable tails need not have moments of order p-2 for large p; that is
why the alive-event restriction matters in KGP4.5.

## KGP5. Correct one-time transfer to iid actual marginal laws

Now assume the actual coefficient rule of each coordinate depends only
on its own state/history in the identical prescribed way, with iid
initial states. Allow an identical own-coordinate killing rule tau_i
and let tau_kill=min_i tau_i. Let mu_t^kill be the actual one-coordinate
subprobability law E[1_(t<tau_i)delta_(x_i,v_i)] of the RAW coordinate.
Conditional on the common LTA clock, these raw coordinate paths,
including their own-coordinate killing flags,
are iid; write their common conditional sublaw mu_t^clock. Then
mu_t^kill=E mu_t^clock.

For ANY real p>0 and r>0, the functional

    J_(r,p)(mu)=integral (r^2+A)^(-p/2) mu^(tensor N)(dz_1...dz_N),
    z_i=(x_i,v_i), A=sum_i|x_i-N^(-1)sum_j x_j|^2,

is convex on finite nonnegative RAW phase measures. The centered
coordinates themselves are not independent; centering occurs only inside
the N-particle integrand. Indeed the elementary formulas

    (r^2+A)^(-p/2)=Gamma(p/2)^(-1)
                  integral_0^infinity l^(p/2-1)e^(-l r^2)e^(-l A)dl,
    e^(-l A)=(Nl/pi)^(d/2) integral_R^d
                         product_i e^(-l|x_i-y|^2)dy

represent J as a positive integral of
[integral e^(-l|x-y|^2)dmu(x,v)]^N. Thus conditional-clock Jensen
gives at EACH deterministic t

    J_(r,p)(mu_t^kill)
       <=E J_(r,p)(mu_t^clock)
        =E[1_(t<tau_kill)(r^2+A_t)^(-p/2)].         (KGP5.1)

Integrate this one-time inequality and use KGP4. There is no independent
particle path-supermartingale claim. Letting r decrease to zero gives,
for admissible p>=2 and the stated velocity killing,

    integral_(t_*)^T integral A^(-p/2)
                      (mu_t^kill)^(tensor N)(dz)dt
       <=C R^(p-2)t_*^(-(p-1)(1+2/sigma)).          (KGP5.2)

At p=2 the same conclusion holds for unrestricted probability marginal
laws with no velocity bound and with right side C t_*^(-1-2/sigma).
This is a positive, time-integrated projected concentration estimate
for actual marginal laws, not only for the specially coupled population.

## KGP6. Gaussian cluster estimate and the dimension threshold

Let m_t be the spatial marginal of mu_t^kill. Denote the right side of
KGP5.2 by C_*. Both of the following follow from KGP5.2:

    integral_(t_*)^T (m_t)^(tensor N){A<=r^2}dt<=C_* r^p,
    integral_(t_*)^T integral e^(-A/(2r^2))m_t^(tensor N)(dx)dt
                                                  <=C_p C_* r^p. (KGP6.1)

For the second, use e^(-z/2)<=C_p z^(-p/2). If g_r is the normalized
d-dimensional Gaussian of covariance r^2 I, exact Gaussian integration
gives

    integral_(R^d) (g_r*m_t)^Ndy
      =N^(-d/2)(2pi r^2)^(-d(N-1)/2)
                     integral e^(-A/(2r^2))m_t^(tensor N)(dx).

Therefore

    integral_(t_*)^T ||g_r*m_t||_N^Ndt
                            <=C C_* r^(p-d(N-1)).  (KGP6.2)

This is a genuine occupation concentration power, but its exponent
is SUBCRITICAL for a density bound. A uniform Gaussian cluster estimate
of order r^(d(N-1)) would imply an L^N spacetime density. The present
range does not reach it. Even if the convenient factor two in KGP1.1
were replaced by an arbitrarily small strict positivity margin, the
radial collision calculation would still require

    p<(ell^2/L^2)(N-1)-2<=N-3<d(N-1).             (KGP6.3)

GPA at beta=p-1 imposes a corresponding restriction. With the actual
stated factor two, the available range is smaller still.

The endpoint must be phrased in terms of Gaussian clusters or a
logarithmically renormalized potential. Literal finiteness of
integral A^(-p/2)m^(tensor N) at p>=d(N-1) fails even for a smooth
nonzero density m: the diagonal transverse dimension is d(N-1),
so radial integration already diverges at equality. Thus one must not
formally set p=d(N-1) in KGP5.2 to claim a density theorem.

For a further algebraic scope check, an Ahlfors Cantor spatial law of
dimension delta with delta(N-1)>p has finite inverse sample-spread
moment while remaining singular; the computation is the same
small-ball argument as PAS in `phase_area_singular_law_obstruction_20261025c.md`.
Taking that law constant in an abstract time parameter shows that the
received subcritical estimate alone does not imply uniform integrability.
It is NOT asserted to be an actual kinetic evolution.

## Precise outcome and next obligation

The future-flight Green potential supplies a new actual fixed-label
occupation estimate and a valid convex transfer to actual iid marginal
laws. It gains one spatial inverse power over the starting inverse-area
exponent; p=2 is completely velocity-moment-free, while higher p is
available for killed laws through a bound only on the alive starting
velocities. No changing quantile memberships enter the theorem.

The unresolved task is a critical Gaussian-cluster estimate, a suitable
logarithmic endpoint, or another dynamic mechanism that upgrades these
subcritical concentration powers to projected uniform integrability or
solution-specific overlap. The present radial Green collision sign has
the exact deficit KGP6.3 and does not provide that upgrade.
