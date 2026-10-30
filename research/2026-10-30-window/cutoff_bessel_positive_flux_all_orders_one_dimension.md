# Positive Bessel flux in one velocity dimension at every jump order

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete distributional representation and finite-source bounds;
author reconstructed, independent audit requested. No spatial Krylov
estimate or unrestricted Hölder conclusion is proved.

This extends PRF's positive-flux interface in d=1 to all 0<sigma<2.
The positive potential is now a finite-mass Bessel convolution. A
controlled finite signed source pays the large marks and the scalar
Bessel correction. The original measure remains in transport.

## BPF1. Exact statement, including the source norm

Let d=1, 0<sigma<2, a=2-sigma, and let

    L_k f(v)=(1/2) integral D_w f(v) k(v,w)|w|^(-1-sigma)dw,
    k(v,w)=k(v,-w),          lambda<=k<=Lambda.

Time, position and retained predictable history may be parameters.
For a measure-level forward equation, condition the coefficient on
the current phase if necessary. Write

    c_sigma=integral_(R)(1-cos w)|w|^(-1-sigma)dw,
    c=lambda/2.

Fix ANY velocity scale R>0. Define the positive probability Bessel
kernel j_a by

    hat j_a(eta)=(1+eta^2)^(-a/2),
    j_(a,R)(v)=R^(-1)j_a(v/R),
    rho_R=j_(a,R)*_v mu.

For every finite nonnegative velocity measure mu there is a finite
nonnegative flux Q_R=A_R rho_R and a finite signed measure F_R such that

    L_k^* mu = partial_vv Q_R + F_R,                     (BPF1.1)

    c c_sigma R^(2-sigma)
       <= A_R <= [c c_sigma+(Lambda-c)C_G]R^(2-sigma),  (BPF1.2)

    ||F_R||_TV
       <= [2c c_sigma+4(Lambda-c)/sigma] R^(-sigma)
                                                     mu(R). (BPF1.3)

Here C_G=C_G(sigma)<infinity is defined explicitly in BPF3.
The coefficient A_R is a measurable scalar defined rho_R-almost
everywhere; it may be extended arbitrarily within these bounds.

For a finite measure in (t,x,v), these constructions are made on
conditional velocity probabilities over its spacetime projection pi mu.
The stronger LOCAL-IN-SPACETIME source bound is then

    |F_R|(E times R_v)
       <= [2c c_sigma+4(Lambda-c)/sigma]R^(-sigma)
                                                     (pi mu)(E) (BPF1.4)

for every Borel spacetime set E. Moreover,

    pi rho_R=pi mu.                                      (BPF1.5)

For an actual law, mu denotes its time occupation, and the exact
interior equation becomes

    (partial_t+v partial_x) mu
                           =partial_vv(A_R rho_R)+F_R. (BPF1.6)

These statements do not assume a phase or spatial density of mu.

If the row equals c on |w|>R and k>=c everywhere, the residual tail
source vanishes. In that downward scalar-large-mark class the right
side of (BPF1.3)--(BPF1.4) reduces to
2c c_sigma R^(-sigma) times the relevant mass. This specialization
uses c equal to the actual scalar tail, rather than necessarily lambda/2.

## BPF2. The positive small-mark Taylor flux

Split k=c+(k-c), and split the nonnegative residual at |w|=R.
For smooth compactly supported f,

    D_w f(v)
       =w^2 integral_0^1 (1-theta)
                    [f''(v+theta w)+f''(v-theta w)]dtheta.

Evenness makes the two terms equal after integration, canceling the
factor one half in L_k. Set z=theta w. The small-residual operator is

    L_res,small f(v)=integral f''(v+z) H_R(v,z)dz,      (BPF2.1)

where

    H_R(v,z)=1_(0<|z|<R)|z|^(1-sigma)
        integral_(|z|/R)^1 (1-theta)theta^(sigma-2)
                                       [k(v,z/theta)-c]dtheta. (BPF2.2)

This formula is ABSOLUTELY integrable at every sigma in (0,2).
One can verify Fubini before changing variables directly:

    (1/2) integral_(|w|<R)|w|^2 nu(dw)
                  =R^(2-sigma)/(2-sigma)<infinity.

The test Hessian is bounded and k-c is nonnegative and bounded.
After integrating against any finite mu, absolute Fubini remains valid.

Define

    Q_res,R(u)=integral H_R(v,u-v)mu(dv).               (BPF2.3)

It is a nonnegative L1 function, with

    integral Q_res,R(u)du
                  <=(Lambda-c)R^(2-sigma)/(2-sigma) mu(R). (BPF2.4)

Its second distributional derivative is the adjoint of the residual
small-mark operator. No derivative of k was taken.

The distinction from a full-tail positive Taylor rearrangement is exact:
the lower integration endpoint |z|/R in (BPF2.2) is positive.
At sigma<=1 it cannot be replaced by zero.

## BPF3. All-order domination by a positive Bessel kernel

For 0<r<1 set

    G_sigma(r)=r^(1-sigma)
                     integral_r^1 (1-theta)theta^(sigma-2)dtheta,
    G_sigma(r)=0 for r>=1.

For sigma!=1,

    G_sigma(r)=r^(1-sigma)/[sigma(sigma-1)]
                                  -1/(sigma-1)+r/sigma. (BPF3.1)

For sigma=1,

    G_1(r)=log(1/r)-1+r.                                (BPF3.2)

These expressions are nonnegative, with value and first derivative
zero at r=1. They have the following behavior at the origin:

    0<sigma<1:  G_sigma(r) is bounded;
    sigma=1:    G_sigma(r)<=C[1+log(1/r)];
    1<sigma<2:  G_sigma(r)<=C r^(1-sigma).              (BPF3.3)

The positive Bessel kernel has the elementary heat-mixture formula

    j_a(z)=1/Gamma(a/2) integral_0^infinity
        e^(-s) s^(a/2-1) (4 pi s)^(-1/2)
                                         exp[-z^2/(4s)]ds. (BPF3.4)

Integrating the Gaussian over z gives mass one; taking its Fourier
transform gives (1+eta^2)^(-a/2). Thus this formula supplies all needed
positivity and normalization without an imported asymptotic theorem.

For a>1, integrating over s in [1,2] gives a positive lower bound on
|z|<=1. For a=1, the portion s in [z^2,1] gives a multiple of
log(1/|z|), and [1,2] adds a positive constant. For a<1, integration
over s in [z^2,2z^2] gives a multiple of |z|^(a-1), uniformly for
0<|z|<=1. Since a-1=1-sigma, these lower bounds imply

    C_G=sup_(0<|z|<1) G_sigma(|z|)/j_a(z)<infinity.     (BPF3.5)

The exact rescaling in (BPF2.2) now gives

    0<=H_R(v,z)
       <=(Lambda-c)R^(1-sigma)G_sigma(|z|/R)
       <=(Lambda-c)C_G R^(2-sigma)j_(a,R)(z).

Consequently

    0<=Q_res,R<=(Lambda-c)C_G R^(2-sigma)rho_R.         (BPF3.6)

This is where one velocity dimension matters. For sigma<1 and d>=2,
the corresponding positive small-mark Taylor envelope is of order
|z|^(1-d), more singular at zero than the Bessel kernel of order
2-sigma>1. The stated domination cannot be transplanted to those
dimensions by changing notation.

## BPF4. The scalar stable correction is a difference of probabilities

Put p=sigma/2 in (0,1), so a/2=1-p. At a nonnegative scalar x,

    x^p-x(1+x)^(p-1)
       =(1+x)^(p-1)-p integral_0^1(x+s)^(p-1)ds.       (BPF4.1)

Indeed x(1+x)^(p-1)=(1+x)^p-(1+x)^(p-1), and the integral
is [(x+1)^p-x^p]/p.

The first term on the right is the Fourier transform of j_a.
For s>0, (eta^2+s)^(p-1) is the transform of the positive kernel

    s^(p-1/2)j_a(s^(1/2)v),

whose mass is s^(p-1). Define

    b_a(v)=p integral_0^1 s^(p-1/2)j_a(s^(1/2)v)ds.

Tonelli and p integral_0^1 s^(p-1)ds=1 show that b_a is another
positive probability kernel. Thus the function in (BPF4.1), at
x=eta^2, is the transform of j_a-b_a, a finite signed L1 kernel
with total variation at most two and total mass zero.

Rescale b_(a,R)(v)=R^(-1)b_a(v/R). The scalar stable adjoint identity
is exactly

    c L_0^*mu
       =c c_sigma R^(2-sigma) partial_vv rho_R
                   +c c_sigma R^(-sigma)(b_(a,R)-j_(a,R))*_v mu.
                                                              (BPF4.2)

The sign follows from L_0's multiplier -c_sigma|eta|^sigma:
the first term has multiplier
-c c_sigma R^(-sigma) x(1+x)^(p-1), while the correction has
-c c_sigma R^(-sigma)[x^p-x(1+x)^(p-1)].

Denote the last term of (BPF4.2) by F_base,R. Then

    ||F_base,R||_TV<=2c c_sigma R^(-sigma)mu(R).        (BPF4.3)

This is a bounded measure operator, not a formal low-frequency
remainder. Its kernels and norm are explicit.

## BPF5. Tail source, scalar coefficient, and disintegration

The residual marks |w|>R have total rate at most

    (Lambda-c) integral_(|w|>R)|w|^(-1-sigma)dw
                            =2(Lambda-c)R^(-sigma)/sigma.

Their adjoint is the difference between the positive receiving measure

    f -> integral mu(dv) integral_(|w|>R)
                     f(v+w)[k(v,w)-c]nu(dw)

and its departure-rate measure. Call the difference F_tail,R.
Both positive measures have the same mass, so

    ||F_tail,R||_TV
                   <=4(Lambda-c)R^(-sigma)mu(R)/sigma. (BPF5.1)

Now set

    Q_R=c c_sigma R^(2-sigma)rho_R+Q_res,R,
    F_R=F_base,R+F_tail,R.

Equations (BPF2.1), (BPF4.2) and the tail identity prove (BPF1.1).
The pointwise domination (BPF3.6) gives the Radon--Nikodym coefficient
A_R and its lower and upper bounds. The source estimates give
(BPF1.3).

For a spacetime-velocity measure, disintegrate over pi mu. Every
conditional velocity probability is treated by the same formulas.
All operations change v only and have uniform mass bounds. Integrating
over any base set E proves (BPF1.4). The Bessel kernel's mass one proves
(BPF1.5). This argument also proves measurability of the constructed
kernels and measures by nonnegative integration and standard
Radon--Nikodym disintegration; it does not assume densities in (t,x).

## BPF6. Exact tag commutation and the source it does NOT pay

Suppose two color occupations satisfy

    mu_1=chi(t,x)mu,     mu_0=(1-chi(t,x))mu,
    chi in {0,1},

and have the same phase row. Every operation above acts only in
velocity at fixed (t,x). Therefore

    rho_R,1=chi rho_R,
    Q_R,1=chi Q_R,
    F_R,1=chi F_R,                                    (BPF6.1)

with the analogous identities for color zero. The SAME A_R works
for both colors. If the original coefficient is predictable, the
same statement holds after phase conditioning whenever I=chi(t,X_t)
under the occupation law, since conditioning on that bit changes
no coefficient on its corresponding base support.

This exact compatibility is useful for a spatial-tag argument.
The source bound is nevertheless O(R^(-sigma)) per unit occupation
mass, not the O(alpha) field-source budget of NCF. It must not be
substituted for that budget. The signed source can also have a
departure part singular in velocity, so (BPF1.4) is not domination
by the phase measure rho_R itself.

## BPF7. Fractional mass and the critical transport commutator remain

Recovering the original measure requires

    mu=(1-R^2 partial_vv)^(a/2)rho_R.

Thus (BPF1.6) is the fractional-mass equation

    (partial_t+v partial_x)
                   (1-R^2 partial_vv)^(a/2)rho_R
                          =partial_vv(A_R rho_R)+F_R. (BPF7.1)

It is not the local kinetic adjoint equation for rho_R.

On smooth Fourier-localized tests, conjugating transport gives

    J_(a,R) (partial_t+v partial_x) J_(a,R)^(-1)

       =partial_t+v partial_x
           +a R^2 partial_v(1-R^2 partial_vv)^(-1)partial_x.
                                                              (BPF7.2)

For the convention exp[-i(xi x+eta v)], the extra multiplier is
-a R^2 xi eta/(1+R^2 eta^2). At high velocity frequency it has
kinetic order sigma under the target dilation, exactly the same
order as the original diffusion. Finite R does not make it a
lower-order perturbation. The conjugated right side is
partial_vv J_(a,R)(A_R rho_R)+J_(a,R)F_R and remains nonlocal.

There is a tempting commuting alternative that exposes a different
failure. The vector field

    D_t=partial_v+(t-t0)partial_x

commutes exactly with partial_t+v partial_x. A Bessel potential along
D_t would therefore commute with transport. But the original
positive Taylor flux averages in the VERTICAL velocity direction,
not along D_t. At a fixed t!=t0, take mu to be a phase point mass:
the positive velocity flux lies on its vertical line, while the
D_t-potential lies on a distinct tilted line. They are mutually
singular away from their intersection; no required flux domination
can hold. That tilted potential also changes x and therefore fails
to commute with multiplication by the spatial tag chi(t,x).

The positive finite-mass pair (mu,rho_R), the finite scalar A_R,
and the exact tag identities are all established. A spatial Krylov,
collision-clock, or communication estimate from (BPF7.1) is still
an additional theorem. HPS's phase-singular examples remain
consistent with this representation, and no phase density of mu
is asserted.

## BPF8. Dependency and next concrete analytic question

PRF, root_positive_riesz_flux_representation.md, supplied the
positive-baseline-plus-residual-flux idea for sigma>1 in all dimensions.
BPF2--5 provide a separate all-order d=1 construction, with finite
mass, explicit source norms and the genuine low-order cases.

The next analytic action is to retain the positive pair and the
critical operator in (BPF7.1), and test a SPATIAL entropy/Krylov estimate
whose source cost uses the local bound (BPF1.4) and the common-color
identity (BPF6.1). Replacing mu by rho_R in transport, using a
commuting tilted potential, or treating the new finite source as
NCF's small source would each leave an unpaid step.
