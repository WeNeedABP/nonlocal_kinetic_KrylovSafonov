# Positive original-matrix action for power-height bridge populations

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: exact local Gaussian-observation lemma, conditional on the stated
actual bridge product equations. It retains a positive original Fisher
term AND a positive fraction of the actual height-curvature source. It
charges no unweighted root bracket or capacity. A full kinetic rectangle
and strict coarse comparison remain separate obligations.

## G1. Source versions and conventions

The complete preceding matrix calculation was read in
`research/2026-11-19-duality-regularisation/notes/challenge_positive_matrix_brier_risk_log_coercivity.md`,
Git blob `9f6b30714c5459e2fba91c0d312930702b77895d`.
The present statement uses the NEW arithmetic-height bridge and separate
power/overlap parameters of `duality_power_height_native_entropy.md`.
It does not assert that the old square-root bridge has the new curvature
ratio.

Fix p>0, k>0 with p k<1, and set

    F(u)=u^(-p),  u>0,
    Phi(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k),
    delta=(1-p k)/(p+1)>0.                              (G1)

The variance mark is Q>0. A is the ORIGINAL latent symmetric bridge
matrix, satisfying `lambda_* I<=A<=Lambda_* I`. It may depend on the
original incoming row, history and current bridge state. No coefficient
is independently resampled or differentiated.

At each current fraction, the original base density p0 and a positive
backward height martingale U_i give latent populations/current/source

    f_i=p0 F(U_i),
    J_i^lat=Q p0 F'(U_i) A grad U_i,
    B_i^lat=(Q/2)p0 F''(U_i)|grad U_i|_A^2.             (G2)

Their original product equations are

    partial_s f_i=(Q/2)D_jD_l[(A f_i)_(jl)]
                          -div J_i^lat+B_i^lat.        (G3)

The actual spatial embedding of the current direction is an m by d
matrix L, and `D=L^T grad_y`. Observe all latent variables with ONE
independent Gaussian of ACTUAL covariance 2C_s, where

    C_s=b[Gamma+Q(1-s)LL^T],  Gamma>0, b>0.             (G4)

Denote the observed populations by n_i, observed matrix densities by
m_i, currents by J_i and sources by B_i. Thus the observed equation has
an additional term `-b Q Delta_D n_i`. This is the exact derivative of
G4 and its heat-matrix convention, not an estimate.

The calculations may first be made with positive smooth observed
populations and finite-energy latent data. A weak application requires
the declared product-chain rule G3 and its approximation/localization
passage, exactly as for the inherited bridge note. This lemma does not
construct that process or infer the chain rule solely from ellipticity.

## G2. Exact overlap geometry

Write n=n0+n1, beta=n1/n, r=beta(1-beta), and

    phi(beta)=Phi(1-beta,beta)
             =r/[beta^k+(1-beta)^k]^(1/k),
    c(beta)=-phi''(beta)
      =(k+1)r^(k-1)/[beta^k+(1-beta)^k]^(2+1/k).       (G5)

Let T_i=partial_i Phi(n0,n1). Then

    T0=beta^(k+1)/[beta^k+(1-beta)^k]^((k+1)/k),
    T1=(1-beta)^(k+1)/[beta^k+(1-beta)^k]^((k+1)/k),
    D T0=beta c D beta,
    D T1=-(1-beta)c D beta.                            (G6)

The conditional original matrices are A_i=m_i/n_i. Define the DIFFERENT
convex combination

    A_eff=[(1-beta)^k A0+beta^k A1]
                              /[beta^k+(1-beta)^k].     (G7)

It still satisfies the same matrix ellipticity bounds. Direct
substitution, with no estimate, gives

    sum_i n_i (D T_i)^T A_i D T_i/T_i
            =(k+1)n c (D beta)^T A_eff D beta.         (G8)

Let

    E=int Phi(n0,n1),
    F_A=int n c (D beta)^T A_eff D beta,
    F_0=int n c |D beta|^2,
    S_T=sum_i int T_i B_i>=0.                          (G9)

Zero population conventions are obtained by limits. The displayed
quantities are finite at a finite regularized stage; the resulting
nonnegative estimates give their legitimate limiting scope.

## G3. Gaussian score remainder for this principal matrix

Let Xi be the directional score of the independent observation Gaussian:

    Xi=-(1/2)L^T C_s^(-1)N,
    kappa_s=||L^T(2C_s)^(-1)L||.

Under the normalized latent feature prior, Xi is a centered Gaussian
independent of that prior, with covariance at most kappa_s I. Define

    s_i=E[Xi | Y,i],  V_i=E[A Xi | Y,i].

Differentiating only the Gaussian gives

    D beta=r(s_1-s_0),  div_D m_i=n_i V_i.               (G10)

One integration by parts shows that the original matrix part of the
Phi action is exactly

    (Q/2) int n c r(V_1-V_0).D beta
      =(Q/2)F_A+(Q/2)int n c r Zeta.D beta,
    Zeta=V_1-V_0-A_eff(s_1-s_0).                       (G11)

This decomposition is allowed to use A_eff rather than the older
reverse-posterior matrix. It retains the same positive matrix as G8,
which is essential for the source completion. Since every matrix in
G11 is bounded by Lambda_*,

    |Zeta|^2<=C Lambda_*^2
          [E(|Xi|^2|Y,0)+E(|Xi|^2|Y,1)].              (G12)

The scalar overlap admits the exact bounds

    c r^2/phi=(k+1)r^k/[beta^k+(1-beta)^k]^2
                                                <=(k+1)/4,
    U0=c r^2/(1-beta)<=(k+1)/4,
    U1=c r^2/beta<=(k+1)/4.                            (G13)

For example, the bound on U0 uses
`[beta^k+(1-beta)^k]^(1/k)>=beta` and
`[beta^k+(1-beta)^k]^2>=4r^k`; the other bound is symmetric.
If M is the total latent feature mass, then

    M E[U_i(Y) on latent colour i]
          =2 int n c r^2 <=[(k+1)/2] E.                (G14)

Here the expectation on the left means the SINGLE random variable
which equals U0 or U1 according to its latent colour, not two
separately normalized priors. Its bound and mean allow the standard
elementary Gaussian weighted-moment inequality

    E[V|Xi|^2]<=C_d kappa_s E[V]log(e/E[V]),  0<=V<=1.

This follows by integrating
`E[V 1_{|Xi|^2>t}]<=min(E[V],C exp(-c t/kappa_s))`.
After rescaling the bounded U in G13, G12--14 imply

    int n c r^2 Zeta^T A_eff^(-1) Zeta
      <=C_(d,k) Lambda_*^2/lambda_*
                          kappa_s E log(eM/E).        (G15)

The zero-risk convention is continuous. A larger unweighted reference
mass may replace M in the logarithm. No fractional power of E appears.

Young's inequality in G11 therefore gives, for every eps>0,

    original matrix action
      >=(Q/2)(1-eps)F_A
        -C_(d,k) Lambda_*^2/(lambda_* eps)
                             Q kappa_s E log(eM/E).    (G16)

## G4. The actual height source pays its complete current

Conditional Cauchy-Schwarz under the SAME observation and the identity

    F'(u)^2/F''(u)=[p/(p+1)]F(u)

give the pointwise/integrated inequality

    |sum_i int D T_i . J_i|
        <=sqrt{ [2Q p/(p+1)] S_T
                   sum_i int n_i (D T_i)^T A_i D T_i/T_i }
        =sqrt{2Q chi S_T F_A},
    chi=p(k+1)/(p+1)=1-delta.                          (G17)

The matrices A_i in this calculation are the actual observed matrix
moments of f_i, exactly those in G7. Replacing them early by Lambda_*
would lose the useful all-contrast parameter range.

Completing the scalar square in S_T yields, for 0<=rho<1,

    S_T+current action
      >=rho S_T - [Q chi/(2(1-rho))]F_A.               (G18)

No unweighted birth mass, Hellinger capacity or source-freezing error
has been introduced. The full actual source is used in its observed
first-variation carrier.

Choose

    rho=delta/4,   eps=delta/4.

Then

    1-eps-chi/(1-rho)
      =(delta/2+delta^2/16)/(1-delta/4)>=delta/2.        (G19)

Combining G16--19, and recalling the exact backward-copy action
`-b Q F_0`, proves

    partial_s E
      >=(Q delta/4)F_A-b Q F_0+(delta/4)S_T
        -C_(d,k) Lambda_*^2/(lambda_* delta)
                                Q kappa_s E log(eM/E). (G20)

In particular, for

    0<b<=delta lambda_*/8,

one obtains the positive original-matrix estimate

    partial_s E
      >=(delta lambda_*/8)Q F_0+(delta/4)S_T
        -C_(d,k) Lambda_*^2/(lambda_* delta)
                                Q kappa_s E log(eM/E). (G21)

All constants have their real dependencies. No small contrast is
assumed, and choosing k<1/p is compatible with p>1.

## G5. Literal clock carrier and scope of the new gain

For the scalar kinetic clock, L=D_r and Gamma is the strictly future
full-phase Gramian. If
`ell=||L^T(b Gamma)^(-1)L||`, Woodbury gives

    kappa_s=(1/2)ell/[1+bQ(1-s)ell],
    int_0^1 Q kappa_s ds=(1/(2b))log(1+bQell).          (G22)

Thus G21 uses the literal mirror-endpoint score carrier from the
inherited matrix theorem, including its factor 1/(2b). The direct
receiver classifier in `duality_height_bridge_endpoint_classifier.md`
applies to the ACTUAL height-bridge risk in G21 under its explicit
native-box, receiver-tail and ordered-limit hypotheses. It does not
require replacing G21's features by pre-current features.

The improvement is the absence of the old unweighted bridge-bracket
debit. Convexity of the full observed height functional separately
controls its finite entrance, at the exact incoming Gaussian heat cost.
The remaining physical rectangle must still match the ORIGINAL height
equation, that incoming heat cost, the full same-clock current history,
and the true coarse/fine/time/exit faces. G21 alone is not that rectangle
and does not imply the unrestricted Hölder theorem.
