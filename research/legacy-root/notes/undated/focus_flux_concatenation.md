# Time-window gain and countable concatenation of closed-focus flux bounds

Version FFC1, 2026-10-24. Written auxiliary candidate; self-checked,
separate review pending. The source CFS1--CFS5 is
`closed_focus_spatial_flux.md`, frozen blob
`2e1f2ea6efc9ef99e567250100841224fbdae53f`. Its proof remains unchanged.
This note does not claim the target Holder estimate from the flux bound;
the entropy/comparison interfaces would have to be checked separately.

## FFC1 — A quantitative short-window estimate

Keep the one-dimensional, 1<sigma<2, actual un-killed finite-cutoff
closed-focus law and independent velocity-label probability J of CFS.
Write

    gamma=(2sigma-1)/(3sigma),  0<gamma<1/2.

On any physical interval I=[s,s+L] of length 0<L<=1 on which one
closed-focus coefficient is used,

    integral_I integral_0^1 sqrt(F_x(S_h J_v mu_t)) dh dt
       <=C L^gamma.                                  (FFC1.1)

The initial law at s is arbitrary. The constant is independent of the
focus parameter, microscopic cutoff, J and every coefficient variation.
If J has mean zero and variance m, the corresponding label flux obeys

    integral_I integral_0^1 integral
       |q_h partial_x p_h|/p_h dz dh dt
       <=C sqrt(m)L^gamma,                            (FFC1.2)

and the same statement holds with denominator 1+p_h.

Here are the scale calculations. In CFS4 write b=1+1/sigma,
B=3/(2sigma+2), H=h^(-3/2). The directional term is bounded both by
L H and by C h^(-B), so its time integral is at most

    C min(L h^(-3/2),h^(-B)).

The crossover auxiliary scale is

    h_0=L^[2(sigma+1)/(3sigma)].

Integrating h^(-B) on(0,h_0) and L h^(-3/2) on(h_0,1) gives
C L^gamma in each case. This includes the two possible singular centers,
the window's initial time and its prescribed focus.

For the coordinate-change term in CFS4.4, a symmetric interval about
the focus maximizes the integral of the decreasing function of distance.
Consequently its time integral is bounded by

    C L h^(-3/2),                         h>=L,
    C h^(-1/2)(1+log(L/h)),                0<h<L.

The h integrals of both pieces are at most C sqrt(L). Since gamma<1/2
and L<=1, this is at most C L^gamma. The same Cauchy--Schwarz argument
as CFS5 then proves the two label-flux bounds.

## FFC2 — One actual process with countably many prescribed focus pieces

Let {I_j} be countably many disjoint open physical-time intervals whose
union has full Lebesgue measure in a fixed time domain. On each I_j fix
an arbitrary real number T_j^* and an arbitrary Borel even b_j in
[lambda,Lambda]. Define on that interval

    k(t,x,v,w)=b_j(t,x+(T_j^*-t)v,(T_j^*-t)w),

with an arbitrary admissible assignment at t=T_j^*. On the remaining
null set assign k=lambda. Use one fixed physical velocity cutoff delta:

    k_delta=lambda for |w|<delta;  k_delta=k otherwise.

This defines a single Borel globally elliptic coefficient and a single
actual global process. Its constant lambda-stable driver and residual
proposal process are not restarted at interval boundaries. On every
bounded time interval, the residual proposal rate is bounded by
C Lambda delta^(-sigma), independently of the number of focus pieces.
The usual finite-proposal recursion therefore constructs the process
across all accumulation points of the partition. The deterministic null
set of unassigned boundary times has zero jump intensity and does not
affect the drift integral. No separate limiting concatenation of path
laws is needed.

Let I be any interval of length at most one. Put L_j=|I intersect I_j|,
and ignore intersections of zero length. On each nonempty intersection,
the actual law at its left endpoint is an admissible arbitrary initial
law for FFC1. The future drivers are independent of that state at the
deterministic starting time. Its coefficient on this intersection is
exactly the indicated closed-focus one. Thus FFC1 applies to the
unchanged actual process on that piece. This uses conditional initial
laws, not a reset of either phase variable or of any driving noise.

By Tonelli's theorem for the nonnegative Fisher and absolute-flux
integrands,

    integral_I integral_0^1 sqrt(F_x(S_h J_v mu_t)) dh dt
       <=C sum_j L_j^gamma,                           (FFC2.1)

and, for the mean-zero label of variance m,

    integral_I integral_0^1 integral
       |q_h partial_x p_h|/p_h dz dh dt
       <=C sqrt(m) sum_j L_j^gamma.                   (FFC2.2)

Again the latter holds with denominator 1+p_h. Infinite sums are
permitted; the assertion is informative precisely when the displayed
sum is finite. Each initial law and the posterior q_h are those of the
single actual process, not of separately chosen piecewise marginals.

## FFC3 — A scale-uniform condition and geometric examples

A sufficient scale-uniform condition on the prescribed partition is

    sum_j |I intersect I_j|^gamma <= A |I|^gamma         (FFC3.1)

for every physical interval I under consideration of length at most one.
Under this condition FFC2 has right sides C A |I|^gamma and
C A sqrt(m)|I|^gamma, respectively. The condition is invariant under
affine time rescaling when imposed on the corresponding family of
intervals: all lengths acquire the same power gamma.

Consecutive intervals whose lengths decrease geometrically toward one
accumulation endpoint satisfy FFC3.1 uniformly. More precisely, suppose
L_(j+1)<=rho L_j with one fixed 0<rho<1 and the intervals occur in this
order without gaps. Any test interval I meets at most two pieces only
partially; their total contribution is at most 2|I|^gamma. All pieces
strictly between them are complete, and their largest length is at most
|I|. Their gamma-powers form a series bounded by
|I|^gamma/(1-rho^gamma). The same argument applies if the test interval
contains the accumulation endpoint and hence an infinite tail. Therefore

    A=2+(1-rho^gamma)^(-1)

is sufficient. Adding a bounded number of exterior intervals only adds
that number to A. The focus parameter T_j^* may vary independently from
piece to piece; it need not equal any endpoint of I_j.

In contrast, N equal pieces filling one test interval have
sum_j L_j^gamma=N^(1-gamma)|I|^gamma. Thus this proof does not give a
uniform constant for arbitrary increasingly rapid focus switching.

## FFC4 — Exact time-reversal and kinetic-scaling interfaces

These statements concern closure of the coefficient class, not an
unproved extension of a flux inequality to a different PDE convention.
Reflect the physical clock and velocity by

    r=t_0-t,  V=-v,  W=-w.

The interval I_j becomes I'_j={t_0-t:t in I_j}, and its focus becomes
T'_j=t_0-T_j^*. Direct substitution gives

    x+(T_j^*-t)v=x+(T'_j-r)V,
    (T_j^*-t)w=(T'_j-r)W.

Thus the reflected coefficient has exactly the same form, with

    b'_j(r,y,z)=b_j(t_0-r,y,z).

Evenness and the ellipticity interval are unchanged. Interval lengths,
their intersections, the constant A in FFC3.1 and the physical cutoff
delta are unchanged as well. Arbitrary real focus parameters are needed
to make this reflected class remain within the stated scope.

For a positive kinetic scale rho, a base point (t_0,x_0,v_0), and

    t=t_0+rho^sigma tau,
    x=x_0+rho^sigma tau v_0+rho^(1+sigma)X,
    v=v_0+rho V,  w=rho W,

put T'_j=(T_j^*-t_0)/rho^sigma. Then exactly

    x+(T_j^*-t)v
      =x_0+(T_j^*-t_0)v_0
         +rho^(1+sigma)[X+(T'_j-tau)V],
    (T_j^*-t)w=rho^(1+sigma)(T'_j-tau)W.

The fixed phase offset, common phase/increment scale, and time change
are absorbed into a new Borel b'_j with the same ellipticity and evenness.
The time intervals become (I_j-t_0)/rho^sigma, and the one global
velocity cutoff becomes delta/rho. For every permitted test interval J,

    sum_j |J intersect ((I_j-t_0)/rho^sigma)|^gamma
      =rho^(-sigma gamma)
        sum_j |(t_0+rho^sigma J) intersect I_j|^gamma
      <=A|J|^gamma.                                   (FFC4.1)

If FFC3.1 is imposed only on intervals of length at most one, this
calculation applies whenever the corresponding original interval has
length at most one; in particular all local scales rho<=1 preserve
that unit-window condition. The transformed coefficient still uses
one process and one cutoff across all transformed pieces.

## FFC5 — Exact scope

The result gives an actual-time absolute flux budget for a specified
class of genuinely position-dependent kernels with a quantitative
partition condition. It includes geometric focus cascades with one
global microscopic cutoff and their accumulation time. The estimate
does not require a smooth or finite-density velocity-label law; finite
variance is used only for the flux conclusion.

No assertion is made here for killed-law Fisher information or killed-law
fluxes, nor is a Holder theorem inferred merely from a bound on the
un-killed nonlinear flux. The full target permits kernels with no
prescribed closed-focus partition and no bound on A. It remains outside
the established scope.
