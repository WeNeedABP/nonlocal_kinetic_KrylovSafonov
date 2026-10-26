# A correlation-retaining stable-clock variance telescope for a fixed prior

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

The future-clock/covariance correlation can be retained in a genuine
variance telescope when the spatial prior and bounded label are FIXED
across the current jump-size and interpolation parameters. This note
proves that statement, including the current residual-noise covariance.
It does not assert that the coefficient label in the actual completed
clock has that parameter independence.

Complete source read: TCG in
`two_clock_gaussian_smoothing_20261025b.md`, frozen
`861db9db54b33cb30c83610f8904eae8525c6709`, especially TCG3--4.
The actual tail-map construction TTC and its linear-baseline repair LTB
were also read, frozen respectively
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0` and
`7aa3f460d998b45104addb522d2fe085391c19ee`.

## FPV1. Fixed-prior posterior variance and covariance monotonicity

Let (Z,L) have an arbitrary joint probability law on R^2 times a bounded
real label interval. Let

    B=Var(L)<infinity,
    V(C)=Var(E[L | Z+G_C]),

where G_C is an independent centered Gaussian with covariance 2C. The
prior law of (Z,L) is fixed in this definition. For positive definite
C, this is equivalently the centered version of the usual integral
of the squared smoothed label density divided by the smoothed mass
density. In particular 0<=V(C)<=B.

If C<=D in positive-semidefinite order, realize G_D=G_C+G_(D-C) with an
independent second Gaussian. Conditional Jensen, or the L2 contraction
of conditional expectation, gives

    V(D)<=V(C).                                    (FPV1.1)

This requires no density or moment bound on Z. All scalar covariance
parameters below multiply the ENTIRE covariance matrix.

## FPV2. Exact clock-weighted statement

Let S be an independent positive alpha-stable subordinator, 0<alpha<1,
with E exp(-theta S_h)=exp(-k h theta^alpha). Define

    l_r=(-r,1),
    C_h=integral_(0,h] l_r l_r^T dS_r,
    A_h=min_z integral_(0,h] (1-zr)^2dS_r,
    E_v=e_v e_v^T,      C_(rho,h)=rho E_v+C_h.

For fixed 0<sigma_0<sigma_1, put

    D(rho,h)=V(sigma_0 C_(rho,h))-V(sigma_1 C_(rho,h))>=0.

Then

    E integral_0^infinity dh integral_0^infinity q^(-1-alpha)dq
           integral_0^q D(rho,h)/(rho+A_h) d rho
                 <=C_(alpha,k,sigma_0,sigma_1) B.   (FPV2.1)

Multiplying by the stable clock's normalization constant only changes C.
Any restriction of the h, q or rho integrals preserves this upper bound.
The result retains the correlation between D(rho,h) and the SAME future
covariance/Schur complement in its denominator.

## FPV3. Marginal self-similarity is enough; no false joint clock law

Tonelli applies because the integrand is nonnegative. Integrating q
first gives

    integral_(q>=rho) q^(-1-alpha)dq=rho^(-alpha)/alpha.

For each fixed h, the JOINT law of (C_h,A_h) is

    C_h =_law h^(1/alpha) D_h C_1 D_h,
    A_h =_law h^(1/alpha) A_1,
    D_h=diag(h,1).                                 (FPV3.1)

The Schur complement scaling follows either from its variational formula
or from the displayed matrix congruence. For the expectation of this
single-h integrand one may therefore use one random matrix C_1 and its
Schur complement A_1. Tonelli then permits using that SAME C_1 in the
integral over h. This does not assert that the actual process h->C_h
has that joint law; only its individual-h marginals are used.

Now change rho=h^(1/alpha)z. The measure and leverage become

    rho^(-alpha) d rho dh/(rho+A_h)
                 = (dh/h) z^(-alpha) dz/(z+A_1),

while the covariance becomes

    h^(1/alpha) D_h (C_1+z E_v)D_h.                (FPV3.2)

The prior (Z,L) is unchanged by these operations. This is the specific
place where a q- or rho-dependent family of priors cannot be silently
substituted for FPV1's fixed prior.

## FPV4. Pathwise matrix bracketing gives an actual logarithmic telescope

Fix a realization of C_1 and a number z>0. Set

    B_z=C_1+z E_v,
    m_z=lambda_min(B_z)>0,    M_z=lambda_max(B_z),
    a_z=sigma_0 m_z,         b_z=sigma_1 M_z,
    H_h=diag(h^(2+1/alpha),h^(1/alpha)).

Matrix order and FPV1 imply that the variance difference in FPV3.2 is
at most

    V(a_z H_h)-V(b_z H_h).

Let R_z=(b_z/a_z)^alpha>=1. The smaller homogeneity exponent of H_h is
1/alpha, so b_z H_h<=a_z H_(R_z h). It follows that

    0<=D_transformed(z,h)
       <=F_z(h)-F_z(R_z h),    F_z(h)=V(a_z H_h).   (FPV4.1)

The function F_z is nonincreasing and takes values in [0,B]. For every
such function and every R>=1, Tonelli for its positive Stieltjes
decrement gives the exact identity

    integral_0^infinity [F(h)-F(Rh)] dh/h
             =log(R)[F(0+)-F(infinity)]<=B log(R).

Consequently the h integral in FPV4.1 is at most

    alpha B log(sigma_1 M_z/(sigma_0 m_z)).         (FPV4.2)

No posterior variance was pulled outside an expectation of leverage.
The bracketing and telescope were performed for the same realized
matrix that supplies that leverage.

## FPV5. The remaining random condition-number cost is integrable

Write m=lambda_min(C_1), M=lambda_max(C_1), and A=A_1. Then

    m_z>=m,     M_z<=M+z,     0<A<=M.

On setting z=A y, the remaining z integral in FPV4.2 is bounded by

    C_alpha A^(-alpha)
           [1+log(sigma_1/sigma_0)+log(M/m)].       (FPV5.1)

Indeed log((M+A y)/m)<=log(M/m)+log(1+y), and both
`integral_0^infinity y^(-alpha)/(1+y)dy` and the same integral with
log(1+y) inserted are finite for 0<alpha<1.

Here is an elementary check of its expectation. Retain only the stable
clock masses U and W on [1/4,1/3] and [3/4,1]. The two separated
directions have uniformly positive Gram determinant, as in TCG3. Their
retained covariance has

    lambda_min>=c U W/(U+W)>=c' min(U,W).

Adding the other clock increments increases the least eigenvalue, so
the same lower bound holds for m. Also A>=c min(U,W) by TCG3 and
M<=2S_1. Thus m and A have negative moments of every order. The stable
variable S_1 has finite positive moments of every order beta<alpha;
this follows directly from the Laplace representation of x^beta,
since `1-exp(-k theta^alpha)` is O(theta^alpha) at zero.

The bounds log(1+x)<=C_beta(1+x^beta), Cauchy--Schwarz, a beta with
2beta<alpha, and the negative moments prove

    E[A^(-alpha)(1+log(M/m))]<infinity.             (FPV5.2)

Combining FPV3--5 proves FPV2.1.

## FPV6. Precisely what remains for the actual completed clock

At a current clock jump of size q, the actual heat-martingale coefficient
and the current law inside its interpolation may depend on q and on
the residual interpolation length rho. Conditioning on the prior clock
and those current parameters leaves the FUTURE clock independent, but
does not make those different current priors a single fixed (Z,L).

If V in FPV2 is replaced by V_(q,rho), then the q integration and the
change rho=h^(1/alpha)z produce an h-dependent family of variance
functions. FPV4's bounded monotone function F_z(h) is no longer supplied
by covariance monotonicity alone: the underlying prior/label changes
as h changes. A separate actual-law comparison of those current priors,
or a common-prior representation with its costs controlled, is needed.

Thus future-clock correlation itself has been handled in the fixed-prior
case. This note does not pay the actual coefficient Fisher term TCG1.6,
does not assert a clock-averaged occupation estimate, and does not resolve
the target. Its positive lemma can be used only after verifying exactly
the parameter independence stated in FPV1--2.
