# A time-dependent quadratic-shear profile class in every dimension

Date: 3 November 2026. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: QSH.

This extends the coalescing idea beyond a scalar radial profile.
The unknown reduced function may depend arbitrarily on all d spatial
variables and on physical time. Its special dependence on velocity
is still essential. No general kinetic estimate is inferred.

## QSH1. Statement of the kinetic proper class

Fix d>=1, 0<sigma=2s<2 and 0<lambda<=Lambda. Choose a fixed small
a>0 so that [-3a,3a]^d is contained in B1 and [-sqrt(a),sqrt(a)]^d
is contained in B1. Let f be a bounded smooth classical solution of
the exact original equation, with true complete velocity exterior,
M=||f||_infinity and H=||h||_(L^infty(Q)). Assume that in the fixed
phase box |x|_infinity<=2a, |v|_infinity<=sqrt(a),

    f(t,x,v)=G(t,x+v odot v),
    v odot v=(v_1^2,...,v_d^2),                       (QSH1)

where the consistent reduced function G is defined on the needed
argument range. The proof uses only its values on [-2a,2a]^d,
where G(t,y)=f(t,y,0). Beyond that box it uses the actual smooth
zero-velocity trace as a bounded comparison extension; it does not
assume that G agrees with that trace outside the asserted range.
No values outside the original spatial domain are silently supplied
by this notation.

There are beta>0 and C<infinity depending only on d,sigma,lambda,
Lambda,a such that f has a uniform Euclidean C^beta estimate on

    [1/2,1] x {|x|_infinity<=a/16}
                 x {|v|_infinity<=sqrt(a/16)},

with bound C(M+H). The exponent beta can be chosen at least
c_(d,sigma)lambda/Lambda. G may vary arbitrarily in all its spatial
arguments and time; this is not a one-active-position assumption.
The original coefficients retain their unrestricted measurable
dependence and need not have quadratic-shear form themselves.

We prove a d-dimensional one-sided finite-variation parabolic
estimate first. Its finite-clock, true-exit and fixed-function
cutoff details are recorded so the extension of OSP is explicit.

## QSH2. Exact positive-orthant pushforward

Under w -> z=w odot w, the stable velocity measure has density

    nu_+(z)=1_(z_j>0 all j)
          (z_1+...+z_d)^(-(d+sigma)/2)
                                  product_(j=1)^d z_j^(-1/2).  (QSH2)

Each of the 2^d preimages contributes the Jacobian
2^(-d) product z_j^(-1/2), so there is no missing factor.
Write |z|_1=sum |z_j| and set alpha0=sigma/2 in (0,1).
Its exact radial tail in this norm is

    N_+(r)=integral_(|z|_1>r) nu_+(z)dz
          =(|S^(d-1)|/sigma) r^(-alpha0).             (QSH3)

Indeed |z|_1=|w|^2. Thus small jumps have a finite first moment
and every tail moment of order beta<alpha0 is finite. Although
the density is singular at coordinate faces, it has an ordinary
strictly positive lower bound on each compact angular subcone of
the positive orthant.

## QSH3. A common receiving region for arbitrary displacement

Let two scalar-vector states be y0,y1 in R^d, put Delta=y1-y0
and rho=|Delta|_1>0. On the cube

    A_rho={z: 2rho<=z_j<=3rho for every j},

both z and z+Delta have all coordinates in [rho,4rho]. Their
densities in QSH2 are therefore bounded below by

    c_dsigma rho^(-d-alpha0),
    c_dsigma=(4d)^(-(d+sigma)/2)4^(-d/2)>0.

The joint channel with increments z+Delta for state0 and z for
state1 and density

    lambda min(nu_+(z),nu_+(z+Delta))1_(A_rho)(z)dz    (QSH4)

makes both receivers exactly equal to y1+z. Its rate is at least

    lambda c_dsigma rho^(-alpha0)
          =lambda c_* N_+(rho),
    c_*=c_dsigma sigma/|S^(d-1)|>0.                  (QSH5)

The two marginal subtractions are dominated by lambda nu_+.
Run their nonnegative residual measures independently. Neither
coordinate ordering nor symmetry of the positive-orthant measure
is needed. This is the point at which a jump support with nonempty
interior differs from the velocity-only support in kinetic phase
space.

## QSH4. The power-cost calculation in all spatial dimensions

Take F(y0,y1)=|y1-y0|_1^beta, 0<beta<=alpha0/2. For any mark z
of either residual marginal, the triangle inequality gives

    [F_after-F_before]_+
          <=(rho+|z|_1)^beta-rho^beta.

Using the exact tail QSH3, integration by parts as in OSP6 proves

    integral [(rho+|z|_1)^beta-rho^beta]nu_+(z)dz
       <=beta C_* rho^beta N_+(rho),
    C_*=1/(1-alpha0)+2/alpha0.                       (QSH6)

The reset contribution is -lambda c_* rho^beta N_+(rho).
Consequently the common/residual coupling for any two rows bounded
between lambda nu_+ and Lambda nu_+ has

    A F<=-(lambda c_*/2)rho^beta N_+(rho)             (QSH7)

whenever

    beta=min(alpha0/2, lambda c_*/(4 Lambda C_*)).    (QSH8)

The favorable coalescence term has no factor beta; all unfavorable
increments do. This is why every fixed ellipticity contrast is
allowed. The power may be small, but it is structural and positive.

## QSH5. Complete finite-cutoff parabolic consequence

Consider a bounded classical g(t,y), y in R^d, with a pointwise
bounded source in a fixed spatial box, for the equation

    partial_t g=integral[g(t,y+z)-g(t,y)]
                                  k(t,y,z)nu_+(z)dz+h,
    lambda<=k<=Lambda.                              (QSH9)

Retain only |z|_1>=epsilon. The base mass N_+(epsilon) is finite.
The joint channel QSH4 can be proposed from the fixed finite
measure lambda nu_+(z) above this cutoff and accepted with the
ratio of its density to that proposal. All its first-marginal
marks z+Delta have |z+Delta|_1>=d rho>=rho. Thus the reset is
entirely retained whenever rho>=epsilon. Propose each residual
marginal from Lambda nu_+ above the cutoff with its exact Borel
residual acceptance ratio. This gives finite, nonexplosive,
coadapted chains with the actual original cutoff marginal rows
in their joint filtration. Coordinate-face singularities cause
no difficulty because the proposal measure above epsilon is finite.

As in OSP4, discarding unfavorable-free negative increments before
truncation leaves QSH7 valid with no cutoff error. Cap the cost
above its maximum on the pre-stop comparison box; receiving caps
can only reduce the generator. Stop at the first gap at most eta,
either true ambient exit, or a fixed elapsed time h0 inside the
time buffer, choosing epsilon<eta. On the pre-stop box,
rho^beta N_+(rho) is bounded below by a fixed positive constant.
Bounded finite-chain Dynkin then gives

    E tau<=C|y0-y1|_1^beta.                          (QSH10)

Choose a smooth bounded nonnegative phase cutoff zero on the
inner box and at least one on the outer exit set. Its generator
is bounded by
C Lambda integral min(|z|_1,1)nu_+(z)dz<infinity.
Each marginal's original cutoff formula is valid at the common
stopping time because the coupling is coadapted. Consequently
the probability of an ambient exit is at most C E tau, with the
cutoff evaluated at the TRUE receiving point, even after a distant
overshoot. The fixed time-budget failure is at most E tau/h0.

The small generator omission for this one fixed classical g is
at most

    e_epsilon<=C Lambda ||grad_y g||_compact
                           integral_(|z|_1<epsilon)|z|_1 nu_+(z)dz,

which tends to zero since alpha0<1. Subtract the two original
backward g formulas up to tau. The source costs
2(H+e_epsilon)E tau, failures cost the bounded amplitude times
their just-proved probabilities, and a small-gap termination costs
the individual compact continuity modulus omega_g(eta). First
epsilon->0 at fixed g,eta, then eta->0, yields

    |g(t,y)-g(t,y')|<=C(M+H)|y-y'|_1^beta             (QSH11)

on any fixed inner box and positive time buffer. No rough process
limit is taken. This is the complete vector counterpart of OSP's
stopping argument; it does not appeal to an unstated elliptic
Harnack theorem for singular angular kernels.

For time continuity, the norm of a marginal increment is bounded
by the sum of |z|_1 over its dominating finite proposals. The
large/small mark argument using QSH3 gives

    E(increment norm)^beta<=C h^(beta/alpha0),

uniformly in the cutoff. Use QSH11 at the common earlier time,
pay actual ambient exits by Ch, and let epsilon decrease to zero
for the fixed g. This proves the time exponent beta/alpha0>beta.
The pointwise source requirement in QSH9 is essential to this
finite-chain argument and will now be supplied from the original
classical kinetic equation.

## QSH6. Retain the actual source and exterior before applying QSH9

On [-3a,3a]^d use the actual trace G_hat(t,y)=f(t,y,0), which agrees
with G on [-2a,2a]^d. Multiply G_hat by a fixed smooth
cutoff equal to one on [-2a,2a]^d and zero outside (-3a,3a)^d;
extend by zero. Call the resulting bounded smooth function g.
Its amplitude is at most M. At a source y in [-a,a]^d, v=0,
its material derivative is g_t. For every |w|<=sqrt(a), the
actual quadratic-shear identity gives

    f(t,y,w)=G(t,y+w odot w)=g(t,y+w odot w).

The reduced argument lies in [-2a,2a]^d, and the velocity stays
in the assumed phase box. Thus every possible exterior discrepancy
has |w|>sqrt(a), and its complete generator effect is bounded by
C_(d,sigma,a)Lambda M. There is no artificial condition on the
true exterior of f.

To handle the essential source norm, first keep only velocity marks
|w|<=delta0, where a fixed delta0<min(sqrt(a),1/4) keeps all
receivers near these source points inside the original classical
region. The discarded TRUE tail costs at most C Lambda M
delta0^(-sigma). The remaining inner extremals and material
derivative are continuous by the local classical derivatives and
Hessian domination. Their a.e. inequalities therefore extend to
every source before restricting to v=0. At that fiber the inner
receiving values agree with the quadratic-shear extension. Restoring
the extension's own bounded tail costs another C Lambda M
delta0^(-sigma). No continuity of the true far exterior is used.
The positive and negative increments of g under nu_+ consequently
have a scalar extremal interval containing g_t up to an error

    H_*=H+C_(d,sigma,a)Lambda M.

Project g_t onto that interval and interpolate its sign-maximizing
and sign-minimizing rows, exactly as in TRH4. Finite first moments
and the individual compact derivative make all response integrals
continuous; the selector is Borel. This supplies a common row
k_*(t,y,z) in [lambda,Lambda] and an ACTUAL pointwise scalar-vector
source bounded by H_* for QSH9. Equivalently, the pushforward of
an already valid pointwise original row is the average over the
2^d signs of sqrt(z); the extremal selection avoids relying on
values of the essential original source on a null fiber.

Apply QSH11 and its time estimate on the inner argument box
[-a/4,a/4]^d, for t>=1/2. On the final phase box of QSH1,
y=x+v odot v belongs to [-a/16,a/8]^d. This map is uniformly
Lipschitz there. Composing the spatial and time moduli proves
the asserted Euclidean C^beta estimate for f, with C(M+H).

## QSH7. Exact scope

This gives a time-dependent, genuinely d-spatial-dimensional
proper class, without coefficient regularity or small contrast.
Its proof works because the SAME unknown function G determines
the entire velocity fiber by the explicit quadratic-shear formula.
General kinetic profiles have no such reduction. In particular,
the common receiving region in QSH3 lives in the reduced variable;
a physical velocity jump cannot change an arbitrary source position.
The unrestricted target remains unresolved.

The finite-clock and stopped-comparison architecture was developed
in OSP (`f5ea4f2955ae9186970bf4deb3f6071b56526c0d`). All additional
load-bearing facts here—the positive-orthant pushforward, common
receiver cube, vector power drift, and actual kinetic reduction—
are proved explicitly above. No claim of an optimal exponent is
made for this class.
