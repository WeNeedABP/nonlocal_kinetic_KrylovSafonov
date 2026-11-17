# Translation-covariant bounded matrix features and the exact product-source energy

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: TCM26, version 1.
Status: complete auxiliary candidate; independent audit required.
The physical law, copy, and literal source are unchanged. The
feature is a separate choice from NCM26's coordinate chart.

This removes a receiving-feature mismatch by an exact orthogonal
representation of velocity translation. It also gives an all-tail
product-source energy for the corresponding COVARIANT increments.
The actual copy uses ordinary increments, so its connection cost
must still be retained. No native source sign is inferred.

## 1. A uniformly conical translation representation

Fix 0<a<1, put n=1+2d, and define

    beta(v)=d^(-1/2)(cos(v_1),sin(v_1),...,cos(v_d),sin(v_d)),
    psi(v)=(1,a beta(v))/sqrt(1+a^2),
    G(v)=psi(v)psi(v)^T.                                  (TCM1)

Then |beta|=1 and |psi|=1. Let T_w be the orthogonal block
matrix with a leading scalar 1 and rotation by w_j on the
j-th cosine/sine block. Exactly,

    psi(v+w)=T_w psi(v),
    G(v+w)=T_w G(v)T_w^T,
    T_(w+z)=T_w T_z=T_z T_w.                              (TCM2)

Write B_j=(partial_(w_j)T_w)|_(w=0), a fixed skew-symmetric
matrix. The matrices B_j commute. The common acute cone of
TCM1 gives SMB26's SAME risk comparison

    ((1-a^2)/(1+a^2))^2 Bcal<=Rcal<=Bcal,                 (TCM3)

where Rcal is the symmetric matrix square risk for these features.
Thus changing this auxiliary feature keeps the native two faces.

The full natural feature injection also persists. The components
of beta are bounded C2, hence NLA10--12 give |L^g beta|<=C.
The covariance of beta under the strictly positive Student eta
is positive definite: a linear combination of its sine/cosine
components with zero variance would be constant eta-almost
everywhere, hence everywhere by continuity. The distinct
coordinate trigonometric modes and the constant function are
linearly independent, so every coefficient would vanish. Finite
dimension then gives a positive covariance eigenvalue.

The ACTUAL marked eta reset therefore gives
Gamma^g(z dot beta)>=c|z|^2. The NCF/NCM scalar-square proof
applies without change and yields

    L^g G+C_a G>=c_a I_n.                                (TCM4)

No periodicity of the actual state, coefficient, or physical
velocity is imposed. Only these bounded test functions are periodic.

## 2. Exact true-product moment conjugation

Let the literal colored source be

    B_i(dx,dv)=m_i(dx)eta(v)dv,

with arbitrary finite spatial measures m_i. Keep the exact TBC
kernel k_tau and put

    N_i(y)=int G(v)k_tau(y-x-tau v)m_i(dx)eta(v)dv.

For matrix fields define the group action

    (K_w H)(y)=T_w^T H(y+tau w)T_w.                       (TCM5)

Changing variable u=v+w in N_i(y+tau w) proves

    K_w N_i(y)
       =int G(v)k_tau(y-x-tau v)m_i(dx)eta(v+w)dv.        (TCM6)

This is an exact identity with the original product source. It
is not a statement for the actual evolved population. The source
posterior Z(y) is the symmetric minimizer for (N_0,N_1). Orthogonal
equivariance of the objective implies that K_w Z is precisely the
symmetric minimizer for the pair (K_w N_0,K_w N_1).

Since |D log eta|<=C, the reweighting eta(v+w)/eta(v) differs from
1 by at most C|w| for |w|<=1 and is bounded above and below by
fixed positive constants on that range. Write

    Delta_w^cov Z=K_w Z-Z.

Then the finite perturbation stationarity gives the risk estimate

    Tr[(Delta_w^cov Z)N(Delta_w^cov Z)]
                    <=C|w|^2 R_B(y),  |w|<=1,           (TCM7)

where N=N_0+N_1 and R_B is the source's OWN symmetric risk.

Here are the details. At fixed y write dmu_i for
k_tau m_i eta(v)dv, e_i=(iI-Z)psi, Delta=Delta_w^cov Z, and
r_w=eta(v+w)/eta(v). Stationarity of Z and of Z+Delta under
the original and reweighted moment pairs, respectively, gives

    sum_i int e_i dot Delta psi dmu_i=0,
    sum_i int r_w |Delta psi|^2 dmu_i
       =sum_i int (r_w-1)e_i dot Delta psi dmu_i.

Cauchy--Schwarz with weight r_w bounds the left side by
the square root of itself times
[sum_i int (r_w-1)^2/r_w |e_i|^2 dmu_i]^(1/2).
The ratio bound is C|w|^2, and r_w is uniformly bounded below.
This proves TCM7. No inverse moment matrix enters.

## 3. Infinitesimal product scores in the same frame

The exact infinitesimal form of TCM6 is

    tau partial_j N_i=B_j N_i+N_i B_j^T+H_(i,j),

    H_(i,j)=int G(v)k_tau(y-x-tau v)m_i(dx)
                                      partial_j eta(v)dv.       (TCM8)

The logarithmic Student score is bounded, so
-CN_i<=H_(i,j)<=CN_i. Define the covariant derivative of the
source predictor by

    D_j^cov Z=tau partial_j Z-[B_j,Z].                    (TCM9)

Differentiating the Sylvester equation and using the common
orthogonal connection gives

    N(D_j^cov Z)+(D_j^cov Z)N
                         =2H_(1,j)-H_j Z-Z H_j,
    H_j=H_(0,j)+H_(1,j).                                (TCM10)

The right side is exactly the relative-score perturbation, with
no feature-derivative remainder. In particular the NCM relative
Sylvester estimate and stationarity give

    |D_j^cov Z|<=C_n,
    Tr[(D_j^cov Z)N(D_j^cov Z)]<=C R_B(y).               (TCM11)

The second assertion also follows by dividing TCM7 by the square
of a coordinate increment and taking its limit. Relative second
Student derivatives give bounded second covariant derivatives
by the same differentiated Sylvester proof. These are product
scores; NCM's ordinary recent predictor only has the TBC scores
at a_tau, absent a separately proved refit estimate.

## 4. An exact all-tail covariant product-copy energy

Let

    L_copy f(v)=PV int A_0^copy ell_copy(w)
                                      [f(v+w)-f(v)]nu(dw),

and let the corresponding matrix group generator be

    L_copy^cov H(y)=PV int A_0^copy ell_copy(w)
                                      [K_wH(y)-H(y)]nu(dw).

Equation TCM6 gives

    L_copy^cov N_i(y)
       =int G(v)k_tau(y-x-tau v)m_i(dx)L_copy eta(v)dv.   (TCM12)

The exact Student/copy pair has

    |L_copy eta(v)|<=C A_0^copy eta(v).                 (TCM13)

This is HVR17. A direct full-tail check is short: on |w|<=1,
the paired second difference of eta is at most C eta(v)|w|^2.
On |w|>1 the copy density ell_copy(w)|w|^(-d-sigma) is bounded
by C eta(w), because both have tail exponent 2(d+sigma).
The convolution inequality eta*eta<=C eta follows by splitting
|u|>=|v|/2 from |v-u|>=|v|/2 and using integrability of eta.
It retains the far incoming region u near zero. This proves
TCM13, with the paired small-mark integral finite for sigma<2.

Consequently, in Loewner order,

    -C A_0^copy N_i<=L_copy^cov N_i<=C A_0^copy N_i.

The group action K_w is self-adjoint after integration in y and
averaging the even mark measure: changing y to y+tau w sends
its trace dual to K_(-w), and T_(-w)=T_w^T. Thus stationarity
of the source predictor gives the EXACT identity

    Ecal_B^cov
      :=int int A_0^copy ell_copy(w)
           Tr[(Delta_w^cov Z)N(y)(Delta_w^cov Z)]nu(dw)dy
       =sum_i int Tr[(iI-Z)^2 L_copy^cov N_i]dy
       <=C A_0^copy int R_B(y)dy.                       (TCM14)

There is no factor 1/tau and no tail cutoff. The linear term
after expanding the square vanishes because Z is the SAME
source prior's symmetric minimizer. Small marks are legitimate
by TCM7, and large marks by bounded Z and the finite copy tail.

## 5. What the exact physical ledger becomes

For the ACTUAL recent population retain its own predictor W
and let M_i be its moment output densities. Define sender matrices

    C_i(y,w)=int Q(z,w)G(v)k_tau(y-x-tau v)nu_i(dx,dv),
    C=C_0+C_1,
    Delta_w^cov W=T_w^T W(y+tau w)T_w-W(y).              (TCM15)

The receiving feature identity TCM2 now gives the full reverse
physical loss contribution exactly as

    Jcal_cov-Dcal_cov,

    Jcal_cov=2 PV int int
              Tr[Delta_w^cov W(C_1-CW)]dy nu(dw),
    Dcal_cov=int int
              Tr[Delta_w^cov W C Delta_w^cov W]dy nu(dw)>=0.      (TCM16)

The frozen feature reaction in NCM is included inside TCM16;
it has not been discarded. One may recover it by splitting the
rotation from the ordinary output shift and using TCM4.

The ACTUAL copy changes O but not the physical V. Its positive
square is therefore still

    Ccal_plain=int int A_0^copy ell_copy(w)
         Tr[(W(y+tau w)-W(y))M(y)(W(y+tau w)-W(y))]dy nu(dw).

The literal source is exactly NCM14 with these features. Hence

    Rcal'=Jcal_cov-Dcal_cov+Ccal_plain+Scal.             (TCM17)

In particular Ccal_plain is NOT the covariant energy in TCM14.
Replacing it would omit the finite-dimensional rotation connection.
Nor can W be replaced by Z without a same-law paid refit. The
coefficient-weighted C_i in TCM15 also differ from M_i, so the
physical linear term does not vanish by stationarity.

## 6. Scope and source checks

The new exact statements are the bounded translation feature,
the true-product conjugation TCM6, its likelihood/score estimates,
and the complete-tail covariant energy TCM14. They retain the
actual source and do not rely on a posterior-density floor.

SMB26 v1 (d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42)
supplies the symmetric regression algebra. NCM26 v1
(6f0089762906965e7e1f3752547c47d74484abe1) supplies the full
ledger and relative Sylvester argument; it has been independently
audited by fourier_contrast. NCF26 v1
(2f13418b8e84a6e5243070a0be7848c747f66b07) supplies the natural
feature-generator method. HVR
(39f5d7e13dbbb32466bbae912a7c1c5a05834c14), NLA
(a0b78dd9cf86ae5c47327a3028c7754b878fd8e9), and TBC
(f23d3bc7796fb18dc49b423d1a43ad40fd456cfc) fix the exact
source, complete natural row and copy.

The remaining native task is to pay the current-source and
connection terms in TCM17 with its retained physical square and
the true source chronology. The algebra does not give a sign for
Scal. No full kinetic Holder resolution is claimed.
