# The entire finite inner flux is absorbed without spending the common jump action

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **IFA34**.
Status: exact strengthening of DPW34 at the actual triangular stable
observer. It leaves the complete residual finite tail unchanged. It
does not establish a sign for that tail or a density theorem for the
original rough operator.

Complete sources read: SDP34 v2
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**, DPW34
**e9ccd673002837de9caf36ebe45a80c6c05b9b62**, TDP34
**301a78ee51cf9631920dd14fe1927989dab99e2d**, TQB34
**c3d2ed820c3360dcb24e187763db23c14d3377d8**, and SFG34
**e2ee7ca3bf540b79bc180e7ff3d541058da119d3**. The scalar potential
below uses SDP's higher fixed soft exponent, not SFG's exponent 4
when that would fail to supply the necessary polynomial moment.

## 1. The componentwise comparison already supplied by SDP/TDP

At one actual physical time let mu_0,mu_1 be the two original finite
positive populations, with any common bounded source tags in [0,1].
Let K_h be TDP's triangular stable observer and put

    a_i=K_h*mu_i,       a=a_0+a_1,       pi=a_1/a,
    M(h)=int a pi(1-pi),
    Delta M(h)=M(h)-M(h/2)>=0.                    (I1)

Both colours have the same source-independent observation. Their
physical source measures need not have densities. The prior is held
fixed only for the auxiliary age comparison.

Take R(h)=kappa h^(1/sigma), with 0<kappa below a structural constant,
and the original positive SFG small-flux split with soft exponent
L>d+sigma/2+2. Denote its normalized scalar potential by Psi_R, its
mass by Z_R=c_(sigma,L)R^(2-sigma), and its true observed matrix flux
for colour i by B_i. The original residual row remains between fixed
positive structural bounds. SFG gives

    0<=B_i<=C Z_R m_i I,
    m_i=Psi_R*_v a_i.                             (I2)

SDP's relative kernel comparison, transferred to the triangular
observer by TDP, is a POINTWISE kernel statement. It therefore applies
separately to every positive input measure, not only to their sum:

    (1-C kappa^2)a_i<=m_i<=(1+C kappa^2)a_i.       (I3)

Combining I2--3 yields the particularly useful componentwise bound

    0<=B_i<=C Z_R a_i I.                          (I4)

No common physical action, native height source, or new physical
carrier has been used to obtain I4. The receiving kernel retains its
whole polynomial tail. The constant is uniform for the stated small
kappa range.

## 2. Keep the original two-colour covariance together

Write B=B_0+B_1. The exact quadratic entropy action of the local
finite flux is

    (1/2) sum_i int T_i(a) div_v^2 B_i
      =int B:(grad_v pi tensor grad_v pi)
                    -int C_B:D_v^2 pi,
    C_B=B_1-pi B=(1-pi)B_1-pi B_0,                (I5)

where T_0=pi^2 and T_1=(1-pi)^2. This is TCM/TQB's identity before
splitting C_B into the potential-colour and physical/potential pieces.
The first term is nonnegative. I4 directly implies

    |C_B|<=C Z_R a pi(1-pi).                      (I6)

Here and below matrix norms are Frobenius norms, with dimension absorbed
in the structural constant. In particular

    int |C_B|^2/a
       <=C Z_R^2 int a pi^2(1-pi)^2
       <=C Z_R^2 M(h).                           (I7)

The actual dyadic Pearson Hessian estimate of SDP/TDP is

    int a|D_v^2 pi|^2<=C h^(-4/sigma)Delta M(h).   (I8)

Consequently the WHOLE signed inner error obeys

    |int C_B:D_v^2 pi|
       <=C kappa^(2-sigma) h^(-1)
                                  sqrt[M(h)Delta M(h)].    (I9)

This controls the complete coefficient/colour covariance, including
the mass/potential mismatch, on the actual physical observation. It
does not identify the potential ratio with pi. Indeed no potential
ratio is needed in the final estimate.

For comparison, if theta=m_1/(m_0+m_1), I3 separately gives

    |theta-pi|<=C kappa^2 pi(1-pi),
    |int(theta-pi)B:D_v^2 pi|
       <=C kappa^(4-sigma) h^(-1)
                                  sqrt[M(h)Delta M(h)].    (I10)

Thus the formerly separate mismatch is even smaller, but I9 alone
is enough and avoids an unnecessary split.

## 3. Exact weighted absorption and all faces

Fix 0<e<H, delta>0 and w(h)=(H/h)^delta. Set

    Bulk=int_e^H w M dh/h,
    Ddyad=int_e^H w Delta M dh/h.

DPW's exact telescoping formula retains the nonpositive fine strip and
gives

    Ddyad<=log(2)[M(H)+delta Bulk].                (I11)

Apply Cauchy--Schwarz to I9 with measure w(h)dh/h. For every actual
allocation epsilon_B>0, Young's inequality yields

    int_e^H w |int C_B:D_v^2 pi| dh
      <=epsilon_B delta Bulk
        +C epsilon_B^(-1) kappa^(4-2sigma)/delta
                                      [M(H)+delta Bulk].   (I12)

There is NO common-action term on the right side. The fine strip in
I11 was discarded only because it has a favourable sign; no positive
fine boundary or source is absent from I12.

Integrate I12 against any nonnegative physical time weight. At a
shrinking upper age H_t=H-zeta t, use the identity
w(h)=w(H_t)(H_t/h)^delta at each fixed physical time. The same bound
then has w(H_t)M(t,H_t) as its coarse integrand and the genuine wedge
bulk. The source prior does not change during this age comparison,
and no derivative of H_t is inserted into I12.

Thus the TQB rectangle, or the SWQ wedge, absorbs the entire inner
error by choosing

    kappa^(4-2sigma)<=c delta,                     (I13)

with c small enough for the declared coarse and bulk allocations.
For the wedge c can depend on its fixed positive 1-zeta. This is
possible for every fixed sigma<2 and does not assert uniform constants
as sigma tends to 2.

## 4. What physical reserve is now available

Keep the ORIGINAL TQB decomposition of the actual row, for example
reserve lambda_0=lambda/2 before representing the positive residual
by the SFG small flux and its true finite tail. The triangular observer
amplitude b<lambda_0 contributes its exact physical commutator as in
TQB. Formula I12 requires none of the available common vertical action
(lambda_0-b)A_0. Its entire coefficient can therefore remain on the
positive side of the same signed balance, together with the observer's
own-amplitude action and the nonnegative matrix-gradient term in I5.

This is a strengthening of the prior allocation, not an additional
copy of any physical action. It is particularly useful when another
genuine source-relative tail estimate needs that common branch. The
native source, exits, time faces, and original conservative population
remain exactly those of TNF/SWQ; IFA changes only the analytic payment
of their inner Hessian error.

The actual residual tail still has rate C kappa^(-sigma)/h and retains
its signed receiving classifier action. Neither I9 nor the extra
unspent branch gives a sign for it. A bound for that tail on the SAME
law remains the unresolved mathematical obligation.
