# A log-determinant corrector retains an exact predictor-refit source term

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: LDC26, version 1.
Status: complete algebra and regularized same-law ledger candidate;
independent audit required. The signed native source is not paid.

This note tests the logarithmic moment bound BLC26 against the exact
HBT21 source. The result is an identity, not a new obstruction for
actual kinetic laws. It identifies the term that a proposed
log-determinant telescoping argument must retain. A regularization
parameter is kept in the full physical ledger: BLC controls the
unregularized potential, but does not itself control its inverse
matrix derivative.

## 1. The unchanged prior and the scalar-posterior loss matrix

Keep the exact NLA/HVR colored recent population, birth record S,
physical age c=L-tau, and TBC observation O=X+tau V+W_tau. Let
P_i(y), i=0,1, be its colored output densities. Integrals below
also include the unchanged measure of S; formulas at one output
are conditional on S. Put

    P=P_0+P_1,  p=P_1/P,  r=P p(1-p),
    M_i=int G(v) k_tau(y-x-tau v) nu_i(dx,dv),
    A_i=M_i/P_i,
    Q=p^2 M_0+(1-p)^2 M_1=r A,
    A=p A_0+(1-p)A_1,  D=A_0-A_1.                       (LDC1)

Initially G is exactly BLC's Gaussian-weighted affine Gram matrix.
Both colors are either positive at all outputs or identically zero
on this birth fiber. Identically zero colors contribute no risk
and can be omitted. BLC15 gives positive definite A_i on every
nonzero color fiber. The reversed weights in A are essential.

Write R_i,N_i for the SAME literal product source's scalar and
matrix output densities. Its own color posterior is v=R_1/R,
R=R_0+R_1. At the CURRENT posterior p, define

    ell=R_0 p^2+R_1(1-p)^2,
    Q_B=p^2 N_0+(1-p)^2 N_1=ell A_B.                   (LDC2)

A_B is a convex combination of the source's own conditional
matrices, with weights R_i(i-p)^2/ell. It is not obtained by
replacing p with v. A zero ell contributes zero in the formulas.

## 2. Differentiate before any source refit

For arbitrary scalar/matrix variations one has

    dr=p^2 dP_0+(1-p)^2 dP_1,
    dp=[-p dP_0+(1-p)dP_1]/P,
    dQ=p^2 dM_0+(1-p)^2 dM_1+2r D dp.                 (LDC3)

The last term is the derivative of the scalar predictor inside
the matrix loss. It vanishes after a scalar trace only in special
cases; it cannot be omitted from a determinant functional.

Fix rho>0 and set

    A_rho=A+rho I_n,    f_rho=-log det A_rho,
    F_rho=r f_rho,      n=d+1,
    t_rho=Tr[A_rho^(-1)D],
    c_rho=f_rho+n-rho Tr[A_rho^(-1)].                   (LDC4)

The ordinary matrix differential of the determinant gives

    dF_rho=c_rho dr-Tr[A_rho^(-1)dQ].                  (LDC5)

Consequently its first derivative with respect to (P_i,M_i) is

    psi_0=p^2 c_rho+2p^2(1-p)t_rho,
    psi_1=(1-p)^2 c_rho-2p(1-p)^2 t_rho,
    H_0=-p^2 A_rho^(-1),
    H_1=-(1-p)^2 A_rho^(-1),
    dF_rho=sum_i [psi_i dP_i+Tr(H_i dM_i)].             (LDC6)

All these coefficients are bounded at fixed rho. TBC's relative
first and second scores also bound their output derivatives at a
fixed positive observation floor. No individual derivative norm
of the native row is used in this assertion.

## 3. Exact renewal source and its Bregman remainder

Let kappa=1/h. The FORWARD physical source is

    (dP_i/dc)_src=kappa(R_i-P_i),
    (dM_i/dc)_src=kappa(N_i-M_i).

Equations LDC3 imply exactly

    (dp/dc)_src=kappa (R/P)(v-p),
    (dr/dc)_src=kappa(ell-r),
    (dQ/dc)_src=kappa(Q_B-Q)
                  +2kappa r(R/P)(v-p)D.                (LDC7)

For positive definite matrices define the nonnegative convex
Bregman divergence of f(C)=-log det C by

    D_f(B,A)=f(B)-f(A)+Tr[A^(-1)(B-A)]>=0.              (LDC8)

Use A_(B,rho)=A_B+rho I. Substituting LDC7 into LDC5 yields

    (dF_rho/dc)_src
      =kappa[ell f(A_(B,rho))-r f(A_rho)
                    -ell D_f(A_(B,rho),A_rho)]
       -2kappa r(R/P)(v-p)t_rho.                       (LDC9)

For verification, apply the determinant differential to
Q+rho r I=r A_rho. Its source variation is
kappa[ell A_(B,rho)-r A_rho]
plus the SAME 2kappa r(R/P)(v-p)D term. The elementary identity
f(B)-D_f(B,A)=f(A)+n-Tr(A^(-1)B) then proves LDC9.

The concave potential Psi_rho=-F_rho=r log det A_rho is the
candidate with a favorable Bregman term in REVERSE age tau.
Because dc/dtau=-1, its exact reverse source is

    (dPsi_rho/dtau)_src
      =kappa[r log det A_rho-ell log det A_(B,rho)
                    -ell D_f(A_(B,rho),A_rho)]
       -2kappa r(R/P)(v-p)t_rho.                       (LDC10)

The last term is unsigned. It is a scalar-predictor refit coupled
to the difference of the two conditional moment matrices. The
ordinary scalar Brier source kappa(r-ell), the determinant
Bregman sign, and BLC's logarithmic potential bound do not remove
it by algebra.

Here is a scalar-matrix check of the necessity of that term.
Take n=1, P=R=1, p=1/2, A_0=3/4, A_1=1/4. Then r=1/4,
A=1/2 and t_0=1. Take source posterior v=3/4 and both source
conditional matrices equal to 1/2. Then ell=r, A_B=A, and all
three terms inside the bracket in LDC10 vanish, whereas the
remaining source equals -kappa/8. The reversed choice v=1/4
gives +kappa/8. This is an algebraic snapshot calibration only;
it is not an actual full-row/native near-bit counterexample.

## 4. The complete physical and copy pairing at fixed rho

The previous calculation is not the whole kinetic derivative.
Let Q(z,w)=q_s(z,w)g(v+w)/g(v) be the exact natural row. The
canonical natural drift is included by taking the symmetric-PV
integral, equivalently NLA10's compensated integral plus b^g.
Let ell_copy(w)=<w>^(-d-sigma) and let A_0^copy be the fixed
TBC copy coefficient. Use different notation from the matrix
A_0 in LDC1. For frozen derivative tests psi_i,H_i in LDC6,
write Delta_w H_i(y)=H_i(y+tau w)-H_i(y), and likewise psi_i.

The reverse PHYSICAL contribution to the derivative of
int F_rho is exactly

    J_phys=-sum_i E_(nu_i,copy) PV int Q(z,w) {
           Delta_w psi_i(y)
          +Tr[G(v+w) H_i(y+tau w)-G(v)H_i(y)]} nu(dw).
                                                               (LDC11)

The COPY contribution is exactly

    J_copy=sum_i E_(nu_i,copy) PV int A_0^copy ell_copy(w) {
           Delta_w psi_i(y)+Tr[G(v)Delta_w H_i(y)]} nu(dw).
                                                               (LDC12)

The reverse SOURCE contribution is

    J_src=kappa sum_i int [psi_i(P_i-R_i)
                                    +Tr(H_i(M_i-N_i))]dy,        (LDC13)

which is the negative of LDC9. Thus

    d/dtau int F_rho=J_phys+J_copy+J_src.              (LDC14)

The focal transport cancellation is exact: differentiating
x+tau v while physical time decreases cancels dX=V dc. No
derivative of q_s is taken and no physical receiver is deleted.
The vector/matrix expressions are just the scalar Dynkin
formula applied entry by entry after the envelope differential.

At fixed rho and fixed positive tau floor, the derivative tests
and their first two y derivatives are bounded. G is bounded C2.
Small jumps are evaluated with the canonical symmetric-PV
cancellation, or with the compensated form and bounded b^g;
large natural marks have uniformly bounded total rate by NLA12.
The copy's full tail has finite rate as well. These facts justify
LDC11--14 by mark annuli and bounded-test localization at the
actual fixed smooth stages. The transport terms can be canceled
before removing the phase localization, so no unproved first
velocity moment is being assumed. Endpoint terms are exactly
the values of int F_rho at the chosen observation endpoints.

## 5. What survives rho decreasing to zero

BLC26 gives the finite unregularized potential

    int r[-log det A]
      <=C B[1+log(1/tau)+log(e/B)],  B=int r.            (LDC15)

Since 0<A<=I, for 0<rho<=1 the regularized integrand lies between
-n log(2)r and r[-log det A] and converges pointwise. Dominated
convergence therefore identifies its potential limit. BLC's
separate literal-source bound similarly applies to
ell[-log det A_B], keeping ell and the current p exactly.

This DOES NOT supply uniform integrability of A_rho^(-1), of
t_rho, or of the physical/copy pairings LDC11--12. BLC's proved
inverse-power bounds have a different, risk-dependent price.
Any passage of the complete signed ledger to rho=0 must control
these terms or prove a signed cancellation before the limit.

Even at fixed rho, F_rho has no universal Hessian sign in all
(P_i,M_i) variables: it is a determinant perspective in matrix
directions but the scalar Brier factor is concave in the masses
when the conditional matrices coincide. One therefore cannot
identify its physical second-order contribution with HBT's
already retained nonnegative scalar square.

## 6. Scope, provenance, and the next exact obligation

BLC26 v2, blob 9675387c07ba3257a62d1e6d53048a951022ab4a,
proves LDC15 on this same prior; its independent root audit is
3a2125e55e330ba5c2372b12c1947c973fd8602e. NLA, blob
a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, supplies the exact
natural law, bounded Student potential and full-tail generator.
HVR, blob 39f5d7e13dbbb32466bbae912a7c1c5a05834c14, supplies
the seeded renewal source and focal observation. HBT26 v1,
a5ea5d5688beadd69fbd916179c24752334d5463, identifies the
surviving scalar immutable source-minus-square.

Earlier PMR and PSC already construct positive projective matrix
reactions and preserve their exact physical currents; they do
not differentiate this Brier-weighted posterior determinant.
Their blobs are 4dcef68acd1b0451c632e298d8b8a335a5ebec52 and
86c3da91a570cad39ffb59f08304933e663323be. This note claims only
the displayed additional posterior-source calculation.

The next obligation is a SAME-LAW signed estimate for LDC10
together with LDC11--12, or a different homogeneous risk whose
envelope removes this predictor-refit derivative. The symmetric
matrix risk in the separately frozen SMB26 lemma is one such
algebraic alternative; its different physical current still
requires a complete ledger. No source payment or unrestricted
kinetic Holder conclusion follows from LDC15 alone.
