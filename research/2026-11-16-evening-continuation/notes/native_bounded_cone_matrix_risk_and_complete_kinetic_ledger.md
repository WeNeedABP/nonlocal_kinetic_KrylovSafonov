# A bounded cone matrix risk on the complete native kinetic ledger

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: NCM26, version 1.
Status: complete same-law identity and quantitative auxiliary
estimates; independent audit required. The receiving covariance
current and literal source remain unpaid.

This uses SMB26's SYMMETRIC matrix regression, not the nonnormal
parallel-sum predictor. It gives a bounded predictor with both
native faces, a genuine full-natural-generator injection, and an
exact physical/copy/source ledger. No row, source, observation,
birth record, or receiving tail is replaced. The useful negative
feature term is displayed separately from the still unsigned
receiving-matrix covariance.

## 1. The exact population and risk

Keep the complete NLA/HVR construction at any fixed smooth
classical stage. Conditional on the original observed birth S,
let nu_(h,i,c), i=0,1, be HVR's seeded recent colored population,
and let B_(i,c)=Pi mu_(i,c)=m_(i,c)(dx)eta(v)dv be its LITERAL
product source. Its forward equation is

    partial_c nu_i=A_c^* nu_i+kappa(B_i-nu_i),
    kappa=1/h.                                           (NCM1)

Here A_c is the actual natural kinetic generator. This equation
is for the existing positive mixture of actual source futures;
it does not insert new physical jumps at rate kappa. Every later
actual mark remains. The actual marked product-reset component
has the different, fixed structural rate a_*.

Use the unchanged TBC observation

    O=X+tau V+W_tau,  c=L-tau,
    a_tau=tau^(1+1/sigma),
    copy row A_0^copy ell_copy(w),
    ell_copy(w)=<w>^(-d-sigma).                           (NCM2)

Fix 0<a<1 and put n=d+1,

    beta(v)=v/<v>,
    psi(v)=(1,a beta(v))/sqrt(1+a^2),
    G(v)=psi(v)psi(v)^T,  0<=G<=I.                       (NCM3)

All expectations and y integrals below also integrate the
unchanged measure of S. Define scalar and matrix output densities

    P_i(y)=int k_tau(y-x-tau v) nu_i(dx,dv),
    M_i(y)=int G(v)k_tau(y-x-tau v) nu_i(dx,dv),
    P=P_0+P_1,  p=P_1/P,  r=Pp(1-p),  M=M_0+M_1.         (NCM4)

Let W(y) be the symmetric minimizer of

    F_M(W)=Tr[W M_0 W+(I-W)M_1(I-W)].

Equivalently,

    MW+WM=2M_1,    0<=W<=I.                              (NCM5)

Write R(y)=F_M(W), Rcal=int R(y)dy, and Bcal=int r(y)dy.
SMB26 gives the exact uniform comparison

    ((1-a^2)/(1+a^2))^2 Bcal<=Rcal<=Bcal.                (NCM6)

Thus every established positive scalar coarse face transfers to
Rcal, and its native near-bit fine face transfers without an
inverse covariance factor. This is a different risk from the
parallel-sum trace. No endpoint density or matrix floor is needed
for the comparison.

For completeness, at positive physical age and observation floor
M is positive definite on every nonzero birth fiber: the exact
phase-box proof BLC7 applies unchanged, and the vectors psi at
0,e_1,...,e_d span R^n. The positive copy kernel preserves this.
There is no need for a uniform inverse bound. The canonical
singular extension in SMB7 also defines the risk at all other
fibers; zero-mass fibers can be omitted.

## 2. Bounded matrix scores do not require conditioning bounds

The relative TBC copy scores give, in Loewner order,

    -C a_tau^(-1)M_i<=partial_j M_i<=C a_tau^(-1)M_i,
    -C a_tau^(-2)M_i<=partial_j partial_k M_i
                                      <=C a_tau^(-2)M_i. (NCM7)

At every positive definite M these imply

    |D_y W|<=C_n a_tau^(-1),
    |D_y^2 W|<=C_n a_tau^(-2),                           (NCM8)

with no dependence on the condition number of M.

Here is a full finite-dimensional proof. If the symmetric X solves
MX+XM=2H and |M^(-1/2)HM^(-1/2)|<=b, the integral inverse of
the Sylvester map gives -bI<=X<=bI. In an eigenbasis of M,
with eigenvalues lambda_i, put C=M^(-1/2)HM^(-1/2). Then

    X_ij=2 sqrt(lambda_i lambda_j) C_ij/(lambda_i+lambda_j),
    (M^(1/2)X M^(-1/2))_ij
                         =2lambda_i C_ij/(lambda_i+lambda_j).

Its Frobenius norm is at most 2 sqrt(n)b. Applying this first
to H=M_1 proves the same weighted bound for W. Differentiating
NCM5 gives

    M(DW)+(DW)M=2DM_1-(DM)W-W(DM).

NCM7 and the weighted bound for W make the right side relatively
bounded by C a_tau^(-1)M. The same inverse argument bounds DW
both in ordinary norm and in the weighted similarity norm.
Differentiate once more: every new term is either D^2 M_i,
D^2 M times W, or DM times DW. Their relative norms are bounded
by C a_tau^(-2), proving NCM8. No differentiable eigenbasis is
used; the eigenbasis calculation is only a pointwise estimate.

There is also a risk-weighted score estimate. Put
e_i(y,v)=(iI-W(y))psi(v), and s_j=partial_j log k_tau.
Differentiate the least-squares stationarity against any fixed
symmetric H. It gives

    Tr[(partial_j W)M H]
      =sum_i int s_j e_i dot H psi(v)
                                  k_tau nu_i(dx,dv).

Taking H=partial_j W and using |s_j|<=C/a_tau yields

    Tr[(partial_j W)M(partial_j W)]
                         <=C a_tau^(-2)R(y).             (NCM9)

This estimate uses the CURRENT same prior; it is not a score
estimate for a reset prior fitted elsewhere.

## 3. A full natural feature injection

The actual natural generator is exactly NLA10, including its
canonical drift and every large receiving mark. NCF26 proves
for the unnormalized chart the uniform bound

    L^g G+2C_0 G>=b_a diag(0,I_d),                       (NCM10)

with b_a=a_* c_eta a^2/[2(1+a^2)] for our normalization, where
c_eta I=int beta beta^T eta and c_eta>0. Its proof uses:

* the actual marked reset, giving
  Gamma^g(z_v dot beta)>=a_* c_eta |z_v|^2;
* the full-tail bound |L^g beta|<=C, with no row derivative;
* the exact product rule L^g f^2=2f L^g f+Gamma^g f.

The same conclusion follows directly from NLA10: beta is bounded
C2, the small row and canonical drift have structural bounds,
and the full natural large-row rate is uniformly finite. The
receiving region near zero at large sender velocity is included.

A useful strengthening is

    BOX:  L^g G+C_a G>=c_a I_n,  c_a>0.                 (NCM11)

Indeed, for phi=z dot psi,

    |z|^2<=2(1+a^2)phi^2+(1+2a^2)|z_v|^2.

Adding one further copy of phi^2 to NCM10 gives NCM11 with
C_a=2C_0+1 and
c_a=min{[2(1+a^2)]^(-1), b_a/(1+2a^2)}. The coefficient a
is fixed positive; this full-I injection degenerates as a tends
to zero. It is a genuine natural-generator statement, not an
application of original increment evenness to a non-even row.

## 4. The complete physical, copy and source identity

For one mark w write

    Delta W=W(y+tau w)-W(y),    E_i(y)=iI-W(y),
    Q(z,w)=q_s(z,w)g(v+w)/g(v).

The receiving feature matrices at the CURRENT sender output are

    A_i(y,w)=int Q(z,w)G(v+w)
                         k_tau(y-x-tau v)nu_i(dx,dv),
    A(y,w)=A_0(y,w)+A_1(y,w).                           (NCM12)

These are not M_i, and generally not a scalar multiple of M_i.
Define

    Fcal=-sum_i E_(nu_i,copy) Tr[E_i(y)^2 L^g G(V)],

    Jcal=2 PV int int Tr[Delta W (A_1-A W)]dy nu(dw),

    Dcal=int int Tr[Delta W A Delta W]dy nu(dw)>=0,

    Ccal=int int A_0^copy ell_copy(w)
                        Tr[Delta W M Delta W]dy nu(dw)>=0.        (NCM13)

The trace in Jcal equals its version with
A_1-(AW+WA)/2, because Delta W is symmetric. The principal
value is the original symmetric-PV convention; equivalently it
is the compensated natural expression plus its exact drift.

For the literal product source, write

    N_i(y)=int G(v)k_tau(y-x-tau v) B_i(dx,dv).

Let Z(y) be its OWN symmetric minimizer and R_B(y) its risk.
The exact source at the CURRENT W is

    Scal=kappa[Rcal-int sum_i Tr[E_i(y)^2 N_i(y)]dy]
         =kappa[Rcal-int R_B(y)dy
                      -int Tr[(Z-W)N(Z-W)]dy],  N=N_0+N_1.       (NCM14)

The refitting gap is nonnegative and retained with its sign.
It is not legitimate to replace the current source loss by R_B.

The full reverse-age ledger is

    BOX:  Rcal'=Fcal+Jcal-Dcal+Ccal+Scal.                (NCM15)

To verify the signs, the reverse physical term before splitting is

    -sum_i E PV int Q(z,w) {
      Tr[G(v+w)E_i(y+tau w)^2]-Tr[G(v)E_i(y)^2]}nu(dw).

Keep E_i(y) frozen in the feature difference to obtain Fcal.
For the remainder use the exact symmetric square identity

    F_A(W)-F_A(W+Delta W)
       =2Tr[Delta W(A_1-AW)]-Tr[Delta W A Delta W],

giving Jcal-Dcal with the receiving feature in NCM12. The copy
changes y but not V. Its linear term is
-2Tr[Delta W(M_1-MW)]=0 by NCM5, leaving +Ccal. The source is
the envelope derivative NCM14. Focal transport cancels exactly
against dX=V dc. These computations prove NCM15.

All terms are legitimate at a fixed positive observation floor.
NCM8 bounds output derivatives, G is bounded C2, and the original
row is even. The small symmetric-PV sum has O(|w|^2) after the
first-order cancellation, including the g-ratio's odd part. The
large natural row has bounded total rate; the full copy tail is
finite. Dcal and Ccal are finite by the first-difference bound.
One may first use mark annuli and compact phase localization,
cancel transport, and then remove the cutoffs by these bounds.
There is no assumption that the natural row itself is even and
no unproved velocity first moment is required. Endpoint terms
are the actual risk values at the chosen physical/observation
faces. No reset receiver or exit-causing mark is excluded.

## 5. The retained negative deviation term

Applying NCM11 to the fixed nonnegative loss matrices E_i(y)^2
gives

    Fcal<=C_a Rcal-c_a Tcal,

    Tcal=int [P_0 Tr(W^2)+P_1 Tr((I-W)^2)]dy
         =int P Tr[(W-pI)^2]dy+n Bcal.                 (NCM16)

Thus the exact identity has the useful consequence

    Rcal'<=C_a Rcal-c_a Tcal
                         +Jcal-Dcal+Ccal+Scal.          (NCM17)

Tcal is finite and nonnegative. It retains the Euclidean matrix
deviation from the scalar predictor as well as n times ordinary
binary risk. It can pay bounded components of a future estimate;
it has no automatic factor 1/tau.

## 6. What this does and does not close

The scalar-posterior determinant in LDC26 has an additional
predictor-refit derivative in its source. The symmetric matrix
risk removes that derivative by its own envelope theorem, while
changing the risk and its physical current. SMB26's cone
comparison ensures that this change keeps both native faces.

The two remaining issues are exact and visible in NCM17:

1. The linear physical term uses A_i(y,w), which contains the
   ACTUAL row and the receiving G(v+w). Stationarity for M_i
   does not cancel it. Neither bounded W nor NCM11 identifies
   these different measures.
2. Scal still compares the current recent risk with a literal
   product loss at the same predictor. Its favorable refit gap
   does not by itself assign a sign to the entire difference.

NCM9 alone is a copy-scale bound and can produce a critical
1/tau cost after the full stable mark integral. It must not be
reported as an integrable clock. Likewise, replacing G(v+w)
by G(v) inside Dcal changes the physical square and requires
an explicit paid estimate. No such replacement is made here.

A next concrete route is to estimate Jcal+Ccal+Scal against
the simultaneously retained Dcal and Tcal using the exact
product source chronology. A merely favorable feature reaction,
an auxiliary full-law information bound, or a positive conditional
matrix determinant is not a substitute for that estimate.

## 7. Source binding and prior scope

SMB26 v1, d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42, supplies
the symmetric minimizer, its exact gap, and the sharp cone-risk
comparison. NCF26 v1, 2f13418b8e84a6e5243070a0be7848c747f66b07,
supplies the same-natural-generator bounded-chart proof. Both
were derived in communication among root, fourier_contrast and
native_information; this is not an independent review of them.

NLA, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, HVR,
39f5d7e13dbbb32466bbae912a7c1c5a05834c14, and TBC,
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc, specify the actual
law, seeded source, copy and full-tail conventions. BLC26 v2,
9675387c07ba3257a62d1e6d53048a951022ab4a, supplies the phase-box
positivity argument used only to justify a pointwise positive
matrix at fixed floors, not a uniform inverse norm.

PMR and PSC already prove bounded projective positive matrix
reactions and retain their kinetic currents: blobs
4dcef68acd1b0451c632e298d8b8a335a5ebec52 and
86c3da91a570cad39ffb59f08304933e663323be. They do not establish
the source/current estimate missing in NCM17. No unrestricted
kinetic Holder theorem or new density conclusion is claimed.
