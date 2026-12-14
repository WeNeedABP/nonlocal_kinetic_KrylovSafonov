# A uniform finite-p Gaussian reserve from reverse Holder and affinity

Date: 23 November 2026 UTC. Author: /root, with independent algebraic
checks and the affinity simplification by /root/proof_frontier and
/root/repository_history.
Identifier: BRH37.
Status: proved general-prior independently relaxed Gaussian/Fisher
comparison. The complete selected rough-row allocation remains open.

## 1. Exact interfaces and theorem

GBF37, challenge_effective_height_gaussian_bridge_fisher.md, exact
5dbd13c471136738fe1439a6da5b4061959399d9, with root audit
0679d6fd79ca4ca02fbd9bacde227825ab75d37c, identifies the independently
relaxed receiver value used below. PFD37, exact
0a41d8a227e676702e62adc39c707ef93e7b151f, audited at
e2e59f5ec9dd0a4db682b93a584306652f331907, identifies its actual posterior
pair and base-noise defect. DGO37, exact
c16daeb7a41a0780877460d63329f5fbd17926dd, states the complete-current
criterion that is still conditional.

Let mu be any finite positive measure on R^n, of mass M, and let
nu=g*mu be nonzero, where 0<=g<=G_max<infinity. Fix a positive Gaussian
covariance Gamma and an n-by-d physical map L with

    L^T Gamma^(-1)L=kappa^2 I_d, kappa>0.

No Gaussian shape, source moment, positive lower bound on g, finite
support, or source-rarity restriction is imposed. Let 0<p<=1/4 and set

    P=K_Gamma mu, A=K_Gamma nu, R=A/P,
    I=int P R^p, a=R^(p-1), B=K_Gamma a,
    epsilon=p/(2-p), beta=sigma/2,
    V_L=p(1-p)int P R^p |L^T grad log R|^2.             (B1)

For h in the phase space put

    I_h=int P(y)R(y+h)^p dy,
    C_h(z)=B(z+h),
    Bcal(h)=I+(1-p)I_h
                 -(2-p)int B^(1+epsilon)C_h^(-epsilon)dnu. (B2)

This is precisely GBF's old-source, independently relaxed receiver
value. In particular the relaxation may be below the true receiving
caps; that is legitimate for this lower comparison. We will also prove
directly that Bcal(h)>=0. The actual source and posterior are unchanged.

Fix b>=4 and let W_b be a centered physical Gaussian mark with covariance
b/(p*kappa^2) I_d. There are positive constants c_(d,b), C_(d,b), uniform
in every datum above and in p, such that

    E Bcal(L W_b) >= c_(d,b) kappa^(-2) V_L
                                  -C_(d,b) p G_max^p M. (B3)

Consequently, for the full isotropic stable measure of any fixed order
0<sigma<2,

    int Bcal(Lw) nu_sigma(dw)
       >=c_(d,sigma) p^beta kappa^(sigma-2) V_L
          -C_(d,sigma) p^(1+beta) kappa^sigma G_max^p M. (B4)

Use b=4 in B4. A fixed factor in the convention for nu_sigma only changes
the displayed constants. The stable left side is nonnegative and may be
interpreted as an extended integral; its finiteness in an application
belongs to that application's existing current/law interface. The broad
Gaussian average in B3 is finite for the actual objects B1.

For the intrinsic-floor feature g=u_i^k+e, 0<=e<=1, G_max<=2. Thus neither
constant depends on the lower floor. The unfloored case is included
directly, without a limiting change of prior. Summing the two feature
slots changes only the fixed mass-error factor.

## 2. The exact sourcewise representation

Write q=p/(1-p) and r=1/(2+q)=(1-p)/(2-p). Then

    epsilon=q/(2+q), 1-r=1/(2-p),
    a^(1+q)=R^(-1), a^(-q)=R^p.                         (B5)

At a source z define its ACTUAL analytic Gaussian output law

    rho_z(dy)=K_Gamma(y-z)a(y)dy/B(z).

It is an Euler-weighted law and is not asserted to be Gaussian. Put

    A_h(z)=E_(rho_z)[a(Y+h)/a(Y)]^(-q),
    T_h(z)={E_(rho_z)[a(Y+h)/a(Y)]}^(-epsilon).

Translation of the Gaussian convolution gives T_h=(B/C_h)^epsilon.
Using A=K_Gamma nu and B5 gives the exact identities

    int B dnu=I,
    int B A_h dnu=I_h,
    Bcal(h)=int B(z) j_h(z)nu(dz),
    j_h=1+(1-p)A_h-(2-p)T_h.                            (B6)

For any positive random variable t, E t^(-q)>=(E t)^(-q).
Weighted arithmetic-geometric mean with weights 1-r and r then proves
j_h>=0. This sourcewise representation is an analytic disintegration
of the global relaxed value. It is not a statement that the original
rough physical row has a nonnegative current at each source.

## 3. A single physical Gaussian fiber

First work in d dimensions with standard Gaussian density gamma_d.
Let a>0, B=E_gamma a, and rho=a*gamma_d/B. Set

    S=b/p, H~N(0,S I_d), Y~N(0,I_d), X=Y+H,
    t=q/2, alpha=1-p/2=(1+q/2)/(1+q),
    N=(E_gamma a^(1+t))^(1/(1+t)),
    D=Ent(rho|gamma_d),
    Abar=B^(-1)E[a(Y)^(1+q)a(X)^(-q)],
    Tbar=E_H[(K_1 a)(H)/B]^(-epsilon),
    jbar=1+(1-p)Abar-(2-p)Tbar.                          (B7)

The next estimates apply with the natural extended-value conventions;
Section 8 verifies the required finite norms for the actual ratios B1.

## 4. Reverse Gaussian Holder pays a Renyi entropy factor

We use the positive-exponent Gaussian reverse Holder theorem of
Chen, Dafnis and Paouris, Theorem 1(ii), equation (1.5), in
arXiv:1306.2410v2, pp.1--2:
https://arxiv.org/pdf/1306.2410v2 .
The primary statement was opened and checked on 23 November 2026.
For a centered Gaussian vector with covariance T, its lower product
bound applies when T dominates the block matrix formed by each marginal
covariance multiplied by its chosen exponent. It requires neither
log-concavity nor symmetry of the input functions.

For (Y,X) in B7 and exponents alpha and 1/2, the covariance difference
is the tensor product with I_d of

    [[p/2, 1], [1, (1+S)/2]].

Its determinant is [p(1+S)-4]/4=[p+b-4]/4>=0. Hence the theorem applies
to the positive functions a^(1+q) and a^(-q), giving

    Abar >= B^(-1) N^(1+q) (E_X a^(-t))^2.              (B8)

Jensen inside K_1, followed by the usual monotonicity of positive
moments applied to a^(-t), gives

    Tbar<=B^epsilon E_X a^(-epsilon)
          <=B^epsilon (E_X a^(-t))^(2r)
          <=Abar^r (B/N)^(1-r).                         (B9)

All exponent identities in the last step are exact:
epsilon+r=1-r=(1+q)r. Also, writing a/B as the density of rho relative
to gamma_d and using Jensen under rho gives

    log(N/B)>= [t/(1+t)]D=epsilon D.                   (B10)

Since (2-p)Abar^r<=1+(1-p)Abar, B9--B10 imply

    jbar >=[1-exp(-pD/(2-p)^2)] [1+(1-p)Abar].          (B11)

This is stronger than merely retaining a bounded entropy deficit: the
incoming factor Abar has not been discarded.

## 5. Gaussian affinity makes the entropy coercivity linear

Let gamma_V be the density of X, where V=1+S. Ordinary Holder gives

    Z_aff:=int gamma_d^(t/(1+t)) gamma_V^(1/(1+t))
       <=B^(t/(1+t))(E_X a^(-t))^(1/(1+t)).

Thus B8 yields

    Abar>= Z_aff^(2+q)(N/B)^(1+q).                     (B12)

Direct Gaussian integration gives the exact prefactor

    Z_aff^(2+q)
       =V^(dt)[(1+t)/(1+tV)]^(d(1+t)).                 (B13)

For p<=1/4, t<=1/6 and
1+tV<=7/6+(2/3)b. Since V>=1 and 1+t>=1,

    Z_aff^(2+q)>=c_aff,
    c_aff=[7/6+(2/3)b]^(-7d/6)>0.                     (B14)

Moreover (1+q)epsilon=p/[(1-p)(2-p)]>=p/2. Equations B10--B14 give
Abar>=c_aff*exp(pD/2). In B11 the entropy coefficient is at least p/4
and 1-p>=3/4. It follows that

    jbar >=(3/4)c_aff[exp(pD/2)-exp(pD/4)]
          >=c_ent pD,
    c_ent=(3/16)c_aff.                                (B15)

This finite-p source entropy inequality is uniform in the entire
positive function a. Its proof uses the actual tilted rho; no bound
on its density relative to gamma_d has been imposed.

## 6. Transverse conditioning keeps the original phase Gaussian

Whiten Gamma. The d columns of E=Gamma^(-1/2)L/kappa are orthonormal;
complete them by E_perp. At each original source z, write the Gaussian
own-noise variable as E*x+E_perp*eta. For fixed eta let

    a_(z,eta)(x)=a(z+Gamma^(1/2)(E*x+E_perp*eta)),
    B_(z,eta)=int gamma_d(x)a_(z,eta)(x)dx,
    rho_(z,eta)=a_(z,eta)*gamma_d/B_(z,eta).

The transverse marginal of rho_z has the exact weight

    gamma_(n-d)(eta) B_(z,eta)/B(z).

The incoming Abar is the average of its fiber incoming values with
this weight. The ratio C_h/B is the same weighted average of the fiber
ratios. Convexity of x^(-epsilon) therefore makes the full Tbar no larger
than the weighted average of the fiber Tbar values. Consequently B15
gives

    E Bcal(L W_b)>=c_ent p D_phys,                     (B16)

where the paid entropy is exactly

    D_phys=int nu(dz) int gamma_(n-d)(eta) B_(z,eta)
                           Ent(rho_(z,eta)|gamma_d)deta. (B17)

This is the conditional PHYSICAL noise entropy. It is not silently
replaced by the possibly larger full phase entropy. The tilted
transverse weight is retained. The case n=d has no transverse integral.

## 7. From the physical entropy to the actual Fisher and stable clock

The Gaussian exponential test with parameter 1/4 gives on each fiber

    E_(rho_(z,eta)) |x|^2
                 <=4 Ent(rho_(z,eta)|gamma_d)+2d log 2.

After the exact source integration, the left side is the actual colored
posterior physical own-noise moment divided by kappa^2. At an output y,
the directional gradient of log R is the difference between the colored
and base posterior means of the physical noise, up to sign. The base
posterior own-noise second moment, integrated with P R^p, is bounded by
G_max^p M d. Jensen and the squared triangle inequality therefore give

    V_L <=8p kappa^2 D_phys
                +(4d log 2+2d)p kappa^2 G_max^p M.     (B18)

We used I<=G_max^p M and 1-p<=1. No source-position moment appears.
Combining B16 and B18 proves B3, for example with

    c_(d,b)=c_ent/8,
    C_(d,b)=c_ent[d(log 2)/2+d/4].                     (B19)

The isotropic stable density dominates a fixed positive multiple of
p^beta*kappa^sigma times the density of W_b on ALL physical marks.
To see this, rescale s=sqrt(p)*kappa*w. The density ratio is a fixed
multiple of |s|^(-d-sigma)exp(|s|^2/(2b)), whose minimum over positive
radii is strictly positive (attained at |s|^2=b(d+sigma)). Since Bcal
is nonnegative, multiplying B3 by this domination constant proves B4.
Both the singular small marks and the full infinite tail are retained.

## 8. Integrability, zero slots, and intrinsic floors

For a nonzero colored measure nu there is a bounded whitened ball
carrying positive colored mass. Its Gaussian contribution bounds A(y)
below by c*exp(-|y|^2/2-C|y|-C), while P is bounded above by a fixed
multiple of M. Hence

    a(y)^(1+q/2)=R(y)^(-(1-p/2))
       <=C exp[(1-p/2)|y|^2/2+C|y|+C].                 (B20)

For every fixed source and every fixed transverse noise eta, B20 has
a strict Gaussian integrability margin p/2. Thus the fiber B, N and
entropy in Sections 3--6 are finite. Also a>=G_max^(p-1)>0, so every
negative power used there is bounded. The reverse Holder theorem applies
to measurable functions with the stated finite norms; any remaining
product expectation is valid as a nonnegative extended integral.

For the original combined object, Tonelli and B5--B6 give

    int B A_h dnu=I_h<=G_max^p M,
    int B dnu=I<=G_max^p M.

The nonnegative current Bcal is at most I+(1-p)I_h. Its broad Gaussian
average is therefore finite. Thus the source/fiber incoming terms are
finite almost everywhere under their actual weights, and B16 in turn
shows that D_phys is integrable. No exchange of divergent signed terms
or unproved global entropy assumption is needed. An identically zero
unfloored slot is omitted and has zero Fisher and current.

The intrinsic floor simply sets g=u_i^k+e. Its linear-mass subtraction
has zero translation/covariance current and cancels from these formulas.
The receiver relaxation may go below its true effective-height floor,
which only lowers the value. All constants remain uniform as e decreases
to zero, and the direct unfloored argument above does not require passing
a changing optimizer through that limit.

## 9. What is now resolved, and what is not

B3--B4 settle the general-prior DEFECTIVE relaxed Gaussian/Fisher
comparison that was open in GBF/GTE. The full stable error is
p^(1+sigma/2), so the GRD high-frequency examples with Fisher O(p) are
covered exactly at their possible defect scale. Gaussian priors, finite
mixtures, nonbinary heights, exponentially rare colored mass and arbitrary
finite source measures are all included. This is a finite-p result, not
only a critical limiting theorem.

The exact GBF joint floor for a global constant physical row is above
this independently relaxed value. The original source-dependent rough
row has additional signed source/material and receiving terms. BRH does
not bound that full selected remainder. In particular SPO's static
selected p*log(1/p) obstruction remains valid: it concerns those additional
terms and does not contradict this positive relaxed bound.

To apply DGO to the unrestricted native target, retain enough of the
global constant joint floor and prove that the actual selected remainder
costs only omega(p)=o(p^(sigma/2)), with all source prices, caps, tails and
history conditions on the same law. SCC/SDH establish restricted
subcritical-prior interfaces; their whole-prior diameter hypothesis is
not available by simply refitting packets or discarding a native tail.
The unrestricted regularity target remains OPEN.
