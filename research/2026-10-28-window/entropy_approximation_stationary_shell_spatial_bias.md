# Nonperturbative suppression of kinetic-scale spatial bias for lacunary shells

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: new auxiliary theorem in the explicitly confined OU model;
independent reconstruction requested. It is not a theorem about the
unconfined original LSP law and does not exclude every singular spatial
invariant measure.

## SSB1. Actual-law statement

Let 1<sigma<2, gamma>0, x in the circle R/(2pi Z), and v in R. Suppose
an ACTUAL stationary conservative kinetic law has

    dX=Vdt,
    velocity drift -gamma V,
    no continuous velocity martingale,
    k(x,v,w)=a0+sum_(j>=1) b_j(x,v)1_(E_j)(w),
    E_j={1/m_j<=|w|<2/m_j},          m_(j+1)>2m_j,
    lambda<=k<=Lambda,              |b_j|<=B.             (SSB1.1)

Its jump density is k|w|^(-1-sigma), and a0>0. A finite sum is allowed.
The coefficients may be Borel. Let mu be the invariant probability on
phase space. No regularity or uniqueness for its density is assumed.
For integer spatial frequencies n_j>0 satisfying

    kappa_0<=n_j/m_j^(sigma+1)<=kappa_1                 (SSB1.2)

with fixed positive bounds, the following estimate holds:

    |int exp(i n_j x)dmu|
       <=C B [m_j^(-(sigma-1))
            +sum_(k<j)(m_k/m_j)^sigma
            +sum_(k>j)(m_j/m_k)^(2-sigma)].             (SSB1.3)

The constant depends only on the displayed fixed parameters, including
a0,gamma,kappa_0,kappa_1. Increasing it covers the finitely many small m_j.
The same estimate applies to 2n_j, with adjusted kappa bounds.

Thus when the two ratio sums tend to zero, as they do for sufficiently
superlacunary m_j, the spatial Fourier bias at BOTH n_j and 2n_j tends
to zero, even for fixed order-one bounded b_j. This conclusion is not a
formal epsilon expansion. In particular the proposed paired choice
b_j=epsilon[cos(n_jx+m_jv)+cos(n_jx-m_jv)] cannot produce a uniform
nonzero bias of cos(2n_jx) by this mechanism at the kinetic scale.

The OU drift is essential in this statement's stationary setting. It is
an additional confinement model, not silently included in the original
even zero-drift kinetic problem.

## SSB2. Uniform first moment and a velocity small-ball bound

Every such stationary law satisfies

    int |v|dmu<=C,
    mu{|v|<=r}<=C r^(sigma-1),             0<r<=1.       (SSB2.1)

For the moment estimate take F(v)=sqrt(1+v^2). Its stable jump generator
is bounded above by C Lambda: use its bounded second derivative for
|w|<=1 and its Lipschitz constant for larger jumps. The latter integral
is finite because sigma>1. Moreover

    -gamma v F'(v)=-gamma v^2/sqrt(1+v^2)
                                      <=-gamma F(v)+gamma.

Let theta_R be a smooth nondecreasing concave bounded truncation with
0<=theta_R'<=1, theta_R'=1 below R, and theta_R'=0 above 2R. Concavity
and the jump chain rule give pointwise

    A[theta_R(F)]<=theta_R'(F)[C-gamma F].

This is a legitimate bounded stationary test. Therefore

    gamma int theta_R'(F)F dmu<=C,

and monotone convergence of the integrals on {F<=R} yields the first
moment bound. No finite moment was assumed to start this argument.

Next let F_r(v)=sqrt(v^2+r^2). Its centered second differences are
nonnegative. For |v|<=r and 4r<=|w|<=8r, they are at least c r.
The lower stable bound consequently gives

    L_K F_r(v)>=c lambda r^(1-sigma)1_(|v|<=r).

The full L_K F_r is nonnegative. Stationarity and the OU drift give

    int L_K F_r dmu
        =gamma int v^2/sqrt(v^2+r^2)dmu
        <=gamma int |v|dmu<=C.

This proves (SSB2.1). The unbounded F_r test is legitimate after the first
moment estimate: its small-jump martingale is square integrable by its
Lipschitz bound, and its large-jump increments have integrable absolute
sum because int_(|w|>1)|w|nu(dw)<infinity. Equivalently one can localize
Ito's formula and use these explicit bounds. No second velocity moment
or velocity density is used.

## SSB3. A bounded exact backward Poisson test

Let A0=v partial_x-gamma v partial_v+a0 L0 be the constant-kernel
kinetic OU generator, where L0 has multiplier -c_sigma|eta|^sigma and
put a=a0 c_sigma. For n>0 define

    c_t=(1-exp(-gamma t))/gamma,
    D_n(t)=a n^sigma int_0^t c_s^sigma ds,
    Phi_n(x,v)=-exp(i n x)int_0^infinity
                       exp[i n c_t v-D_n(t)]dt.          (SSB3.1)

This bounded function is smooth in x,v and satisfies A0 Phi_n=exp(i n x).
Indeed the integrand is the explicit free kinetic OU semigroup applied
to exp(i n x); differentiating in t and integrating gives the identity.
All velocity derivatives needed for Ito are finite. The exponential
factor decays at large t because c_t tends to 1/gamma.

For a shell at scale m, put L_m f=int_(1/m<=|w|<2/m)[f(v+w)-f(v)]nu(dw).
Its multiplier is -Q_m(eta)=-m^sigma Q(eta/m), where

    Q(z)=int_(1<=|w|<2)(1-cos(zw))|w|^(-1-sigma)dw.

Then

    L_m Phi_n(x,v)=exp(i n x)H_(m,n)(v),
    H_(m,n)(v)=int_0^infinity Q_m(n c_t)
                              exp[i n c_t v-D_n(t)]dt.   (SSB3.2)

Write h=n^(1/(sigma+1)). Elementary integration at t~h^(-sigma), followed
by the exponentially decaying large-t tail, gives

    int_0^infinity exp[-D_n(t)]dt<=C h^(-sigma),
    int_0^infinity (n c_t)^2 exp[-D_n(t)]dt<=C h^(2-sigma).

Since Q_m(eta)<=C min(m^sigma,m^(sigma-2)eta^2), this implies

    ||H_(m,n)||_infinity
       <=C min[(m/h)^sigma,(h/m)^(2-sigma)].             (SSB3.3)

The constants are uniform for n>=1. On t<=1/gamma use c_t comparable to
t and D_n(t)>=c n^sigma t^(sigma+1); the remaining t have exponential
rate comparable to n^sigma. These bounds require no coefficients from
the actual law.

## SSB4. At a matching kinetic scale the shell response localizes at v=0

Suppose kappa=n/m^(sigma+1) lies in [kappa_0,kappa_1] and set
epsilon_m=gamma m^(-sigma), z_*=kappa/epsilon_m. Changing variables
eta=n c_t=mz in (SSB3.2) gives

    H_(m,n)(v)=int_0^(z_*) f_m(z)exp(i m z v)dz,
    f_m(z)=Q(z)/(kappa-epsilon_m z) E_m(z),
    E_m(z)=exp[-a int_0^z u^sigma/(kappa-epsilon_m u)du].  (SSB4.1)

For all sufficiently large m,

    ||f_m||_L1(0,z_*)+||f_m'||_L1(0,z_*)<=C,
    f_m(0)=f_m(z_*-)=0.                                (SSB4.2)

Here is a direct proof, including the potentially singular upper endpoint.
Choose m large enough that epsilon_m<=min(a/2,kappa_0/2), so z_*>=2.
Write d=kappa-epsilon_m z and g=E_m/d, so f_m=Qg. Then

    E_m'=-a z^sigma g,
    g'=(epsilon_m-a z^sigma)E_m/d^2.

On [0,1], d>=kappa_0/2, so f_m and f_m' have uniform bounds. On
[1,z_*), g is decreasing and

    int_1^(z_*) g dz<=1/a,
    int_1^(z_*) |f_m'|dz
       <=||Q'||_infinity/a+||Q||_infinity g(1)<=C.

Moreover g'/g<=-a z^sigma/(2d) there. The integral of 1/d diverges at
z_*, so g(z)->0 and f_m has zero upper trace. The lower trace vanishes
because Q(0)=0. Finally Q(z)<=c_sigma|z|^sigma (the shell is a subset
of the full stable integral), and therefore

    int_0^(z_*) f_m dz
       <=(1/a0)int_0^(z_*)(-E_m')dz<=1/a0.

This proves (SSB4.2). This monotonic-g proof was independently supplied by
`/root/entropy_approximation/square_dini_audit` during reconstruction.
For smaller m the upper-endpoint exponent need not give a bounded-variation
amplitude. We use only (SSB3.3) there and enlarge the final expectation
constant; no small-m pointwise 1/|v| assertion is needed.

Integration by parts, together with the L1 bound, now yields

    |H_(m,n)(v)|<=C min(1,1/(m|v|)).                    (SSB4.3)

Unlike a bare sup-norm estimate, this uses the cancellation of the entire
backward clock integral before its actual-law expectation is taken.
The original coefficient b_j is never differentiated.

Let beta=sigma-1 in (0,1). By (SSB2.1), a dyadic decomposition gives

    int min(1,1/(m|v|))dmu
      <=C m^(-beta) sum_(k>=0)2^(-k(1-beta))+C/m
      <=C m^(-(sigma-1)).                              (SSB4.4)

For annuli outside |v|<=1 use only their probability bound one. Thus the
matching shell's actual expectation is bounded by C m^(-(sigma-1)).

## SSB5. Stationarity pays all other shells exactly

On every C_b^2 velocity test the disjoint shell sum is absolutely
convergent: its small-shell tail is bounded by C||f''|| sum m_k^(sigma-2),
which is finite because m_(k+1)>2m_k. For the particular Phi_n, (SSB3.3)
also makes the required shell drift sum finite. Its full actual generator
is the bounded expression

    A Phi_n=exp(i n x)+sum_k b_k(x,v)exp(i n x)H_(m_k,n)(v).

Localization in Ito's formula, boundedness of Phi_n and of this full
remaining drift, and conservativity justify taking its stationary
expectation. The potentially unbounded transport and OU terms cancel
inside A0 Phi_n before expectation. Hence

    int exp(i n x)dmu
       =-sum_k int b_k(x,v)exp(i n x)H_(m_k,n)(v)dmu.     (SSB5.1)

For n=n_j use (SSB4.4) on k=j. On k<j use the first bound in (SSB3.3),
and on k>j use the second. Since h_j=n_j^(1/(sigma+1)) is comparable
to m_j, this proves (SSB1.3).

This step applies to the full infinite-shell stationary law if one exists;
it is not a claim that a chosen finite approximation converges to it.
It also does not require a density for that invariant law.

## SSB6. Scope of the obstruction

The estimate prevents a uniformly positive expectation of cos(2n_jx)
in the proposed kinetically scaled, superlacunary paired construction.
It applies at fixed coefficient amplitude and so avoids the unproved
uniform remainder in a second-order perturbation expansion.

It does NOT prove spatial absolute continuity, because singular measures
can have Fourier coefficients tending to zero. It does NOT cover every
choice of n_j relative to m_j, nor remove the OU confinement, nor treat
0<sigma<=1 by the present convex first-moment argument. The exact saved
Holder target and its time-dependent Borel-label obligation remain open.
