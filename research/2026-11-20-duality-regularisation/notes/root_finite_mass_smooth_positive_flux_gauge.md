# A finite-mass positive flux with uniform receiver Besov regularity

Date: 20 November 2026. Author: /root.
Identifier: **SFG34**.
Status: all-dimension, all-order auxiliary factorization and receiver
regularity estimate, submitted for independent review. The original
kinetic mass and its observed flux remain different quantities.

Inputs read completely: PMP5, **acee395e411e60a62718f520ee30ed6fba4bf6bd**,
already proves a finite positive matrix potential in all dimensions/orders;
PMG34, **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**; and the receiver
derivative calculation RFD34, **23960b06970d64b9cfc76a75f115405c27a212d2**,
independently audited at **d776054e70acd947a61e53668aae8e465498df68**.
The gain is a finite common observation with quantitative receiver
derivatives and translations in the explicit PMG gauge. Positive
factorization itself is inherited, not a new range extension.

## 1. A soft variance split preserves the complete physical row

Fix d>=1, 0<sigma=2a<2, and an even measurable full row
lambda<=k<=Lambda. Let gamma_theta have covariance theta I and
normalize c_(d,a) by its stable Gaussian mixture. For R>0 put

    chi_R(theta)=(1+theta/R^2)^(-4).

The physical generator splits EXACTLY as L_k=L_(k,R)+L_(k,tail),
with the two nonnegative jump kernels

    K_(k,R)(w)=c_(d,a) k(w)int_0^infinity
                    chi_R(theta)theta^(-1-a)gamma_theta(w)dtheta,
    K_(k,tail)(w)=c_(d,a) k(w)int_0^infinity
                [1-chi_R(theta)]theta^(-1-a)gamma_theta(w)dtheta. (SFG1)

The second is a genuine finite-rate channel:

    int K_(k,tail)(w)dw<=C R^(-sigma).              (SFG2)

Indeed 1-(1+t)^(-4)<=min(4t,1), integrable against t^(-1-a).
Nothing is discarded or replaced by a different physical row.

Define the universal positive scalar kernels

    R_(a,R)(q,xi)=int_0^infinity
       chi_R(q+ell)(q+ell)^(-1-a)gamma_ell(xi)dell,
    J_R(v)=int_0^infinity R_(a,R)(q,v)dq,
    Z_R=int J_R(v)dv
          =R^(2-sigma) Beta(1-a,3+a),
    Psi_R=J_R/Z_R.                                 (SFG3)

Tonelli and theta=q+ell prove the mass formula. Thus Psi_R is an
even probability observation. It scales as R^(-d)Psi_1(v/R), has
mean zero and covariance c_a' R^2 I. The covariance constant is
one half the ratio Beta(2-a,2+a)/Beta(1-a,3+a).
Fourth and sixth moments are finite as well.

## 2. One positive common scalar observation in every dimension

Use the full-row heat mean maps from RFD:

    h_q=P_q k,       V_q=Id+q grad log h_q,
    J_q=DV_q,       xi_q=V_q^(-1),
    B_q(v)=h_q(xi_q(v))J_q(xi_q(v))^2/det J_q(xi_q(v)).

The covariance bounds for J_q and its global bi-Lipschitz inverse
are uniform. Define

    N_(k,R)(v)=c_(d,a)int_0^infinity
                          R_(a,R)(q,xi_q(v))B_q(v)dq. (SFG4)

For every fixed structural c_0>0, R_(a,R)(q,c_0 v) and R_(a,R)(q,v)
are uniformly comparable, independently of q,R,v. Change ell to
c_0^2 ell: both (q+c_0^2 ell)/(q+ell) and
[1+(q+c_0^2 ell)/R^2]/[1+(q+ell)/R^2] have fixed positive upper
and lower bounds. Gaussian rescaling supplies another fixed power.
Radial monotonicity and c|v|<=|xi_q(v)|<=C|v| give

    c_*J_R(v)I<=N_(k,R)(v)<=C_*J_R(v)I.            (SFG5)

This matrix kernel is integrable in EVERY d and sigma. The exact
finite-mass operator identity is

    L_k phi(v_0)=(1/2)int N_(k,R)(w):D^2phi(v_0+w)dw
                                        +L_(k,tail)phi(v_0). (SFG6)

Multiply the actual PMG Itô identity at variance theta by
c_(d,a)chi_R(theta)theta^(-1-a)dtheta. SFG3 justifies absolute
Fubini for bounded Hessians; bounded phi handles the tail. There is
no Riesz coarse-scale divergence even in d=1,sigma<=1.

## 3. Scalar profile and source-compatible pointwise weights

Integrating q first gives

    J_R(v)=int_0^infinity W_R(ell)gamma_ell(v)dell,
    W_R(ell)=int_ell^infinity chi_R(theta)theta^(-1-a)dtheta
                    comparable to ell^(-a)(1+ell/R^2)^(-4). (SFG7)

For the upper bound use monotonicity of chi_R; for the lower bound
restrict theta to [ell,2ell]. Splitting ell at |v|^2 and R^2
then gives, with r=|v| and two-sided structural comparisons,

    J_R(v) comparable to
      r^(2-d-sigma),                    r<=R, d+sigma>2;
      1+log(R/r),                       r<=R, d+sigma=2;
      R^(2-d-sigma),                    r<=R, d+sigma<2;
      R^8 r^(-d-sigma-6),               r>=R.       (SFG8)

The critical and subcritical cases occur only for d=1. The critical
expression has zero scaling degree. Values at v=0 are immaterial.

In every case,

    J_R(v)<=C R^2 |v|^(-d-sigma).                  (SFG9)

For r<=R above criticality this is r^2<=R^2. At criticality use
r^2[1+log(R/r)]<=C R^2. Below criticality use
R^(2-d-sigma) r^(d+sigma)<=R^2. For r>=R the ratio is R^8 r^(-6).

## 4. Receiver derivatives retain the soft tail factor

The RFD fixed-q estimates are unchanged:
|D^j B_q|<=C_j q^(-j/2) for j=0,1,2, and inverse-map derivatives
have their stated Gaussian scales. Its resolvent derivative estimates
gain chi_R(r^2) on any annulus comparable to r.

For q>=r^2 use chi_R(q+ell)<=chi_R(r^2). For q<=r^2 use

    chi_R(ell)/chi_R(r^2)<=max(1,(r^2/ell)^4),

and absorb this fixed polynomial into exp(-c r^2/ell), retaining a
Gaussian with a slightly larger variance. The same operation works
for its first two derivatives. Thus the q-split proof of RFD12--14
gives, in all dimensions and orders,

    N_(k,R) is C^1 off zero,
    |D N_(k,R)(v)|<=C r^(1-d-sigma)chi_R(r^2),     (SFG10)

and, for 0<|h|<=r/4,

    |D N_(k,R)(v+h)-D N_(k,R)(v)|
      <=C |h|r^(-d-sigma)chi_R(r^2)
                                    [1+log(r/|h|)]. (SFG11)

The derivative q integral converges even in the low-dimensional cases
where the untempered potential diverges. SFG8 and SFG10 imply

    |D N_(k,R)(v)|^2 |v|^(d+sigma)<=C J_R(v).      (SFG12)

For r>=R the left side is at most
C r^(2-d-sigma)chi_R(r^2)^2, while J_R has only one tail factor.
For r<=R use the three small-r cases in SFG8. No derivative of k
is taken.

## 5. Quantitative receiver translations of the complete matrix flux

Put beta=2-sigma in (0,2). For every row and every h,

    ||N_(k,R)(.+h)-2N_(k,R)+N_(k,R)(.-h)||_(L1)
                           <=C min(R^beta,|h|^beta). (SFG13)

L1 uses any fixed matrix norm. For |h|>=R use SFG5 and total mass.
For |h|<R, outside |v|<=8|h| integrate SFG11 along the segment
to get C|h|^2 r^(-d-sigma)chi_R(r^2)[1+log(r/|h|)].
Its spatial integral is at most C|h|^(2-sigma), because
int_1^infinity u^(-1-sigma)(1+log u)du is finite.

Inside that ball, if d+sigma>2 the integrable size in SFG8 gives
C|h|^beta. At d+sigma=2, necessarily d=1,sigma=1, subtract the
common constant matrix N_(k,R)(16|h|) from all three terms.
Evenness and SFG10 bound the remaining local differences by
C[1+|log(|v|/|h|)|], whose integral is O(|h|).
If d+sigma<2, necessarily d=1,sigma<1, N_(k,R) is continuous at
zero and SFG10 gives

    |N_(k,R)(v)-N_(k,R)(0)|<=C|v|^(1-sigma).

Subtract that common constant instead. The local integral is
O(|h|^(2-sigma)). This proves SFG13, with no extra critical logarithm
in the second difference.

For |h|<=R there are also the first-difference bounds

    ||N_(k,R)(.+h)-N_(k,R)||_(L1) <=
       C R^(1-sigma)|h|,                   sigma<1;
       C |h|[1+log(R/|h|)],                sigma=1;
       C |h|^(2-sigma),                    sigma>1. (SFG14)

Use the same ball split and integrate SFG10 outside it. For sigma<1
the full gradient has L1 norm at most C R^(1-sigma), proving that
case directly. Consequently the normalized matrix kernels have a
uniform B^(2-sigma)_(1,infinity) second-difference seminorm at most
C R^(-(2-sigma)).

For an ACTUAL source measure with its own measurable row k_z put

    F_R(v)=int N_(k_z,R)(v-v_0)mu(dz),
    rho_R(v)=int J_R(v-v_0)mu(dz).

These are receiving-velocity densities, still possibly measures in
the base (t,x), and c rho_R I<=F_R<=C rho_R I.
Minkowski/Tonelli transfers SFG13--14 to F_R, multiplying the right
sides by the actual source mass. This is uniform receiver-velocity
translation regularity of the finite matrix flux, not a density
assertion for mu or compactness in the unsmoothed base variables.

## 6. Matched zeroth and gradient commutators

Let the original source kernel be K_z(w)=k_z(w)|w|^(-d-sigma).
For a bounded classical receiver function g define

    S_g(v)=int K_z(v-v_0)|g(v_0)-g(v)|^2 mu(dz),
    E_g(v)=int N_(k_z,R)(v-v_0)[g(v_0)-g(v)]mu(dz),
    C_g(v)=int D N_(k_z,R)(v-v_0)[g(v_0)-g(v)]mu(dz).

The original row remains attached to v_0. Weighted Cauchy--Schwarz,
SFG5, SFG9 and SFG12 yield

    |E_g(v)|^2<=C R^2 rho_R(v) S_g(v),
    |C_g(v)|^2<=C rho_R(v) S_g(v).                 (SFG15)

These hold in every dimension/order. Integrating after division by
rho_R pays both by the SAME ORIGINAL full receiving carre energy,
with the R^2 factor for the zeroth commutator. At zero denominators
the corresponding numerators vanish. For inverse-power native
heights, g=sqrt(F(u)), the scalar convex Bregman inequality pays
|delta g|^2 for every p>0.

This complements RGC's full-Riesz receiving-current estimate with
a finite scalar potential, including d=1,sigma<=1. It does not
estimate arbitrary derivatives of g or assume a phase density.

## 7. Exact kinetic equation and remaining obligation

Disintegrating F_R=A_R rho_R gives structural positive matrix bounds.
The original forward equation is still

    (partial_t+v.grad_x)mu=(1/2)div_v div_v(A_R rho_R)
                           +L_(tail)^*mu+retained source. (SFG16)

The tail has total variation at most C R^(-sigma)mass(mu).
Time and transport act on mu, while the matrix flux acts on
rho_R=Z_R Psi_R*_v mu. Replacing one by the other changes the
equation. Convolving the whole equation retains its true kinetic
transport commutator. SFG13 and SFG15 give receiver regularity and
source-compatible relative errors to use in that calculation; they
do not assert that a local kinetic Aleksandrov theorem already applies.
