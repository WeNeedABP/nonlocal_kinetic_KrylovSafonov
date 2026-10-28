# Small spatial response from a singular-velocity product source

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
auxiliary product-source estimate; fresh audit requested. This tests a
source class that need not have a phase density or finite phase entropy.
It does NOT remove the accumulated position--velocity correlation gap.

Inputs read: the full positive-power barrier VS1--VS3 in
`velocity_slab.md`; the actual stationary circle construction audited in
`counterexample_probe_nonkinetic_segregation_input_audit.md`; and the
free causal response formula TSR1--TSR3.

## SVP1. A fixed product measure and the precise estimate

Let mu be a probability on R^d such that for all unit e, all real b,
and 0<r<=1,

    mu{|e.dot v-b|<=r}<=C_mu r^epsilon,   0<epsilon<2.  (SVP1.1)

Keep TSR's free isotropic kinetic response R_w, spatial torus, and
finite physical source interval [0,T]. Let B(t,x,v,w) be bounded,
measurable and even in w. The source measure is

    B(t,x,v,w) dt dx mu(dv),

with one FIXED velocity measure mu, independent of (t,x). No density
of mu is assumed. For the increment shell E_m={1/m<=|w|<2/m},
the projected response satisfies

    ||int_(E_m) R_w[B_w dt dx mu] nu_sigma(dw)||_(L2(dt dx))
       <=C m^(-b_sigma) ||B||_infinity sqrt(T),
    b_sigma=min(epsilon/2,2-sigma)>0.                  (SVP1.2)

The output norm may be taken on the whole time line. The estimate is
uniform over arbitrary temporal and spatial frequency multiplicity,
velocity dependence of B, and increment subchannels inside the shell.
There is no critical logarithm. Constants depend on the stated slab
bound and the fixed stable parameters.

More generally the right side before integrating the shell is the
corresponding L2(dt dx mu) norm of B_w times C m^(-sigma-b_sigma).
This is a bounded source-operator assertion; it does not replace the
semigroup of an actual rough velocity generator by the free semigroup.

## SVP2. The backward free profile localizes uniformly in temporal frequency

Use temporal Fourier sign exp(-i omega t) and spatial Fourier sign
exp(+i n.dot x). For a nonzero spatial frequency n, write N=|n|>=1, e=n/N,
h=N^(1/(sigma+1))>=1, and beta=omega/N. The physical-velocity profile
paired with the time/space Fourier coefficient of B is

    H_(n,omega,w)(v)
      =int_0^infinity [cos(s n.dot w)-1]
         exp[-a N^sigma s^(sigma+1)/(sigma+1)]
                        exp[i s(N e.dot v-omega)] ds
      =h^(-sigma) int_0^infinity [cos(h z e.dot w)-1]
            exp[-a z^(sigma+1)/(sigma+1)]
                        exp[i h z(e.dot v-beta)] dz.    (SVP2.1)

For F_kappa(z)=[cos(kappa z)-1]exp[-a z^(sigma+1)/(sigma+1)],

    ||F_kappa||_L1<=C min(kappa^2,1),
    ||F_kappa'||_L1<=C min(kappa^2,|kappa|),
    F_kappa(0)=F_kappa(infinity)=0.                     (SVP2.2)

For |kappa|<=1 use |sin(kappa z)|<=|kappa|z and
|1-cos(kappa z)|<=C kappa^2 z^2 in the derivative; for larger
kappa the derivative costs at most C|kappa|. All remaining powers
of z have finite integrals against the fixed exponential. Integration
by parts and the direct L1 bound therefore give, uniformly over
w in E_m,

    |H_(n,omega,w)(v)|
       <=C m^(-sigma) A(h,m)
           min(1,[ell(h,m)|e.dot v-beta|]^(-1)),        (SVP2.3)

where

    ell(h,m)=min(h,m),
    A(h,m)=(h/m)^(2-sigma),  1<=h<=m,
            (m/h)^sigma,     h>=m.

The harmless range |h e.dot w| between one and two is absorbed in
the constants. The temporal frequency merely changes the real slab
center beta; this is why the uniformity in ALL centers in (SVP1.1)
is essential.

## SVP3. Slab control and Parseval pay every coefficient mode

For ell>=1, the slab bound and dyadic annuli give

    int min(1,[ell|e.dot v-beta|]^(-1))^2 mu(dv)
                                                 <=C ell^(-epsilon).

Indeed the innermost interval has mass C ell^(-epsilon); successive
annuli contribute C ell^(-epsilon)2^(-k(2-epsilon)) until radius one,
and the outside contributes at most ell^-2. Thus (SVP2.3) implies

    ||H_(n,omega,w)||_(L2(mu))
       <=C m^(-sigma) A(h,m)min(h,m)^(-epsilon/2)
       <=C m^(-sigma-b_sigma).                         (SVP3.1)

For h<=m optimize the monomial
m^(sigma-2)h^(2-sigma-epsilon/2); for h>=m the bound is at most
m^(-epsilon/2). The endpoint equality of the powers causes no sum
and hence no logarithm.

The time/space Fourier coefficient of the response is the integral
of Bhat(omega,n,v,w) times H_(n,omega,w)(v) against mu. Cauchy--
Schwarz in mu and (SVP3.1), followed by Parseval in (t,x), give

    ||R_w[B_w mu]||_(L2(dt dx))
       <=C m^(-sigma-b_sigma)||B_w||_(L2(dt dx mu)).

The spatial zero mode is zero. Integrate in w using Minkowski and
nu_sigma(E_m)=C m^sigma to obtain (SVP1.2). Start with finite smooth
time/space Fourier approximations if desired; TSR's measure-source
L1 endpoint defines the same operator and justifies passage to a
bounded measurable B by approximation. The fixed product reference
dt dx mu is what makes Parseval legitimate even when mu is singular.

## SVP4. Actual stationary circle measures satisfy the slab premise at every order

Here is a source check for the genuinely singular nonkinetic invariant
measures already present in the repository. Let mu_circle be an actual
stationary probability for an increment-even stable-comparable circle
generator, with no additional drift. Represent its periodic operator
using real increments; a wrapped stable density and bounded even
circle multiplier admit such a representation with the same comparison
constants. Fix any circle center b.

VS1 supplies p<sigma, epsilon=sigma-p>0, and

    phi_r(y)=(r^2+y^2)^(p/2),
    L phi_r(y)>=c(r+|y|)^(-epsilon)

for every admissible real even kernel. Choose a smooth periodic
function F_(r,b) agreeing with phi_r(y) on |y|<=1/2 around b and
equal to a fixed constant away from |y|<1. Take 0<r<=1/8; circle
period 2pi leaves ample margins. On |y|<=1/4 the difference from
phi_r vanishes near the base and has generator bounded in absolute
value by a constant independent of r,b: outside a fixed receiving
radius its size is at most C(1+|w|^p), integrable since p<sigma.
Hence there

    L F_(r,b)>=c(r+|y|)^(-epsilon)-C.

Away from |y|<1/4, local second derivatives of F_(r,b) are uniformly
bounded and all farther increments have finite rate and bounded
receiving values. Therefore globally on the circle

    L F_(r,b)>=c r^(-epsilon)1_(dist(v,b)<=r)-C.         (SVP4.1)

The function is bounded smooth for each positive r, so stationarity
of the ACTUAL martingale law gives int L F_(r,b) dmu_circle=0.
Consequently

    mu_circle{dist(v,b)<=r}<=C r^epsilon,                (SVP4.2)

uniformly in b. Lifting representatives to [-pi,pi) gives the same
real-interval estimate, up to a fixed factor for a wrapped interval.
Thus d=1 singular stationary carriers from the audited circle
construction satisfy (SVP1.1), for every 0<sigma<2. This is not an
assertion that the circle-valued process is itself a target-admissible
real kinetic velocity process; only its probability measure is used
as a source in SVP1.

For sigma>1 one may sharpen the barrier choice to p=1 by convexity,
giving epsilon=sigma-1. The same all-center statement then follows
with that explicit exponent.

## SVP5. Actual stationary real OU velocity marginals above order one

There is also a real-velocity source check in every dimension when
1<sigma<2. Let an ACTUAL stationary conservative velocity law have
drift -gamma V, gamma>0, and the full predictable stable jump bounds.
The standard smooth Lyapunov test sqrt(1+|v|^2), with bounded concave
truncations, gives E|V|<=C without assuming this moment initially.
Its jump generator is bounded above since sigma>1, and its OU drift
is at most C-gamma sqrt(1+|v|^2).

For any unit e and any real center b, use
F_r(v)=sqrt(r^2+(e.dot v-b)^2). Convexity makes its entire centered
jump contribution nonnegative, and projected marks comparable to r
give

    L_K F_r>=c r^(1-sigma)1_(|e.dot v-b|<=r).

Stationarity yields

    E L_K F_r=gamma E[(e.dot V)F_r'(e.dot V-b)]
                                             <=gamma E|V|<=C.

The test is legitimate because its increments are Lipschitz, large
jump first moments are integrable, and E|V| is now finite. This proves
(SVP1.1) with epsilon=sigma-1, uniformly in all e and b. No density of
the actual stationary marginal has been assumed. The OU drift is an
explicit source-model assumption here; the RESPONSE operator SVP1
remains the free zero-drift operator from TSR.

## SVP6. The correlation boundary remains exact

The source class is genuinely larger than finite-entropy phase
densities: it includes product measures with singular velocity
marginals, including the actual circle measures checked above.
Velocity singularity by itself therefore does not defeat the
frequency-multiplicity bound for this source geometry.

An accumulated actual kinetic law generally has a correlated measure
rho(dt,dx,dv), not dt dx mu(dv). Its conditional velocity distributions
can depend on (t,x), and its velocity-conditioned spatial measures
need not have the Parseval budget used in SVP3. A global velocity slab
bound does NOT justify replacing that correlated law by its product
of marginals. Nor is the free forcing response the full nonlinear
response of an arbitrary rough old generator. These are the precise
remaining limitations; no entropy-free theorem for correlated actual
laws or the original classical target is asserted.
