# Convex directional variation along actual finite-variation velocity paths

Date: 2026-10-28. Author: `/root/final_minty_audit`.
Status: exact scalar path lemma and martingale identity. It does not
bound the separate variation of U_t or U_x along a path.

## BVD1. Deterministic statement

Let U be convex and C1 on a neighborhood of the compact range of an
absolutely continuous path `gamma(t)=(t,X_t)`, where `X'=V` and V is
cadlag and BV on [a,b]. Set

    A_t=U_x(t,X_t),
    S_t=U_t(t,X_t)+V_t A_t.

Then S is a cadlag BV function and

    G := dS - A dV                                   (BVD1.1)

is a nonnegative finite measure on the open time interval. It has no
atoms. In particular, if L bounds |U_x| on the compact range, then

    TV_(a,b)(S) <= 2 sup_[a,b]|S| + 2 L TV_[a,b](V).  (BVD1.2)

Endpoint conventions may instead be handled by extending the path and
working on a compact interior subinterval. The estimate is deliberately
coarse and suffices for integrability.

## BVD2. Proof without a Hessian trace chain rule

Convolve U on a buffered neighborhood to obtain smooth convex U_epsilon.
Its gradients converge uniformly on the path range. For
`S_epsilon=grad U_epsilon(gamma) dot (1,V)`, the ordinary BV product
rule and smooth chain rule give

    dS_epsilon
      = [(1,V)^T D²U_epsilon(gamma) (1,V)] dt
        + U_epsilon,x(gamma) dV.

The first measure is nonnegative by convexity. Since V is bounded on a
compact interval, S_epsilon converges uniformly to S; the coefficient
of dV also converges uniformly. Passing in distributions gives a
nonnegative distribution G. It is therefore a nonnegative locally
finite Radon measure. The identity implies S is locally BV, and its
negative variation is bounded by L TV(V). Its bounded oscillation then
gives (BVD1.2), including finiteness up to any retained compact endpoints.

Both U_t(gamma) and A are continuous. Hence the only jumps of S are

    Delta S_t=A_t Delta V_t.

These are exactly the atoms of A dV, so G has no atoms. This proof
does not assert that either component of grad U restricted to a general
DC curve is BV. Only its directional combination S is controlled.

## BVD3. What the actual martingale pays

Suppose now V is an actual martingale with integrable total variation
on [a,b], X'=V, and A is bounded. A is continuous and adapted, hence
predictable. The pathwise Stieltjes integral agrees with the stochastic
integral and has mean zero. Thus, with the usual consistent endpoint
convention,

    E G((a,b]) = E S_b - E S_a.                       (BVD3.1)

The right side is nonnegative. The pathwise bound also yields finite
expected variation of S whenever the displayed gradient bounds and
E sup|V| are finite. For the original bounded-jump even stable law with
sigma<1, finite expected total velocity variation follows directly from

    E integral_a^b integral_(|w|<R) |w| K_t(dw) dt
       <= C(d,sigma) Lambda (b-a) R^(1-sigma).

This is the bounded-jump setting; the full untruncated sigma<1 stable
tail has no finite first moment and is not covered by that estimate.

For the actual call potential `U(t,x)=E(x-X_t)_+`, under ACP's moment
and nonatom hypotheses, take an independent copy `(X',V')`. Its derivative
formulas give

    E S_t = E[(V_t-V'_t) 1_{X'_t<X_t}]
          = (1/2) E[(V_t-V'_t) sign(X_t-X'_t)]
          = (1/2) d/dt E|X_t-X'_t|.                  (BVD3.2)

The derivative is justified by absolute continuity of X, nonatoms, and
uniform integrability of the velocities on the retained time interval.
Consequently (BVD3.1) identifies the mean directional defect with one
half of the increase of this derivative. This does not make that defect
zero; expected pair separation can be strictly convex for integrated
martingale velocities.

## BVD4. Exact limitation for the whole-graph program

On the formal whole-graph Hessian

    D²U=rho [[b²,-b],[-b,1]],

the direction `(1,b)` lies in its kernel. Substituting this matrix into
the smooth formula would suggest G=0. Passing to that conclusion from
the mollified positive measures requires a trace/concentration argument
which BVD does not provide. A continuous positive limiting defect can
remain even when the formal ordinary quadratic expression vanishes.

Moreover S alone does not separate the gradient components. The equation
`S=H+V A` controls a single scalar combination of `H=U_t(gamma)` and
`A=U_x(gamma)`. It does not imply finite variation of H or A individually.
Writing `dH=G-V dA` would already presuppose the missing BV regularity
of A. Thus the finite expected TV of the actual velocity does pay a
genuine scalar directional estimate and martingale cancellation, but
does not by itself pay MTL's level preservation or the desired quantile
acceleration/variation premise.
