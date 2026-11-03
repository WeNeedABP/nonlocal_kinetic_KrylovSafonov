# Fixed smooth moving packets retain a positive degree even under rapid scale collapse

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written argument; independent audit requested.
Abbreviation: MPC.

MPL proved damping of a strict velocity peak but left open a packet
whose scale becomes tiny only immediately before observation. This note
closes that loophole for every one fixed smooth compact packet shape,
allowing arbitrary C1 amplitude, scale, position center, and velocity
center. The key additional fact is that values at finitely many points
recover every infinitesimal parameter of a translated and dilated
compact shape. The equation therefore limits its rate of concentration.

This is a theorem for a stated finite-dimensional profile class. It is
not a proof of the unrestricted target, because its constants depend
on the entire fixed shape and its parameter-recovery condition number.

## MPC1. Statement and exact scope

Fix d>=1, 0<sigma<2, q=1+sigma, and 0<lambda<=Lambda. Let

    F in C_c^infinity(R^d_y x R^d_u),       max F=1.

Fix this nonzero shape throughout the statement. It may change sign.
Choose R_F>=1 large enough to contain its support and all the finite
evaluation points used below. Let a,r>0 and X,V be C1 functions of
time, and set

    f(t,x,v)=a(t) F((x-X(t))/r(t)^q,(v-V(t))/r(t)).       (MPC1)

Suppose 0<r(t)<=r_max<=1 and that the scaled support, the maximum
point, and the finite evaluation points all lie strictly in
B_(1/2) x B_(1/2), uniformly in t. For example, this holds if
|X|,|V|<=1/4 and r_max R_F,r_max^q R_F are sufficiently small.
Assume f solves the exact repository equation for some Borel
increment-even row lambda<=k<=Lambda and actual essential forcing
bound H=||h||_(L^infty(Q)). Put M=||f||_(L^infty(D)).

There are constants k_*=c_F lambda>0 and C_*=C_F(1+Lambda)>=1
depending only on d,sigma,F and the indicated ellipticity constants,
and an exponent

    beta=min(sigma/2,k_*/C_*)>0,                         (MPC2)

such that, for every 0<t<=1,

    a(t) <= (H/k_*) r_max^(sigma-beta) r(t)^beta
        + M [1+sigma C_* t/r(t)^sigma]^(-beta/sigma).   (MPC3)

Consequently, for each tau>0,

    a(t)<=C_(F,d,sigma,lambda,Lambda,tau)(M+H)r(t)^beta
                                                   for t>=tau. (MPC4)

The complete family has a uniform Euclidean C^(beta/q) estimate on
the target interior, with a constant depending on the same fixed
shape. Thus an arbitrarily late, arbitrarily rapid shrinking scale
cannot produce a fixed-contrast counterexample within MPC1.

The C1 parameter assumption is part of this profile-class theorem.
The actual kernel is allowed every measurable state/time dependence
permitted by the original target. No spatial or velocity regularity
of that row is used, and the full exterior values in MPC1 are retained.

## MPC2. A compact shape has no infinitesimal affine-dilation symmetry

Put

    D F=q y.grad_y F+u.grad_u F.

The 2d+2 smooth functions

    F, partial_(y_1)F,...,partial_(y_d)F,
    partial_(u_1)F,...,partial_(u_d)F, D F               (MPC5)

are linearly independent. Indeed, suppose

    c F+b_y.grad_y F+b_u.grad_u F-e D F=0.              (MPC6)

If e=0 and b=(b_y,b_u) is nonzero, F solves an elementary scalar
linear ODE along each complete straight line parallel to b. Such a
line eventually leaves the compact support, so that ODE makes F zero
everywhere. If e=0 and b=0, then c F=0 forces c=0.

If e is nonzero, the affine vector field in MPC6 has the single fixed
point z_*=(b_y/(e q),b_u/e). Every other orbit is unbounded in one
time direction: its components relative to z_* are multiplied by
exp(-e q t) and exp(-e t). Along this orbit F again solves a scalar
homogeneous linear ODE. Its value is zero once the orbit leaves the
compact support, so it is zero along the whole orbit. Continuity then
makes it zero at z_* as well. This contradicts max F=1. Therefore
e=0, then b=0 and c=0, proving independence.

It follows by elementary finite-dimensional linear algebra that there
are 2d+2 points z_j=(y_j,u_j) at which the evaluation matrix of MPC5
is invertible. To see this directly, if the vectors of all evaluations
failed to span R^(2d+2), a nonzero orthogonal vector would give a
linear dependence of MPC5. Fix one such collection once for F. The
inverse matrix has a finite norm C_F; no uniform bound over all
possible shapes is asserted. Include these points and a point where
F=1 in the choice of R_F.

## MPC3. The equation bounds every concentration parameter

Let ell'=r'/r and use the scaled variables in MPC1. Direct chain rule
gives the exact formula

    (partial_t+v.grad_x)f / a
      =(a'/a)F+B_y.grad_y F+B_u.grad_u F-ell' D F
                                            +r^(-sigma)u.grad_y F,

    B_y=(V-X')/r^q,             B_u=-V'/r.              (MPC7)

Since the row is even, the complete generator at a scaled point obeys

    |L_k f| <= C_F Lambda a r^(-sigma).                (MPC8)

This follows from the exact change w=r z and
|delta_z^2 F|<=min(C_F|z|^2,4||F||_infty). Its integral against
|z|^(-d-sigma) is finite for 0<sigma<2. No generator of a purported
rescaled solution has been substituted for the true full generator.

The PDE and the essential source bound imply at every interior point

    |(partial_t+v.grad_x)f|<=C_F Lambda a r^(-sigma)+H. (MPC9)

Here is the pointwise justification. Initially the equation and
essential source bound give the two extremal inequalities almost
everywhere. For each fixed smooth profile, both extremal operators
are continuous in (t,x,v), by local Hessian domination and the complete
bounded tail; the classical material derivative is continuous too.
The inequalities therefore extend to every interior point. This
prevents an arbitrary representative of h on a null moving curve
from changing any conclusion.

Apply MPC7--9 at the fixed scaled evaluation points. Invert the
matrix from MPC2. Since u_j.grad_y F is a fixed finite vector, this
gives, in particular,

    |r'|/r <= C_F[(1+Lambda)r^(-sigma)+H/a].           (MPC10)

The same argument bounds |a'|/a, |V-X'|/r^q, and |V'|/r by that
right side. The scale estimate does not assume slow motion and does
not use a spatially flat center section.

## MPC4. The actual peak still loses amplitude

At a fixed global maximum point (y_*,u_*) of F, both phase gradients
vanish. Evaluating MPC7 there therefore gives

    (partial_t+v.grad_x)f=a'.

At that point every receiving value of F is <=1. Once a velocity mark
z is outside a fixed ball containing u_* and the velocity support of
F, the receiving value is zero. Thus for some explicit c_F>0,

    L_k f <=-2k_* a r^(-sigma),
    k_*=(lambda/2) integral_(|z|>=R_tail)|z|^(-d-sigma)dz
        =(lambda S_d)/(2sigma R_tail^sigma)>0.          (MPC11)

The same continuity argument as in MPC3 gives the amplitude inequality

    a'<=-2k_* a r^(-sigma)+H.                          (MPC12)

This is full-profile peak damping. Arbitrary center motion and scale
motion disappear from the chain rule at a genuine phase maximum;
they cannot supply a separate favorable material derivative there.

Consider the open high-amplitude set

    E={t: a(t)>(H/k_*)r(t)^sigma}.                     (MPC13)

On E, MPC12 and MPC10 imply

    a'/a<=-k_*r^(-sigma),
    |r'|/r<=C_*r^(-sigma),
    |(r^sigma)'|<=sigma C_*,                          (MPC14)

where C_*=C_F(1+Lambda) can be increased once to absorb the term
H/a<k_*r^(-sigma). This is legitimate because k_*<=C_F lambda
and lambda<=Lambda.

## MPC5. Late scale collapse incurs a power amplitude cost

Let (s,t] be the connected high-amplitude component ending at a time
t in E. For s<u<t, the last inequality in MPC14 gives

    r(u)^sigma<=r(t)^sigma+sigma C_*(t-u).

Hence

    integral_s^t r(u)^(-sigma)du
      >=(1/(sigma C_*))log[1+sigma C_*(t-s)/r(t)^sigma]. (MPC15)

Integrating the first inequality in MPC14 and using beta<=k_*/C_*
yields

    a(t)<=a(s)[1+sigma C_*(t-s)/r(t)^sigma]^(-beta/sigma).
                                                                  (MPC16)

If s=0, a(0)<=M because the normalized maximum lies in D. MPC16 is
the second term in MPC3. No lower bound on the initial scale is needed.

If s>0, continuity gives a(s)=(H/k_*)r(s)^sigma. The scale inequality
also yields

    integral_s^t r(u)^(-sigma)du
                      >=(1/C_*)|log(r(t)/r(s))|.       (MPC17)

If r(s)>=r(t), use MPC17 in the amplitude decay to get

    a(t)<=(H/k_*)r(s)^(sigma-beta)r(t)^beta
          <=(H/k_*)r_max^(sigma-beta)r(t)^beta.

If r(s)<r(t), monotonicity a(t)<=a(s) gives the same bound directly,
because beta<=sigma. If the current t is outside E, its defining
inequality gives that bound directly as well. These cases prove MPC3.
Endpoint limits at s are obtained by continuity. When H=0, E is the
whole interval because a>0, so only the s=0 case occurs.

The mechanism is quantitative: on a high-amplitude interval a scale
drop by a factor R costs at least a factor R^(-beta) in amplitude.
If the whole interval starts at an already tiny scale, MPC15 gives
the same power cost using the elapsed positive time. The earlier MPL
short-lifetime loophole is closed for MPC1 without assuming that the
small scale persists for a prescribed earlier time interval.

## MPC6. Actual Euclidean Holder estimate for this packet class

Fix tau>0. MPC3 yields, on [tau,1],

    a(t)<=A r(t)^beta,
    A=C_(F,d,sigma,lambda,Lambda,tau)(M+H).             (MPC18)

At a fixed time,

    ||f(t)||_infty<=C_F A r^beta,
    ||grad_(x,v) f(t)||_infty<=C_F A r^(beta-q).

For two phase points a distance delta apart, split according as
r<=delta^(1/q) or r>delta^(1/q). The first case uses the amplitude
bound, and the second uses the gradient bound; since beta<q, both
give C_F A delta^(beta/q).

For time differences, the full generator estimate and the equation
give at every fixed interior phase point

    |partial_t f|<=C_F(1+Lambda)a r^(-q)+H
                   <=C_F(1+Lambda)A r^(beta-q)+H.      (MPC19)

We used r<=1, sigma<q, and |v|<=1/2. Let delta=t_2-t_1 and put
epsilon=delta^(1/q). If r>=epsilon throughout [t_1,t_2], integration
of MPC19 gives C(A+H)delta^(beta/q). Otherwise, let u and w be the
first and last times in that interval with r<=epsilon. At those
times the amplitude is at most C_F A epsilon^beta. On the two end
intervals [t_1,u] and [w,t_2], if nonempty, r>=epsilon, so MPC19
gives the same integrated bound. The two small middle endpoint
values then give the claimed estimate without needing to integrate
through the tiny-scale portion. Compactness and continuity give the
first and last times, including endpoint cases.

Combining phase and time estimates proves

    ||f||_(C^(beta/q)([tau,1]xB_(1/2)xB_(1/2)))
                       <=C_(F,d,sigma,lambda,Lambda,tau)(M+H). (MPC20)

The evaluation-point geometry in MPC1 is all that was needed to
derive the amplitude bound. The actual estimate then holds on the
whole displayed interior because the complete compact packet and
its true exterior were used in MPC8 and MPC19.

## Scope limits and next obligation

The parameter-recovery matrix need not remain well-conditioned when
F varies with the small scale. Nor does this proof cover a profile
with an expanding rescaled tail or a sum of increasingly many moving
packets. These are actual remaining hypotheses, not technicalities
silently absorbed into a structural constant.

In particular, MPC does not exclude the general exact target's
counterexamples or prove the desired structural estimate. It rules
out one concrete proposed mechanism: concentration of a single fixed
smooth packet by arbitrarily accelerated scale and center motion.
Its input is entirely elementary and self-contained; no stochastic
representation, homogeneous tangent theorem, or reference clock is
assumed.
