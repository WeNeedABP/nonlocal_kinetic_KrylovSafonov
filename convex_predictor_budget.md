# An actual-time convex predictor budget

Version CPB1, 2026-10-24. **Auxiliary candidate, self-checked; separate
review pending.** This uses CTP1--CTP6 at frozen hash
`d1133b95a39f3f5671b69f4883e905dd08d1b34f`. The earlier file is unchanged.
The scope is d=1, `1<sigma<2`, an un-killed actual even stable-comparable
law with finite first moments initially, on a finite interval `[0,T]`.
No projected uniform-integrability conclusion is claimed.

## CPB1 — A uniform predictor error for each actual law

Write

    W(t,y)=E|X_t-y|,        U(t,h,y)=E|X_t+hV_t-y|.

For `0<=t<=t+h<=T`, the martingale property of V gives

    E[X_(t+h)|F_t]=X_t+hV_t.

Conditional Jensen and the Lipschitz property of absolute value imply

    0<=W(t+h,y)-U(t,h,y)
       <=E|X_(t+h)-X_t-hV_t|
       <=C_(sigma,Lambda) h^(1+1/sigma).             (CPB1.1)

The last difference is the stochastic integral
`integral_t^(t+h)(t+h-r)dV_r`. The weighted martingale estimate CTP3.2
therefore bounds it by

    C_(sigma,Lambda)
       [integral_t^(t+h)(t+h-r)^sigma dr]^(1/sigma)
       =C_(sigma,Lambda) h^(1+1/sigma).

The estimate is uniform in y, the microscopic cutoff, and the initial
state or initial law. It is an actual-law conditional-mean comparison,
not a comparison to a process with a frozen coefficient.

## CPB2 — Integrated error improves to order h squared

Put

    B_T=E sup_(0<=r<=T)|V_r|<infinity.

The same maximal-tail calculation gives the explicit bound
`B_T<=E|V_0|+C_(sigma,Lambda)T^(1/sigma)`.

For each fixed y, `f(t)=W(t,y)` is convex by CTP6 and is B_T-Lipschitz.
Thus its distributional second derivative is a nonnegative measure
with total mass at most `2B_T` on `(0,T)`. At almost every t,

    f'(t)=E[V_t sign(X_t-y)].

Convexity in h of the predictor gives

    U(t,h,y)>=W(t,y)+h f'(t)                         (CPB2.1)

at these times. One can also obtain CPB2.1 directly from the scalar
supporting-line inequality for absolute value, with sign(0)=0.
The formula for f' follows in the almost-everywhere sense by dominated
differentiation; for each absolutely continuous path, the derivative
of `|X_t-y|` equals `V_t sign(X_t-y)` almost everywhere, including its
level set up to a null set. Fubini is justified by B_T.

Fix `0<=a<=b<=T-h`. Convex Taylor's formula in measure form, followed
by Tonelli, yields

    integral_a^b [f(t+h)-f(t)-h f'(t)]dt
       =integral_a^b integral_(t,t+h)
                      (t+h-r) f''(dr)dt
       <=(h²/2) f''((a,b+h))
       <=B_T h².                                   (CPB2.2)

Endpoints at which the derivative is not unique do not affect the
outer Lebesgue integral. The kernel bound h²/2 comes from
`integral_(r-h)^r (t+h-r)dt=h²/2`; restricting t to `[a,b]` only
decreases it. Combining CPB1.1, CPB2.1, and CPB2.2 gives the uniform
actual-time budget

    0<=integral_a^b [W(t+h,y)-U(t,h,y)]dt
       <=B_T h².                                   (CPB2.3)

In particular the weaker pointwise estimate of order h^(1+1/sigma)
does not have to be integrated independently at each physical time.
The improvement uses convexity in physical time and its bounded total
slope variation.

## CPB3 — Positive collision interpretation and exact limitation

The CTP2 production F gives, in distributions in y,

    W(t+h,y)-U(t,h,y)
       =integral_t^(t+h) F(r,t+h-r,y)dr.             (CPB3.1)

This is CTP3.1 with focus `T_*=t+h`. Consequently CPB2.3 implies the
positive double-parameter budget

    integral_a^b integral_t^(t+h)
                      F(r,t+h-r,y)drdt <=B_T h².    (CPB3.2)

Using CTP2.2, it also bounds the same integral with F replaced by

    [2lambda/(sigma(sigma-1))](t+h-r)^sigma
       integral |z-y|^(1-sigma) rho_(r,t+h-r)(dz).

These statements first hold for almost every y. The everywhere upper
bounds for the nonnegative potentials follow by convex mollification
and Fatou as in CTP3. The left side of CPB2.3 itself is continuous in
y and already has the pointwise bound proved there.

For example, if `0<h<=T/2`, restricting the changed variables to
`h<=r<=T-h` gives

    integral_h^(T-h) integral_0^h F(r,u,y)du dr
       <=B_T h²,                                   (CPB3.3)

by applying CPB3.2 on `a=0,b=T-h` and setting `u=t+h-r`.
All restrictions and endpoints in this formula are explicit; no
physical-time interval beyond `[0,T]` is used.

A separate quantitative lower bound for the predictor error when its
initial focused projection lies in a ball of the intrinsic noise size
could convert CPB2.3 into a polynomial tube occupation estimate.
Such a lower bound and that consequence are not asserted here.
Even such tube control would require a further argument for arbitrary
small spacetime sets. The present Riesz-potential budgets, like CTP5,
do not prove a Lebesgue-relative occupation modulus or the target.
