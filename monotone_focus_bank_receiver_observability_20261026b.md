# A globally monotone future-focus calibration has a common receiving mean

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: the child derived time-integrated receiver Fourier mixing and the uniform monotone-link brackets. `/root/clock_hessian` supplied the simpler first-mean/Jensen observability step below.
Status: proved specified-field obstruction using the actual original energy. It does not replace global calibration by approximate current-law decoding.

## MFB1. Exact calibration and geometric scope

Fix N, T<=1, focal ages T_j, phases theta_j, and positive frequencies lambda_j. Set

    S_N(r,x,v)=sum_(j=1)^N
           -cos(lambda_j[x-(T_j-r)v]+theta_j).       (MFB1.1)

Assume the bounded field F has the GLOBAL calibration

    F(r,x,v)=Phi_r(S_N(r,x,v)),   0<=Phi_r<=1,       (MFB1.2)

where the links are jointly measurable and nondecreasing in their scalar argument. Nonincreasing links are handled identically. The identity must hold throughout the relevant source AND receiving phase region, not merely with high probability under one current law. No uniform derivative or continuity assumption on the links is needed for the energy statement; if F is a classical solution, its existing regularity is retained.

Choose a fixed smooth probability density H supported in a bounded receiving velocity interval, with integrable Fourier transform `hat H`. This can be chosen strictly inside the target velocity cylinder. Source paths are actual original-kernel kinetic paths, stopped inside a fixed compact phase region, with alive velocities in another fixed bounded interior interval. No new receiving path is launched.

The principal analytic conclusion is a deterministic function c(r) in [0,1] such that

    integral_0^T sup_x |integral H(u)F(r,x,u)du-c(r)|dr
                            <=Epsilon_rec,          (MFB1.3)

with an explicit frequency-dependent error below. This uniform-in-x receiving estimate permits arbitrary dependence of the alive event and source position.

## MFB2. Uniform finite Fourier brackets for all monotone links

Let theta=(theta_1,...,theta_N) be Haar-uniform on the N-torus and put `S(theta)=sum_j -cos theta_j`. Its distribution has no atoms: condition on all angles except theta_1, and use that a cosine takes any specified value on a Haar-null set. Its distribution function is therefore uniformly continuous on its compact support.

For every bracket accuracy kappa>0 there are an integer M and deterministic nonnegative coefficient bounds b_m, indexed by `|m|_infinity<=M`, with finite sum B, such that every nondecreasing `Phi:[-N,N]->[0,1]` admits real trigonometric polynomials P^- and P^+ satisfying

    P^-(theta)<=Phi(S(theta))<=P^+(theta),
    |Haar(P^±)-Haar(Phi(S))|<=kappa,
    |hat P^±(m)|<=b_m,    sum_m b_m<=B.             (MFB2.1)

M and B depend only on N and kappa, not on the link.

Here is a finite construction. Choose a scalar threshold grid fine enough that the Haar probability of every grid interval and its small neighboring enlargement is uniformly small. Monotonicity brackets any link between lower and upper grid step functions; their integral gap is at most the largest interval probability times the total variation of the link, which is at most one. Express these step functions using nonnegative threshold increments of total mass at most one. Replace the FINITELY MANY threshold indicators by continuous lower/upper ramps with small Haar gap. Each ramp composed with S is continuous on the torus, so approximate it uniformly by a real trigonometric polynomial and shift down/up by the approximation tolerance to retain pointwise inequalities. Choose all grid and approximation errors sufficiently small to give kappa. Every resulting link polynomial is a bounded convex combination of this fixed finite polynomial list plus a constant. Taking a common maximum degree and coefficientwise envelope gives M and the summable bounds b_m. The construction uses finitely many evaluations of Phi on the grid; it is therefore measurable for a jointly measurable time-varying family Phi_r.

In particular the coefficient bounds dominate each time-dependent coefficient separately. A bound merely on the coefficient sum at a single time would not by itself justify the time-varying integration used next.

## MFB3. Receiver averaging and its exact Fourier clock

Put

    Lambda_m=sum_j m_j lambda_j,
    B_m=sum_j m_j lambda_j T_j,
    c(r)=Haar[Phi_r(S(theta))].                    (MFB3.1)

For a Fourier mode of either bracket, substituting the receiving phases and integrating in u gives, up to a unit phase factor,

    exp(i Lambda_m x) hat H(B_m-r Lambda_m).         (MFB3.2)

The zero mode is the bracket's Haar mean. Applying the two pointwise brackets therefore gives, UNIFORMLY IN x,

    |integral H(u)F(r,x,u)du-c(r)|
       <=kappa+sum_(m not=0) b_m |hat H(B_m-r Lambda_m)|.             (MFB3.3)

Consequently (MFB1.3) holds with

    Epsilon_rec=kappa T+sum_(m not=0) b_m Kappa_m,
    Kappa_m=integral_0^T |hat H(B_m-r Lambda_m)|dr.  (MFB3.4)

If Lambda_m is nonzero, a scalar change of variables gives

    Kappa_m<=||hat H||_L1/|Lambda_m|.

If Lambda_m=0, its exact value is `T|hat H(B_m)|`; such a mode has not been silently discarded. This finite Fourier criterion is valid for arbitrary focal ages and frequencies.

One simple sufficient separation hypothesis is

    Delta_M=min_(0<|m|_infinity<=M)|sum_j m_j lambda_j|>0,

in which case

    Epsilon_rec<=kappa T+B||hat H||_L1/Delta_M.      (MFB3.5)

For example it suffices to require `lambda_j>2M sum_(i<j)lambda_i` for every j>=2 and a sufficiently large lambda_1. The largest active frequency then gives `|Lambda_m|>=lambda_j/2>=lambda_1/2`. These extra separation and scale requirements may depend on N and kappa. No dimension-free degree bound or assertion for every merely factor-two lacunary array is made.

This argument approximates only the stated class of scalar monotone tests. It does NOT claim TV convergence of the entire N-dimensional phase vector to Haar, which would be false for its finite-dimensional physical graph.

## MFB4. The actual original jump energy pays the resulting label conflict

Take two actual populations using the SAME field F and original kernel, stopped at zeta_i<=T. Write

    m_i(r)=P_i(r<zeta_i),
    d_0=E_0 integral_0^zeta_0 F(r,X_r,V_r)^2 dr,
    d_1=E_1 integral_0^zeta_1 [1-F(r,X_r,V_r)]^2 dr,
    E_i=E_i integral_0^zeta_i Gamma_K F(r,X_r,V_r) dr.

Suppose on a deterministic measurable interval/set J of positive length both survival probabilities satisfy `m_i(r)>=p0>0` almost everywhere. No independence of survival and position is assumed.

The stable lower bound on the fixed bounded source/receiver velocity ranges gives

    integral H(u)|F(r,x,u)-F(r,x,v)|^2 du
                                      <=C Gamma_K F(r,x,v).        (MFB4.1)

Hence the sum of the two RECEIVING squared label losses over J is at most

    2(d_0+d_1)+2C(E_0+E_1).                        (MFB4.2)

On the other hand, Jensen bounds the receiving loss to label i below by the square of its receiving first mean minus i. Both that mean and c(r) lie in [0,1], so replacing the former by c(r) costs at most twice the absolute error in (MFB3.3). Sum the two populations, use their survival lower bounds only now, and integrate:

    receiving loss sum over J
       >=p0 integral_J [c(r)^2+(1-c(r))^2]dr
                              -4 Epsilon_rec
       >=p0 |J|/2-4 Epsilon_rec.                  (MFB4.3)

Combining yields the exact budget

    d_0+d_1+C(E_0+E_1)
                         >=p0 |J|/4-2 Epsilon_rec. (MFB4.4)

For instance, choose kappa and the frequency separation so that `Epsilon_rec<=p0|J|/16`. Then the left side is at least `p0|J|/8`. Thus this globally calibrated future-bank field cannot simultaneously be near opposite endpoint colors on the two populations and have small original energy, once both have positive physical-time survival on the same window.

Every receiver is sampled at the original occupied `(r,X_r)` base. Full original overshoots and stopping remain inside the definitions of d_i and E_i; no changed law, source-record disclosure, or new receiver occupation is substituted.

## MFB5. Exact relation to posterior calibration and the remaining gap

If an actual solution or a chosen posterior version has the GLOBAL scalar monotone form (MFB1.2), the theorem applies directly; no separate receiving-state approximation is needed. Approximate current-law classification by a bank statistic does not imply that form at receiving states. A scalar posterior calibration defined only almost surely under the current law also requires a justified receiving-state version or an absolute-continuity interface before this argument can be applied there.

The earlier FBE inequality retains the correct extra error `A_H=E integral H|F-g_N|^2` when such a global calibration is unavailable. It is not circular to bound receiver discrepancies by the original energy of F, but it would be circular to assume that the bank decoder agrees with F on those receivers merely because it predicts the label on the current law. Rapid departure and recovery provide a concrete reason for the distinction.

The uniform finite Fourier brackets impose an extra scale/separation condition for this general monotone-link theorem. Arbitrary vector-valued calibration, an additional x-dependent link, unrestricted current-law-only posterior descriptions, and the full target remain outside its scope.
