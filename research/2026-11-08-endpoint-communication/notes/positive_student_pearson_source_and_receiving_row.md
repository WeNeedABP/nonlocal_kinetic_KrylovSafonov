# A positive Student Pearson source with a common receiving mark law

Date: 2026-11-09 UTC. Author: `/root/paired_trace`.
Abbreviation: PSR.
Status: **proved kernel and full receiving-action interface; independent
audit requested.** The last coefficient covariance is displayed exactly,
not bounded by a native temporal estimate.

Version 2 corrects the linear covariance sign in PSR20, as independently
identified by root and cohort_decoder. The exact prior frozen bytes are
retained at versions/positive_student_pearson_source_and_receiving_row_v1.md,
blob 40682b997fa72beae83a64977d3e833b279f8ad6. The positive squared
residual, all kernel statements and their proofs are unchanged.

## 1. Primary source check and the two Student densities

The special-function input is the positive Stieltjes formula stated in
the introduction of M. E. H. Ismail, *Integral Representations and
Complete Monotonicity of Various Quotients of Bessel Functions*,
Canadian Journal of Mathematics 29(6), 1198--1207 (1977),
DOI [10.4153/CJM-1977-119-5](https://doi.org/10.4153/CJM-1977-119-5).
The publisher's complete PDF was opened, and the special case in its
introduction and the supporting discussion in Sections 2 and 4 were
checked. The displayed special case is used below; the web extraction
of the more general formula (2.1) has ambiguities in its denominator.

Publisher PDF:
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DABC93C8E23ED6C113587B0BB6723600/S0008414X0002527Xa.pdf/integral_representations_and_complete_monotonicity_of_various_quotients_of_bessel_functions.pdf

Small- and large-argument Bessel limits were checked against the
primary NIST DLMF entries [10.7](https://dlmf.nist.gov/10.7),
especially 10.7.3--4 and 10.7.8, and
[10.17](https://dlmf.nist.gov/10.17). No secondary-source positivity
claim is required.

For d>=1 and 0<sigma<2 put a=sigma/2 and define

    p_(nu,H)(w)=Gamma((d+nu)/2)/[pi^(d/2)Gamma(nu/2)]
                    H^nu(H^2+|w|^2)^(-(d+nu)/2),
    p_H^+=p_(sigma+2,H),        p_H^0=p_(sigma,H).       (PSR1)

Both are probabilities. The first has finite first and second moments.
For q=H|xi|, the Gaussian inverse-Gamma integral gives

    p_(nu,H)-hat(xi)
       =2^(1-nu/2) q^(nu/2)K_(nu/2)(q)/Gamma(nu/2).   (PSR2)

Thus the only possible convolution ratio is

    gamma(q)=p_H^0-hat/p_H^+-hat
               =2a K_a(q)/[q K_(a+1)(q)].              (PSR3)

Its positivity as a characteristic function is established explicitly
next. It is not inferred just from positivity of its numerical values.

## 2. An explicit positive mixture proves the convolution identity

Ismail's special-case Stieltjes formula is

    K_a(sqrt z)/[sqrt z K_(a+1)(sqrt z)]
      =int_0^infinity
        2/[pi^2 t (J_(a+1)(sqrt t)^2+Y_(a+1)(sqrt t)^2)]
                              dt/(z+t),        z>0.   (PSR4)

Set

    omega(u)=8a/[pi^2 u^3(J_(a+1)(u)^2+Y_(a+1)(u)^2)].
                                                               (PSR5)

Changing t=u^2 in PSR4 gives

    gamma(q)=int_0^infinity omega(u) u^2/(q^2+u^2)du,
    omega(u)>0,             int_0^infinity omega(u)du=1. (PSR6)

The last normalization follows by monotone convergence q down to
zero and gamma(0)=1 from the small-argument K asymptotic. There is
no atom at an infinite scale. At a=1/2, omega(u)=2/[pi(1+u^2)] and
gamma(q)=1/(1+q), which also checks the constants.

Let Y_H be the ordinary Yukawa probability from BYR,

    Y_H-hat(xi)=(1+H^2|xi|^2)^(-1),
    Y_1(w)=int_0^infinity e^(-t)
                       (4pi t)^(-d/2)e^(-|w|^2/(4t))dt.

Define the ordinary positive radial probability

    Gamma_H(w)=int_0^infinity omega(u)Y_(H/u)(w)du.     (PSR7)

Equations PSR2--7 prove, in every dimension,

    Gamma_H-hat(xi)=gamma(H|xi|),
    p_H^+*Gamma_H=p_H^0.                               (PSR8)

The ratio positivity and the classical Stieltjes formula are inherited
special-function facts. The application to the exact native receiving
population below is the new research interface.

## 3. Full tail, gradient and multiplier estimates

The checked Bessel limits, positivity of J^2+Y^2, and compactness on
bounded positive u intervals imply the global comparisons

    omega(u) asymp u^(sigma-1)      for 0<u<=1,
    omega(u) asymp u^(-2)           for u>=1.            (PSR9)

Constants here and below depend on d,sigma, fixed in advance.
The two Bessel functions do not vanish together, as follows from
their nonzero Wronskian. Consequently PSR9 has genuine two-sided
constants, not merely an asymptotic subsequence interpretation.

Write r=|w|/H. Directly from the positive mixture,

    Gamma_H(w) asymp H^(-d) r^(-d-sigma),       r>=1;
    Gamma_H(w) asymp H^(-d) r^(1-d),           0<r<=1, d>1;
    Gamma_H(w) asymp H^(-1)[1+log(1/r)],       0<r<=1, d=1.
                                                               (PSR10)

Here is a proof of the estimates needed for this use. For H=1 put
U(r)=Y_1(w). Changing variables z=ur in PSR7 gives

    Gamma_1(r)=r^(-d-1)int_0^infinity omega(z/r)z^d U(z)dz.

The bound omega(u)<=C u^(sigma-1), valid for ALL u, gives the far
upper bound using the finite positive radial moment
int z^(d+sigma-1)U(z)dz. Restricting z to [1,2] gives the matching
lower bound when r>=2; positivity on the intervening compact annulus
handles 1<=r<=2. For d>1, the bound omega(u)<=C u^(-2), also valid
for all u, gives the near upper bound using
int z^(d-2)U(z)dz<infinity. This is the finite negative first moment
of a d-dimensional Yukawa law; it follows from its Gaussian mixture
because d>1. The same restriction z in [1,2] gives the near lower
bound. In d=1 use U(z)=exp(-z)/2 and split the u integral at 1 and
1/r; the middle part is comparable to int_1^(1/r) du/u.

Differentiating the radial Yukawa mixture gives

    |grad Gamma_H(w)|<=C H^(-1)|w|^(-d),       0<|w|<=H,
    |grad Gamma_H(w)|<=C H^sigma |w|^(-d-sigma-1), |w|>=H.
                                                               (PSR11)

For completeness, U is decreasing. After differentiation and z=ur,
the same two global omega bounds use respectively the finite integrals
int z^(d-1)|U'(z)|dz and int z^(d+sigma)|U'(z)|dz. They are finite
by integration by parts and the preceding Yukawa moments; for d=1
the first is U(0)=1/2. Differentiation at a nonzero radius is justified
by the positive Gaussian representation and these integrable bounds.

In particular the following four useful hypotheses hold:

    |grad Gamma_H(w)|<=C Gamma_H(w)/H        for |w|>=H,
    int_(|w|<=H) |w||grad Gamma_H(w)|dw<=C,
    Gamma_H(w)>=c_D H^(-d)                  for 0<|w|<=D H,
    sup_xi |xi| |Gamma_H-hat(xi)|<=sigma/H.              (PSR12)

The third holds for every FIXED D<infinity. For the last, the
integral K_nu(q)=int_0^infinity exp(-q cosh t)cosh(nu t)dt gives
K_(a+1)(q)>=K_a(q), and PSR3 gives q gamma(q)<=2a=sigma.
This argument was checked against the primary integral representation
at [DLMF 10.32](https://dlmf.nist.gov/10.32).

The full stable domination is an immediate consequence of PSR10:

    Gamma_H(w)<=C H^sigma nu(w),
    nu(w)=|w|^(-d-sigma),             w!=0.             (PSR13)

For sigma<=1 Gamma_H need not have a first moment. It nevertheless
has mass one. The flux in the next section has finite mass because
the ORIGINAL observation p_H^+ has a first moment.

## 4. The Pearson flux is exactly a genuine receiving population

The elementary Pearson identity for PSR1 is

    q_H(w):=(H^2+|w|^2)p_H^+(w)/(d+sigma)
              =(H^2/sigma)p_H^0(w),
    grad q_H(w)=-w p_H^+(w).                           (PSR14)

For arbitrary colored phase priors rho_i, set

    P_i=rho_i*_v p_H^+,      G_i=P_i*_v Gamma_H
                                      =rho_i*_v p_H^0,
    M_i=rho_i*_v[w p_H^+(w)]
                           =-(H^2/sigma)grad_v G_i.   (PSR15)

Thus the heavier positive Pearson population is a TRUE additive
Gamma_H birth from the observed P, rather than only a formal flux.
The signed transport current remains

    W_H=-2int(M_1-bM).grad_x b,
    b=P_1/(P_0+P_1).                                  (PSR16)

Its control from the hypotheses PSR12 is a separate weighted-gradient
argument. Formula PSR15 does not itself give a favorable sign.

At a fixed positive scale, a genuine physical source

    h_H(w)=c_s H^(-sigma)Gamma_H(w)                     (PSR17)

is dominated by a small fixed fraction of the native stable floor
when c_s is small, by PSR13. It may be added to the ORIGINAL history
row by the CSP finite-prefix construction, including a critical
time-dependent scale. The complete physical law and the same sharp
field are retained. There is no need for an absolute first moment
of this added channel when sigma<=1: its finite-rate large jumps
are actual jumps, and symmetry gives the small-jump drift convention.

The direct symmetric raw-field pairing costs at most
C c_s times the full original absolute-curvature clock. At the
observed P, this source has the exact binary information contribution

    S_Gamma=-c_s H^(-sigma) D_Gamma(b),
    D_Gamma(b)=int P(z)int Gamma_H(w)(Delta_w b)^2dw dz
              =r_G-r_P+int G(b-beta_G)^2.              (PSR18)

No information error is introduced by a comparison to an approximate
birth. Here the observed receiving population is exactly G.

## 5. The entire LAR finite remainder uses this same mark law

Apply LAR to the full original collision action after the observation
p_H^+, retaining its common phase copy. Choose 0<a_0<lambda and
R=ell=epsilon H, with one sufficiently small FIXED structural
epsilon as required by LAR. LAR's receiving rows satisfy

    k_i^rec nu=a_0 nu+b_i^out nu+j_i^lap/P_i.

The two nonnegative remainder densities are both dominated by
C_epsilon H^(-sigma)Gamma_H(w). For the original outer part this
follows from PSR10 on |w|>=epsilon H. For the Laplace part use

    j_i^lap/P_i<=C epsilon^(-1-sigma)H^(-1-sigma)
                                  |w|^(1-d)e^(-|w|/(epsilon H)),

and compare separately |w|<=H and |w|>=H with PSR10. In d=1 the
logarithmic factor in Gamma only improves the small-mark comparison.

Therefore there are increment-even functions 0<=eta_i(z,w)<=C_epsilon
such that, for EACH color's same FULL forward collision action,

    k_i^rec(z,w)nu(w)
       =a_0 nu(w)+H^(-sigma)eta_i(z,w)Gamma_H(w).       (PSR19)

All large marks are included. This is an analytic receiving-row
representation, not a new physical law. In general eta_0 and eta_1
differ even when the original unobserved equation had one common
state row; the observations condition the latent histories differently.

The following exact square identifies what is still unpaid. Write

    P=P_0+P_1, b=P_1/P,
    bar eta=b eta_1+(1-b)eta_0,
    h=b(1-b)(eta_1-eta_0),
    E_nu(b)=int P int(Delta_w b)^2nu(dw).

Let T_k^H include the fixed copy subtraction A L_nu, with A<a_0.
Adding the TRUE physical source PSR17 once, and only once, gives

    T_k^H+S_Gamma
       =-(a_0-A)E_nu(b)
        +H^(-sigma)int P(z)Gamma_H(w)
                  [2h Delta_wb-(bar eta+c_s)(Delta_wb)^2]dw dz

       =-(a_0-A)E_nu(b)
        -H^(-sigma)int P Gamma_H(bar eta+c_s)
                       [Delta_wb-h/(bar eta+c_s)]^2
        +H^(-sigma)int P Gamma_H h^2/(bar eta+c_s).      (PSR20)

The first equality is just
2i b-b^2=i^2-(i-b)^2 for each color, followed by summation.
The second is completion of a square. It retains the full stable
negative square, the finite-channel negative square, and the exact
posterior receiving-row covariance. Matching the mark law does NOT
remove the last positive term. Its temporal payment is an additional
obligation; a generic bound by C H^(-sigma)r_P remains critical.

## 6. A positive scale generator, with a precise order restriction

There is another exact consequence useful for a changing Student
observation. Differentiating PSR2 and using PSR3 gives

    H partial_H log p_H^+-hat(xi)
                              =-q^2 gamma(q)/sigma.   (PSR21)

Define the positive, generally infinite-mass Levy density

    j_H(w)=(1/sigma)int_0^infinity
                      omega(u)u^2 Y_(H/u)(w)du.        (PSR22)

Its even compensated generator has symbol -q^2 gamma(q)/sigma:
use PSR6 and u^2[(1+q^2/u^2)^(-1)-1]. Tonelli applies to the
nonnegative cosine deficit. Thus, in distributions,

    H partial_H p_H^+=L_(j_H)p_H^+.                    (PSR23)

The same positive-mixture estimates as in Section 3 give

    j_H(w) asymp H |w|^(-d-1),                 |w|<=H,
    j_H(w) asymp H^(sigma+2)|w|^(-d-sigma-2),   |w|>=H.
                                                               (PSR24)

In particular int min(1,|w|^2)j_H(w)dw is finite. For sigma>=1,

    j_H(w)<=C H^sigma nu(w).                           (PSR25)

For a differentiable increasing H(tau), the additional observation
term in D=partial_t-partial_tau is -(H'/H)L_(j_H)P. It can consume
at most C H'H^(sigma-1) of a common stable collision floor. At
H=epsilon tau^(1/sigma), or the logarithmically narrower scale,
this is uniformly small for epsilon small. This statement concerns
the forward distribution and preserves the physical source law.

For 0<sigma<1, PSR25 is FALSE near w=0: j_H has order one, more
singular than the original order sigma. The positive scale identity
still holds, but its subtraction is not covered by this stable-floor
argument. BYR's rational Bessel observation remains a distinct
all-order source/scale option. No missing scale term is discarded.

## Scope

PSR proves the initially unverified Pearson convolution positivity,
the exact full-tail source realization, the pointwise and multiplier
hypotheses for a weighted transport argument, and a common finite
mark law for the full LAR receiving remainder. It leaves the exact
last term of PSR20 and the native same-time spatial communication
problem unresolved. It does not infer any physical replacement law
or original-row regularity from the analytic receiving representation.

Repository inputs: LAR 172a5475a8568ade81dfd2e820f3d086007c6761;
BYR 4ec4e2dfd23f58af13e4a592c70788a2d14cee0d;
STP 4e9be74162b202664b30ab3cc0cda9405ffb64a2;
CSP b23244dc5c1cf244dd4b8c84efc73e8c115f9217.
