# An actual stable-comparable common-field law with singular terminal position

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: complete auxiliary construction; independent audit requested.
This is an endpoint diagnostic, NOT a counterexample to the target
Holder estimate. It proves that even an actual common state field with
both stable bounds need not give a Lebesgue density for X at one fixed
terminal time. It does not construct a positive-time carrier, mutually
singular hidden-innovation fibers, or infinite TGI mutual information.

## STC1. Normalize the stable generator and the circle

Fix any 0<sigma<2. On the circle R/(2pi Z), use normalized Lebesgue
measure dx/(2pi), and let L=(-Delta)^(sigma/2), so

    L exp(imx)=|m|^sigma exp(imx).

The real-line symmetric stable generator is -L, with Levy density
c_sigma |w|^(-1-sigma)dw. Its action on periodic smooth functions is
exactly the displayed circle operator. Constants form L's nullspace.
For a mean-zero trigonometric polynomial g, L^(-1)g is defined by
multiplying each NONZERO Fourier coefficient by |m|^(-sigma).
No inverse is ever applied to a nonzero constant mode.

Fix epsilon=1/8. Choose a smooth nondecreasing H:[0,1]->[0,1] with
H(0)=0, H(1)=1, and write M_H=sup|H'|. Fix c>=8 M_H. These constants
remain the same at every stage. Let delta_n>0 have sum finite and
0<delta_n<=1/64, for example delta_n=2^(-n-8).

## STC2. One positive stage with a uniformly bounded coefficient

Let f be a strictly positive real trigonometric polynomial of mean one,
and let m_f be its minimum. Choose an integer k larger than twice its
degree. Then g=f cos(kx) has mean zero. Its finite Fourier expansion
implies

    ||L^(-1)(f cos kx)-k^(-sigma) f cos kx||_infinity
       <= C_sigma k^(-sigma-1)
                       sum_m |m| |fhat(m)|.                  (STC1)

For example this follows by applying the mean-value theorem to
|k+m|^(-sigma) for |m|<=degree(f) and to the negative-frequency copy.
Thus k can be chosen arbitrarily large so that

    |L^(-1)(f cos kx)|<=2 k^(-sigma) f(x) pointwise.           (STC2)

Put Delta=c k^(-sigma). Increase k further until

    Delta ||Lf||_infinity<=delta_n m_f.                      (STC3)

The positive stable circle semigroup P_u=exp(-uL) then obeys, for
0<=u<=Delta,

    |P_u f-f|<=u||Lf||_infinity<=delta_n f.                  (STC4)

Define two smooth positive functions

    rho(u,x)=P_u f(x)+epsilon H(u/Delta) f(x)cos(kx),

    q(u,x)=P_u f(x)
       -epsilon Delta^(-1)H'(u/Delta)L^(-1)(f cos kx)(x),

and set a(u,x)=q(u,x)/rho(u,x). The mean of rho is one. Since
Delta^(-1)k^(-sigma)=1/c, STC2 gives

    |q-P_u f|<= (2 epsilon M_H/c)f<=epsilon f/4.

Consequently, throughout the entire stage,

    (1-delta_n-epsilon)f<=rho<=(1+delta_n+epsilon)f,
    (1-delta_n-epsilon/4)f<=q<=(1+delta_n+epsilon/4)f.

In particular rho and q are strictly positive and

    1/2<=a(u,x)<=2.                                         (STC5)

All these bounds are independent of f, k, and n. Direct differentiation
and the zero-mean convention for L^(-1) give the exact forward equation

    partial_u rho=-Lq=-L(a rho),       rho(0)=f.              (STC6)

At the end of the stage the next density is

    f_new=P_Delta f+epsilon f cos(kx)
          =f(1+epsilon cos kx)+e,
    |e|<=delta_n f.                                         (STC7)

It is again a strictly positive real trigonometric polynomial of mean
one. No approximate forward equation or sign-changing density is used.

## STC3. Concatenate with summable relative errors

Start with f_0=1. Inductively choose integers k_n so large that all
requirements of STC2 hold with f=f_(n-1), and additionally

    k_n>4 sum_(j<n) k_j+4,
    Delta_n=c k_n^(-sigma)<=2^(-n-2) U,

where U>0 is a prescribed total operational horizon. This is possible
because each condition is an eventual lower bound on k_n. Let
S=sum Delta_n<U/2. Keep a=1 and the uniform initial density until time
U-S, and then concatenate the stages, which accumulate exactly at U.
Define a(U,x)=1 and a=1 afterward if an extension is wanted. The result
is Borel in (u,x), periodic in x, smooth in x on every stage, and obeys
STC5 everywhere after harmless choices at stage boundaries.

Let

    Q_n(x)=product_(j=1)^n (1+epsilon cos(k_j x)).

The frequency separation ensures that Q_n has mean one. From STC7,

    f_n/[f_(n-1)(1+epsilon cos(k_n x))]
       in [1-delta_n/(1-epsilon),1+delta_n/(1-epsilon)].

Since sum delta_n<infinity, multiplication yields fixed 0<c_*<=C_*<infinity
such that

    c_* Q_n<=f_n<=C_* Q_n                    for EVERY n,x. (STC8)

This is a pointwise comparison with a summable relative error product.
It is not inferred merely from small absolute errors of the densities.

## STC4. The limiting Riesz product is singular

The probability measures Q_n dx/(2pi) converge weakly to a probability
measure mu_R. Indeed every fixed Fourier coefficient stabilizes: any
frequency introduced by a sufficiently late factor has absolute value
at least k_n-sum_(j<n)k_j, which tends to infinity. Uniform density of
trigonometric polynomials in continuous circle functions then gives
weak convergence and uniqueness of the limit.

The strong frequency separation gives, for all j!=l,

    integral cos(k_j x) dmu_R=epsilon/2,
    integral cos(k_j x)cos(k_l x) dmu_R=epsilon^2/4,
    integral cos(k_j x)^2 dmu_R=1/2.

These follow by expanding the finite product; signed sums with
coefficients in {-1,0,1} have unique representations. In particular
2k_j cannot be one of those signed sums. For

    A_N(x)=N^(-1) sum_(j=1)^N cos(k_j x),

orthogonality under normalized Lebesgue measure gives E_dx A_N^2=1/(2N).
Under mu_R its mean is epsilon/2 and its variance is at most 1/(2N).
Along N=2^m, Chebyshev and Borel--Cantelli therefore give

    A_(2^m)->0       Lebesgue-almost everywhere,
    A_(2^m)->epsilon/2       mu_R-almost everywhere.

The two full-measure sets are disjoint. Thus mu_R is singular with
respect to circle Lebesgue measure. This proof does not appeal to an
unstated Riesz-product singularity criterion.

## STC5. Real-line actual process and the accumulation time

Let Z be a real standard symmetric sigma-stable Levy process with the
normalization in STC1. Let Y_0 be uniform on [0,2pi), independent of Z.
On each finite stage solve on the REAL line

    dY_u=a(u,Y_(u-))^(1/sigma) dZ_u.                         (STC9)

The coefficient is positive, bounded, smooth and periodic in space on
each stage, with a finite global Lipschitz constant on that stage. Thus
the usual small-jump compensated L2 Picard construction, interlaced with
the finitely many large jumps on compact time intervals, constructs
the stage solution. For sigma<1 one may equivalently use the absolutely
summable small-jump integral. Finite-stage Lipschitz constants need not
be uniform as n increases: stages are solved successively before U.

Here is also the finite-stage marginal identification being used.
For a positive smooth periodic a, the backward equation with generator
-aL and a smooth terminal test has a smooth solution on a finite stage.
Here is a direct energy justification of that finite-stage fact. In
forward time after reversing the terminal problem, write v_t=-a L v.
The weighted energy has the exact leading identity

    d/dt integral v^2/a
       =-2||L^(1/2)v||_2^2-integral v^2 a_t/a^2.

At integer spatial order m, differentiation gives the same coercive
leading term for D^m v, plus terms a^(j)L D^(m-j)v, j>=1. Their highest
remaining order is m+sigma-1<m+sigma/2, since sigma<2; multiplication
by the smooth coefficient derivatives and interpolation absorb them
into an arbitrarily small part of the leading dissipation plus C_m
||v||_(H^m)^2. All coefficient derivatives are bounded on this one
closed stage. These estimates at every m and Gronwall construct the
smooth solution, for example by implicit time steps: the resolvent
v+delta a L v=f is coercive after multiplication by 1/a, with bilinear
form integral(v phi/a)+delta<L^(1/2)v,L^(1/2)phi>. Lax--Milgram,
smooth bootstrap, and the preceding uniform step estimates yield the
limit. The positive-kernel maximum principle supplies its sup bound.
Ito applied to that backward solution proves uniqueness of finite
signed-measure solutions of the forward equation by duality. Therefore the explicitly smooth rho in STC6 is
exactly the law of Y modulo 2pi on that stage. This is the only smooth
finite-stage parabolic fact required; no assertion about a uniformly
rough terminal kernel is imported.

The stage solutions concatenate consistently on [0,U). Their multiplier
b_u=a(u,Y_(u-))^(1/sigma) is predictable and bounded above and below by
fixed positive constants. Extend b to the single time U arbitrarily.
The stable stochastic integral integral_0^u b_v dZ_v is defined up to
and INCLUDING U: its compensated small-jump part has finite L2 bracket
because b is bounded and integral_(|z|<=1) z^2 nu(dz)<infinity, while
its large-jump part has finitely many jumps almost surely. Consequently
it has a finite cadlag limit at U and supplies an actual process there.
There is no deterministic jump at U, since Z has none.

Changing variables w=b_u z in the predictable jump compensator shows
that the ACTUAL Y row is

    a(u,Y_(u-)) c_sigma |w|^(-1-sigma)dw du.                 (STC10)

The change between the driving cutoff |z|<=1 and the physical cutoff
|w|<=1 contributes zero drift: the intervening annulus is symmetric.
Thus the row is increment-even, between one half and twice the same
stable density, with zero symmetric-truncation drift. The bounded
coefficient and compact-time construction justify its martingale and
characteristic identities through U by localization. No limit law with
lost ellipticity is substituted at the accumulation time.

Let mu be the law of Y_U modulo 2pi. Almost sure continuity at the
fixed time U and the stage marginal identity show f_n dx/(2pi)->mu
weakly. Passing STC8 against nonnegative continuous tests yields

    c_* mu_R<=mu<=C_* mu_R.                                 (STC11)

Hence mu is singular. If N is a null Borel support of mu_R on the
circle, then the real variable Y_U is supported on the countable union
of the lifts N+2pi m, m in Z. That union is real-line Lebesgue null.
Therefore the REAL-LINE law of Y_U is singular as well. The torus was
used to construct periodic densities, not to change the real stable
jump kernel or the final assertion.

## STC6. Exact kinetic lift with the same structural bounds

Fix a physical terminal T>0 and set

    g(t)=T-t,
    u(t)=integral_0^t g(s)^sigma ds,
    U=u(T)=T^(sigma+1)/(sigma+1).

Use the preceding construction for precisely this U. The deterministic
stable integral

    Ztilde_t=integral_0^t g(s)^(-1) dZ_(u(s)),     t<T,

has independent stationary stable increments: its characteristic
exponent on [a,b] is |xi|^sigma integral_a^b g(s)^(-sigma)du(s)
=|xi|^sigma(b-a). Thus it is a standard sigma-stable process on [0,T)
and has its usual extension to T. This identity also defines the
integral rigorously by deterministic step approximations; its stable
integrability norm is finite on [0,T].

Set V_0=0 and, for t<=T,

    V_t=integral_0^t a(u(s),Y_(u(s)-))^(1/sigma) dZtilde_s.

Its bounded multiplier makes V cadlag and finite through T, exactly
as in STC5. For t<T, deterministic time-change of STC9 gives

    dY_(u(t))=g(t)dV_t.

Define X_t=Y_(u(t))-g(t)V_t. Integration by parts yields

    dX_t=V_t dt,        X_0=Y_0.

Since g(t)V_t->0 as t increases to T, the same identity extends
continuously and

    X_T=Y_U.                                               (STC12)

At physical time t<T, Y_(u(t)-)=X_t+g(t)V_(t-). Consequently V has the
common STATE-FIELD row

    K(t,x,v,v+w)
       =a(u(t),x+(T-t)v)c_sigma |w|^(-1-sigma).              (STC13)

It is Borel, increment-even, and satisfies the fixed bounds

    (c_sigma/2)|w|^(-1-sigma)
        <=K(t,x,v,v+w)<=2c_sigma |w|^(-1-sigma).

At t=T choose any coefficient in the same interval; a single time
has no compensator mass. These structural constants do not deteriorate
with the spatial frequencies or with the accumulation of the stages.
The kinetic law is actual and conservative on R_x times R_v, and its
terminal spatial distribution is singular by STC11--12.

## STC7. Exact diagnostic scope and remaining research obligation

This construction disproves a proposed blanket inference

    stable lower activity + a common state field
       => a Lebesgue density for every fixed-time spatial endpoint.

It does NOT disprove the repository's Holder estimate: forward terminal
singularity and backward regularity in an initial state are different
properties. It also does NOT supply mutually singular endpoint laws
for different TGI hidden innovations under one fixed retained source,
and does not establish infinite information in that experiment. The
singular support in STC11 may be shared by many incoming laws.

Only one terminal time is singled out. No positive-measure set of
physical times with singular spatial occupation, and no measurable
velocity-hyperplane carrier, is constructed. The source-time averaged
same-law overlap/observation-stability question remains open. CPC's
positive-dimensional conditional concentration bounds are consistent
with this example; power small-ball bounds do not assert densities.

## External source check and provenance

The motivating local-diffusion distinction was checked in Claude
Martini, "On the marginal laws of one-dimensional stochastic integrals
with uniformly elliptic integrand", AIHP Probability and Statistics
36 (2000), 35--43, primary PDF:
https://www.numdam.org/item/AIHPB_2000__36_1_35_0.pdf .
Its introduction, p.37, records Fabes--Kenig's singular terminal-law
example, whereas Martini proves absence of atoms. The stable Riesz-
product construction and the kinetic focal lift above are derived here;
no stable conclusion is imported from that diffusion example.
