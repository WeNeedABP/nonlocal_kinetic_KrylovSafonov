# Exact scale stationarity and the averaged potential-kernel mass current

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **SSM37**.
Status: proved covariance/potential scaling and averaged mass identities;
independent audit requested. No sign for the decision-loss-weighted
kernel current is inferred from a scalar mass identity.

## 1. Exact sources, fixed parameters and scope

This is an explicit source for the scaling observation used in MPC37,
`repair_weighted_kernel_mass_and_posterior_centering.md`, frozen blob
`e8299bb2a6dc4b3708f2b682b69129f0a5ad5ee1`. The proof here uses only:

- RTO35, `b892602da21bb595d11a16dc13a3cc885e57455c`, and CFC35,
  `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`;
- GSC37, `ce1767a307c609feac6bdcec4697eb7304b337fa`, with audit
  `d8ad894ad275ba2a946f26cacf4f71138077be3b`;
- USP37, `066544f4eded3babe505acc900ebde741d4d5edb`, with audit
  `b8c49ba7be0d5e64522b74b7d201182e1478298c`;
- TPD26, `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, whose explicit
  Student barrier is used below.

The full sources were read. The complete kernel-current convention is
that in USP and WCC37: Gaussian covariance evolution is represented by
the literal boundary variance copy, while the separate ordinary time
derivative acts on the potential with the realized future field held
fixed. It must not differentiate the covariance a second time.

Fix the original sigma in (0,2), the actual row bounds, the positive
observer intensity, its own-time cap constant A_cap, the Student
parameters and the multiplier gamma>=0. They are structural constants,
chosen before the actual law. In particular neither the intensity nor
the cap is sent to zero as H or R changes. The potential is universal
over the declared row interval and independent of the actual prior and
of its feedback. The assertions are about the full observer, after
finite implementation truncations have been removed in the stated
identities. A fixed physical variance truncation alone need not respect
the scaling.

## 2. Transform the entire future Poisson field

Use free coordinates e=(e_x,e_v), with physical mark map

    L_u w=(-u w,w),
    R_t(e_x,e_v)=(e_x+t e_v,e_v),
    D_h=diag(h^(1+1/sigma) I_d,h^(1/sigma) I_d), h=T-t.

Thus R_t has determinant one and gives current physical relative
coordinates. The future covariance is

    Gamma_t^T=int_(u in (t,T),a>0)
          min(a,A_cap(T-u)^(2/sigma)) L_u L_u^T N(du,da). (S1)

The intensity of N is a fixed structural multiple of
`du a^(-1-sigma/2)da`. Set

    u=t+h v, a=h^(2/sigma)b, 0<v<1.                       (S2)

The image point measure Ntilde has EXACTLY the same fixed intensity
on (0,1)x(0,infinity): the time Jacobian h cancels the factor
`h^(-1)` from the variance Levy density. Moreover

    D_h^(-1) R_t L_(t+h v) h^(1/sigma)=(-v I_d,I_d)^T.

Consequently

    Sigma_0^1(Ntilde)=D_h^(-1)R_t Gamma_t^T R_t^T D_h^(-1)
      =int min(b,A_cap(1-v)^(2/sigma))
                      (-v I_d,I_d)^T(-v I_d,I_d) Ntilde(dv,db). (S3)

This transforms the WHOLE tail, not only the one-time covariance.
Every later tail (u,T) becomes (v,1) within the same Ntilde. Hence
all correlations between the present covariance, future covariances
and the potential are retained.

Write the exact score parameters at u as
`kappa_u=(T-u)^(-1/sigma)sqrt(g_u)` and `c_u>=1`, as in GSC.
The normalized parameters computed from Ntilde satisfy

    g_u=gtilde_v, c_u=ctilde_v,
    kappa_u=h^(-1/sigma) kappatilde_v,
    A_u=c_u/(T-u)=h^(-1) Atilde_v.                       (S4)

Here kappatilde_v uses remaining normalized age 1-v. These are
pathwise identities under S2, not independent resamplings at each v.

## 3. Exact homogeneity of the Student potential

TPD's Student barrier, with its fixed row normalization absorbed in
the clock, is of the form

    W_rho(ell,z)=C rho^b (Lambda ell+rho^sigma)^(-b/sigma)
       F(z/[R(Lambda ell+rho^sigma)^(1/sigma)]).

Its constants and b>0 are fixed. Therefore, for every h>0,

    W_(h^(1/sigma)rho)(h ell,h^(1/sigma)z)=W_rho(ell,z). (S5)

USP uses

    Pi_u e=A_u e_x+(1+A_u u)e_v,
    ell_(t,u)=int_t^u [1+A_u(u-s)]^sigma ds,
    B_(u,N)(t,e)=C_r sum_(j>=0)2^(-rj)
             W_(2^j/kappa_u)(ell_(t,u),Pi_u e).

For e=R_t^(-1)D_h E, E=(X,V), direct substitution in S4 gives

    Pi_u e=h^(1/sigma)[Atilde_v X+(1+Atilde_v v)V],
    ell_(t,u)=h int_0^v[1+Atilde_v(v-s)]^sigma ds.         (S6)

Together with S5 and the scaling of kappa_u, this proves

    B_(u,N)(t,R_t^(-1)D_h E)=B_(v,Ntilde)(0,E).           (S7)

For the cutoff potential, put delta=epsilon/h and interpret the
integral as zero if delta>=1. Since `kappa_u^sigma du` is unchanged
by S2, USP's complete nonnegative integral obeys

    P_N^epsilon(t,R_t^(-1)D_h E)
                    =P_Ntilde^delta(0,E;terminal 1).     (S8)

The same equality holds at epsilon=0 by monotone convergence. USP's
majorant is finite almost surely at each fixed t, so this limit is a
finite potential at EVERY E outside one common null event for that t.
No pointwise-in-time stationary sample path is being asserted.

The drift shear R_t in S6 is essential. Replacing free coordinates by
fixed physical coordinates without this shear would give the wrong
projection and would not prove S8.

## 4. Law of the mass and the finite-cutoff sign

Set

    m_N^epsilon(t)=int K_(Gamma_t^T)(e)
                                    exp(-gamma P_N^epsilon(t,e))de.

Change variables by e=R_t^(-1)D_h E. The Gaussian density Jacobian
cancels exactly. Equations S3 and S8 give the pathwise representation

    m_N^epsilon(t)=int K_(Sigma_0^1(Ntilde))(E)
                      exp(-gamma P_Ntilde^delta(0,E;1))dE. (S9)

The law of its entire right side depends on t,T,epsilon ONLY through
delta=epsilon/(T-t). In particular the zero-cutoff mass has a fixed
law on (0,1], independent of the terminal age. Thus

    E_N m_N^0(t)=mbar_gamma,       0<mbar_gamma<=1.        (S10)

The positive lower bound `mbar_gamma>=exp(-C gamma)` follows already
from USP. EAM's exponential-moment upgrade is not needed for S9--S10.

Use one normalized point measure Ntilde for all delta. Increasing
delta deletes a terminal interval of the nonnegative potential
integral; the current covariance Sigma_0^1 is unchanged. Therefore
the random right side of S9 is nondecreasing in delta. With

    f_gamma(delta)=E of the right side of S9,

we have

    E m_N^epsilon(t)=f_gamma(epsilon/(T-t)),
    f_gamma is nondecreasing, f_gamma(0)=mbar_gamma,
    f_gamma(delta)=1 for delta>=1.                       (S11)

For a fixed positive epsilon, the averaged mass is consequently
nondecreasing in calendar time t. Its distributional derivative is a
nonnegative locally finite measure. The zero-cutoff averaged mass
has ZERO distributional derivative. Neither assertion requires
differentiating a stationary normalized field sample path.

## 5. Quantitative cutoff removal on every positive-age band

Let delta_0=b_0/sigma>0 be USP's fixed soft exponent. If epsilon<=h/2,
its U9 late-integral bound, applied only to u in (T-epsilon,T), gives

    E sup_e[P_N^0(t,e)-P_N^epsilon(t,e)]
      <=C int_(T-epsilon)^T (T-u)^(-1+delta_0)
                   (u-t)^(-delta_0) E[g_u^((sigma-b_0)/2)]du
      <=C (epsilon/h)^delta_0.                          (S12)

The fixed inverse covariance moment is finite by CFC; no independence
between different u is used. Since `|exp(-gamma x)-exp(-gamma y)|`
is at most `gamma |x-y|` for nonnegative x,y, S12 implies

    0<=E[m_N^epsilon(t)-m_N^0(t)]
                         <=C_gamma(epsilon/h)^delta_0.  (S13)

Thus the means converge uniformly on every compact positive-age
band. Their distributional mass-current measures converge to zero
there. This is the precise cutoff-removal statement; it is not a
claim that pointwise time derivatives converge.

## 6. What this cancels in the complete current

At the regularized finite stages let

    G_(q,N)(t,z,y)=K_Gamma partial_t w_N
                      +L_(q,z)(K_Gamma w_N)-w_N C_t K_Gamma,
    w_N=exp(-gamma P_N^epsilon).

Here C_t is the TRUE boundary variance-addition generator, with the
fixed own-time cap. USP's boundary invariance leaves w_N unchanged
at that current variance mark. Integrating over y removes the full
physical stable generator, since its source row q(z,w) is held fixed
during this output integration. All receiving marks are retained:

    int G_(q,N)(t,z,y)dy
       =int K_Gamma partial_t w_Ndy-int w_N C_t K_Gammady
       =:M_N^epsilon(t).                                (S14)

In particular this quantity is independent of z and of the actual
source row. The independent-boundary covariance calculation then
gives, distributionally after averaging,

    E_N M_N^epsilon(t)=D_t E_N m_N^epsilon(t).             (S15)

At a smooth finite stage S15 is the ordinary derivative identity.
For the full observer it may equivalently be defined and passed by
testing in time; bounded masses and the preceding convergence suffice
for the stated scalar identity. No absolute convergence of an
age-zero, unintegrated decision current is inferred from it.

For a source-only multiplier b(t,z) independent of N, the corresponding
averaged loss term is exactly `int b(t,z)mu_t(dz)` times S15 whenever
the complete current is legitimately tested. At zero cutoff it
vanishes; at positive cutoff it is favorable if b>=0. The original
actual prior can be used here because it is independent of the
realized observer. It need not be spatially homogeneous or passive.

An Euler decision theta_N(y), a posterior r_N(y), or their sourcewise
output averages depend on N. S15 therefore does NOT cancel a product
of M_N with such an observer-dependent multiplier. Nor does a
mass-zero signed kernel have zero pairing with an order-one decision
loss. The remaining mixed receiving and actual copy terms in WCC
and QRC survive. The result here is an exact scaling and centering
resource, not a proof of the current inequality needed for closure.
