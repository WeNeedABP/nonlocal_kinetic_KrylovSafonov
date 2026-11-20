# Uniform original collision coercivity for forecast-averaged sharp perspectives

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary collision theorem; independent audit requested.
The forecast averaging proposal is due to `/root`. This note proves its
uniform original-row collision input. It does not by itself justify a
nonlinear actual-time chain rule or close the target regularity theorem.

The original point-prior calculation is in
`duality_sharp_power_point_prior_collision_test.md`, blob
`67cec2e7f8a88c7f4d733191304df49202d98bbf`. The exact component deficit
identity is in `duality_general_prior_collision_deficit_bound.md`, blob
`2c8f427adcf43ef47388a95075e010593157fd31`. The earlier near-maximum
theorem is `duality_near_maximum_collision_coercivity.md`, blob
`ef769e199fcf78c5134dc76982174e5084036746`.

The proof below uses only the ALPHA comparison from that theorem.
Its beta comparison does not transfer directly to a forecast jump,
because the latter shifts the spatial Gaussian factor. A favorable
sign and the exact source deficit remove the need for that comparison.

## 1. Observation kernels and functional

Fix `d>=1`, `0<sigma<2`, `b=1-sigma/2`, `m>0`, and `q=1+a in (1,2]`.
For h>0 choose epsilon>0 with `m epsilon^2<=1`, and set
`delta_x=h epsilon`. The eventual natural choice is
`epsilon=h^(1/sigma)`. For each `|c|<=h`, observe the original measure
mu through

    f_(h,c)(y,v)=int G_(delta_x^2)(y-X-cV)
                                  G_(epsilon^2)(v-V)mu(dX,dV),
    g_(h,c)=J_v f_(h,c),             J=Psi_m*,
    F_(h,c)(mu)=W int f_(h,c)^q g_(h,c)^(1-q),
    W=M(epsilon)^a, M(epsilon)=int_(B_epsilon)Psi_m.       (F1)

Write S_c for the observation map in (F1), and S_c^* for its action
on tests. Define

    phi=G_(epsilon^2), k=Jphi, r0=phi(0)/k(0), C0=W r0^a,
    r=f/g, alpha=S_c^*(r^a), beta=S_c^*J(r^q),
    U_c=W[q alpha-a beta],
    F_delta=F_(h,c)(delta_z),
    D_c=M F_delta-F_(h,c)(mu),
    d_c(z)=F_delta-U_c(z).                               (F2)

Here M is the total original mass. As before, `0<r<=r0`,
`c<=C0<=C`, and

    C0 q^(-d/2)<=F_delta<=C0,
    d_c(z)>=0, int d_c dmu=D_c>=0.                       (F3)

The point value F_delta is independent of c and of the spatial
Gaussian variance. The exact Bregman identity holds with the
forecast component densities:

    d_c(z)=W int g_z B_q(r_z,r),
    B_q(s,t)=s^q-q t^(q-1)s+a t^q.                       (F4)

The original collision is always taken in the ORIGINAL velocity:

    L_k U_c(X,V)=(1/2)int delta_w^2 U_c(X,V)k(X,V,w)nu(dw),
    lambda<=k<=Lambda, k(X,V,w)=k(X,V,-w),
    nu(dw)=|w|^(-d-sigma)dw.                             (F5)

No shift of the original source position occurs in (F5).

## 2. The point profile is unchanged by the forecast shear

For z0=(X0,V0), its observed component has

    f0=G_(delta_x^2)(y-X0-cV0)phi(v-V0),
    g0=G_(delta_x^2)(y-X0-cV0)k(v-V0),
    r_*=phi(v-V0)/k(v-V0).

Thus its ratio is independent of y. At a source velocity shift w,
the point-prior alpha is exactly

    alpha_*(z0+(0,w))=int phi(v-w)[phi(v)/k(v)]^a dv.     (F6)

Both the spatial Gaussian and the forecast shift integrate out.
The same is true of the point-prior beta profile. In particular the
audited point calculation applies without changing its constants.

We will also use `alpha_*(z0+(0,w))<=alpha_*(z0)` for every w.
Indeed k/phi is radially nondecreasing by its positive Gaussian
variance mixture, so `(phi/k)^a` is radial nonincreasing. Its
convolution with the centered radial Gaussian has its maximum at
zero. This last assertion follows, for example, by layer-cake
integration of centered ball indicators and the corresponding
centered Gaussian ball-probability maximum.

There is `R_a>=1`, `R_a<=C_(d,b)a^(-1/2)`, such that

    qW alpha_*(z0+(0,w))<=F_delta/4
                                       when |w|>=R_a epsilon. (F7)

This is (P10) with `4qC` in place of `2qC` in the choice of radius.
Set R=2R_a below.

## 3. Only the alpha term needs a receiving-point comparison

Fix z0 and put `E=d_c(z0)/C0`. The power comparison

    B_q(s,t)>=a|s^(q/2)-t^(q/2)|^2

and the exact same normalization as in (N7) of the earlier
near-maximum note give

    int f0 |(r/r0)^(q/2)-(r_*/r0)^(q/2)|^2<=E/a.        (F8)

An original velocity shift changes the observation mean by `(cw,w)`.
Its squared Gaussian precision length is

    |cw|^2/delta_x^2+|w|^2/epsilon^2
       =[1+(c/h)^2]|w|^2/epsilon^2<=2|w|^2/epsilon^2.    (F9)

The Gaussian likelihood Holder argument, with exponents q and q/a,
therefore yields, uniformly in |c|<=h,

    qW |alpha(z0+(0,w))-alpha_*(z0+(0,w))|
       <=q C0 exp(aR^2)(E/a)^(a/q),   |w|<=R epsilon.   (F10)

For original source-velocity derivatives up to order two on
`|w|<=epsilon`, the same argument gives

    qW epsilon^j |D_v^j(alpha-alpha_*)(z0+(0,w))|
       <=C_d C0(E/a)^(a/q),              j=0,1,2.        (F11)

The Hermite factors have bounded Gaussian moments uniformly in
q in (1,2], and the precision bound (F9) is at most two. These
estimates differentiate the observation kernel, never a conditional
prior or an original coefficient.

## 4. The beta term is paid at the source and favorable at receivers

The exact source identity in (F2), together with `alpha<=r0^a`, gives

    aW beta(z0)=qW alpha(z0)-F_delta+d_c(z0)
        <=q C0-F_delta+d_c(z0)
        <=(1+d/2)a C0+C0 E.                             (F12)

This is the crucial bounded quantity. No uniform bound for beta at
all forecast receivers is needed.

Since beta is a positive Gaussian convolution in the original phase
variables, paired kernel comparison and (F9) imply

    delta_w^2 beta(z0)
       >=-2[1-exp(-[1+(c/h)^2]|w|^2/(2epsilon^2))]beta(z0).

Consequently, for |w|<=epsilon, the positive contribution from
`-aW delta_w^2 beta` is at most
`C_d C0(a+E)|w|^2/epsilon^2`. The point alpha has its maximum at
z0, so its paired difference there is nonpositive. Combining this
with (F11), for every `0<r_s<=1`, gives

    (1/2)int_(|w|<=r_s epsilon)delta_w^2 U_c(z0)k nu
       <=C_s Lambda C0 epsilon^(-sigma)r_s^(2-sigma)
                                    [a+E+(E/a)^(a/q)]. (F13)

Here C_s depends only on d and sigma and may be enlarged harmlessly.

At every receiving point, beta>=0, so `U_c<=qW alpha`. Therefore
(F7) and (F10), together with `U_c(z0)=F_delta-C0E`, show that

    delta_w^2 U_c(z0)<=-F_delta
           for R_a epsilon<=|w|<=2R_a epsilon,           (F14)

provided

    E<=c_F/8,
    q exp(aR^2)(E/a)^(a/q)<=c_F/8,
    c_F=2^(-d/2).

Indeed the receiving value is at most `F_delta/4+c_F C0/8`,
whereas the source value is at least `F_delta-c_F C0/8`.

Finally, the global supporting-hyperplane bound `U_c<=F_delta`
gives `delta_w^2 U_c(z0)<=2C0E` for EVERY other mark. Hence all
marks outside the small ball, excluding the negative annulus, cost
at most

    C_t Lambda C0 E r_s^(-sigma)epsilon^(-sigma),
    C_t=|S^(d-1)|/sigma.                               (F15)

This retains the entire stable tail. The favorable negative beta
at receivers is the reason a Bessel likelihood comparison there
is unnecessary.

## 5. Explicit source and average deficit thresholds

Put

    J_a=|S^(d-1)|(1-2^(-sigma))R_a^(-sigma)/(2sigma),
    N=lambda c_F J_a,
    r_s=min{1,[N/(4C_s Lambda a)]^(1/(2-sigma))}.        (F16)

Then the baseline a term in (F13) is at most N/4. Choose e_a>0
no larger than all of

    1, a, c_F/8,
    a[c_F/(8q exp(aR^2))]^(q/a),
    a[N/(16C_s Lambda r_s^(2-sigma))]^(q/a),
    N r_s^sigma/(8C_t Lambda).                         (F17)

Enlarging C_s once makes (F13)--(F17) imply

    d_c(z0)<=e_a C0
       implies L_k U_c(z0)<=-(N/2)C0 epsilon^(-sigma).   (F18)

In particular `N>=c_(d,b,sigma)lambda a^(sigma/2)`.

For arbitrary sources, the positive-convolution argument of the
general deficit note uses (F9) and yields the uniform estimate

    L_k U_c(z)<=C_nu' Lambda epsilon^(-sigma)
                          [(1+d/2)a C0+d_c(z)],
    C_nu'=int[1-exp(-|u|^2)]nu(du)<infinity.             (F19)

Integrating (F18) on its good set and (F19) on the complement gives
the following inequality for EVERY finite prior, without a deficit
smallness assumption:

    Collision_c<=epsilon^(-sigma)[-kappa_a C0 M+B_a D_c],
    kappa_a=N/2,
    B_a=kappa_a/e_a
                 +C_nu' Lambda[1+(1+d/2)a/e_a].         (F20)

Although the right side may be positive for a broad prior, its
negative constant and coefficient are uniform in `|c|<=h`.

Let omega>=0 be any probability density on [-1,1] and put

    Fbar_h(mu)=int_(-1)^1 omega(u)F_(h,hu)(mu)du,
    Dbar_h=M F_delta-Fbar_h=int omega(u)D_(hu)du.

The derivative of Fbar is the same average of the original tests,
so (F20) gives

    Collision_bar<=epsilon^(-sigma)
                              [-kappa_a C0 M+B_a Dbar_h]. (F21)

Thus `Dbar_h<=kappa_a C0 M/(2B_a)` implies

    Collision_bar<=-(kappa_a/2)C0 M epsilon^(-sigma)
                 <=-c lambda a^(sigma/2)C0 M epsilon^(-sigma).
                                                               (F22)

Only the average deficit has to be small; there is no requirement
that every forecast slice separately be near its maximum.

## 6. Connection with the proposed actual-history ledger

For `epsilon=h^(1/sigma)`, the collision scale in (F22) is 1/h.
Choosing a small after the ellipticity tuple makes its
`a^(sigma/2)` coefficient stronger than a reaction coefficient
proportional to a. The forecast average also gives an exact way to
write its free-transport derivative as a derivative of the averaging
weight, which can be bounded by the averaged deficit. Those are
separate identities, to be proved in the actual-time ledger.

The present proof is instantaneous and uses the actual original
source rows. It introduces neither a replacement kernel nor a new
conservative law. Applying it along an arbitrary weak adjoint
evolution still requires a legitimate chain rule, the exact
auxiliary derivative and its boundary term, and the original
localization/source bookkeeping. No phase density or moment bound
has been silently inserted to justify those further steps.
