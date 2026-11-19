# Oblique Bessel scores and the critical clock left by shear cancellation

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: exact auxiliary score and covariance-feasibility lemmas, with
an instantaneous two-shear entropy diagnostic. Independent audit
requested. These results test two concrete repairs suggested by `/root`;
they do not contradict the original Holder target or an argument using
additional actual-history information.

Inputs: the exact sheared-Bessel definitions and physical rectangle in
`challenge_sheared_bessel_three_density_ledger.md`, blob
`47a7da9f7dcf89165252625868829279c1a38a6d`, and the new logarithmic
comparison/averaged-Fisher resource in
`duality_sheared_bessel_cauchy_entropy_and_averaged_fisher.md`, blob
`1bfbdaf90477b4718f982997fa7f79e58e9a8814`. The latter does not claim a
critical zero-weight auxiliary estimate. The parent and I independently
obtained the homogeneous covariance sign below; the nonhomogeneous
extension and two-shear diagnostic are written here explicitly.

## 1. Bounded own-direction scores after a high-order Bessel observation

For a real l let E_l=D_v-l D_x, and let J_l^beta have multiplier

    (1+|eta-l xi|^2/(2m))^(-beta), m>0.

Its added noise is (-lW,W), with a Bessel law of order beta.
At beta_0=(d+1)/2 that velocity kernel is a normalized multiple of
`exp(-sqrt(2m)|w|)`. This follows directly from the Gaussian--Gamma
mixture and the elementary half-integer Bessel integral. Therefore
its weak logarithmic gradient has magnitude at most sqrt(2m).
For every beta>=beta_0, the extra Bessel convolution preserves

    |D_(E_l) J_l^beta nu|<=sqrt(2m) J_l^beta nu       (O1)

for every positive finite phase prior nu. A positive Gaussian
convolution may be included to make every derivative classical.
No phase moment of nu enters this inequality.

At beta_1=(d+3)/2 the kernel is instead a normalized multiple of
`(1+sqrt(2m)|w|)exp(-sqrt(2m)|w|)`. Its radial log derivative is
`-2m r/(1+sqrt(2m)r)`, its second radial log derivative is
`-2m/(1+sqrt(2m)r)^2`, and its tangential log Hessian eigenvalues
are `-2m/(1+sqrt(2m)r)`. Thus for beta>=beta_1,

    |D_(E_l)^2 J_l^beta nu|<=C m J_l^beta nu,        (O2)

again by positive convolution. The norm is the operator norm in
the d-dimensional E_l directions.

For a bounded passive matrix label A relative to nu, put

    n=J_l^beta nu, q=J_l^beta(A nu), A_obs=q/n.

Then O1 applied componentwise gives

    |D_(E_l) A_obs|<=C sqrt(m)||A||_infinity.        (O3)

In particular, if z=J_l^beta f and rho=J_0^b z is its ACTUAL
additional vertical Bessel flux carrier, both E_l log z and
E_l log rho are bounded by sqrt(2m) (take the same observation m).
Consequently

    int rho |D_(E_l)log(rho/(1+z))|^2<=C m M.       (O4)

This pays the own-direction part of the score mismatch directly.
The physical derivative is still

    D_v=E_l+l D_x.                                 (O5)

The spatial remainder in a Cauchy--Schwarz estimate therefore carries
l^2. With l=kappa h and natural Gaussian B_xx of order h^(p+1),
the corresponding auxiliary multiplier is h^(1-p). The favorable
own-direction bound does not silently change that multiplier.

## 2. A universal covariance identity for the negative-auxiliary rectangle

First consider a scalar two-by-two covariance, tensored with Id;
the calculation also holds in any fixed spatial/velocity direction.
Let Q(h)>0 be C1, Q'(h)>=0, and Q(h) tend to zero at h=0. Write

    Q=[[q_xx,q_xv],[q_xv,q_vv]], B=Q'/2,
    C_transport=[[-q_xv,-q_vv/2],[-q_vv/2,0]].       (O6)

The sign of C_transport follows from Fourier transport
`-xi.grad_eta` applied to the Gaussian exponent. In the rectangle
T-kappa^(-1)partial_h the common Gaussian matrix is

    M=C_transport-B/kappa.

Set l=kappa h and define the strictly positive transverse variance

    R(h)=(1,l)Q(h)(1,l)^T.

The exact identity is

    (1,l)M(1,l)^T=-R'(h)/(2kappa).                  (O7)

Indeed differentiating R includes both `2kappa q_xv` and
`2kappa l q_vv`; these are precisely the transport terms in O6.
For a homogeneous covariance

    Q=[[A h^(p+2),B_0 h^(p+1)],
       [B_0 h^(p+1),C h^p]], AC>B_0^2,

O7 reads

    (1,l)M(1,l)^T
       =-(p+2)/(2kappa)
          [A+2kappa B_0+kappa^2 C]h^(p+1)<0.       (O8)

Thus no positive choice of the offdiagonal covariance constants can
make this transverse Gaussian contribution favorable after the
Bessel transport is canceled. The bracket is a genuine variance.

There is a stronger nonhomogeneous consequence. Suppose a bounded
physical velocity diffusion is to pay the adverse term in the
direction E_l=0. Its quadratic contribution in that direction is
at most C l^2. A necessary matrix condition is therefore

    R'(h)<=C_0 h^2.                                 (O9)

Integrating from the fine face gives R(h)<=C h^3. Since Q is
increasing in the positive-semidefinite order, for 2h in the range

    kappa^2 h^2 q_vv(h)
       =|(1,2kappa h)-(1,kappa h)|_(Q(h))^2
       <=2R(h)+2|(1,2kappa h)|_(Q(h))^2
       <=2R(h)+2R(2h)<=C h^3.

Hence necessarily

    q_vv(h)<=C h, q_xx(h)<=C h^3, |q_xv(h)|<=C h^2. (O10)

The q_xx estimate follows by decomposing (1,0) into (1,l)-(0,l),
and the cross bound follows from positivity. In particular, a
Gaussian velocity variance of order h^p with p<1 cannot satisfy
this proposed coercivity mechanism, even with nonhomogeneous tuning.
This is a matrix-feasibility statement under the declared bounded
physical-diffusion premise. It does not replace an unproved carrier
comparison in the actual nonlocal matrix flux.

## 3. Two distinct shears give a uniformly bounded carrier entropy

Fix distinct real a,b, beta>=beta_1, and m_obs>0. Define

    Z_h=J_(a h)^beta J_(b h)^beta nu,
    R_h=J_(0,m_orig)^(b_orig) Z_h,                   (O11)

where the last Bessel observation is the original potential, with
fixed b_orig,m_orig. The observation in Z has independent noises
W_1,W_2 and phase noise

    (-a h W_1-b h W_2,W_1+W_2).

An additional original vertical mark W is decomposed EXACTLY as

    delta W_1=b W/(b-a),
    delta W_2=-a W/(b-a).                            (O12)

The spatial shifts cancel and the velocity shifts sum to W. O1's
logarithmic Lipschitz bound gives a translation entropy cost at most
sqrt(2m_obs)(|delta W_1|+|delta W_2|) for the product noise.
Retaining the latent prior and W, using joint convexity/data
processing, and using E|W|<infinity therefore proves

    D(R_h||Z_h)+D(Z_h||R_h)<=C M,                    (O13)

uniformly in h>0 and every finite prior nu. The constant depends
on a,b and the fixed Bessel parameters. Both orientations are
legitimate; convexity in the second argument is used for the second
one. An additional common Gaussian/Cauchy observation only decreases
the entropy comparison.

This improves a logarithmic carrier comparison. It does not make
the two-shear family a positive auxiliary convolution evolution.
Its exact residual commutator is

    (T-kappa^(-1)partial_h)Z_h
      =J_(a h)^beta J_(b h)^beta(Tnu)
       +(1-a/kappa)(partial_l J_l^beta)|_(l=a h)
                                      J_(b h)^beta nu
       +(1-b/kappa)J_(a h)^beta
                     (partial_l J_l^beta)|_(l=b h)nu. (O14)

Both coefficients cannot vanish when a and b differ. Neither residual
is asserted to be a positive Markov generator.

## 4. An exact point-prior critical-clock diagnostic

Take nu=delta_(0,0), with no additional small observer. The two
independent Bessel noises yield a C2 positive full phase density
k_h, and the invertible linear map above gives

    k_h(x,v)=h^(-d) k_1(x/h,v).                      (O15)

Use the nonnegative background entropy
`eta(r)=(1+r)log(1+r)-r`. Define H(h)=int eta(k_h).
Differentiating the exact spatial dilation and integrating by parts
gives

    -H'(h)=(d/h)int [k_h-log(1+k_h)].                (O16)

The integral on the right tends to one as h tends to zero. To verify
the only limit needed, change x=hX in int log(1+k_h): its integrand
becomes `h^d log(1+h^(-d)k_1(X,v))`, which tends to zero pointwise
and is bounded by the integrable k_1. Thus

    -H'(h)=(d/h)(1-o(1)).                            (O17)

The exact free physical transport derivative of this functional is
zero: the point prior at zero is fixed under free transport. The
Eulerian transport integration gives the same result.

The original FULL stable collision is o(1/h), uniformly over the
allowed even rows at that point. Here is a tail-safe bound. The
own-direction derivatives in O1--O2 and the identities

    D_v=(b E_(a h)-a E_(b h))/(b-a),
    D_x=(E_(a h)-E_(b h))/((b-a)h)

show that the first and second V derivatives of k_h relative to
k_h are bounded independently of h. Consequently
`D_v^2 log(1+k_h)` is uniformly bounded. The first-variation source
test for the physical collision is

    U_h(z)=int k_h(y-z)log(1+k_h(y))dy.

Its vertical Hessian is uniformly bounded, whereas
`0<=U_h<=log(1+||k_h||_infinity)<=C+d log(1/h)` for h<=1.
The stable integral over |w|<=1 is therefore O(1); its entire outer
tail is O(1+|log h|). Thus, for every sigma in (0,2),

    |Collision_k H|<=C_(Lambda,sigma)(1+|log h|)=o(1/h). (O18)

The bounded background test is essential when sigma<=1: a linear
|w| tail bound from a logarithmic score would not be integrable.

Combining O17--O18, the actual instantaneous expression along the
negative-auxiliary rectangle obeys at this prior

    Collision_k H-kappa^(-1)H'(h)
                   =d/(kappa h)(1-o(1))+o(1/h)>c/h. (O19)

Thus the residual in O14 has a genuine critical clock. A uniformly
bounded two-carrier KL comparison and bounded own-direction scores
do not turn it into an integrable error at the fine auxiliary face.

This is an instantaneous prior diagnostic, not a constructed physical
solution with a persistent spatial atom. It leaves open additional
actual-history information, a lawful recent-cohort age damping, a
signed cancellation with another functional, or a different trace
argument. Those mechanisms must pay O19 explicitly; the two-shear
observation alone does not remove it.
