# A jointly convex potential for the full shear-projection family

Version CTP1, 2026-10-24. **Auxiliary candidate, self-checked; separate
review pending.** This records a positive structural identity for actual
full-class laws in d=1, `1<sigma<2`. It strengthens the independent
projection equations in source_checks N14 by retaining their common
convex potential. It does not prove a trace estimate at shear zero or
projected spacetime uniform integrability.

## CTP1 — Actual-law scope and joint convexity

Let `(X_t,V_t)` be an un-killed actual constant-small-jump
finite-perturbation process on a finite interval, with

    dX_t=V_t dt,
    lambda |w|^(-1-sigma) <= K(t,X_t,V_t,w)
                         <= Lambda |w|^(-1-sigma),
    K(t,z,w)=K(t,z,-w).

The coefficient may depend arbitrarily measurably on all base variables
and the increment. Assume the initial law has finite first moments in
x and v. Uniform upper stable bounds imply finite first moments on
bounded time intervals when sigma>1. All results below are uniform in
the microscopic cutoff. They also apply to any actual process with the
same martingale characteristics and these moment properties.

For real shear h and level y define

    U(t,h,y)=E |X_t+h V_t-y|,
    rho_(t,h)=Law(X_t+h V_t).

At each t, U is a finite convex function jointly in `(h,y)`, not only
convex in y. It is 1-Lipschitz in y and is Lipschitz in h with constant
`E|V_t|`. In distributions in `(h,y)`,

    D²_(h,y) U
      =2 E[delta_(X_t+hV_t-y)
                  [[V_t²,-V_t],[-V_t,1]]] >=0,       (CTP1.1)
    U_yy=2 rho_(t,h).                               (CTP1.2)

The right side of CTP1.1 is a matrix-valued locally finite measure even
though the original velocity law need not have a second moment. For
example, on `|h|<=H, |y|<=Y`, the hh entry for a fixed `(x,v)` is
bounded after integration by

    2v² min(2H,2Y/|v|) <= C_(H,Y)(1+|v|).

The other entries are bounded by first moments as well. Tonelli and
the one-dimensional identity `(|r|)''=2delta_0` therefore justify the
formula directly. The measure notation includes possible line-supported
or otherwise singular Hessians; no density of rho is presumed.

At a smooth point where rho has a density and the conditional second
moment is finite, the Hessian determinant is

    det D²_(h,y)U
        =4 rho_(t,h)(y)² Var(V_t | X_t+hV_t=y).       (CTP1.3)

This recovers the moment-interaction determinant for a fixed shear.
The additional information here is that these matrices for all shears
are Hessians of ONE convex function.

## CTP2 — Exact positive equation without a tail-replacement source

Put `r=X_t+hV_t-y` and define the nonnegative function

    F(t,h,y)
      =E integral (|h w|-|r|)_+ K(t,X_t,V_t,w)dw.     (CTP2.1)

For `h!=0`, the stable bounds give

    [2lambda/(sigma(sigma-1))] |h|^sigma
       integral |z-y|^(1-sigma) rho_(t,h)(dz)
       <= F(t,h,y)
       <= [2Lambda/(sigma(sigma-1))] |h|^sigma
       integral |z-y|^(1-sigma) rho_(t,h)(dz).        (CTP2.2)

The value at h=0 is zero. The displayed potentials may be infinite at
individual y, but F is locally integrable in `(t,h,y)`. Indeed, on a
bounded y interval the integral of `|z-y|^(1-sigma)` is bounded uniformly
in z, and bounded shear intervals give a bounded factor `|h|^sigma`.

The exact equation is

    (partial_t-partial_h)U=F >=0                    (CTP2.3)

as distributions. It follows from

    |r+u|+|r-u|-2|r|=2(|u|-|r|)_+,

and the fact that the transport contribution to partial_t U is
`E[V_t sign(X_t+hV_t-y)]=partial_h U`.

Here is a limiting justification that does not apply an unbounded-test
Dynkin formula at a singular point. Convolve `|r|` in its level variable
with a nonnegative compactly supported smooth approximate identity.
The resulting functions are convex, have derivative bounded by one,
and differ uniformly from `|r|` by a quantity tending to zero. Their
collision productions are exactly the corresponding y convolutions
of F. Smooth-test Dynkin formulas follow by ordinary localization;
the large-jump tails are controlled by
`integral_(|w|>1)|w| K dw<infinity`, and the first-moment bounds control
the transport and endpoint terms. After testing against a compact
smooth function of `(t,h,y)`, the local integrability in CTP2.2 and
approximate-identity convergence pass to CTP2.3.

This proof uses the ORIGINAL full stable kernel. Thus no signed
large-jump replacement or unbounded exit-source test is hidden in
CTP2.3. Killing is deliberately not asserted in this note. For the
projected-occupation application an un-killed global upper estimate,
if eventually proved, would dominate the stopped occupation measure.

For comparison with the Bessel positive-potential interface, if one
instead starts from

    T mu=beta^(-1) partial_vv(a J_beta mu)+R,
    beta=2-sigma,        ell<=a<=B,

then the collision portion of CTP2.3 is exactly

    (2h²/beta) Q_(t,h),
    Q_(t,h)=(x+h v)_#(a J_beta mu_t),
    ell J_(beta,|h|)rho_(t,h)
        <=Q_(t,h)<=B J_(beta,|h|)rho_(t,h),          (CTP2.4)

where `J_(beta,|h|)` is convolution by the law of h times an independent
J_beta variable. A source potential `integral |x+hv-y|dR` must then be
included and justified by its first absolute moment. Mere finite total
variation of R would not suffice. Formula CTP2.4 is a comparison of
positive measures and does not require Q or rho to have densities.

## CTP3 — A uniform positive-potential budget along every focus

Fix any real focus T_* and two physical times `s<t`. Set

    Y_r=X_r+(T_*-r)V_r,       g(r)=T_*-r.

Then `dY_r=g(r)dV_r`: the drift cancels pathwise. The same convex
approximations as above yield, in distributions in y,

    E|Y_t-y|-E|Y_s-y|
       =integral_s^t F(r,T_*-r,y)dr >=0.             (CTP3.1)

The left side is bounded above by `E|Y_t-Y_s|`. A structural weighted
martingale estimate gives

    E|Y_t-Y_s|
       <=C_(sigma) [Lambda integral_s^t |g(r)|^sigma dr]^(1/sigma).
                                                               (CTP3.2)

For precision, write `A=Lambda integral_s^t |g|^sigma`. For each R>0,
split the actual jump martingale according to `|g(r)w|>R`. The upper
bound gives a big-jump probability at most `C_sigma A R^(-sigma)`.
The remaining compensated martingale has expected quadratic variation
at most `C_sigma A R^(2-sigma)`; its maximal tail has the same
`C_sigma A R^(-sigma)` bound by the L2 maximal inequality. The
compensator of the removed big jumps is zero, since the coefficient
and cutoff are even in w. Thus

    P(|Y_t-Y_s|>R)<=min(1,C_sigma A R^(-sigma)).

Integration in R proves CTP3.2 exactly because sigma>1. The argument
requires neither independent increments nor regularity of k.

Consequently, for every y,

    integral_s^t |T_*-r|^sigma
       integral |z-y|^(1-sigma) rho_(r,T_*-r)(dz)dr
       <= C_(sigma,lambda,Lambda)
                         [integral_s^t |T_*-r|^sigma dr]^(1/sigma).
                                                               (CTP3.3)

Initially CTP3.1 holds for almost every y. The everywhere upper bound
in CTP3.3 follows either by the convex mollifications and Fatou, or by
lower semicontinuity of the nonnegative potential in y. In particular
no claim of finiteness of an instantaneous singular convex-generator
value has been used.

## CTP4 — Remaining trace issue

The actual lower ellipticity appears positively in CTP2.2 and CTP3.3,
and CTP1 retains the joint Radon consistency through convexity. These
facts are stronger than selecting unrelated conditional kernels for
each shear. However CTP3.3 is a Riesz-potential budget for the focused
projection, not a Lebesgue-relative estimate on arbitrary sets in
`(t,X_t)`. Bounded Riesz potentials alone can coexist with singular
measures of sufficiently large dimension. Treating CTP1 only through
its determinant returns the already known variance-weighted moment
bound, leaving low conditional variance uncontrolled.

No estimate of the shear-zero trace `U_yy(t,0,dy)` on arbitrary small
spacetime sets has been derived here. That remains the analytic step
needed to turn this convex interface into a full-class occupation or
Holder result.

## CTP5 — A quadratic Riesz-energy budget from two actual copies

There is a stronger quadratic counterpart of CTP3. Take two independent
copies of the actual process, with independent draws from the same
initial law, and fix T_*. Write

    Y_r^i=X_r^i+(T_*-r)V_r^i,       D_r=Y_r^1-Y_r^2,
    A_(s,t)=integral_s^t |T_*-r|^sigma dr.

The process D is a centered jump martingale. Relative to the joint
filtration its unweighted velocity-difference jump rate is the sum of
the first copy's increment rate and the second copy's reversed
increment rate. This sum is even and lies between
`2lambda |w|^(-1-sigma)` and `2Lambda |w|^(-1-sigma)`.
Its focused jumps are multiplied by `T_*-r`. Neither the difference
nor either conditional projection is assumed to be Markov.

Apply the same convex mollification and first-moment localization as
in CTP2--CTP3 to `|D_r|`. The lower rate gives

    [4lambda/(sigma(sigma-1))]
    integral_s^t |T_*-r|^sigma E|D_r|^(1-sigma) dr
       <= E|D_t|-E|D_s|
       <= E|D_t-D_s|
       <= C_(sigma,Lambda) A_(s,t)^(1/sigma).        (CTP5.1)

The last estimate is exactly the big-jump/small-jump tail argument in
CTP3, now with upper constant 2Lambda. The value `|D_r|^(1-sigma)` is
allowed to be infinite on exceptional times. Fatou after convex
mollification proves the integrated inequality without a pointwise
Tanaka formula at D=0.

Independence and the definition of rho turn CTP5.1 into

    integral_s^t |T_*-r|^sigma
       integral integral |y-y'|^(1-sigma)
              rho_(r,T_*-r)(dy)rho_(r,T_*-r)(dy') dr
       <=C_(sigma,lambda,Lambda) A_(s,t)^(1/sigma).   (CTP5.2)

This also has a precise Fourier interpretation. Put `alpha=sigma-1`
and use `rhohat(xi)=integral exp(-i xi y)rho(dy)`. For any probability
measure rho, including singular ones,

    integral integral |y-y'|^(-alpha)rho(dy)rho(dy')
       =c_alpha integral |xi|^(alpha-1)|rhohat(xi)|² dxi,
    c_alpha=2^(-alpha)Gamma((1-alpha)/2)
                          /[sqrt(pi)Gamma(alpha/2)].          (CTP5.3)

Both sides are extended nonnegative integrals. To verify the formula,
write `|r|^(-alpha)` as
`Gamma(alpha/2)^(-1) integral_0^infinity
 u^(alpha/2-1)exp(-u r²)du`, use the Gaussian Fourier identity, and
apply Tonelli. The remaining u integral gives the displayed constant.
Thus CTP5.2 bounds a weighted time integral of the squared homogeneous
`H^(-(2-sigma)/2)` norm of the focused spatial projection.

Finally the pair potential has an exact representation through U:

    integral_R [1-U_y(t,h,y)²]dy
       =2 E|X_t^1+hV_t^1-X_t^2-hV_t^2|.             (CTP5.4)

Indeed `U_y=2F_rho-1` almost everywhere and
`E|Y^1-Y^2|=2 integral F_rho(1-F_rho)dy`. Finite first moments justify
these integrals. CTP5.1 is therefore also the positive production
budget for this bounded-slope functional of the jointly convex
potential along the characteristic `h=T_*-t`.

The Sobolev order in CTP5.3 is negative for every sigma<2. Hence this
quadratic estimate does not itself prove absolute continuity or
uniform integrability, and it does not remove the shear-zero trace
obligation stated in CTP4.

## CTP6 — Joint convexity in physical time and space

Under the same un-killed actual-law assumptions, the shear-zero
potential

    W(t,y)=U(t,0,y)=E|X_t-y|

is jointly convex in `(t,y)` on the physical time strip. In particular,
its Hessian has the exact matrix-measure representation

    D²_(t,y)W
       =2 E[delta_(X_t-y)
                    [[V_t²,-V_t],[-V_t,1]]] dt >=0. (CTP6.1)

The notation on the right means integration against a test function
of `(t,y)`; the tt entry is locally finite even without a global second
velocity moment. This property uses that V is a centered-increment
martingale. It is not asserted for killed laws or arbitrary signed
sources.

Here is a first-moment proof with the localization issue made explicit.
The upper stable bounds and sigma>1 give

    E sup_(r<=T)|V_r|<infinity

for each finite horizon and first-moment initial law: apply the
big-jump/small-jump maximal-tail argument from CTP3 to V-V_0 and
integrate its tail. A bounded predictable integrand against dV also
gives a true integrable martingale, with integrable running supremum.
Indeed its transformed jump sizes have the same upper tail and
truncated quadratic-variation bounds, up to the bound on the
integrand; symmetric compensation is preserved by this predictable
linear multiplication. This argument includes state-dependent jump
rates and does not assume independent increments.

Fix real a,b and a smooth convex function phi with bounded first and
second derivatives and at most linear growth. Put

    Z_r=X_r-a r-b,             H_r=(V_r-a)phi'(Z_r).

Pathwise, Z is continuous of finite variation on compact time
intervals. The semimartingale product formula, with no quadratic
covariation term, gives

    dH_r=(V_r-a)² phi''(Z_r)dr + phi'(Z_r)dV_r.      (CTP6.2)

To justify taking expectations, first stop when the nonnegative
drift integral or the relevant processes exceed a finite level.
The stopped H values are uniformly integrable, since
`|H_r|<=||phi'||_infinity(sup_(u<=T)|V_u|+|a|)`.
The stochastic integral has the integrable maximal bound just proved.
The nonnegative drift increases to its full value; optional stopping,
uniform integrability, and monotone convergence therefore give

    EH_t-EH_s=E integral_s^t (V_r-a)² phi''(Z_r)dr,

and the latter integral is finite. Also

    d/dr E phi(Z_r)=EH_r

in the absolutely continuous sense, by the bounded derivative of phi
and the integrable velocity supremum. Hence `r -> E phi(X_r-ar-b)`
is convex. Uniform convex mollifications of absolute value now show
that `r -> W(r,ar+b)` is convex on every affine line of nonvertical
direction. Convexity on vertical lines follows from absolute value
itself. These line restrictions prove joint convexity of W.

For the exact Hessian formula, `W_yy=2rho_(t,0)` follows from the
absolute-value potential, and
`W_ty=-2 E[V_t delta_(X_t-y)]dt` follows by one transport derivative.
For the tt entry, convolve in y by a nonnegative smooth compact
approximate identity rho_epsilon. Formula CTP6.2 with a=0 gives

    partial_tt(W*rho_epsilon)(t,y)
       =2 E[V_t² rho_epsilon(X_t-y)]

in distributions. Local finiteness and passage to the limit do not
require `EV_t²<infinity`. On a bounded receiving y interval choose a
smooth convex phi with bounded derivative and phi'' at least one on
a slightly larger interval. The expectation identity above yields

    E integral_s^t V_r² 1_(|X_r|<=Y)dr
       <=C_Y(E|V_s|+E|V_t|)<infinity.               (CTP6.3)

This bound supplies domination for the y-mollified expressions on
compact time and space sets. The limit is precisely the tt entry in
CTP6.1. The mixed and yy entries require only first moments or mass.

Thus the singular monokinetic constraint in MI can also be viewed as
a rank constraint on the singular Hessian of this physical convex
potential. CTP6 does not establish a quantitative density estimate
for W_yy, a regularity theorem for a measurable conditional mean
velocity, or a rule forbidding transfer between singular and
absolutely continuous pieces. Those steps remain unproved.
