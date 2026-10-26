# The complete positive-power cutoff table still permits singular transport

Date: 2026-10-26. Author: `/root/signed_transport`.
Status: explicit scope diagnostic; independent review requested.
The example has zero collision generator and is outside the target class.
It shows precisely why the HKS density inequalities, even together with
their pressure budget and bounded moments, do not themselves prove UI.

## CTS1. A fixed singular free-transport law

Fix h in (0,1) and choose

    h/(1+h)<=D<1.

Let nu be the equal-weight two-branch self-similar Cantor probability on
[0,1], with contraction ratio a=2^(-1/D)<1/2. Its elementary interval
estimate is

    nu(I)<=C_D |I|^D, |I|<=1.                      (CTS1.1)

For example choose n with a^(n+1)<|I|<=a^n. An interval I meets at most a
structurally bounded number of level-n Cantor intervals; each has mass
2^(-n)=a^(nD)<=C|I|^D. Let Y have law nu and set

    X_t=(1+t)Y, V_t=Y, 0<=t<=1.

This is an actual free-transport law, dX=V dt, with zero collision operator.
All phase moments are bounded and every time-integrated velocity slab has
mass at most C r^D. Its spatial spacetime occupation is supported on

    E={(t,(1+t)y):0<=t<=1, y in supp(nu)},

a Lebesgue-null set, by Fubini and the null Cantor spatial fibers. It
assigns this set total occupation one.

## CTS2. Every HKS density-cutoff inequality holds

Choose the normalized even CFP example
eta_l(x)=c l^(-1)exp(-sqrt(1+(x/l)^2)), and let m_l be its spatial
convolution. Its exponential tail and CTS1.1 give, uniformly in t and
0<l<=1,

    ||m_l(t)||_infinity<=C_D l^(D-1),
    integral m_l(t,x)dx=1.                         (CTS2.1)

To check the first estimate, split the source spatial measure into
|x-z|<=l and dyadic annuli 2^k l<|x-z|<=2^(k+1)l. The resulting sum is
bounded by C l^(D-1) sum_k 2^(kD)exp(-c2^k), including a fixed near term.

For every HKS-admissible mass degree 1-h<gamma<=1, put

    zeta=2-gamma, q=2-zeta/(1+h)>1.

Then, uniformly in l and H>=1,

    integral_0^1 integral_(m_l>=2H)m_l^q dxdt
                                 <=C_(D,gamma)[1+l^(-1)H^(-zeta)].
                                                            (CTS2.2)

If 2H>C_D l^(D-1), the left side is zero. Otherwise
l^(-1)H^(-zeta)>=c l^(-1+zeta(1-D)), while CTS2.1 bounds the left
side by C l^(-(1-D)(q-1)). The required exponent comparison is

    (1-D)(q+zeta-1)<=1.

It holds because
q+zeta-1=1+h zeta/(1+h)<1+h and 1-D<=1/(1+h).
Thus a single fixed singular law satisfies the entire density-cutoff
table, not merely one selected q or one ball estimate.

## CTS3. The same pair-pressure outputs also remain finite

For every p>1, spatial convolution gives the exact pair expression

    integral m_l^2 E_(pi_l^2)|V-W|^p dx
      =E[(eta_l*eta_l)((1+t)(Y-Y'))|Y-Y'|^p],       (CTS3.1)

where Y,Y' are independent nu samples. The convolution kernel has an
upper bound C l^(-1)exp(-c|z|/l), and the pair difference obeys
P(|Y-Y'|<r)<=C r^D. The same annulus sum therefore gives

    integral m_l^2 D_p dx<=C_(D,p) l^(p+D-1)<=C_(D,p). (CTS3.2)

The bound is uniform in t and l. The global moments, ordinary transport
equation, velocity slab powers, pressure bound, and every density-cutoff
output are consequently compatible with singular spatial occupation.

The positive lower collision bound, and the dynamical identity from which
HKS extracted its source, have not been preserved by this example. It
does not refute HKS or the target. A continuation must use additional
actual collision/transport compatibility, rather than infer arbitrary-
set UI solely from the already extracted cutoff and pressure inequalities.
