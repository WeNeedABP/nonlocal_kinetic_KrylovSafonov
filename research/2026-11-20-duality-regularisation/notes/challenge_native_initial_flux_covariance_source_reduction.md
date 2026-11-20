# Native source reduction of the initial flux-colour covariance

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **RCP34**.
Status: exact same-law source reduction and integrated vanishing-error
estimate. It isolates the remaining bounded coefficient/colour mixing
covariance; it does not bound that remaining term by the native source.

Complete inputs read: SFG34 **b715ed6c7c674e64fbdeef3a071d94cff10c7f6d**,
TCM34 **307fc8cd6a3eb7f8a852e707097c9946581b17b1**, SDP34 version 2
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**, and VSB34 version 2
**462a7f83638590d849d77dd1b12a590759237a51**. The weighted dyadic
identity below was supplied independently by root and is rederived
here only as a use-point; it must not be counted as a second source
of reserve.

## C1. One actual physical carrier, with its original passive label

At a fixed physical time let mu be the actual finite parent law, with
immutable label I in {0,1}, and mu_1=1_(I=1)mu projected to phase.
Retain the full actual history in the source carrier wherever needed.
First reserve a constant physical stable branch lambda_0 in (0,lambda).
All finite fluxes in this note are formed from the residual original
row k_z-lambda_0; the full original source still dominates its energy.

Let g(t,x,v) in [0,1] be a classical receiving field and set

    e(t)=int |1_(I=1)-g(t,z)|^2 mu(dz,dI),
    E_g(t)=int mu(dz,dI)int
       |g(t,x,v+w)-g(t,x,v)|^2 K_z(w)dw.             (C1)

Here K_z is the FULL original source row. The receiver velocity tail
is complete. Spatial disintegration below uses the actual spatial
marginal; no spatial or phase density of mu is assumed.

At radius R, let F_R,F_(1,R) be the SFG residual matrix fluxes from
mu and mu_1, and rho_R,rho_(1,R) their universal scalar potentials.
Set

    A_R=F_R/rho_R,       b_R=rho_(1,R)/rho_R,
    C_R=F_(1,R)-b_R F_R.                            (C2)

The ratios are receiving densities relative to the common positive
potential measure. They satisfy structural bounds on A_R and
0<=b_R<=1. Assign arbitrary bounded values on the zero carrier.

## C2. An exact weighted source bound before phase observation

The initial covariance obeys

    int |C_R|^2/rho_R
                      <=C [R^2 E_g(t)+Z_R e(t)].   (C3)

Here the integral is with respect to receiving velocity and the
original spatial marginal, and Z_R is the scalar potential mass.
To prove it, first compare mu_1 with g mu. Let delta=1_(I=1)-g(z).
The source-feature differences of flux and potential obey pointwise

    |F_(1,R)-F_(g mu,R)|^2/rho_R
                                 <=C J_R*(delta^2 mu),
    |rho_(1,R)-rho_(g mu,R)|^2/rho_R
                                     <=J_R*(delta^2 mu).     (C4)

These are Cauchy--Schwarz on the literal source measure, using
N_(k,R)<=C J_R I. Their integrated right sides are Z_R e(t).

For the deterministic receiving g, the SFG zeroth defect and its
scalar counterpart give

    |F_(g mu,R)-g F_R|^2/rho_R<=C R^2 S_g,
    |rho_(g mu,R)-g rho_R|^2/rho_R<=C R^2 S_g.      (C5)

The scalar estimate uses J_R<=C R^2|w|^(-d-sigma), exactly as SFG15.
Since |F_R|<=C rho_R, subtracting the scalar error times F_R/rho_R
from the matrix error, then using C4--5, proves C3. This argument
does not identify a random passive label with a deterministic field;
its discrepancy e(t) is retained explicitly.

## C3. Exact decomposition after the stable kinetic observation

Use SDP's common kinetic stable convolution K_h and define

    f_h=K_h*mu,       pi_h=(K_h*mu_1)/f_h,
    m_h=K_h*rho_R,   theta_h=(K_h*rho_(1,R))/m_h,
    B_h=K_h*F_R,
    R_pot,h=K_h*F_(1,R)-theta_h B_h.               (C6)

Then, identically,

    R_pot,h=K_h*C_R + V_R,h,

    V_R,h=K_h*(A_R b_R rho_R)
             -[K_h*(b_R rho_R)/(K_h*rho_R)]
                                      K_h*(A_R rho_R).       (C7)

The first term is a transported INITIAL receiving covariance. The
second is precisely the conditional covariance of the bounded matrix
A_R and colour b_R created by this phase observation, multiplied by
m_h. They are different objects.

Conditional Jensen on K_h, valid also for a singular pre-observation
spatial measure, gives

    int |K_h*C_R|^2/m_h<=int |C_R|^2/rho_R.         (C8)

There is no claim that the second term in C7 vanishes or is bounded by
C3. TCM's zero-source example shows that such a generic inference is
false after spatial observation.

## C4. Its signed Hessian pairing is an actual vanishing native error

Choose the higher soft cutoff from SDP, so its required moment is
finite, and put

    R(h)=varrho h^(1/sigma), 0<varrho<=varrho_*.

Let

    P_t(h)=int f_h pi_h^2,
    D_t(h)=P_t(h/2)-P_t(h)>=0.

This is the fixed ORIGINAL passive label's Pearson quantity, not a
Pearson quantity with a moving A_R or b_R. SDP gives
m_h=Z_R mbar_h<=C Z_R f_h and
`int f_h |D_v^2 pi_h|^2<=C h^(-4/sigma)D_t(h)`.
Combining C3 and C8 with these two estimates proves

    |int (K_h*C_R):D_v^2 pi_h|
      <=C [varrho^(2-sigma/2)h^(-1/2)sqrt(E_g(t))
                  +varrho^(2-sigma)h^(-1)sqrt(e(t))]
                                                        sqrt(D_t(h)). (C9)

All R-dependent carriers in this estimate are the same ones at the
displayed h. No differentiation of a moving flux has been performed.
The powers follow from Z_R comparable to R^(2-sigma), and in
particular the source term has the integrable square-root-age scale.

Fix 0<epsilon<H and w(h)=(H/h)^delta with 0<=delta<1. Define

    I_t=int_epsilon^H w(h)D_t(h)dh/h,
    J=int_epsilon^H w(h)dh/h,
    W=int_epsilon^H w(h)dh<=H/(1-delta).            (C10)

Cauchy--Schwarz in h gives the exact useful allocation

    int_epsilon^H w(h)|int(K_h*C_R):D_v^2 pi_h|dh
      <=C sqrt(I_t)[varrho^(2-sigma/2)sqrt(W E_g(t))
                          +varrho^(2-sigma)sqrt(J e(t))].    (C11)

It retains the distinct genuine age costs for original source and
physical passive-feature approximation, just as the earlier BVT
transfer did on a different observer.

For a nonnegative physical weight psi, another Cauchy--Schwarz gives
the same bound integrated in t, with sqrt(I_t) replaced by
sqrt(int psi I_t dt), and E_g,e replaced by their psi-weighted time
integrals. Constants do not depend on classical-stage derivatives.

## C5. Weighted colour telescope and the native diagonal

Let M_t(h)=int f_h pi_h(1-pi_h). Since the tag-one mass is fixed,
D_t(h)=M_t(h)-M_t(h/2). Substitution h=2u gives exactly, when
epsilon<=H/2,

    I_t=(1-2^(-delta))int_epsilon^H w M_t dh/h
       +2^(-delta)int_(H/2)^H w M_t dh/h
       -2^(-delta)int_(epsilon/2)^epsilon w M_t dh/h.  (C12)

The final term is favorable. Since M_t is nondecreasing,

    I_t<=log(2)[delta int_epsilon^H w M_t dh/h+M_t(H)]. (C13)

For delta=0 the first term is zero, with its continuous interpretation.
This is root's weighted dyadic refinement used on the same colour
quantity; it is not an extra entropy budget.

For the native choice g=sqrt(F(u_1)) with actual capped u_1 and
F(u)=u^(-p), the scalar Bregman inequality gives
`int_0^T E_g(t)dt<=C p+o_j(1)` by VSB4c. Also

    |1_(I=1)-sqrt(F(u_1))|^2
                       <=|1_(I=1)-F(u_1)|,

so FFD's physical comparison gives
`sup_t e(t)<=C[p+alpha^p+alpha]+o_j(1)`.

On FFD's legal diagonal, L=log(1/alpha), m=log L,
p=c_p log L/L, epsilon=L^(-B), delta=c_w log m/m,
all the weight factors I_t and J grow at most polynomially in m.
For example I_t<=log(2)sup w mass(mu), and
J=O(m^(1+c_w B+o(1))/log m). Thus both terms in C11, integrated
in physical time, tend to zero. True exits and the classical stage
are removed FIRST at each fixed alpha, cap, p and positive epsilon.
No assertion about a limiting bridge law is used.

## C6. Exact remaining coefficient problem

After C11, the only part of R_pot in C7 not covered by this source
reduction is V_R,h, the actual phase-mixing covariance of A_R and b_R
on rho_R. The bounded coefficient and the underlying potential both
change with R(h). SDP's fixed-tag dyadic formula cannot simply be
applied to that moving numerator. Its actual radius-profile birth,
the physical residual tail, and the kinetic transport identity remain.

This is a stricter reduction than a generic norm estimate of R_pot:
the true initial covariance and passive-field approximation are now
paid on their own native source, and the surviving term is written
on one precise receiver carrier. It is not a proof that all matrix
work is source-small or a resolution of the TARGET.
