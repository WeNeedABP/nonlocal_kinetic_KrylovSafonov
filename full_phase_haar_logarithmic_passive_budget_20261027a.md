# Full phase Haar priors have a logarithmic passive budget

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary theorem; independent reconstruction requested.

This extends UPL from a spatial Haar prior with constant velocity to a
Haar prior in **all phase coordinates**. Both copied observation
coordinates are wrapped modulo the phase torus. It is a frozen posterior
experiment, not an assertion that an actual kinetic law becomes Haar,
and not an estimate for an arbitrary evolving prior. In particular,
periodicizing velocity here is part of the observation experiment and
is not a replacement for the original kinetic equation on R^d velocities.

Inputs read: UPL,
`uniform_periodic_logarithmic_passive_budget_20261027a.md`
(`0d08e9ffa64c863b78fb876172272f80c0609961`); its independent audit;
CDL, `comparable_density_logarithmic_passive_budget_20261027a.md`
(`9b5fc3d3dc738b07d2bb2d4dedd14813823c841c`); and the full SCM proof,
`stable_kinetic_covariance_inverse_moments_20261026b.md`
(`7f24f574abc657cc00cd179d038bf82a651df40f`). The new calculation is a
kinetic Fourier square function; it does not require the covariance
family at different horizons to form a heat semigroup.

## FPH1. Exact experiment and statement

Let d>=1, 0<sigma<2, and let a vary over a fixed compact interval
[a_0,a_1] in (0,infinity). Write nu(dq)=c_(sigma/2)
q^(-1-sigma/2)dq. Let Z=(Y,V) be Haar-uniform on T^(2d), independently
of the copied SCM covariance C_h, and let its color be F(Z) in [0,1].
For each hidden z, direction theta in S^(d-1), and current size q, the
current velocity jump is theta T_(q,z,theta)(B_q), where B_q is centered
normal of variance q. The maps are jointly measurable, odd, increasing,
and satisfy 0<ell<=T'<=L almost everywhere with fixed bounds.

The pre-observation is O=Z+G modulo T^(2d), where G is centered normal
of covariance 2a C_h. The post-observation replaces O by
O+(0,theta T_(q,Z,theta)(B_q)), using the **same original pre-posterior**
m(o)=E[F(Z)|O=o]. Define

    T_(q,theta)=E[2F(Z)(m(O_post)-m(O))
                                -(m(O_post)^2-m(O)^2)].

Let V_F=||F-mean F||_2^2, with normalized Haar measure, and define

    R_(k,l)=max(|l|, |k|^(1/(1+sigma))),
    L_kin(F)=sum_((k,l)!=0) log(2+R_(k,l)^2)|F_hat(k,l)|^2.

Then

    E_copy integral_(h>0) dh integral_(q>0) nu(dq)
       integral_(S^(d-1)) dtheta/2 integral_(a_0)^(a_1) da/a
                                |T_(q,theta)|
          <= C [V_F+sqrt(V_F L_kin(F))].                 (FPH1.1)

The constant depends only on the displayed structural parameters and
clock normalization. All current sizes and all copied horizons are
included, with the absolute value taken before integrating current
channels. A finite right side proves absolute integrability.

If, at equal physical time,

    |F(x,v)-F(y,w)|
        <= H (dist_T(v,w)+dist_T(x,y)^(1/(1+sigma)))^eta,
        0<eta<=1,

then, for V_F>0,

    budget <= C V_F [1+
                  sqrt((1+log_+(H/sqrt(V_F)))/eta)].      (FPH1.2)

For V_F=0 all currents vanish. No regularity of the current map in the
hidden state z is assumed.

## FPH2. Haar posterior and the stable current envelope

Fix one positive covariance C_h and a. The wrapped observation density
is identically one. With P_G denoting the torus Gaussian multiplier
exp(-n^T G n),

    m=P_(a C_h)F,
    E_h=V_F-||m-mean F||_2^2.

At a fixed current channel q,theta the scalar mark density r_z(j) is
even and, by its bi-Lipschitz change of variables,

    r_z(j)<=g_q(j):=(ell sqrt(2pi q))^(-1)
                                  exp(-j^2/(2L^2 q)).

Put a_j=P_(a C_h)r_.(j) and
c_j=P_(a C_h)(F r_.(j))-m a_j. Then a_j<=g_q and
||c_j||_2<=g_q(j) sqrt(E_h). The exact quadratic identity, with
Delta_w m(z)=m(z+(0,w))-m(z), gives

    T_(q,theta)=-integral a_j |Delta_(theta j)m|^2
                +integral c_j delta_(theta j)^2 m.       (FPH2.1)

All integrals here include z and j. The second term follows by using
evenness in j on the original cross term 2c_j Delta_(theta j)m.
Define

    D_v(g)=integral_R^d ||Delta_w g||_2^2 |w|^(-d-sigma)dw,
    Phi_v(g)=integral_R^d ||delta_w^2 g||_2 |w|^(-d-sigma)dw.

Integrating the Gaussian envelope in q and then polar directions,
with the full current-size range retained, yields

    integral nu(dq) dtheta/2 |T_(q,theta)|
                       <= C [D_v(m)+sqrt(E_h) Phi_v(m)]. (FPH2.2)

This is the same elementary conditional covariance identity as UPL2,
now on the full phase torus. It does not require a Schur-complement
statistic, because the whole observation density is Haar.

## FPH3. Fixed-covariance kinetic scaling and the energy term

SCM gives the marginal-in-horizon identity in law

    C_h =_law h^(2/sigma) D_h C D_h,
    D_h=diag(h I_d,I_d),

where C has the unit-horizon copied law. Nonnegativity and Tonelli allow
this marginal scaling in the absolute budget; no pathwise identity for
one unchanged clock is asserted.

Fix C,a, and write b_0=a lambda_min(C), b_1=a||C||. The Fourier exponent
of m_h=P_(a h^(2/sigma)D_h C D_h)F is

    Q_(k,l)(h)=a h^(2/sigma) (h k,l)^T C (h k,l),

so

    b_0 [h^(2+2/sigma)|k|^2+h^(2/sigma)|l|^2]
       <=Q_(k,l)(h)
       <=b_1 [h^(2+2/sigma)|k|^2+h^(2/sigma)|l|^2].       (FPH3.1)

Parseval and the velocity stable multiplier give

    integral_0^infinity D_v(m_h)dh
      =C_sigma sum_(k,l) |l|^sigma |F_hat(k,l)|^2
                               integral_0^infinity exp(-2Q_(k,l)(h))dh
      <=C_sigma b_0^(-sigma/2) V_F.                      (FPH3.2)

Terms with l=0 contribute zero, and for l!=0 the lower velocity part
of (FPH3.1) suffices for the last integral. Thus no division by a zero
velocity frequency has been made.

## FPH4. A kinetic Fourier square function

Set

    f(t)=min(t^(2/sigma),t^(2+2/sigma)),
    L_0=max(b_0^(-sigma/2),b_0^(-sigma/(2(1+sigma)))).

For every t>0,

    b_0 f(L_0 t)>=f(t).                                  (FPH4.1)

Indeed f(Lt)>=min(L^(2/sigma),L^(2+2/sigma))f(t), and the
chosen L_0 makes b_0 times that minimum equal to one. Decompose the
nonconstant Fourier modes into orthogonal blocks F_j with
2^j<=R_(k,l)<2^(j+1), j>=0. The integer lattice ensures R>=1 on all
nonzero modes. Equations (FPH3.1) and (FPH4.1) show

    Q_(k,l)(h)>=f(h 2^(sigma j)/L_0)

on the j-th block, after harmless constants if endpoints are changed.
Also |l|<=2^(j+1), hence

    ||delta_w^2 m_(h,j)||_2
       <=C min(2^(2j)|w|^2,1)
            exp(-c f(h 2^(sigma j)/L_0)) ||F_j||_2.

Radial integration gives

    Phi_v(m_h)<=C sum_(j>=0) 2^(sigma j)
            exp(-c f(h 2^(sigma j)/L_0)) ||F_j||_2.        (FPH4.2)

First work with finitely many modes. Substitute h=L_0 s in the square
of this series. For j<=k, substitute y=s 2^(sigma k) and discard the
other exponential. The coefficient integrated against s(1+s)ds is
at most

    2^(-sigma(k-j)) integral_0^infinity
                           y(1+y) exp(-c f(y))dy.

The integral is finite and the geometric convolution kernel is
summable. Therefore

    integral_0^infinity h(1+h/L_0) Phi_v(m_h)^2 dh
                                          <=C L_0^2 V_F. (FPH4.3)

Finite Fourier approximation and Fatou give the same bound for F in
L^2. In particular this is a square function over the full range of
kinetic copied horizons; it never differentiates C_h in h and does not
assume that the matrices C_h are pathwise increasing under this scaling.

By Cauchy--Schwarz, the covariance term of (FPH2.2) is bounded by

    C L_0 sqrt(V_F J_C),
    J_C=integral_0^infinity E_h/[h(1+h/L_0)]dh.           (FPH4.4)

## FPH5. The logarithmic color norm and the Holder alternative

Parseval gives

    E_h=sum_(k,l)!=0 (1-exp(-2Q_(k,l)(h)))|F_hat(k,l)|^2.

Put h=L_0 s. For 0<s<1, (FPH3.1) bounds Q by

    A_(k,l) s^(2/sigma),
    A_(k,l)=b_1 max(L_0^(2/sigma),L_0^(2+2/sigma))
                                              (|k|^2+|l|^2).

Using 1-exp(-2Q)<=min(1,2Q), splitting the s integral at the point
where A s^(2/sigma)=1, and using the integrable weight on s>1, gives

    J_C<=C [L_kin(F)+V_F
                          (1+log_+ b_1+|log b_0|)].      (FPH5.1)

Here log(2+|k|^2+|l|^2)<=C_sigma log(2+R_(k,l)^2), and
|log L_0|<=C_sigma |log b_0|. If A<1 the same scalar integral is
bounded by a constant, so this calculation needs no lower bound on A.

Alternatively the Haar Gaussian increment identity and the stated
kinetic Holder modulus yield

    E_h<=min(V_F, C_d H^2
                    [b_1^eta+b_1^(eta/(1+sigma))] h^(2eta/sigma)).

The Gaussian moment constants are uniform for 0<eta<=1. Integrating
this minimum as above gives

    J_C<=C V_F [(1+log_+(H/sqrt(V_F)))/eta
                              +1+log_+ b_1+|log b_0|].  (FPH5.2)

This proof of the Holder consequence avoids a pointwise estimate on
individual Fourier coefficients. It also keeps the amplitude V_F,
which is useful when the color is almost constant.

## FPH6. Averaging the copied covariance and scope

Since L_0<=1+b_0^(-sigma/2), the fixed-C estimate from (FPH3.2),
(FPH4.4), and (FPH5.1) or (FPH5.2) needs only inverse moments of
lambda_min(C), together with logarithmic moments of ||C|| and of
lambda_min(C). SCM supplies every inverse moment and every logarithmic
trace moment. Cauchy--Schwarz handles their products. The compact a
interval is harmless. This proves (FPH1.1) and (FPH1.2).

No positive moment at or above the stable index is used. The full
covariance may be badly conditioned; its upper eigenvalue enters only
logarithmically, while all polynomial costs use the lower eigenvalue.
The state-dependent current is still evaluated using the original
pre-posterior, and its adaptive dependence has not been dropped.

Together with UPL and CDL, this identifies three rigorous favorable
frozen-prior geometries: spatial Haar with fixed velocity, comparable
spatial densities with fixed velocity, and full phase Haar. Extending
the present full phase result to merely comparable phase densities
would require a normalized, anisotropic Gaussian square function; the
scalar heat-semigroup argument of CDL cannot simply be reused because
h -> h^(2/sigma)D_h C D_h need not have positive matrix derivative.
None of these statements by itself supplies the unproved common-mass
lower bound for the actual CSO residual occupations.
