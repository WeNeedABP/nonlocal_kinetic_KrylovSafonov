# A bounded Bessel shift entropy pays the matrix-flux score mismatch

Date: 2026-11-19 UTC. Author: `/root`.
Status: independent reconstruction with a simpler kernel-entropy
integrability proof; independent audit requested. The underlying
correct-carrier estimate and matrix-flux consequence were ALREADY
proved in this window by the challenge agent, as credited below.
The mixed transport term remains explicit and unpaid.

Complete inputs read:
`challenge_all_order_bessel_matrix_potential.md`, blob
`8a6002d80add612cf5c4febb6b79dec46162d6fd`, and
`challenge_physical_auxiliary_bessel_pair_ledger.md`, blob
`2386d17c4a931a736fd75f2d10c7897ff1158a12`.
Also read in full after identifying the duplication:
`challenge_bessel_shift_entropy_flux_coercivity.md`, blob
`17c91d6757853117d5e2172c1a5c98baca459756`, independently audited
by the adjoint agent at `../audits/duality_audit_bessel_shift_entropy_flux.md`,
blob `14a388026adaf092c727cce19af2234ab1682278`. Its S2--S17 already give the following
shift dissipation and matrix-flux estimate, with an arbitrary Bessel
shift order. The present E2 Gaussian lower bound plus Lp argument
simplifies the finiteness proof; E3--E14 reconstruct the special
case in which shift and observation orders are equal. These are not
claimed as a new closure. No new external theorem is used here.

## 1. A scale-independent kernel entropy

Fix d>=1, 0<b<1 and m>0. Let J be convolution in velocity with

    psi_m(v)=m^b/Gamma(b) int_0^infinity
                  q^(b-1) exp(-mq) G_(q I_d)(v)dq,
    Jhat(eta)=(1+|eta|^2/(2m))^(-b).                (E1)

Write psi_(2b,m)=psi_m*psi_m. There is a finite constant C_(d,b),
INDEPENDENT of m, such that

    C_(d,b)=int psi_m(w) D(psi_m || tau_w psi_m)dw
           =int [psi_m(v)-psi_(2b,m)(v)]log psi_m(v)dv<infinity.
                                                               (E2)

Here tau_w f(v)=f(v+w), and D is equal-mass relative entropy.
The equality follows by Tonelli after establishing absolute
integrability of the two logarithmic terms. The quantity is
nonnegative because it is an average of relative entropies.

For completeness, finiteness needs no special-function asymptotics.
At m=1, restricting q to [1,2] in the Gamma mixture gives
psi_1(v)>=c exp(-C|v|^2). Both psi_1 and psi_(2b,1) have finite
second moments, so their integrals against log_-(psi_1) are finite.
For p>1 sufficiently close to one,

    ||psi_1||_p <= int Gamma_density(q)||G_q||_p dq<infinity,

because the negative Gamma moment has order d(1-1/p)/2<b.
Convolution contraction gives psi_(2b,1) in the same L^p. The elementary
bound log_+ r<=C_p r^(p-1) on r>=1, followed by Holder, controls both
positive logarithmic integrals. More precisely use an exponent no
larger than p-1 so its conjugate power is at most p; the region
psi_1>=1 has finite volume. This proves the assertion.
Finally psi_m(v)=m^(d/2)psi_1(sqrt(m)v). The constant log m term
cancels in E2 and the changes of variables remove m entirely.

## 2. Uniform shift entropy for every Bessel-observed prior

Let nu be ANY finite positive measure on full phase space, and suppose
z=J nu has a spatial density (otherwise disintegrate over its spatial
base measure). No position or velocity moment is assumed. Set

    Xi(z)=int psi_m(w) int z(x,v)
                           log[z(x,v)/z(x,v+w)]dx dv dw.       (E3)

The equivalent nonnegative form is

    Xi(z)=1/2 int psi_m(w) int [z-z_w][log z-log z_w]dx dv dw.

At each spatial fiber, z is a mixture of translates of psi_m. Joint
convexity of relative entropy, applied with the SAME mixing measure
at numerator and translated denominator, yields

    D(z(x,.) || z(x,.+w))
                      <=rho(x)D(psi_m||tau_w psi_m).

Integrating x and w therefore proves

    0<=Xi(z)<=C_(d,b) M, M=mass(nu).                (E4)

This is an actual Bessel-convolution bound for arbitrary priors. It
is not a claim that arbitrary bounded ratios control reverse Fisher.

For the entropy with bounded-below density, put r=1+z and define

    Xi_+(z)=1/2 int psi_m(w) int
                      [z-z_w][log(1+z)-log(1+z_w)]dx dv dw.
                                                               (E5)

Since log(1+u) is a contraction of log u in their common order,

    0<=Xi_+(z)<=Xi(z)<=C_(d,b)M.                    (E6)

Equivalently E5 is the average of the nonnegative relative-entropy
densities r log(r/r_w)-r+r_w. This formulation avoids subtracting
infinite background masses; the integral is finite by E6.

## 3. Exact common-heat dissipation and the correct-carrier mismatch

Hold m and the physical prior FIXED. Let S_h be any common Gaussian
convolution evolution with positive covariance derivative 2B_h, and
put z_h=J S_h nu. On each compact interval of positive h,

    partial_h z_h=div(B_h grad z_h),
    partial_h r_h=div(B_h grad r_h), r_h=1+z_h.

Every fixed velocity translate solves this SAME heat equation.
The relative-entropy chain rule consequently gives

    -partial_h Xi_+(z_h)=D_J(h),
    D_J(h)=int psi_m(w) int r_h
       |grad log r_h-grad log(r_h)_w|_(B_h)^2 dx dv dw>=0. (E7)

This follows first for smooth densities on bounded truncations from
the local identity for r log(r/r_w)-r+r_w. Its cutoff error is
bounded by C ||B_h|| R^(-2) times the finite entropy integral on
positive h intervals, and hence vanishes. Nonnegative dissipation
and approximation give the improper-boundary inequality below even
when the prior is singular. No entropy of the infinite constant
background is introduced.

Jensen in the probability kernel psi_m gives

    int r_h |J grad log r_h-grad log r_h|_(B_h)^2
                                                    <=D_J(h). (E8)

Thus for every H>0,

    int_0^H int (1+z_h)
       |J grad log(1+z_h)-grad log(1+z_h)|_(B_h)^2 dh
                                              <=C_(d,b)M.     (E9)

The coefficient 1+z_h, and therefore also z_h, is the CORRECT receiving
Bessel carrier. It was not replaced by the original S_h nu carrier.
This is the previously established shift-entropy dissipation, distinct from the
Gaussian/Bessel ratio perspective in the earlier ledger.

## 4. Application to the exact fixed-Bessel matrix flux

Use the exact original forward representation and smoothing from the
cited physical ledger:

    T mu=c_m D_vD_v:(A g)+S,  g=J mu,
    z_h=S_h g,     A_h z_h=S_h(A g),
    lambda0 I<=A_h<=Lambda0 I,     c_m>0.            (E10)

The parameter m is fixed. Therefore A_h is a genuine finite passive
label under the SAME Gaussian evolution:

    -partial_h int z_h |A_h|_F^2
                          =2 int z_h |grad A_h|_(B_h)^2.       (E11)

Let ell_h=log(1+z_h), and abbreviate

    I_v=int |grad_v z_h|^2/(1+z_h),
    L_v=int z_h |grad_v A_h|_F^2,
    Z_v=int (1+z_h)|J grad_v ell_h-grad_v ell_h|^2.

For smooth approximants the actual matrix term in the entropy of z_h is

    P_h=c_m int A_h z_h:D_vD_v J ell_h.

One integration by parts, with D=J grad_v ell_h-grad_v ell_h, gives

    P_h/c_m=-int A_h grad_v z_h.grad_v ell_h
             -int z_h div_v A_h.grad_v ell_h
             -int [A_h grad_v z_h+z_h div_v A_h].D.

Uniform ellipticity, Cauchy--Schwarz and Young therefore imply

    P_h <=-(c_m lambda0/2) I_v+C c_m(L_v+Z_v).        (E12)

For the coefficient-gradient cross term use z_h^2/(1+z_h)<=z_h.
For the score-mismatch term use exactly the carrier (1+z_h), not
z_h times an unproved inverse ratio. The last mixed coefficient term
is bounded by L_v+Z_v. These facts prove E12 with structural constants.
Weak versions follow by retaining the displayed nonnegative Fisher
terms and using the actual positive Gaussian smoothing.

For the kinetic Gaussian covariance Q_p(h) in the earlier ledger,

    B_h comparable to diag(h^(p+1)I,h^(p-1)I), p>=1.

Combining E9 and E11 gives at each fixed physical time

    int_0^H h^(p-1)(L_v+Z_v)dh<=C M.                (E13)

In particular, for p=1 the complete principal matrix term E12 has an
UNWEIGHTED auxiliary-time error budget. For the natural stable choice
p=2/sigma, the weight is h^(2/sigma-1). The physical coefficient c_m
is fixed during these statements.

## 5. What remains unpaid in the physical entropy balance

For eta(z)=(1+z)log(1+z)-z, the exact balance is still

    partial_t int eta(z_h)
       =P_h-int Cmat_h:
                    [grad z_h tensor grad z_h/(1+z_h)]
          +(b/m)int grad_v P_m z_h.grad_x log(1+z_h)
          +<S,S_h^*J log(1+z_h)>.                 (E14)

E12--13 close the principal velocity flux's score mismatch with the
correct carrier and the finite original matrix label. They do NOT
remove the Bessel mixed transport term in the third term of E14.
A direct Cauchy estimate against the small spatial Gaussian Fisher
still has a nonintegrable fine-scale coefficient. The indefinite
Gaussian mixed term also requires its declared completion-of-squares
ledger; a velocity estimate alone is not spatial hypoellipticity.

Changing m with h invalidates E11's passive-label premise unless the
Stein-mixture numerator variation is separately paid. No such change
is made in this note. The reconstructed uniform shift entropy is a reusable
resource for the remaining two-time calculation; it is not an
assertion of general phase integrability or of the target theorem.
