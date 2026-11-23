# The whole averaged Gaussian copy as an old-decision dilation and energy

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **ACD37**.
Status: proved positive-age averaged-copy identities and moment bounds;
independent audit requested. No closing copy domination is asserted.

## 1. Exact antecedents and the law being kept

Read HCC37, `repair_joint_hinge_complete_current_and_raw_optimizer.md`,
exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with independent
audit `652943deb2e74e2d1736b35bb0d978ae25e29c83`; HPE37,
`root_joint_hinge_pair_and_native_endpoints.md`, exact
`988fa0496328671ae425faede1f9ee56f8c767c1`; and SSM37,
`potential_exact_scale_stationarity_and_mass_current.md`, exact
`d2dddc5e529af0267f4aaac800c416ae138533e2`. The full RTO35 and
CFC35 sources, exact `b892602da21bb595d11a16dc13a3cc885e57455c`
and `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, and their matching
audits `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba` and
`bab3fdbc01cd2fff6aec1afaa0cbe7361d289b5b` were read.

The whole future observer is the original capped Poisson observer,
at one fixed positive intensity and own-time cap. The physical law,
its current actual marginal mu and the current height fields are
held fixed while differentiating only the observer distribution.
No row is optimized anew, no receiving prior is substituted, and no
pathwise retained future mark is resized.

The identity is for the unweighted Gaussian kernel. A USP potential
weight would have an additional whole-future profile derivative;
it cannot be included by silently differentiating K alone.

## 2. Fixed terminal coordinates and exact covariance-law scaling

Fix terminal T and write tau=T-t. Use the FIXED terminal free chart

    z=(X_t+(T-t)V_t,V_t),
    L_u w=((T-u)w,w).                                  (D1)

Between physical velocity jumps this coordinate is constant under
free transport. It is the original free chart followed by one fixed
terminal shear. In this chart the observer covariance is

    Gamma_tau=int_(t<u<T, a>0)
       min(a,A_cap(T-u)^(2/sigma)) L_u L_u^T N(du,da).  (D2)

Put beta=sigma/2, r=(T-u)/tau and a=tau^(2/sigma)b.
The time Jacobian tau cancels tau^(-1) from the variance Levy
density. Thus the transformed Poisson field has the same fixed
intensity on (0,1)x(0,infinity). Consequently

    Gamma_tau has law D_tau Sigma D_tau,
    D_tau=diag(tau^(1+1/sigma)I_d,tau^(1/sigma)I_d),
    Sigma=int min(b,A_cap r^(2/sigma))
                        (rI_d,I_d)^T(rI_d,I_d) Ntilde(dr,db). (D3)

The law of Sigma is independent of tau. This is an equality in law
for the FULL observer. It does not say that the actual decreasing
future covariance has a differentiable scaled sample path.

Let

    A=diag((1+1/sigma)I_d,(1/sigma)I_d).

In the coupled scaling representation of D3,

    partial_tau Gamma_tau=(A Gamma_tau+Gamma_tau A)/tau. (D4)

Using a current physical chart while holding its coordinates fixed
would add a transport/shear derivative. D4 is used only in D1.

## 3. Shape moments needed for dominated differentiation

Write the scalar-block normalized covariance as

    Sigma=[[a_0,b_0],[b_0,c_0]] tensor I_d,
    s_0=c_0-b_0^2/a_0>0,
    rho=b_0/sqrt(a_0 s_0).                             (D5)

All positive moments of |rho| are finite at the fixed observer
parameters. Here is a direct version of the CFC argument sufficient
for this claim. On two closed, separated r intervals contained in
(0,1), the cap in D3 is bounded below by a positive constant.
Let S_1,S_2 be the corresponding independent scalar capped-stable
sums, with the cap reduced to that common lower bound. A linear
function r x+v cannot be arbitrarily small on BOTH separated
intervals for a unit vector (x,v). By compactness of that unit
circle this gives

    lambda_min(Sigma)>=c min(S_1,S_2).                 (D6)

For each such capped-stable sum its Laplace transform is at most
C exp(-c lambda^beta) for lambda>=1. The positive Laplace formula
for negative powers therefore gives every inverse moment of S_i.
On the other hand ||Sigma|| has every positive exponential moment,
since its jumps are bounded and its small-jump first moment is
finite. Thus Sigma has all positive norm and inverse-norm moments.
Finally rho^2=c_0/s_0-1 is bounded by a constant times
||Sigma|| ||Sigma^(-1)||, proving the assertion.

These estimates require no moment of the physical prior mu. All
spatial integrability below uses Gaussian source-to-output noise.

## 4. Differentiate the actual value, with its actual old decision

For fixed mu,h let F(Gamma) be HCC's integrated hinge minimum and
theta_Gamma(y) its unique old minimizer. Set

    phi_Gamma(z,y)=sum_i(1-h_i(z)/L-s_i theta_Gamma(y))_+^2.

The Euler equation makes the derivative of theta disappear in the
envelope formula. For e=y-z, Gaussian differentiation using D4 gives

    partial_tau K_(Gamma_tau)(e)
       =(K_(Gamma_tau)(e)/tau)
                         [-tr A+e^T Gamma_tau^(-1)A e]. (D7)

Therefore

    partial_tau F(Gamma_tau)
       =(1/tau)int mu(dz)int K_(Gamma_tau)(e)phi_Gamma(z,y)
                         [-tr A+e^T Gamma_tau^(-1)A e]dy. (D8)

This is a derivative of the OPTIMIZED value. It is not merely the
linear old-decision part of a finite covariance jump.

For completeness, use the terminal-block Gaussian coordinates

    n=e_x/sqrt(a_tau),
    s=(e_v-(b_tau/a_tau)e_x)/sqrt(s_tau),

where a_tau,b_tau,s_tau are the corresponding blocks of Gamma_tau.
Conditional on Sigma and the source, n and s are independent
standard d-dimensional Gaussians. Direct multiplication proves

    e^T Gamma_tau^(-1)A e
       =(1+1/sigma)|n|^2+(1/sigma)|s|^2-rho n.s.       (D9)

The same rho as in D5 occurs: anisotropic scaling cancels from
b_tau/sqrt(a_tau s_tau). In particular

    | -tr A+e^T Gamma_tau^(-1)A e |
                <=C_(d,sigma)(1+|rho|)(1+|n|^2+|s|^2). (D10)

Since 0<=phi<=4, D10 and section 3 dominate the integrated
derivative by C(1+|rho|)/tau. On compact positive-age intervals
this is an integrable bound for one normalized Sigma coupling.
The bounded loss, positive-band unique minimizer, and the ordinary
Gaussian envelope formula thus justify differentiating under the
observer expectation. A source cutoff followed by the Gaussian
noise bound gives the same conclusion for arbitrary probability mu.

The coordinates n,s in D9 are adapted to the TERMINAL covariance
blocks. They are not falsely identified with HAC's current physical
velocity score. Their combined squared norm is the invariant full
whitened Gaussian noise norm.

## 5. Exact identity for the WHOLE averaged removed copy

Let Copy_t F be the actual RTO boundary variance-addition generator
on the value F, including the new minimizing decision for each
receiving covariance. The positive-time Poisson boundary identity is

    partial_t E_N F(Gamma_t^T)=-E_N Copy_t F.           (D11)

In the partial derivative here mu,h remain fixed. Small variance
marks are controlled by the Gaussian L1 difference and the bounded
loss, and large variance marks have finite intensity. HCC's finite
copy identity and CFC's positive-age inverse moment justify D11
through the full observer limit.

Combining D3, D8 and D11 gives the promised old-decision formula

    -E_N Copy_t F
       =-(1/tau)E_N int mu(dz)int K_Gamma(e)phi_Gamma(z,y)
                              [-tr A+e^T Gamma^(-1)A e]dy. (D12)

The favorable finite-copy adaptation in HCC H13 is already INCLUDED
in the left side and therefore in D12. It must not be added again.
D12 replaces the entire averaged covariance-copy term in HCC H15,
not only its old linear kernel increment. This is an averaged law
identity; no analogous equality is asserted at an individual
realized covariance.

The quadratic expression in D12 need not have one sign for each
Sigma or each noise. A and Gamma do not generally commute. The
average covariance-addition current is nonnegative by common
convolution monotonicity, as already shown in HCC.

## 6. An exact old-decision energy form

The following equivalent expression was suggested by
`/root/repository_history`. At fixed positive Gamma define

    M(y)=int K_Gamma(y-z)[1_(p_0>0)+1_(p_1>0)]mu(dz)>0,
    v(y)=-int K_Gamma(y-z)(y-z)[p_0-p_1]mu(dz).         (D13)

The definition of v uses OWN Gaussian noise and does not assume a
global first moment of z. HPE's balance would formally also write
it as int K z(p_0-p_1)dmu. On each output compact the hinge balance
is strictly monotone in theta, so theta is locally Lipschitz. Its
weak derivative, obtained by differentiating the balance, is

    grad_y theta=Gamma^(-1)v/M                       (D14)

almost everywhere. The positive-part chain rule applies almost
everywhere; no second derivative is assigned at a hinge threshold.

The Gaussian dilation is -div_y(Ae K). Integrating by parts in y
and using phi_theta=2(p_1-p_0) and the balance proves

    int mu(dz)int K phi[-tr A+e^T Gamma^(-1)A e]dy
                       =2int (Av).Gamma^(-1)v/M dy.    (D15)

One may first use output cutoffs. The Gaussian own-noise moment
bound below gives integrable majorants for the energy and dilation
terms; bounded loss gives vanishing boundary terms along expanding
cutoffs. Thus D15 requires no phase first moment of mu.

Let F_y=int K phi dmu. Cauchy--Schwarz, with the active indicator,
gives

    |Gamma^(-1/2)v|^2/M
       <=F_y [int K(|n|^2+|s|^2)1_active dmu]/M.       (D16)

Also HPE's A_pair(y)=int Kp_0dmu=int Kp_1dmu satisfies

    4A_pair(y)^2<=M(y)F_y.                            (D17)

The factor F_y/M is between zero and four. Hence the right side
of D16 is an honest bounded Gaussian-noise defect whose total
mass is F(Gamma). In particular it is integrable, which completes
the integration-by-parts justification. Standard elementary
Gaussian entropy splitting yields the fixed-covariance estimate

    |Dilation_Gamma F|
       <=C_(d,sigma)(1+|rho|)
                           F(Gamma) log(C/F(Gamma)),   (D18)

with zero interpreted continuously. To see the last step directly,
split |n|^2+|s|^2 at R: the low part costs R F, while the high
part costs C exp(-cR) because F_y/M<=4; choose R proportional
to log(C/F). D18 is a RISK-scale estimate, not merely an
amplitude-mass estimate. The random factor 1+|rho| remains
correlated with F(Gamma) when the observer is averaged.

## 7. Exact balanced-pair version and limits of the bridge

Let Pi_Gamma be HPE's old balanced pair. Its marginals are
K p_i mu dy. For any source/output function a(z,y),

    int mu(dz)int K sum_i p_i^2 a(z,y)dy
       =int [p_0(z_0,y)a(z_0,y)+p_1(z_1,y)a(z_1,y)]dPi_Gamma. (D19)

Apply this to the actual dilation quadratic in D12. The ENTIRE
averaged copy is thereby written on the same old pair whose
marginals match the retained native source curvature. No receiving
covariance pair has been passed to an old law without an identity.
Since p_i<=2, D10 also gives a crude first-power pair clock with
quadratic full-noise weight and the retained shape factor.

D12, D15 and D19 are equivalent descriptions of the same full
averaged copy, not additional reserves to be summed. D18 alone
does not give a subcritical Osgood clock after averaging. Nor is
the shape factor monotone in covariance merely because F is.
Pricing a quadratic-noise/shape clock by HAC can deteriorate its
absolute tail exponent, and such a tail is not automatically
smaller than a required propagation lower bound.

The bridge resolves an exact law/interface problem: the actual
removed copy, including its changed decision, can be expressed on
the old optimized Gaussian experiment AFTER the true observer
average. It does not yet prove that the physical/source reserve
pays that expression at a rate sufficient to close the target.
