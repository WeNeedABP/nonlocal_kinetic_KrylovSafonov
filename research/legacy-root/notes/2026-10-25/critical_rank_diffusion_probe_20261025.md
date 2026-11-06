# A logarithmic critical-rank barrier loses its sign at high contrast

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **exact auxiliary diffusion calculation, author checked; separate
review pending.** The model below has sigma=2 and is outside the target's
open interval sigma in (0,2). It is a diagnostic for one proposed critical
rank proof, not a counterexample to the target, and no nonlocal limiting
argument is claimed.

## CRD1 — Exact angular reduction and crossing coefficient

Consider the one-dimensional kinetic diffusion generator

    T_a=A partial_D+a partial_AA,      lambda<=a<=1.

Away from D=0, set z=sgn(D)A/|D|^(1/3) and consider

    F(D,A)=h(z)+log|D|.

Suppose h(z)=3log|z|+C_+ +o(1) at positive infinity and
h(z)=3log|z|+C_-+o(1) at negative infinity. Direct differentiation on
both half planes gives

    T_a F=|D|^(-2/3)[a h''(z)-z^2 h'(z)/3+z].     (CRD1.1)

At D=0 and A nonzero, the jump of F from negative to positive D is
sgn(A)J, where J=C_+-C_-. Thus its distributional transport source is

    J |A| delta_0(D).                              (CRD1.2)

A uniform nonnegative off-interface generator and J>0 would provide a
natural route to the critical pair-crossing trace, after justifying
stopping and logarithmic endpoints. The sign of J is therefore essential.

## CRD2 — The extremal angular ODE

Write u=h'. The equation making the least allowed generator zero is

    min_(a in [lambda,1]) a u'=z^2 u/3-z.

Equivalently, with N=z^2u/3-z,

    u'=N/lambda if N>=0, and u'=N if N<0.         (CRD2.1)

Select the solution having the non-explosive asymptotic u(z)~3/z at
positive infinity. For z>=0 it is independent of lambda:

    u(z)=exp(z^3/9) integral_z^infinity t exp(-t^3/9)dt.

It satisfies 0<u(z)<3/z for z>0, so N<0 there. Let

    u_0=u(0)=integral_0^infinity t exp(-t^3/9)dt>0.

For negative z put y=-z and v(y)=u(-y). Initially v solves

    v'=-(y^2v/3+y)/lambda,
    v(y)=exp(-y^3/(9lambda))
         [u_0-lambda^(-1) integral_0^y t exp(t^3/(9lambda))dt].

There is a unique first y_*>0 with v(y_*)=-3/y_*. Beyond that point the
coefficient in CRD2.1 is one and

    v(y)=-(3/y_*)exp(-(y^3-y_*^3)/9)
          -exp(-y^3/9) integral_(y_*)^y t exp(t^3/9)dt. (CRD2.2)

To verify the switch, set w=v+3/y. At a zero of w its derivative is
-3/y^2<0, independently of the coefficient. Therefore a crossing can
occur only from positive to negative, and once it occurs it cannot
reverse. Existence follows either from the displayed solution or its
large-y expansion v=-3/y-9lambda/y^4+O(y^-7) if the first branch were
continued indefinitely.

For precise small-lambda behavior set y=lambda^(1/3)t and
v=lambda^(-1/3)V(t). On the first branch,

    V(t)=exp(-t^3/9)
       [lambda^(1/3)u_0-integral_0^t tau exp(tau^3/9)dt].

The first root of V(t)+3/t converges to a finite positive root t_0 as
lambda tends to zero. Indeed this continuous function is positive near
zero and negative at some finite t by its asymptotic -9/t^4; at every
root its derivative is -3/t^2. Consequently y_* is comparable to
lambda^(1/3), and tends to zero.

## CRD3 — The jump is negative for sufficiently large contrast

The jump is the convergent symmetric integral

    J(lambda)=lim_(R to infinity) integral_(-R)^R u(z)dz
             =integral_0^infinity [u(y)+v(y)]dy.

On 0<y<y_* the integral of v stays bounded as lambda tends to zero,
by the scaled formula in CRD2. On y>=y_*, subtract CRD2.2 from the
solution v_1 of the coefficient-one equation continued from v_1(0)=0.
This gives

    v(y)=v_1(y)+C(lambda) exp(-y^3/9),
    C(lambda)=-(3/y_*)exp(y_*^3/9)
                       +integral_0^(y_*) t exp(t^3/9)dt.

Thus C(lambda)=-3/y_*+O(y_*^2) tends to negative infinity. The integral
of u+v_1 is finite: its 3/y and -3/y tails cancel and the remaining
tail is O(y^-4). The removed initial interval contributes only a bounded
quantity. Since integral_(y_*)^infinity exp(-y^3/9)dy converges to a
strictly positive constant,

    J(lambda) tends to negative infinity as lambda tends to zero. (CRD3.1)

At contrast one, numerical integration gives J approximately 5.44143;
the rigorous conclusion needed here is only CRD3.1. A concrete numerical
probe with scipy.integrate.solve_ivp(method='Radau'), backward integration
from R=60 with u(R)=3/R-9/R^4, gave:

| 1/lambda | J from the finite-interval probe |
|---:|---:|
| 1 | 5.44143 |
| 2 | 3.89691 |
| 4 | 2.41418 |
| 10 | 0.40332 |
| 100 | -6.34473 |
| 1000 | -19.38129 |

The numerical values are exploratory and are not used to certify a
particular transition contrast.

Finally, among differentiable angular functions with the same positive-
infinity asymptotic u=3/z+O(z^-4), the inequality

    min_a[a u'-z^2u/3+z]>=0

forces u' >= G(z,u), with G equal to the right side of CRD2.1. Since G
is nondecreasing in u, backward scalar comparison, followed by sending
the right endpoint to infinity, gives u<=u_extremal pointwise. The
endpoint error is damped by a factor at most
exp(-integral_z^R t^2/3 dt). If both logarithmic tail constants exist,
their jump consequently satisfies J<=J(lambda). Hence the same class of
uniform off-interface-subharmonic logarithmic barriers cannot have a
positive crossing coefficient at sufficiently high contrast.

## CRD4 — What this does and does not show

The exact angular normalization is useful: a logarithmic radial term is
not automatically a positive budget for critical rank changes. Even the
local diffusion analogue has a genuine high-contrast sign obstruction
within this scale-homogeneous barrier class. This does not establish
failure of the critical trace itself, permit extrapolation to sigma<2,
or rule out nonhomogeneous or law-dependent renormalization arguments.
No consequence for the target estimate is asserted.
