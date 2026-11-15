# A shrinking rational velocity pole does not by itself evade uniform Holder control

Date: 2026-11-15 UTC. Authors: `/root/independent_route`, with the
concurrent relative-amplitude improvement of `/root/lag_flux`.
Abbreviation: **RVC**, version 2.
Status: complete proper-class candidate; independent audit requested.
This is a statement about explicit classical profiles under the FULL
original kernel class. It does not resolve the unrestricted target.
Version 1, blob `123209d5fdf22f0654586c8fea0fe97644af707c`, is preserved
in `../versions/alternate_rational_velocity_profile_holder_v1.md`.
Version 2 extends the subcritical angular-degree growth corollary to
every stable order; `/root/lag_flux` and `/root` independently supplied
the same exponent bookkeeping after checking version 1.

## 1. The proposed family and the result

The new candidate architecture uses rational velocity modes

    z_a(v)=(v-i a)/(v+i a),       a>0,

whose angular degree may be fixed although their physical velocity
derivatives grow when a decreases. Thus the earlier fixed physical
velocity-bandwidth gate TCG cannot simply be applied. The argument
below instead uses their common value at velocity infinity and the
complete receiving tail in the original equation.

Work in d=1 and let 0<sigma<2. Write

    L_q f=int q(t,x,v,w)D_w f nu_sigma(dw),
    D_w f=[f(t,x,v+w)+f(t,x,v-w)]/2-f(t,x,v),
    lambda<=q<=Lambda,    q(t,x,v,w)=q(t,x,v,-w),

where nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw with one fixed positive
normalization. Suppose the bounded real classical profile is

    f(t,x,v)=sum_(m=-m_0)^(m_0) p_m(t,x) z_a(v)^m,    (RVC1)

where a is FIXED IN TIME for each profile, m_0>=1, and the p_m are
C1 in t and finite trigonometric polynomials in x with a common period
ell<=1. Their maximum physical spatial frequency is omega. The number
of spatial modes need not be fixed. Assume

    sum_m p_m(t,x)=A(t) is independent of x,          (RVC2)
    omega a^(1+sigma)<=C_0.                          (RVC3)

Thus all nonconstant spatial modes vanish at |v| infinity. The proposed
extra cancellation of the first 1/v coefficient is allowed but not
needed. The equation is required only on the original target cylinder:

    f_t+v f_x=L_q f+h,
    (t,x,v) in (0,1] times (-1,1) times (-1,1).       (RVC4)

Let M=||f||_infinity on [0,1] times (-1,1) times R and H=||h||_infinity
on that cylinder. Periodicity and ell<=1 make M also the full-period
norm used below. No equation outside |v|<1 is imposed. The full values
of f there remain in every receiving integral.

**Fixed angular degree theorem.** For fixed m_0, C_0, sigma, lambda,
Lambda, profiles (RVC1)--(RVC4), with 0<a<=1, satisfy

    ||f||_(C^alpha((1/2,1) times (-1/2,1/2)^2))
          <=C(M+H),       alpha=sigma/(1+sigma).     (RVC5)

Here C^alpha is the ordinary Euclidean norm. The constant does not
depend on a, the spatial mode count, coefficient derivatives, or the
number/length of C1 physical time pieces.

**Quantitative subcritical-degree extension.** For every stable order
0<sigma<2, the angular degree may grow, provided for some fixed
0<=r<1 and C_*<infinity,

    m_0<=C_* a^(-r),       omega a^(1+sigma)<=C_0.   (RVC6)

Then (RVC5) holds with the positive exponent

    alpha=sigma(1-r)/max{1+sigma,1+r,
                        sigma+r max(1,sigma)}.     (RVC7)

and constants depending additionally on r,C_*. At sigma=1 this is
exactly alpha=(1-r)/2. At r=0 it recovers sigma/(1+sigma). In particular
a sequence with m_0=O(a^(-r)) at any fixed r<1 cannot defeat every
Holder exponent. The result does NOT assert that m_0 comparable to
a^(-1), or faster, gives a counterexample.

## 2. Elementary angular bounds and their exact provenance

For real v, z_a(v) lies on the unit circle; velocity infinity is its
point z=1. If theta is the shortest angular coordinate from that point,

    |theta(v)|=2 arctan(a/|v|)<=2a/|v|,
    |theta'(v)|<=2/a,    |theta''(v)|<=C/a^2.        (RVC8)

For a trigonometric polynomial P of degree m, the sharp Bernstein
bound ||P'||_infinity<=m||P||_infinity follows immediately from the
exact Riesz translation identity already proved in RBA:

    P'=sum_j w_j P(.+theta_j),   sum_j |w_j|=m.

That identity works in every translation-invariant norm, including
L-infinity; iterating gives the corresponding higher derivative bound.
The exact source is
`lag_relative_full_mark_band_approximation_for_finite_velocity_profiles.md`,
blob `db26e4aa8b82ed1c65e3276f73efcdf6b7f2055f`, with independent audit
`45db40c9c4a23b62d89e29d870ce0e5a03fbb18a`. No spatial or velocity
Hilbert factorization of q is assumed here.

For any such angular polynomial G with G(0)=0 and norm at most D,

    |G(theta(v))|<=D min(1,2m a/|v|).              (RVC9)

The physical velocity derivative bounds and the full stable split give

    ||f_v||<=C(m/a)M,    ||f_vv||<=C(m/a)^2 M,
    sup_(t,x,v) int |D_w f|nu_sigma(dw)
                         <=C_sigma(m/a)^sigma M.  (RVC10)

The last estimate splits at |w|=a/m, using the bounded second derivative
below that scale and the full bounded tail above it. It is not a mark
cutoff in the equation. We write m=m_0 from now on.

Spatial Bernstein gives ||f_x||<=omega M. By RVC2, f_x is an angular
polynomial vanishing at z=1, so RVC9 applied to f_x also gives

    sup_v |v f_x|<=2m a omega M.                   (RVC11)

Every displayed norm can be taken at a fixed physical time.

## 3. Global time-derivative recovery and the exterior collision bound

Put b=m a and first work in the regime b<=b_0, where b_0 is a sufficiently
small absolute constant. Take N=4m+2 equally spaced angular nodes shifted
by a half step, so no node equals z=1. Their real velocities satisfy
|v_j|<=C m a<1. The exact Fejer grid reconstruction bound already proved
in SCM gives

    ||P||_infinity <= [N/(N-2m)] max_j |P(theta_j)|
                   <=2 max_j |P(theta_j)|.         (RVC12)

The phase shift of the grid does not change that proof. At every fixed
x, apply RVC12 to the angular polynomial f_t. The equation at these
physical velocities, RVC10, and RVC11 give the GLOBAL angular bound

    ||f_t||_infinity
      <=C [omega m a+(m/a)^sigma] M+C H.           (RVC13)

This norm includes all real velocities; the equation was used only at
the interior interpolation nodes. The spatial period fits strictly
inside the target x chart. All constants here are independent of m
except the explicit factors displayed.

Next fix any exterior test velocity v_* in [1/2,3/4] or its negative.
Then

    sup_(t,x) |L_q f(t,x,v_*)|
          <=C M b log(e/b),       b<=b_0.           (RVC14)

Here is a direct full-tail proof. For |w| smaller than a fixed fraction
of |v_*|, angular differentiation gives
|f_vv|<=C M(b+b^2) on the entire receiving neighborhood. Its second
difference integral is O(M b). For the remaining marks, subtract A(t)
and use RVC9 with D<=2M. The part whose receiving velocity y lies in a
fixed bounded interval is at most

    C M int_(|y|<=2) min(1,b/|y|)dy
                      <=C M b log(e/b).

The further tail and the subtracted base value cost O(M b), since
the stable density is integrable there. No odd-tail cancellation or
regularity of the actual q is used.

If h is defined only almost everywhere, RVC13--14 are used through
the continuous upper and lower extremal expressions of this smooth
profile. The inequalities extend from the a.e. equation to every
interior point. In particular no bounded representative of h is
silently evaluated at an exceptional maximum or chosen interpolation
velocity.

## 4. The common tail value has a bounded physical derivative

Let F_0(t,theta) denote the spatial average of f in angular coordinates.
Then A(t)=F_0(t,0). Spatial averaging cancels v f_x exactly. Consequently
RVC14 and the equation imply

    |partial_t F_0(t,theta(v_*))|<=H+C M b log(e/b)  (RVC15)

at both signs of any fixed v_* in [1/2,3/4]. For fixed m, the symmetric
average at those two velocities differs from A'(t) by at most
C m^2 a^2||f_t||, because the odd angular Taylor term cancels. Thus

    |A'|<=C(M+H)+C m^2 a^2
                         [omega m a+(m/a)^sigma]M.

Under RVC3, the last factor is at most
C_m a^(2-sigma) M. Since sigma<2 and m is fixed, this proves

    ||A'||_infinity<=C_m(M+H).                      (RVC16)

This argument is why an uncontrolled time-dependent tail constant is
not an escape route. It uses the equation at actual interior velocities,
not an equation at velocity infinity. The symmetric average also avoids
an artificial restriction to sigma<=1.

For the growing-degree extension, use higher fixed-order exterior
extrapolation. Choose L distinct velocities v_1,...,v_L in [1/2,3/4] and
put theta_j(a)=2 arctan(a/v_j). The numbers

    u_j(a)=(theta_j(a)/a)^2

converge to the distinct positive numbers 4/v_j^2. For sufficiently
small a, the Vandermonde system has weights w_j(a), uniformly bounded
by a constant depending only on L and the selected velocities, with

    sum_j w_j=1,
    sum_j w_j theta_j(a)^(2l)=0,        1<=l<L.     (RVC17)

For example these are the Lagrange weights at zero for the nodes u_j.
Their uniform bound follows from the fixed positive separation of the
u_j and their common compact range. The weights depend on a but NOT
on time, since the pole is fixed for each profile.

Apply RVC17 to the even part of partial_t F_0. Taylor's theorem and
the iterated angular Bernstein bound give remainder

    C_L (m a)^(2L)||f_t||_infinity.                 (RVC18)

The weighted exterior values are bounded by C_L(M+H) using RVC15.
Put p=max(1,sigma). RVC13 and omega a^(1+sigma)<=C_0 imply

    ||f_t||<=C a^(-sigma) m^p (M+H).

Choose one fixed integer L such that

    2L(1-r)>sigma+r p.

Under m<=C_* a^(-r), the error in RVC18 is then uniformly bounded by
C_(L,r,C_*)(M+H), since its a power is
2L(1-r)-sigma-r p>0. This proves the uniform version of RVC16 also under
RVC6. No number of temporal pieces enters this estimate.

## 5. Full-tail damping of the actual relative amplitude

Set

    g=f-A(t),       D(t)=||g(t,.,.)||_infinity,

where the norm is over one complete spatial period and all velocities.
The important point is to apply RVC9 with THIS D(t), not merely with
the original solution bound M. At every x, g is an angular polynomial
of degree m with g(t,x,0)=0 in the angular chart. Therefore every
active positive or negative extremum of size D>0 has |v|<=2m a, and

    |g(t,x,v')|<=D/2 when |v'|>=4m a.              (RVC19)

For b=m a sufficiently small, all active extrema are in the physical
PDE velocity domain. A spatial representative of each extremum lies
strictly in (-1,1), and f_x=0 there. At a positive global extremum,
every centered velocity increment is nonpositive. For |w|>=6m a,
both receiving values have g<=D/2. The COMPLETE lower row thus gives

    L_q f<=-c lambda (m a)^(-sigma) D.              (RVC20)

For a negative extremum apply the same argument to -f. No finite
receiver truncation, prescribed q, or semigroup density is involved.

The finite angular representation and RVC13 make D locally Lipschitz
in time. The usual upper-derivative maximum argument, or its a.e.
version at differentiability times, therefore yields

    D'(t)<=-c(m a)^(-sigma)D(t)+H+|A'(t)|.         (RVC21)

The a.e. derivative is zero on the zero set of the nonnegative Lipschitz
function D, so this is sufficient for the comparison there as well.
Using the established bound on A', and D(0)<=2M, gives

    D(t)<=2M exp[-ct/(m a)^sigma]+C(m a)^sigma(M+H).

For t>=1/2, this implies

    D(t)<=C(m a)^sigma(M+H).                       (RVC22)

In the fixed-degree theorem this is C_m a^sigma(M+H). In the
growing-degree theorem it is C a^[sigma(1-r)](M+H).

The earlier, weaker argument using a tail bound relative to M would
give a quadratic damping inequality and lose an exponent. The
relative-D observation above was independently identified by
`/root/lag_flux` while the author derived the uniform A' estimate;
the stronger theorem combines those two calculations.

## 6. Interpolation gives the stated Euclidean estimates

Apply the same angular and spatial Bernstein estimates now to g,
whose instantaneous norm is D. On the target interior,

    ||g_x||<=omega D,
    ||g_v||<=C(m/a)D,
    ||f_t||<=C[omega m a+(m/a)^sigma]D+H.          (RVC23)

The last line uses the equation for f; L_q A=0 and v f_x=v g_x.
Subtracting A' gives the corresponding g_t bound.

For fixed m, RVC3, RVC16, and RVC22 imply

    ||g||<=C_m a^sigma(M+H),
    Lip_(t,x,v)(g)<=C_m a^(-1)(M+H).              (RVC24)

Here the time derivative is in fact bounded uniformly, and the
velocity derivative is C_m a^(sigma-1)(M+H), both no larger than
the displayed conservative Lipschitz bound for a<=1. For two interior
points at Euclidean distance delta,

    |g(z)-g(z')|<=C_m(M+H) min(a^sigma,delta/a)
                    <=C_m(M+H) delta^(sigma/(1+sigma)). (RVC25)

The segment joining the points stays in the convex target interior.
The bounded Lipschitz function A(t) satisfies the same smaller-exponent
estimate on this bounded set. The solution sup norm is already M.
This proves RVC5 in the small-b regime.

For m<=C_*a^(-r), put beta=sigma(1-r) and p=max(1,sigma).
RVC22--23 instead give

    ||g||<=C a^beta(M+H),
    ||g_x||<=C a^(-1-r sigma)(M+H),
    ||g_v||<=C a^[sigma-1-r(sigma+1)](M+H),
    ||g_t||<=C a^[-r(sigma+p)](M+H).              (RVC26)

The first slope exponent 1+r sigma is already positive. If

    v=max{1+r sigma, 1-sigma+r(sigma+1), r(sigma+p)},

the same amplitude/slope interpolation gives delta^[beta/(beta+v)].
Adding beta to the three entries gives respectively 1+sigma, 1+r,
and sigma+r p, exactly RVC7. When sigma=1, the x derivative dominates
because r<1; this reduces to amplitude a^(1-r), slope a^(-1-r), and
exponent (1-r)/2.

For completeness, the excluded regime m a>=b_0 is harmless. With
fixed m it bounds a below. Under m<=C_*a^(-r), r<1, it likewise implies
a>=(b_0/C_*)^(1/(1-r)). The allowed degrees and omega are then bounded
by structural constants. Direct spatial/velocity derivative bounds
and the equation on the target interior give a uniform Lipschitz
estimate there. The additional small-a threshold used in the fixed-L
Vandermonde argument is treated in the same compact-parameter way.

## 7. Consequence for the next candidate architecture

For the proposed Cauchy pole a approximately omega^(-1/2), fixed
angular rational degree is a positive-class calibration even with
arbitrarily many physical time pieces. More generally every fixed
subcritical polynomial growth m=O(a^(-r)), r<1, still has a uniform
positive exponent, at every stable order under RVC3. Thus a sequence
escaping this particular theorem
must fail all such bounds; along an escaping subsequence its angular
degree must be at least a^(-1+o(1)) in the power-scale sense, or another
stated premise must fail.

That is a necessary architecture gate, not evidence that its complement
admits a counterexample. Time-dependent moving poles, spatially varying
limits at velocity infinity, unrelated velocity basis families, or
omega a^(1+sigma) unbounded are outside this theorem and require their
own analysis. The original exact full-class Holder problem remains
open in this investigation.
