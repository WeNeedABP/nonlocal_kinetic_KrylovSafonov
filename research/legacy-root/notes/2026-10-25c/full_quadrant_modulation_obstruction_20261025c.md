# A centered modulation obstruction for the full quadrant functional

Date: 2026-10-25. Author: `/root/signed_transport`.
The velocity-rescaling strengthening in FQM4 was proposed by `/root`.
Status: a smooth instantaneous obstruction to the proposed functional
inequalities, not a counterexample to the target or to a time-integrated
actual-law estimate. Scope: d=1 and 0<sigma<1.

## FQM1. Centered, bounded-moment posterior fields

Let the mass label a range over the circle of length M=2pi. Choose a
smooth periodic function f with

    0<f_min<=f(theta)<=f_max<1,
    bar f=(2pi)^(-1)integral_0^(2pi) f(theta)dtheta.

Assume f=f_min on a nonempty open phase interval J. A smooth duty cycle
can make bar f-f_min arbitrarily close to one: keep f close to one on
most of the circle and give it a short fixed low plateau. All profiles
chosen below are fixed before the integer N tends to infinity.

Choose a smooth periodic B with |B|<(1-f_max)/2, which is affine with
strictly negative slope B(a)=-beta a on a fixed open interval containing
the closure of I. Here beta>0 and I is a nonempty interval. Outside this
larger interval B is extended smoothly and periodically; its precise
extension is immaterial. Define

    p_0^N(a)=f(Na),
    p_+^N(a)=[1-f(Na)-B(a)]/2,
    p_-^N(a)=[1-f(Na)+B(a)]/2.

These three weights are uniformly positive. Let g be an even smooth
probability density supported in (-1/10,1/10), and g_N(v)=N g(Nv). Put

    pi_a^N(v)=sum_(j=-,0,+) p_j^N(a)g_N(v-B(a)-c_j),
    (c_-,c_0,c_+)=(-1,0,1).                       (FQM1.1)

The field is smooth, has fixed compact velocity support, and has

    integral pi_a^N dv=1,
    integral v pi_a^N(v)dv=B+p_+^N-p_-^N=0.      (FQM1.2)

Thus mass and conditional mean are exactly spatially constant. Every
fixed velocity moment is bounded uniformly in N. Define the slowly
varying mean weights

    bar p_0=bar f,
    bar p_+=(1-bar f-B)/2,
    bar p_-=(1-bar f+B)/2.

## FQM2. The full potential on each narrow branch

Use the physical normalization in FQB:

    L_a^N(v)=-integral log|v-w|pi_a^N(w)dw,
    F_a^N(v)=integral_(-infinity)^v pi_a^N(w)dw,
    U_N=L_a^N/pi+H_aF_a^N.

Uniformly for a in I, z in the support of g, and each branch j,

    U_N(a,B(a)+c_j+z/N)
       =[p_j^N(a)-bar p_j(a)]log N/pi+O(1).      (FQM2.1)

The remainder constant may depend on the fixed profiles, I and beta,
but not on N, a or z. Here is a direct real-velocity proof.

The local logarithmic potential has self-component

    p_j^N(a)[log N-integral g(y)log|z-y|dy].

Its second term is uniformly bounded on the compact z-support. Other
components are separated in velocity by at least 1-O(1/N), so

    L_a^N(B(a)+c_j+z/N)=p_j^N(a)log N+O(1).     (FQM2.2)

For the Hilbert transform, fix d>0 so that (a-d,a+d) lies inside the
affine region for every a in I. Shrink d if necessary so beta d<1/4.
Writing c=a+y, the self-component CDF in this neighborhood is

    p_j^N(a+y)G(N beta y+z),
    G(u)=integral_(-infinity)^u g(t)dt.

The Hilbert kernel is

    (2pi)^(-1)cot((a-c)/2)=-1/(pi y)+O(y).

For y>=C/N, with fixed C depending on beta and the g-support, G=1;
for y<=-C/N, G=0. The interval |y|<=C/N contributes O(1) in principal
value after rescaling y=u/N. Smoothness of f and G makes the cancellation
at u=0 uniform in the phase Na. The slowly varying self weight therefore
contributes

    -bar p_j(a)log N/pi+O(1).

The remaining oscillatory weight is a fixed multiple of f(N(a+y))-bar f.
Its integral from C/N to d against 1/y is uniformly bounded: after
u=Ny it has the form integral_C^(Nd) [f(Na+u)-bar f]/u du, and integration
by parts uses a bounded periodic primitive of f-bar f. The small rescaled
interval was already paid.

For each other branch, its CDF is identically zero or identically one in
this local neighborhood, since the branch offsets differ by at least one.
The corresponding slowly varying Hilbert integrals are bounded; their
oscillatory integrals are bounded by the same periodic-primitive argument,
using the symmetric principal value near zero. Finally, the region
|c-a|>=d has an integrable bounded kernel and 0<=F<=1, so it contributes
O(1). Hence

    H_aF_a^N(B(a)+c_j+z/N)
                         =-bar p_j(a)log N/pi+O(1).    (FQM2.3)

Equations FQM2.2–3 prove FQM2.1. In particular the central branch has a
strictly negative logarithmic coefficient whenever Na lies in J.

## FQM3. A quantitative bound for the favorable shape energy

Let Pi_N(a,xi)=integral exp(-i xi v)pi_a^N(v)dv, and let Pi_N,n be its
spatial Fourier coefficients. Define exactly the nonnegative quantity

    D_sigma(pi^N)=sum_(n!=0)|n| integral
       [1-sign(n)sign(xi)] |Pi_N,n(xi)|^2
                                      |xi|^(-2-sigma)d xi. (FQM3.1)

This is the favorable shape term in QEC2/FQB1. There is a fixed constant
such that

    D_sigma(pi^N)<=C_sigma N.                    (FQM3.2)

Indeed, direct evaluation gives

    Pi_N=g_hat(xi/N)exp(-i xi B)
          [f(Na)+(1-f(Na))cos(xi)+i B sin(xi)].

Exact mass and mean cancellation imply, for |xi|<=1,

    ||Pi_N-1||_(L2_a)<=C|xi|^2,
    ||partial_a Pi_N||_(L2_a)<=C N |xi|^2.

For the second estimate, differentiate the displayed expression. The
N f'(Na) term multiplies 1-cos(xi)=O(xi^2); the B' terms have their linear
xi contributions cancel. For |xi|>=1, the elementary bounds are

    ||Pi_N||_(L2_a)<=sqrt(M),
    ||partial_a Pi_N||_(L2_a)<=C(N+|xi|).

By Fourier Cauchy–Schwarz,

    sum_n |n||Pi_N,n|^2
      <=C ||Pi_N-constant||_(L2_a)||partial_a Pi_N||_(L2_a).

Thus the sum is at most C N |xi|^4 for |xi|<=1 and C(N+|xi|) otherwise.
The bracket in FQM3.1 is between zero and two. Integration gives

    D_sigma<=C N integral_0^1 xi^(2-sigma)d xi
                +C integral_1^infinity (N+xi)xi^(-2-sigma)d xi
             <=C_sigma N,

using sigma>0 (and sigma<1 as already assumed). This estimate does not
discard a singular high-velocity-frequency contribution.

## FQM4. Velocity scaling defeats a moment-plus-shape form bound

Choose the duty cycle so that

    D=bar f-f_min>1/(1+sigma),

and fix

    1/(1+sigma)<kappa<D.

Here kappa is a velocity-scaling exponent; it is unrelated to the fixed
kernel-intensity parameter denoted kappa in FQB.

Let r_N=N^(-kappa) and define the rescaled probability field

    pi_tilde_a^N(v)=r_N^(-1)pi_a^N(v/r_N).

It remains smooth with exactly zero conditional mean; its second moment
is O(r_N^2), and all positive moments remain bounded. The potential and
shape energy scale exactly as

    U_tilde_N(a,r_N v)=U_N(a,v)+(kappa/pi)log N,
    D_sigma(pi_tilde^N)=r_N^(1+sigma)D_sigma(pi^N)
                    <=C N^(1-kappa(1+sigma)) -->0.      (FQM4.1)

On the central branch and low plateau Na mod 2pi in J, FQM2.1 gives

    U_tilde_N=[kappa-D]log N/pi+O(1).

The spatial measure of these phases inside I tends to |I||J|/(2pi),
and their posterior central mass is f_min. Consequently

    integral pi_tilde_a^N(v)(U_tilde_N)_-(a,v)dv da
                                     >=c log N-O(1) -->infinity, (FQM4.2)

with c>0 depending only on the fixed profiles. For example, any constant
strictly smaller than f_min(D-kappa)|I||J|/(2pi^2) is valid for large N.

Therefore there is no bound of the form

    integral pi(U_full)_- <= epsilon D_sigma(pi)+C_epsilon(M,M2)

whose moment term is uniformly bounded on bounded M2 ranges, even for
smooth centered compact-velocity posterior fields with fixed mass.
This disproves the proposed infinitesimal form-bound repair, not merely
the bounded negative-part premise. It does not concern an estimate whose
right-hand side includes additional unproved inverse-spread or temporal
information.

## FQM5. A fixed large contrast can exploit the obstruction

This paragraph uses the bounded-jump scalar generator and the full
functional E_full of FQB. It is a statement about instantaneous tangents.

There is a uniform pointwise upper bound on the posterior support,

    U_tilde_N <=[(kappa+2)/pi]log N+C.            (FQM5.1)

For the local logarithm, FQM2.2 without its restriction a in I still gives
L_a^N<=log N+C, since all branch differences at the same a are fixed.
For the Hilbert part, F_a^N is between zero and one and has spatial
Lipschitz constant at most C N. In the symmetric Hilbert integral, split
at distance 1/N: the near part is O(1), while the far kernel integral is
at most (log N)/pi+C. This proves FQM5.1, followed by the scaling shift.

Choose smooth cutoffs 0<=chi<=1 supported in I and 0<=psi<=1 supported
inside J, both nonzero. Choose a velocity cutoff 0<=eta<=1 equal to one near
zero, supported in (-1/3,1/3). Set

    a_N(a,v)=lambda+(Lambda-lambda)
        chi(a)psi(Na)eta(v/r_N-B(a)).             (FQM5.2)

For large N this selects only the central component in its added-rate
term, and that component lies entirely in eta=1. This is a smooth source
rate between lambda and Lambda. By periodic averaging and FQM4.1,

    integral chi(a)psi(Na)eta(v/r_N-B(a))
                    pi_tilde_a^N(v)U_tilde_N(a,v)dv da
                              =-C_sel log N+O(1),
    C_sel=[f_min(D-kappa)/pi]
                      [integral chi da][(2pi)^(-1)integral psi dtheta]>0.

The baseline contribution is bounded above by
lambda M(kappa+2)log N/pi+O(1), by FQM5.1. Therefore any fixed contrast
satisfying

    Lambda/lambda > 1+M(kappa+2)/(pi C_sel)       (FQM5.3)

makes integral a_N pi_tilde^N U_tilde_N negative of order log N. FQB5's
bounded-jump remainder is uniformly moment-paid. Its exact collision
identity consequently yields

    (E_full)_collision' >=c_1 log N-C_1,

whereas the favorable physical transport contribution at m=1,b=0 tends
to zero by FQM4.1 and QEC2. Thus the combined instantaneous derivative
of this fixed full quadrant functional cannot have a moment-paid upper
bound at all ellipticity contrasts.

Nothing here constructs a long-lived solution with divergent occupation
or contradicts the target regularity statement. The functional itself has
bounded endpoints, and short transients may be essential. The exact
remaining research obligation is a time-integrated mechanism or a
different functional that accounts for this oscillatory reweighting.
