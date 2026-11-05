# A scalar-amplitude color-coding probe has an actual kinetic duration cost

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

An instantaneous coefficient-coded velocity-variance gain can survive
the negative Fisher term in FCE. For a controlled, genuinely full-kernel
example, however, a same-sign near-extremal semigroup-color gap cannot
persist throughout a physical interval longer than C d^(sigma/(1+sigma)).
The duration bound is proved on the actual infinite-activity dynamics
by an exact scalar time change and a BV occupation estimate. It does
not settle the general FCE covariance residual or the target problem.

Complete inputs read: FCE `finite_clock_colored_entropy_balance_20261026.md`,
frozen `87305722832578d82b6424218b79195bf85bb924`, and its SIC/AVI inputs.
The additive stable density estimate used below is proved directly.

## SCD1. Why the combined interpolation term need not be negative

At one frozen physical age, take two equally weighted pre-states
(x,v)=(-d,0),(d,0), with smooth spatial color F=beta_d(x) equal to 0
and 1 at these states. Let the frozen linear tail maps be b_0 B_q and
b_1 B_q, with 0<b_0<b_1 fixed. Since F is independent of v,

    Gamma_K(F)=0,       J_q=0,       b_s^color=0

at this snapshot. Inside the heat interpolation the source color stays
fixed, but the two velocity variances become b_i^2 s. At its beginning
the Gaussian observation with covariance a(qE_v+C_h) hides the spatial
labels as d tends to zero. At its end the two velocity variances differ,
so its posterior color variance is strictly positive even in that limit.
For instance the bounded statistic cos(v/sqrt(q)) has different means
under the two final centered velocity Gaussians whenever h/q^alpha stays
in a fixed compact positive interval and the normalized copied clock
mass is bounded. Conditional Cauchy--Schwarz gives a positive posterior
variance from this difference of means.

Thus SIC's combined integral of the coefficient/color Hessian term and
negative Fisher term can be positive while instantaneous outgoing color
energy is zero. Averaging the Gaussian amplitude over a fixed interval
does not change this conclusion. This is only a snapshot test. The PDE
time derivative of such a spatial color is not zero, and its subsequent
velocity dependence must not be omitted.

## SCD2. A full-class scalar-amplitude model realizing that coefficient pattern

Fix 0<sigma<2 and a symmetric scalar sigma-stable Levy process L with
characteristic exponent c|xi|^sigma. Let a be a fixed smooth positive
monotone profile, constant outside a bounded interval, with

    0<a_min<=a<=a_max<infinity.

Let beta be a smooth nondecreasing [0,1]-valued profile, constant 0
and 1 outside a bounded transition interval. For d>0 set

    a_d(x)=a(x/d),      beta_d(x)=beta(x/d).

The actual kinetic generator is

    A_d=v partial_x+a_d(x)^sigma L_stable.

Its jump kernel is a_d(x)^sigma times the fixed symmetric stable density,
so its lower and upper ellipticity constants are independent of d.
This is a full infinite-activity member of the target kernel class,
with smooth coefficients for each d. There is no residual-jump deletion.

The law is constructed explicitly below. We study its actual bounded
semigroup colors P_t^d beta_d, without requiring an unproved regularity
theorem for them. Any classical realization of those colors obeys the
same probabilistic estimate.

## SCD3. Exact space and clock changes

Define the increasing, uniformly bi-Lipschitz coordinate

    phi_d(x)=integral_0^x a_d(z)^sigma dz,
    g_d(y)=a_d(phi_d^(-1)(y))^(-sigma).

Use the SAME additive stable path for two initial positions x_0,x_1
and a common initial velocity v_*. Put

    y_i=phi_d(x_i),
    V_s^*=v_*+L_s,
    Y_s^i=y_i+v_*s+integral_0^s L_r dr,
    t_i(s)=integral_0^s g_d(Y_r^i)dr,
    tau_i=t_i^(-1).

Both clocks are strictly increasing onto [0,infinity), with derivatives
between a_max^(-sigma) and a_min^(-sigma). Define

    X_t^i=phi_d^(-1)(Y_(tau_i(t))^i),
    V_t^i=V_(tau_i(t))^*.

These are actual copies of A_d started from (x_i,v_*). Indeed, before
time change, d phi_d^(-1)(Y_s)/ds=g_d(Y_s)V_s^*. Since dt/ds=g_d(Y_s),
the physical spatial derivative is V. The inverse clock has derivative
a_d(X_t)^sigma, so the time-changed stable velocity generator is exactly
a_d(X_t)^sigma L_stable. This path construction uses no derivative of
a_d in its estimates.

The two operational spatial paths differ by the fixed shift

    Delta=y_1-y_0,       |Delta|<=a_max^sigma |x_1-x_0|. (SCD3.1)

## SCD4. A uniform BV shift-occupation estimate for additive kinetics

Let Z_s=y_0+v_*s+integral_0^s L_rdr. Integration by parts in the stable
stochastic integral gives

    E exp(i xi integral_0^s L_rdr)
      =exp[-c |xi|^sigma s^(sigma+1)/(sigma+1)].

The one-dimensional stable density is bounded: Fourier inversion bounds
its supremum by a constant times integral exp(-c|xi|^sigma)dxi, which is
finite. Scaling therefore gives

    ||density(Z_s)||_infinity<=C s^(-1-1/sigma).   (SCD4.1)

For any bounded BV function b on R, the translation estimate is
||b(.+Delta)-b||_1<=TV(b)|Delta|. Consequently

    E |b(Z_s+Delta)-b(Z_s)|
      <=min(2||b||_infinity, C TV(b)|Delta| s^(-1-1/sigma)).

Set theta=sigma/(1+sigma), so 0<theta<1. Splitting the time integral
where its two bounds agree yields

    E integral_0^infinity |b(Z_s+Delta)-b(Z_s)|ds
      <=C_sigma ||b||_infinity^(1-theta)
                   TV(b)^theta |Delta|^theta.     (SCD4.2)

The bound is uniform in y_0 and v_*. For constant b the left side is
zero, with the evident interpretation of the right side.

## SCD5. Physical clock disagreement has the same duration bound

The functions g_d are uniformly bounded and have uniformly bounded
total variation: monotone composition with phi_d^(-1) preserves total
variation, and dilation by d does not change it. Thus SCD4.2 gives

    E sup_(s>=0)|t_1(s)-t_0(s)|<=C |Delta|^theta.

If m=a_max^(-sigma), both t_i have derivative at least m. The elementary
inverse-clock comparison gives

    sup_(t>=0)|tau_1(t)-tau_0(t)|
       <=m^(-1) sup_(s>=0)|t_1(s)-t_0(s)|.

Hence

    E sup_(t>=0)|tau_1(t)-tau_0(t)|<=C |Delta|^theta. (SCD5.1)

The all-time integrals in SCD4--5 are finite almost surely because their
nonnegative expectations are finite. No conditioning on a future
position or clock event is used.

## SCD6. A signed actual-time estimate for every physical interval

Define

    b_d(y)=beta_d(phi_d^(-1)(y)) g_d(y).

Its sup norm and total variation are uniform in d, by the BV product
bound and the uniform variation bounds for beta_d and g_d. For any
finite physical interval I=[t_0,t_1], change variables by the actual
clock separately in each path:

    integral_I beta_d(X_t^i)dt
      =integral_(tau_i(t_0))^(tau_i(t_1)) b_d(Y_s^i)ds.

Subtract these expressions. The common-interval integrand difference
is bounded by integral_0^infinity |b_d(Y_s^1)-b_d(Y_s^0)|ds. The two
endpoint discrepancies are at most ||b_d||_infinity times
|tau_1(t_0)-tau_0(t_0)|+|tau_1(t_1)-tau_0(t_1)|. Apply SCD4.2 and SCD5.1,
then Fubini, to obtain the actual semigroup estimate

    |integral_I [P_t^d beta_d(x_1,v_*)
                       -P_t^d beta_d(x_0,v_*)]dt|
                  <=C |x_1-x_0|^theta.            (SCD6.1)

Constants depend on sigma, the stable normalization, the fixed bounds
and variations of a and beta, but not on d, I, or the common v_*.
This is an ABSOLUTE VALUE OF A SIGNED TIME INTEGRAL. It is not an
integral of absolute pointwise semigroup differences, and does not
assert total-variation overlap at each individual time.

In particular, if throughout a physical interval I the same-sign gap
P_t^d beta_d(x_1,v_*)-P_t^d beta_d(x_0,v_*) is at least kappa>0, then

    |I|<=C kappa^(-1)|x_1-x_0|^(sigma/(1+sigma)).  (SCD6.2)

For x_i=+/-d this is the kinetic duration scale d^(sigma/(1+sigma)).
Thus the snapshot's positive color-information gain cannot persist as
a same-sign near-extremal semigroup gap over a fixed positive physical
window in this controlled example.

## SCD7. Limitation for the full research problem

The argument uses an actual scalar time-change representation available
for K(x,w)=a_d(x)^sigma |w|^(-1-sigma), a common initial velocity, and
uniform BV of the two profiles. General state-, time-, and radius-
dependent kernels do not have this representation. The signed time
average also does not identify solutions at different physical clocks.

SCD demonstrates an actual physical-duration payment for the simplest
coefficient-color coding mechanism, with no forward-density uniform
integrability. It does not bound FCE's general Hbar term, prove actual
same-time spatial overlap, or resolve the target Hölder estimate.
