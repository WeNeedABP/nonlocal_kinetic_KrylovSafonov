# The exact joint-loss Fisher matrix for arbitrary finite priors

Date: 24 November 2026 UTC. Author: /root.
Identifier: **FLI38**, version 1.
Status: written direct proof; independent audit requested.
This strengthens the fixed-covariance matrix scope of GCB38. It does
not assert covariance-parameter differentiability for a heavy-tailed
prior or a complete stable-current estimate.

## 1. Claim, exact inputs and definitions

GCB38, `transfer_joint_loss_covariance_and_gap_relative_fisher.md`,
exact blob `26251e18163364817e3f8b8973278a0a7368cd71`, obtains its
centered joint-loss matrix identity first for compact priors by
covariance differentiation. GEM38, exact blob
`89dda5e0947580561628fca950defa862ca0d020`, supplies a finite
loss-weighted Gaussian-noise second moment for ANY finite tagged
prior at its actual one-hot Moreau optimum.

Here is a direct fixed-covariance proof that uses only that moment.
Let nu_0,nu_1 be finite tagged measures on R^n, with total mass M.
No density, bounded support, or source-position moment is assumed.
Let Gamma be positive definite, 0<p<=1/4, k>=1, m=2/p and
c=(k+1)/k. Use the actual source optimum s_i of WCM38,
blob `907571e07a7901c9c772233e6f7481659d82c686`, and put

    P=K_Gamma(nu_0+nu_1), A_i=K_Gamma(s_i^m nu_i),
    R_i=A_i/P, f_i=R_i^(1/m)=R_i^(p/2).

Empty tags are omitted. For each nonempty tag the optimum has
positive colored mass, hence A_i and P are positive everywhere.
The source bound 0<s_i<=k/(k+1) is understood nu_i-almost everywhere.

For a source of tag i define the nonnegative loss

    ell_i(z,y)=c[(1-p)sum_j f_j(y)^2
        +p s_i(z)^m f_i(y)^(2-m)+k(1-s_i(z))^2]-1.

Weighted Young and the scalar quadratic minimum prove ell_i>=0.
At the actual optimum its total mass is the gap Z=Q_car-M:

    H(y)=sum_i int K_Gamma(y-z)ell_i(z,y)dnu_i(z)>=0,
    int H(y)dy=Z.

Set xi=Gamma^(-1/2)(y-z), and define

    M_ell=sum_i int dnu_i(z)K_Gamma(y-z)ell_i(z,y)
                                                    xi tensor xi dy,
    W2=tr M_ell.

GEM proves W2<infinity with
W2<=C_n Z log[e(k+2)M/Z]. The claim is the EXACT matrix identity

    M_ell-Z I_n
      =c p(1-p)sum_i int P R_i^p
        [Gamma^(1/2)grad log R_i] tensor
        [Gamma^(1/2)grad log R_i] dy >=0.             (F1)

All integrals in F1 are finite. In particular the gap-relative
Fisher bound of GCB follows without a compact-prior limiting
argument. The parameter differentiation theorem is a separate
question and is not needed here.

## 2. Local smoothness does not require a phase moment

On a compact output set, Gaussian convolutions of finite measures
and all their derivatives are finite and smooth: every polynomial
times a shifted Gaussian is bounded as a function of the source.
The bounds on s_i give the same conclusion for A_i. Since the
positive functions P,A_i have positive minima on that compact set,
f_i and all its required derivatives are bounded there.

Consequently H is smooth locally, and the source integrals can be
differentiated locally under the integral. Terms involving s_i^m
are harmless because this function is bounded. This step uses
local output bounds, not a global bound on f_i^{-1} and not a
moment of the original source positions.

## 3. Output stationarity and its derivative

Regard ell_i temporarily as a function of the output decisions
f=(f_0,f_1). Its explicit output derivative is

    ell_(i,f_j)
       =c[2(1-p)f_j
           +p(2-m)1_(i=j)s_i^m f_j^(1-m)].

Since p(2-m)=-2(1-p) and A_j=P f_j^m, the actual output
decisions satisfy the pointwise stationarity equations

    S_j(y):=sum_i int K_Gamma(y-z)
                               ell_(i,f_j)(z,y)dnu_i(z)=0.   (F2)

Their integrated output Hessian is diagonal:

    sum_i int K_Gamma ell_(i,f_j f_l)dnu_i
      =1_(j=l) 2c m(1-p)P.                                 (F3)

Indeed the j-th diagonal coefficient is
c[2(1-p)P+p(2-m)(1-m)A_j f_j^(-m)]
=2c m(1-p)P.

Fix a constant output direction e. Differentiating H once, F2
cancels every derivative of the output decision:

    partial_e H=sum_i int (partial_e K_Gamma)ell_i dnu_i.

Differentiate again. Differentiating F2 itself gives

    sum_i int (partial_e K_Gamma)ell_(i,f_j)dnu_i
       =-sum_l [sum_i int K_Gamma ell_(i,f_j f_l)dnu_i]
                                                    partial_e f_l.

Substitute this and F3 into the second derivative of H. Since
partial_e f_j=(p/2)f_j partial_e log R_j, one obtains

    partial_ee H
      =sum_i int (partial_ee K_Gamma)ell_i dnu_i - F_e(y),
    F_e(y)=c p(1-p)sum_j P R_j^p
                                   (partial_e log R_j)^2>=0. (F4)

This reconstructs the coefficient exactly. The source optimum
has not been differentiated. Only the exact output stationarity
of the same variational decisions is used.

## 4. Exhaust the output space with a controlled boundary term

Take a smooth radial cutoff chi_R(y)=chi(y/R) with 0<=chi<=1,
chi=1 on B_1 and chi=0 outside B_2. It may be chosen nonincreasing
in radius, so chi_R increases pointwise to one. Integrating F4
against chi_R and using ordinary distributional integration by
parts on this compact output set yields

    int chi_R F_e
      =sum_i int dnu_i int chi_R (partial_ee K_Gamma)ell_i
                          -int H partial_ee chi_R.           (F5)

The boundary term is bounded by C|e|^2 Z/R^2 and tends to zero.
There is no boundary term in source space and no source cutoff.

The Gaussian Hessian identity is

    partial_ee K_Gamma
      =K_Gamma{[e^T Gamma^(-1)(y-z)]^2-e^T Gamma^(-1)e}.

Its absolute value times ell_i is bounded by
||Gamma^(-1/2)e||^2 K_Gamma ell_i (|xi|^2+1).
This is integrable on the FULL joint measure by W2+Z<infinity.
Dominated convergence therefore passes the first term of F5 to
the whole space. Monotone convergence passes its nonnegative
left side; in particular the full directional Fisher is finite.

We obtain, for every e,

    int F_e
      =e^T Gamma^(-1/2)(M_ell-Z I_n)Gamma^(-1/2)e.

Polarization proves F1. This also shows why merely differentiating
an arbitrary positive Gaussian loss is insufficient: F2--F3
supply the crucial nonnegative correction in F4.

## 5. Consequences and remaining limits

For any physical map L and kappa^2=||Gamma^(-1/2)L||_op^2,

    V_car(L)=c p(1-p)sum_i int P R_i^p
                                      |L^T grad log R_i|^2
       <=kappa^2(W2-nZ)
       <=C_n kappa^2 Z log[e(k+2)M/Z].                       (F6)

There is no additive pM. If Z=0, the nonnegative loss vanishes
almost everywhere, hence W2=0 and F1 gives zero Fisher.

Whenever an existing actual-history theorem supplies the literal
covariance chain rule, a decreasing covariance has copy
(1/2)tr[D(M_ell-ZI)] with D=Gamma^(-1/2)(-Gamma')Gamma^(-1/2).
Its gap-relative bound follows immediately. FLI does not on its
own prove differentiability of an arbitrary covariance path or
an actual selected physical law.

The full stable current still involves canonical sources at the
true receivers and the literal original source constraints.
A Gaussian moment estimate is not a lower bound for that current.
For stopped carriers, receiving death measures and the native
fine-age arithmetic also remain. F1 and F6 are auxiliary exact
facts; the authoritative Holder problem remains unresolved.
