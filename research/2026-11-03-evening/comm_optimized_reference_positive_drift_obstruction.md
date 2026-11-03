# Optimizing the additive reference does not pay positive invisible drift

Date: 3 November 2026. Author: `/root/communication`.
Status: complete auxiliary construction; independent reconstruction requested.
Abbreviation: OID.

For 0<sigma<1, this constructs one fixed smooth autonomous original
row and smooth classical profiles whose amplitude, initial wrong-color
mean, actual source variation, and actual martingale energy all tend
to zero. Nevertheless the positive drift debt in VCS stays bounded
below under EVERY common deterministic additive reference in a fixed
ellipticity interval. Thus optimizing that reference alone does not
control the positive invisible drift from those small budgets.

The exact normalized sharp-alpha modulus and opposite-anchor hypotheses
are NOT supplied. This is not a counterexample to the target estimate,
and does not exclude a genuinely signed paired comparison.

## OID1. Fixed parameters, original row, and precise assertion

Work in one velocity dimension with 0<sigma<1 and q=1+sigma. Normalize

    L exp(i xi v)=-|xi|^sigma exp(i xi v),
    nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw.

Fix positive constants

    0<lambda<=kappa_minus<kappa_plus<=Lambda.

For example lambda=1/2, kappa_minus=1, kappa_plus=2, Lambda=3 suffice.
Multiplication by c_sigma converts these to the original physical
ellipticity bounds; that normalization is fixed throughout.

There is ONE fixed smooth periodic function kappa(x) in
[kappa_minus,kappa_plus], independent of N, and for each odd N>=3
a classical profile U_N on [0,1] times the whole phase space,
smooth in phase and for t<1, with a one-sided C1 time derivative at t=1,
such that, with epsilon_N=N^(-1/2),

    0<=U_N<=epsilon_N,
    r_N=(partial_t+v partial_x+kappa(x)L)U_N,
    ||r_N||_infinity<=C epsilon_N.                         (OID1)

Use the actual original kinetic law with row kappa(X_t)nu_sigma,
X_0 uniform on [0,2pi], V_0=0. It has

    E U_N(0,Z_0)<=epsilon_N,
    E TV(integral_0^. r_N(t,Z_t)dt)<=C epsilon_N,
    E integral_0^1 Gamma_(kappa(X_t)L)U_N(t,Z_t)dt
                                              <=C epsilon_N^2. (OID2)

Let a(t,w) be ANY deterministic measurable even additive row with
lambda<=a<=Lambda, and let Q^a be its actual additive kinetic law
with the SAME initial phase law. Define its positive profile drift

    e_N^a(t,z)=[(partial_t+v partial_x+L_a)U_N(t,z)]_+.

There is c>0 independent of N and of the entire selected reference
a such that, after fixing the frequencies as below,

    inf_a E_(Q^a) integral_(3/4)^1 e_N^a(t,Z_t)dt>=c.      (OID3)

For every fixed plateau tolerance epsilon in VCS, U_N is entirely
in its lower strict plateau for all sufficiently large N. Its visible
mark set is then EMPTY, so every VCS replacement row is precisely a
and its debt is exactly e_N^a. The infimum in OID3 therefore permits
the reference to be chosen from the complete profile, while retaining
the genuinely additive, incoming-data-fixed scope.

## OID2. The majority increments and their exact L1 masses

Use AWO's multilinear extension of odd-bit majority,

    H_N(z)=2^(-N) sum_(e in {-1,1}^N)
                  1_(sum e_j>0) product_j(1+e_j z_j).

It lies in [0,1] on [-1,1]^N and is nondecreasing in every coordinate.
Its single-coordinate coefficient is

    b_N=2^(-N) binom(N-1,(N-1)/2)>=1/(2 sqrt(2N)).

Choose integer frequencies K_j=K_1 R^(j-1), R>=4, and write

    F_N(x)=H_N(cos K_1x,...,cos K_Nx),
    M_j(x)=H_N(cos K_1x,...,cos K_jx,0,...,0),
    d_j=M_j-M_(j-1)=cos(K_jx) A_j(x).

Multilinearity and coordinate monotonicity give A_j>=0. Its frequencies
are at most L_(j-1)=sum_(l<j)K_l, and its mean is b_N because the
superincreasing frequencies prevent every nonempty lower signed sum
from vanishing. Thus d_j has mean zero and, with normalized measure
on [0,2pi],

    ||d_j||_1=2b_N/pi,
    integral(d_j)_+=integral(d_j)_-=b_N/pi.                (OID4)

Indeed the nonzero Fourier frequencies of |cos K_jx| are multiples
of 2K_j and cannot pair with A_j. No independence of the cosine
phases is assumed.

The Fourier support of d_j consists of n=+/-K_j+ell with
|ell|<=L_(j-1). The supports of the different d_j and the constant
are disjoint. Let B_N be an upper bound for the sum of absolute
Fourier coefficients of all these polynomials. It can be chosen
finite using only N, before R and K_1 are chosen: the multilinear
coefficients of H_N are fixed and every product of cosines has
Fourier coefficient sum at most one. For example a sufficiently
large multiple of (N+1)2^N is an adequate crude bound.

## OID3. Fixed spatial patches and a velocity cutoff

Choose smooth nonnegative 2pi-periodic functions chi_minus,chi_plus
with disjoint supports and values at most one. Each equals one on
one interval J_minus or J_plus of length 2pi/m, for one fixed large
integer m. The two supports are separated by positive distances.
Choose the fixed smooth periodic coefficient kappa(x) to equal
kappa_minus on the ENTIRE support of chi_minus and kappa_plus on
the ENTIRE support of chi_plus. Its interpolation occurs where both
cutoffs vanish. All these choices are independent of N.

Choose K_1 divisible by m. Every d_j and every function of d_j has
period dividing 2pi/m. For any shift y and either core interval,

    (1/(2pi)) integral_(J_i) [s d_j(x+y)]_+ dx
                                    =(1/m)|s| b_N/pi.     (OID5)

Next choose a fixed large R_v. Let chi_v be smooth, between zero
and one, equal to one on [-R_v-1,R_v+1], and zero outside a larger
fixed interval. The uniform upper stable bound gives

    inf_a inf_(0<=t<=1) Q^a(|V_t|<=R_v)>=1/2             (OID6)

when R_v is large enough. This follows from the standard large-jump
compensator and small-jump maximal bound, or its beta-moment version;
it uses only Lambda,sigma. The additive reference may depend on time
and mark but not on the incoming random position.

For h=1-t put

    U_j^base(t,x,v)
       =epsilon_N P^x_(kappa_j h^q/q) F_N(x+hv),
                         j in {minus,plus},              (OID7)

where P^x_s=exp(s L_x). These are exact smooth bounded additive
backward solutions, with values in [0,epsilon_N]. Define the single
coherent profile

    U_N(t,x,v)=chi_v(v)[chi_minus(x)U_minus^base(t,x,v)
                          +chi_plus(x)U_plus^base(t,x,v)]. (OID8)

It lies in [0,epsilon_N] because the spatial supports are disjoint.
It is smooth and periodic in x, smooth in v, and has compact velocity
support. Its time dependence is smooth before t=1 and has the one-sided
classical C1 interpretation there; the fractional power h^q is not
claimed C-infinity across that endpoint. It supplies actual full
receiving values at every mark.

## OID4. The original forcing and actual energy are small

On each spatial support the original coefficient is exactly kappa_j.
Therefore the time/collision part of U_j^base cancels there. Direct
application of the full generator to OID8 gives only the transport
cutoff term and the velocity-cutoff commutator:

    r_N=chi_v v sum_j chi_j' U_j^base
           +sum_j kappa_j chi_j
                 [L(chi_v U_j^base)-chi_v L U_j^base].    (OID9)

For sigma<1 this commutator has the absolutely convergent exact form

    integral [chi_v(v+w)-chi_v(v)]U_j^base(t,x,v+w)
                                                       nu_sigma(dw).

Since chi_v is fixed Lipschitz and bounded,

    integral min(C|w|,2) nu_sigma(dw)<infinity,

so its magnitude is at most C epsilon_N, independently of every
lacunary frequency. The transport term has the same bound because
v chi_v(v) is bounded. This proves OID1 GLOBALLY, not only inside
the target velocity ball.

The actual original law can be constructed directly. With a symmetric
sigma-stable driving Levy process L^0, set

    dX=V dt,       dV=kappa(X_-)^(1/sigma)dL^0.

The multiplier is bounded, positive and smooth Lipschitz. When
sigma<1, the absolute sum of small driving marks on a finite interval
is finite almost surely. Successive finite-jump approximations converge
by the usual deterministic Gronwall estimate against that finite
variation measure; large marks are finite in number. This constructs
the whole conservative path and its correct stable-scaled row.
No rough martingale-problem existence theorem is being invoked.

For the smooth bounded profile, its drift is r_N and its martingale
part has jump bracket Gamma_(kappa L)U_N. The bounded source makes
this a true square-integrable martingale. The exact square identity
gives

    E integral Gamma_(kappa L)U_N
       =E U_N(1,Z_1)^2-E U_N(0,Z_0)^2
                    -2E integral U_N r_N
       <=epsilon_N^2+2epsilon_N||r_N||_infinity.

This proves OID2, including the full martingale bracket because the
profile is classical and the phase has no continuous martingale part.
All initial laws are supported in the same fixed compact set.

## OID5. Uniform symbol continuity for every admissible reference

For any reference a define its instantaneous even symbol

    psi_a(t,xi)=integral(1-cos(xi w))a(t,w)nu_sigma(dw).

The fixed bounds imply lambda|xi|^sigma<=psi_a<=Lambda|xi|^sigma.
Since 0<sigma<1, the elementary cosine difference estimate gives

    |psi_a(t,xi+eta)-psi_a(t,xi)|
       <=C integral min(|eta w|,2) nu_sigma(dw)
       <=C|eta|^sigma.                                  (OID10)

The constant is uniform over t and ALL measurable even a. No mark
regularity is assumed. The analogous Lipschitz claim at sigma=1 is
not used; the strict order restriction is material both here and
in OID4's commutator.

Fix a frequency index l and restrict its physical remaining ages to

    theta=h^q K_l^sigma/q in [1,2].                      (OID11)

Set rho_l=h^sigma K_l^sigma and

    zeta_l(t)=psi_a(t,hK_l)/rho_l in [lambda,Lambda].

For a Fourier mode n in the lth cluster, |n|/K_l differs from one
by at most C/R. Equation OID10 and the elementary modulus of
|n|^sigma show that the reference symbol, the kappa_j symbol, and
the smoothing multiplier may each be replaced by their central
values with error at most C rho_l R^(-sigma) in the full drift.
The exponent error uses theta in [1,2], so its constant is uniform.

More explicitly, at every phase and for j in {minus,plus},

    (partial_t+v partial_x+L_a)U_j^base
      =epsilon_N rho_l (kappa_j-zeta_l(t))
                     exp(-kappa_j theta)d_l(x+hv)+E_(jl), (OID12)

where

    ||E_(jl)||_infinity
       <=C epsilon_N rho_l B_N
                    [R^(-sigma)+exp(-c R^sigma)].         (OID13)

Here are the other clusters in this bound. Lower frequencies have
|n|<=L_(l-1)<=C K_l/R, so their full drift multipliers are at most
C rho_l R^(-sigma). Higher frequencies have |n|>=c R K_l,
and the multiplier is bounded by
C rho_l (|n|/K_l)^sigma exp[-kappa_j theta(|n|/K_l)^sigma],
which is at most C rho_l exp(-c R^sigma) for large R. Summing the
absolute Fourier coefficients costs only B_N. The constant mode has
zero drift. This establishes the uniform estimate for arbitrary a,
not only constant stable coefficients.

## OID6. Two simultaneous symbols force positive drift

On spatial core J_j and at |v|<=R_v, both spatial and velocity
cutoffs equal one near the source. The only difference between
the drift of U_N and that of U_j^base is the full receiving cutoff
error

    integral [chi_v(v+w)-1] U_j^base(t,x,v+w)
                                                  a(t,w)nu_sigma(dw).

It is bounded by C epsilon_N, because it vanishes for |w|<1.
The time and transport cutoff terms vanish at these core sources.

For an additive reference, conditioning on its entire noise path
leaves X_t modulo 2pi uniform and independent of V_t: the independent
uniform incoming X_0 is simply translated. Hence OID5 holds also
after conditioning on V_t. The safe-velocity event in OID6 has
probability at least one half. Since positive part is one-Lipschitz,
OID12--13 give, on the lth age interval,

    E_(Q^a) e_N^a(t,Z_t)
       >=(epsilon_N rho_l b_N/(2m pi))
             sum_(j=minus,plus) exp(-kappa_j theta)
                                      |kappa_j-zeta_l(t)|
          -C epsilon_N rho_l B_N
                    [R^(-sigma)+exp(-c R^sigma)]-C epsilon_N. (OID14)

Both cores must use the SAME instantaneous reference symbol zeta_l.
For every real zeta and theta in [1,2],

    sum_j exp(-kappa_j theta)|kappa_j-zeta|
       >=exp(-kappa_plus theta)(kappa_plus-kappa_minus)
       >=exp(-2kappa_plus)(kappa_plus-kappa_minus)>0.      (OID15)

The first inequality is the exact weighted-median bound for two
points. It follows even more directly by replacing both weights by
the smaller one and applying the triangle inequality. Thus choosing
the reference from the entire profile cannot remove this leading
positive work.

First choose the integer R, depending on N but independent of a,
so large that the first error in OID14 is at most one quarter of
the positive leading constant times epsilon_N rho_l b_N. Also
ensure R^sigma>2, so the lth age intervals are pairwise disjoint.
Then choose the integer K_1 divisible by m sufficiently large that:

* every interval OID11 lies in 0<h<1/4;
* throughout those intervals, C epsilon_N is at most one quarter
  of the leading constant times epsilon_N rho_l b_N.

This is possible because on OID11,
rho_l=(q theta)^(sigma/q)K_l^(sigma/q), whose minimum increases
with K_1. All frequency choices are made BEFORE the reference a
is selected. We obtain the uniform lower bound

    E_(Q^a) e_N^a(t,Z_t)>=c epsilon_N rho_l b_N
                                           on the lth interval. (OID16)

Finally dtheta=rho_l dh. Each age interval therefore contributes
at least c epsilon_N b_N. Summing the N disjoint intervals gives

    E_(Q^a) integral_(3/4)^1 e_N^a dt
                  >=c epsilon_N N b_N>=c epsilon_N sqrt(N).

With epsilon_N=N^(-1/2), this proves OID3.

## OID7. Signed work, target conventions, and exact limitation

The SIGNED total drift under any additive reference is just

    E_(Q^a) U_N(1,Z_1)-E U_N(0,Z_0),

whose magnitude is at most epsilon_N. Thus the positive work in
OID3 has a correspondingly large negative cancellation. The example
does not refute a signed drift comparison and must not be reported
as a nonzero signed PGC defect.

For the target forward convention use

    f_N(tau,x,v)=U_N(1-tau,x,-v),
    h_N(tau,x,v)=-r_N(1-tau,x,-v).

The fixed original row kappa(x)nu_sigma is unchanged by velocity
reflection, and the exact equation is
partial_tau f_N+v partial_x f_N=kappa(x)L f_N+h_N.
The bounded full exterior profile and forcing both have size
O(epsilon_N). Their rapid oscillations occur near the transformed
initial-time boundary, so no target interior estimate is contradicted.

The positive debt obstruction uses whole-space smooth profiles,
one color, fixed compact initialization, a fixed smooth autonomous
original coefficient, full receiving values, and uniform small
source/energy budgets. It permits every common deterministic
additive reference in the fixed interval. It does NOT permit a
reference depending on the incoming random position; that would
destroy the conditional uniform-position identity. It does NOT
supply the normalized sharp-alpha same-time modulus and opposite
anchors of the actual MRP contradiction family.

Therefore VCS needs more than small color/source/energy budgets to
pay its positive invisible drift, even after optimizing a common
additive reference. A signed cancellation or additional exact sharp-
family structure remains a possible repair and is not excluded.

## Exact dependencies and review scope

The majority polynomial and identity OID4 are reconstructed from
`defect_absolute_work_lacunary_obstruction.md` (AWO), frozen blob
`baaced7a7a138a1d2413f221644d36e0b1ea0881`.
The new spatial patching, small global source, actual original-law
budget, uniform rough-symbol isolation, optimized two-symbol lower
bound, and finite-velocity localization are proved above. No
external theorem or numerical calculation is a proof premise.
Independent review is requested before checked status is assigned.
