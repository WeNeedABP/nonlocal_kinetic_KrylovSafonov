# All-dimensional full-clock Hessian and diffusion color freezing

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary proof; author checked, separate review requested.
HCF extends to every d>=1 with error C sqrt(H T E), using the SAME actual
solution and original energy. The attached pre-jump color current survives;
no target closure is claimed.

Sources read completely: `full_clock_hessian_color_freezing_20261026b.md`
(HCF), `full_clock_color_replacement_20261026b.md` (FCR), and
`tail_transport_all_dimensions_20261025b.md` (TAD). Actual directional
clock laws are constructed in `directional_actual_clock_lift_20261026b.md`
(DAC). The independent covariance proof is
`stable_kinetic_covariance_inverse_moments_20261026b.md` (SCM).

## DCF1. Copied directional covariance and uniform inverse moments

Write sigma=2alpha in (0,2), m(dtheta)=dtheta/2, and
nu(dq)=c_sigma q^(-1-alpha)dq with the exact TAD/DAC normalization. Let N
be an INDEPENDENT copied PRM of intensity du m(dtheta)nu(dq), and set

    p(u,theta)=(-u theta,theta) in R^(2d),
    C_h=int_(0,h)int_S int_0^infinity q p p^T N(du,dtheta,dq). (DCF1.1)

This is the conditional covariance of the corresponding linear kinetic
Gaussian copy. Its trace is finite almost surely on finite h: small q
have summable expected trace and large q have finite activity. The full
unconditional expected trace is not assumed finite.

For completeness, root's finite-frame argument proves all inverse moments
directly. Choose r_1=1/4, r_2=3/4 and the spanning family
p_(i,k)=(-r_i e_k,e_k), i=1,2, k=1,...,d. For some kappa>0 every unit
xi has |xi dot p_j|>=kappa for some j. Choose disjoint positive-measure
time/direction boxes U_j around the centers such that
|p(u,theta)-p_j|<=kappa/2 on U_j. In d=1 the cap is the positive sphere
atom and the two time intervals are disjoint. In higher dimensions use
small disjoint caps about e_k and small time intervals.

Set S_j=int_(U_j)int q N. These are independent positive alpha-stable
variables, E exp(-t S_j)=exp(-a_j t^alpha), a_j>0. For every unit xi
the selected box gives, ON THE SAME REALIZATION,

    xi^T C_1 xi>=kappa^2 S_j/4>=kappa^2 min_j S_j/4.

Thus lambda_min(C_1)>=kappa^2 min_j S_j/4. For any p>0,

    E S_j^(-p)=Gamma(p)^(-1)
                int_0^infinity t^(p-1)exp(-a_j t^alpha)dt<infinity,

and (min_j S_j)^(-p)<=sum_j S_j^(-p). Consequently C_1 is positive
definite almost surely and E lambda_min(C_1)^(-p)<infinity for EVERY
p>0. SCM also supplies an independent covering proof and stronger tails.

The substitutions u=hr and q=h^(1/alpha)z preserve intensity and give

    C_h =_law h^(1/alpha)D_h C_1 D_h,
    D_h=diag(h I_d,I_d).                                  (DCF1.2)

For a unit velocity direction theta put e_theta=(0,theta) and
A_h(theta)=[e_theta^T C_h^(-1)e_theta]^(-1). Since D_h^(-1)e_theta=e_theta,

    A_h(theta) =_law h^(1/alpha)A_1(theta),
    sup_theta E A_1(theta)^(-p)
                       <=E lambda_min(C_1)^(-p)<infinity. (DCF1.3)

Rotation invariance also makes the distribution independent of theta;
only uniformity is needed. Scaling is a single-h distributional statement,
not a pathwise identification between different horizons.
Sherman--Morrison gives the exact directional precision

    e_theta^T(C_h+rho e_theta e_theta^T)^(-1)e_theta
                                  =1/(rho+A_h(theta)).   (DCF1.4)

## DCF2. Directionwise Gaussian bilinear estimate in phase dimension 2d

Let (Z,kappa,b,c) have any hidden joint law, Z in R^(2d), |kappa|<=K,
|b|,|c|<=1. Independently add G of positive Gaussian covariance Sigma.
Write O=Z+G, p=density(O), m_b=E[b|O], R_b=p Cov(kappa,b|O). HCF1--2
give, for every unit e in R^(2d),

    |2 int R_b partial_ee m_b-2 int R_c partial_ee m_c|
                        <=C K (e^T Sigma^(-1)e)||b-c||_2,
    |int p E[A|O]|partial_e m_b|^2
                 -int p E[A|O]|partial_e m_c|^2|
                        <=C ||A||infinity
                                  (e^T Sigma^(-1)e)||b-c||_2. (DCF2.1)

An orthogonal coordinate change reduces this to HCF's arbitrary-coordinate
statement. Its proof uses only directional Gaussian scores S_1,S_2 with
ES_1^2=ell, ES_1^4=3ell^2, ES_2^2=2ell^2, ell=e^T Sigma^(-1)e. The
posterior derivative and adjoint bounds are consequently unchanged. No
density, moments, derivative, or spatial regularity of the hidden prior
or coefficient is required. Both colors MUST use the SAME hidden
state/coefficient law and SAME observation throughout this application.

## DCF3. The same frozen actual directional jump

Take any actual pre-prior P and a bounded solution color |f|<=1. For
fixed current theta,q freeze the actual directional tail map T at each
hidden prestate. More generally q-dependent maps are allowed if they
have the same derivative bounds and the same exact mixture marginal.
With s=q-rho in (0,q), use DAC's conditional scalar Brownian law and set

    Z_s=(x,v+theta P_rho T(B_s)),
    kappa_s=(P_rho T'(B_s))^2/2,
    zeta_s=E[f(t,x,v+theta T(B_q)) | prestate,B_s],
    f_0=f(t,x,v),
    e_(theta,q)(P)=E|f(t,x,v+theta T(B_q))-f_0|^2.

Here l^2/2<=kappa_s<=L^2/2. Both zeta_s and f_0 stay attached to the
SAME Z_s. Conditional Jensen gives

    ||zeta_s-f_0||_2<=sqrt(e_(theta,q)(P)).                 (DCF3.1)

Condition on the independent copied clock and add independent Gaussian
observation covariance

    Sigma=2a[C_h+rho e_theta e_theta^T],
    e_theta^T Sigma^(-1)e_theta=1/[2a(rho+A_h(theta))],     (DCF3.2)

where a ranges in a fixed compact positive interval below l^2/2. For a
bounded color b on this same hidden law, the actual directional currents
are

    H_s(b)=2 int p Cov(kappa_s,b|O) partial_(e_theta,e_theta)m_b,
    D_s(b)=-2 int p E[kappa_s-a|O]|partial_(e_theta)m_b|^2.

Equations (DCF2.1)--(DCF3.2) show

    |H_s(zeta)-H_s(f_0)|+|D_s(zeta)-D_s(f_0)|
                <=C sqrt(e_(theta,q)(P))/(rho+A_h(theta)). (DCF3.3)

This is an integrated Gaussian estimate. It neither asserts a pointwise
posterior-Hessian bound nor changes the current state or source-dependent
tail map. The actual coefficient is rank one; full positive covariance
comes only from the independent external observation.

## DCF4. All current sizes, all auxiliary horizons, and all directions

Define

    L_(H,theta)(rho)=E_copy int_0^H dh/(rho+A_h(theta)),
    B_(H,theta)(q)=int_0^q L_(H,theta)(rho)d rho
                 =E_copy int_0^H log(1+q/A_h(theta))dh.

Uniform negative moments and scaling give

    L_(H,theta)(rho)<=min(C rho^(alpha-1),H/rho).          (DCF4.1)

For the first bound extend h to infinity, then set
h=rho^alpha A_1(theta)^(-alpha)z^alpha; the remaining integral is
alpha int_0^infinity z^(alpha-1)/(1+z)dz<infinity. The second bound is
pointwise. All constants are uniform in theta.

One also has the sharper integrated bound

    B_(H,theta)(q)<=C H log(1+q^alpha/H).                  (DCF4.2)

Indeed set R=q/H^(1/alpha). Jensen and the uniform first inverse moment
bound reduce B/H to int_0^1 log(1+C R t^(-1/alpha))dt. If R<=1,
substitute t=(C R)^alpha u and extend to infinity, using integrability
of log(1+u^(-1/alpha)); this costs C R^alpha. If R>=1, bound the
integrand by log(1+C R)+|log t|/alpha. These imply (DCF4.2).

Since m(S)=|S^(d-1)|/2 is finite, z=q^alpha/H yields

    int_S m(dtheta)int_0^infinity B_(H,theta)(q)^2 nu(dq)
      <=C H int_0^infinity log^2(1+z)z^(-2)dz<=C H.       (DCF4.3)

The last integral is finite at both ends. No lower auxiliary h cutoff or
lower/upper current q cutoff is needed. Integrate (DCF3.3) in s, h and
the independent copy, then apply Cauchy--Schwarz in the JOINT directional
and current-size measure m(dtheta)nu(dq):

    E_copy int_0^H dh int_S m(dtheta)int nu(dq)int_0^q ds
        [|H_s(zeta)-H_s(f_0)|+|D_s(zeta)-D_s(f_0)|]
      <=C int_S m(dtheta)int B_(H,theta)(q)sqrt(e_(theta,q)(P))nu(dq)
      <=C sqrt(H Gamma_P),                              (DCF4.4)

where exact disintegration, not an angular comparison inequality, gives

    Gamma_P=E_P int_Rd |f(t,x,v+w)-f_0|^2 K(t,x,v,w)dw
            =int_S m(dtheta)int e_(theta,q)(P)nu(dq).     (DCF4.5)

A finite current annulus restricts these estimates and may use its own
restricted actual energy. The independent COPIED clock remains full in
that case. Moreover B_(H,theta)(q)<=C q^alpha, so restriction to current
q<=epsilon costs at most C epsilon^(alpha/2)sqrt(Gamma_P), uniformly in
H, because the restricted square integral is <=C epsilon^alpha. This
controls the color-replacement error only, not the retained current.

## DCF5. Original physical occupation and the precise remaining term

Let actual pre-priors vary arbitrarily in physical time and with causally
revealed histories. At each application the copied clock is independent.
Let tau<=T be an original stopping time and suppose the same solution has
original energy

    E=E_actual int_0^tau Gamma_K(f)(t_r,X_r,V_r)dr.

Conditionally apply (DCF4.4), average, and use Cauchy--Schwarz in physical
time, filling the stopped portion with zero. The complete integrated
absolute difference of BOTH currents is at most

    C sqrt(H T E).                                      (DCF5.1)

For q<=epsilon it is at most C epsilon^(alpha/2)sqrt(T E). A fixed
compact logarithmic amplitude average da/a changes only constants.

No future actual clock is inserted into physical-time compensation. The
full copied clock is independent observation noise. DAC's optional
whole-clock conditioning for velocity construction cannot suppress actual
solution-color seams in a physical-time martingale identity.

After replacement the surviving expression is exactly

    -2 int p E[kappa_s-a|O]|partial_(e_theta)E[f_0|O]|^2
       +2 int p Cov(kappa_s,f_0|O)
                         partial_(e_theta,e_theta)E[f_0|O]. (DCF5.2)

The label f_0 is constant during the current frozen interpolation but
varies with hidden prestate; that prestate also controls the current map
and location. Equation (DCF5.1) does not bound (DCF5.2), compare different
evolving priors, pay copied-clock omitted charge or exit entropy, freeze
to an initial population label, or prove spatial occupation. The full
target is still open. The gain is the actual all-dimensional full-clock
replacement by attached pre-jump color in both currents, with the original
energy cost C sqrt(H T E) and no modified kernel.
