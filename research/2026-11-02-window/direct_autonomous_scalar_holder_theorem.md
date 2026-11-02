# A complete interior Holder proof for autonomous Borel scalar amplitudes

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: complete PROPER-CLASS proof candidate, conditional only on the
explicitly proved SAC stopped-component lemma; self-checked, independent
audit requested. It does not resolve the arbitrary-row repository target.

Historical scope: XIH in
`research/2026-10-28-continuation/position_independent_exact_holder.md`
already states a broader position-independent theorem, with an
independent audit conditional on its separately audited reduction chain.
The affine-scalar ASC theorem is broader in another direction. ASH is
a direct constructive alternative through actual stopping and explicit
nonlocal tail iteration; its proper-class theorem is not a new
enlargement of those inherited scopes.

## ASH1. Exact proper-class statement

Fix d>=1, 0<sigma<2, and 0<lambda<=Lambda. Let a:R^d->[lambda,Lambda]
be arbitrary Borel and consider bounded classical solutions of

    (partial_t+v.grad_x)f=a(v)L_nu f+h,
    nu(dw)=|w|^(-d-sigma)dw,

on the source region Q=(0,1] x B1 x B1, with f bounded on
D=[0,1] x B1 x R^d and h bounded on Q. Then there exist structural
alpha_E in (0,1) and C<infinity such that

    ||f||_(C^(alpha_E)((1/2,1) x B_(1/2) x B_(1/2)))
                  <=C (||f||_(L_infinity(D))+||h||_(L_infinity(Q))).
                                                               (ASH1.1)

The Holder norm in (ASH1.1) uses the ordinary Euclidean distance.
No continuity of a is assumed. An amplitude given only on the source
velocity region may be extended arbitrarily in [lambda,Lambda]
elsewhere for the stopped-process construction; no equation is used
at the exterior stopping destinations.

This is the scalar autonomous subclass K(t,x,v,v+w)=a(v)nu(w).
The absence of x and physical-time dependence is essential to SAC's
operational-time construction. The full target allows all those
dependences and nonfactorized mark rows, and remains open.

## ASH2. A fixed local stopped comparison supplied by SAC

Write

    Q_r=(-r^sigma,0] x B_(r^(1+sigma)) x B_r.

SAC supplies structural constants

    0<rho<1, 0<eta<1, 0<T_*<1/2

and an actual stopped backward process from EVERY starting point of
Q_rho with the following properties:

1. Its spatial transport is X'=-V and its physical velocity row is
   a(V)nu. Its stopping age tau is at most T_*.
2. It is stopped on first exit from B_(1/2) in position or velocity,
   in addition to the bounded operational-channel stopping rule.
3. Every stopping destination has physical time in (-1,0], position
   in the closure of B_(1/2), and arbitrary receiving velocity.
4. The two stopped receiving laws from ANY two points in Q_rho have a
   common submeasure of mass at least eta, supported strictly inside
   Q_1. The receiving time here is the SAME absolute physical time,
   not an equality of independently chosen ages.

Here are the parameter choices establishing that these are the local
consequences of SAC rather than extra assumptions. Choose its simplex
inside B_(1/8), with a fixed positive radius R. Choose the operational
horizon H so small that H/lambda<1/4 and the residual radius
C H^(1/sigma) is sufficiently small relative to R for SAC5. Select
T0<T1 with H>2u0+Lambda T1, T1/T0 fixed, and a sufficiently short first
jump band. Choose the target and starting position balls to be small
fixed fractions of R T0, and target velocities inside B_(1/8).
All good component paths then remain strictly inside the stated
half-balls. Finally choose rho so that its position/velocity starting
box fits those starting balls and

    rho^sigma<=min(1/4,(T1-T0)/2).

For every starting physical time t in (-rho^sigma,0], the absolute
receiving-time interval (t-T1,t-T0) contains the common interval
(-T1,-T0-rho^sigma), of length at least (T1-T0)/2. SAC's uniform
space-time component on this common box gives eta. Taking eta smaller
if necessary makes eta<1. All these choices depend only on the
structural parameters, not on a or f.

## ASH3. Nonlocal exterior debt is paid at the actual exit jump

Let u be bounded and classical on the normalized source patch, with

    T u=a(v)L_nu u+g,       ||g||_infinity<=H_*,
    |u|<=1 on Q_1.

Suppose, for the available times/positions of all stopping destinations,

    |u(t,x,v)|<=1+G(|v|),        |v|>1,                (ASH3.1)

where G>=0 and integral_(|v|>1)G(|v|)|v|^(-d-sigma)dv is finite.
For the process of ASH2, an output with |V_tau|>1 must be a velocity
exit jump from a pre-jump velocity of norm at most 1/2. Its position
has not jumped and its time remains in (-1,0]. The exact stopped Levy
compensator therefore gives

 E[G(|V_tau|)1_(|V_tau|>1)]
   <=E integral_0^tau integral_(|v'|>1)
            G(|v'|)a(V_(s-))|v'-V_(s-)|^(-d-sigma)dv' ds
   <=C_tail integral_(|v'|>1)G(|v'|)|v'|^(-d-sigma)dv', (ASH3.2)

with C_tail=T_* Lambda 2^(d+sigma). This is a genuine predictable
stopped-jump calculation, not an insertion of a future endpoint event
into an unstopped compensator. Other stopping destinations lie within
the velocity range where |u|<=1.

The stopped martingale identity, with backward physical age, is

    u(z)=E u(z_tau)+E integral_0^tau g(z_s)ds.

Clip u at its destinations to [-1,1]. Its expectations under two
probability measures with common mass eta differ by at most
2(1-eta). The two clipping errors are paid by (ASH3.2), and the two
source errors cost at most 2H_*T_*. Hence

 osc_(Q_rho) u
   <=2(1-eta)+2 C_tail integral_(|v|>1)G(|v|)nu(dv)
                                                  +2H_*T_*.   (ASH3.3)

Every time/position exit remains inside the larger normalization
cylinder Q_1. No exterior spatial or earlier-time growth estimate is
needed for this comparison.

## ASH4. Choose a small exponent to make the tail debt small

For 0<alpha<min(sigma,1), put theta=rho^alpha and

    G_alpha(r)=2(theta^(-1)r^alpha-1),       r>1.

Its stable tail is exactly

 integral_(|v|>1)G_alpha(|v|)nu(dv)
    =2 |S^(d-1)| [theta^(-1)/(sigma-alpha)-1/sigma].   (ASH4.1)

This tends to zero as alpha tends to zero. Choose one structural
alpha>0 so small that

    theta>=1-eta/2,
    2 C_tail integral G_alpha nu<=eta/2.

Choose H_*>0 so that 2H_*T_*<=eta/2. Then (ASH3.3) implies

    osc_(Q_rho)u<=2-eta<=2theta                     (ASH4.2)

whenever u has the interior and exterior bounds in ASH3 with G_alpha.
The normalization debt near |v|=1 is harmless: exit sources are in
B_(1/2), so all marks reaching |v|>1 have a fixed positive size.
There is no hidden divergent first-moment estimate at sigma>=1.

## ASH5. Nested intervals provide exactly the required exterior growth

First prove the estimate at the origin in normalized coordinates.
Assume |u|<=1 on the whole available velocity strip and
||g||_infinity<=H_*. We construct nested intervals [m_k,M_k] such that

    length([m_k,M_k])=2theta^k,
    u(Q_(rho^k)) subset [m_k,M_k],
    [m_(k+1),M_(k+1)] subset [m_k,M_k].              (ASH5.1)

Start with [-1,1], and let c_k=(m_k+M_k)/2. Set

    u_k(t,x,v)=theta^(-k)
       [u(rho^(k sigma)t,rho^(k(1+sigma))x,rho^k v)-c_k].

Its amplitude is a_k(v)=a(rho^k v), still in the same proper class, and
its source satisfies

    ||g_k||_infinity
       <=H_* rho^(k(sigma-alpha))<=H_*.

Its Q_1 range is [-1,1]. We now check the full exterior inequality
instead of assuming it. Nested intervals imply

    |c_(k+1)-c_k|<=(1-theta)theta^k.

For r=|v|>1 choose j=ceil(log(r)/log(1/rho)). If j<=k, the point used
in u_k lies in the outer cylinder Q_(rho^(k-j)); its rescaled time and
position automatically fit there. Therefore

    |u_k(t,x,v)|
       <=theta^(-k)[theta^(k-j)+theta^(k-j)-theta^k]
       =2theta^(-j)-1
       <=2theta^(-1)r^alpha-1=1+G_alpha(r).          (ASH5.2)

This applies in particular at every time/position of ASH3's possible
stopping destinations. If j>k, the original global strip bound |u|<=1
and c_k in [-1+theta^k,1-theta^k] instead give

    |u_k|<=2theta^(-k)-1<=2theta^(-1)r^alpha-1.

Thus the same exterior bound always holds, including receivers outside
the initial velocity cylinder. For each fixed k, u_k is still bounded,
so its stopped identity is justified without passing an unbounded test
through the original generator.

Apply (ASH4.2) to u_k. Its range on Q_rho has diameter at most 2theta.
Consequently an interval of length 2theta^(k+1), contained in the old
interval, contains u on Q_(rho^(k+1)). Such an interval exists because
the smaller range is already contained in [m_k,M_k]. This completes
the induction (ASH5.1).

For arbitrary 0<r<=1, choosing rho^(k+1)<r<=rho^k yields

    osc_(Q_r)u<=2theta^k<=2rho^(-alpha)r^alpha.      (ASH5.3)

No global velocity range of the normalized u_k was incorrectly held
fixed during the iteration: its actual growth was paid in ASH5.2.

## ASH6. Localization, Galilean recentering, and Euclidean Holder regularity

For z0=(t0,x0,v0) in the desired interior, use the Galilean kinetic
coordinates

    t=t0+r0^sigma tau,
    x=x0+r0^sigma tau v0+r0^(1+sigma)y,
    v=v0+r0 w.

Choose a structural r0>0 so small that the pullback of Q_1 is contained
strictly inside (0,1] x B1 x B1 for every such z0. This is possible
because t0>1/2 and |x0|,|v0|<1/2. The velocity-exterior strip still has
available f values since D includes every velocity. Its source position
and time coordinates remain in D.

The rescaled kernel is a(v0+r0 w)nu, again autonomous and scalar with
unchanged ellipticity. Divide f by

    A=||f||_(L_infinity(D))
                 +H_*^(-1)r0^sigma ||h||_(L_infinity(Q)).

If A=0 the conclusion is immediate. Otherwise the normalized strip is
bounded by one and its source by H_*. Apply ASH5 at each center. This
proves a structural oscillation bound C A r^alpha in every sufficiently
small kinetic cylinder about every point of the desired interior.

For two such points, choose the later physical time as center and write
Delta t>=0. A containing backward kinetic cylinder has radius bounded
by a structural multiple of

    max(Delta t^(1/sigma), |Delta v|,
           |Delta x-Delta t v_later|^(1/(1+sigma))).

For Euclidean distance delta<=1 and |v_later|<=1/2, this radius is at
most C delta^(1/(1+sigma)). Thus

    |f(z)-f(z')|<=C A |z-z'|^(alpha/(1+sigma))

when the two points are sufficiently close. For farther points the
boundedness of f gives the same estimate after increasing C. Set
alpha_E=alpha/(1+sigma). This proves (ASH1.1), including its source
term, in the claimed autonomous scalar-amplitude proper class.

## ASH7. Why this does not settle the saved target

The proof uses the actual scalar row and exact transport throughout,
and has no coefficient-continuity premise. Its decisive special
feature is the fixed operational stable process: on each plateau the
physical clock is the integral of the fixed function
1/a(Z_s+b_j). This yields the triangular physical-duration map in SAC.
For a(t,x,v), or a general measurable increment-even row, changing a
plateau changes its physical history and the later clock/mark law.
Those fixed functions and their uniform substitutions are then
unavailable. The full target's actual-history overlap/current gate is
not removed by this proper-class theorem.

## ASH8. Fixed-profile factorized kernels

By SAC8, the complete proof also applies to K(v,w)=a(v)j(w), where
a is Borel with fixed positive lower and upper bounds and j is one
fixed even Levy density between lambda_0 nu and Lambda_0 nu. The exit
compensator uses the upper product bound. Under kinetic scaling,

    j_r(w)=r^(d+sigma)j(rw)

remains fixed across physical states and obeys the SAME two stable
bounds. Thus every iteration uses the same structural constants.
The Euclidean Holder exponent and norm constant depend only on d,sigma
and those displayed bounds, with no coefficient regularity.

If one is given a factorization K(v,w)=a(v)j(w) only through the total
ellipticity lambda nu<=K(v,w)<=Lambda nu, normalize at any reference
velocity v_*: put j_*(w)=K(v_*,w) and a_*(v)=a(v)/a(v_*). Then
lambda nu<=j_*<=Lambda nu and lambda/Lambda<=a_*<=Lambda/lambda.
Consequently the proper-class constants can be expressed using just
the original d,sigma,lambda,Lambda. The factorization itself remains
an added proper-class hypothesis and is not part of the exact target.
