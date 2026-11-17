# Power-affinity currents, exact bilinear marks, and the normalization clock

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **PBC28**, version 1.
Status: proved auxiliary identities and scoped normalization obstruction;
independent audit requested. The unrestricted target remains unresolved.

This resumes TCH27/MHD27 at an exact algebraic boundary. The symmetric
power affinity has a coefficient-divergence identity whose residual
vanishes at degree two. At that degree, every actual even physical mark
is represented exactly, without a Taylor remainder. The resulting
bilinear overlap is a collision density, however. Its natural bounded
normalization has a real dimensional clock and vanishes even when the
colors have identical diffuse laws. These facts prevent treating its
zero fine face as an information-theoretic contradiction.

## 1. Fixed-prior conventions

Use MHD27's actual Gaussian covariance `2C`, with `C>0` on `R^n`, and
physical map `L:R^D->R^n`. The original finite colored priors have total
mass at most one. A bounded symmetric matrix label obeys
`lambda Id<=A_lat<=Lambda Id`. Define

    P_i=mu_i*g_(2C), N_i=(A_lat mu_i)*g_(2C), A_i=N_i/P_i,
    D=(A_0+A_1)/2, Delta=A_1-A_0,
    h_p=(P_0 P_1)^(p/2), H_p=int h_p,
    M_p=int h_p D, 1<=p<=2,
    g=D_L log sqrt(P_0P_1), d=D_L log(P_1/P_0).

Here `D_L=L^T grad_y`; the unindexed D is the matrix mean. Zero-color
cases are identically zero. Otherwise Gaussian outputs are positive.
For complete elementary analytic justification one may first use compact
latent support. Gaussian score bounds then justify cutoff integration by
parts. The p=2 results below hold for arbitrary finite priors by bounded
Gaussian derivatives and the exact convolution formula, without latent
moments. No arbitrary-prior analytic extension of every p in (1,2) is
needed or asserted here.

All auxiliary covariance derivatives hold the prior, label, and L fixed.
As in MHD, `partial^L_ij` is the covariance derivative in
`(L_i L_j^T+L_j L_i^T)/2`; its heat generator is `D_(L,i)D_(L,j)`.
Write `Div_L M=sum_ij partial^L_ij M_ij` with ordered indices.

## 2. Exact symmetric-power matrix identity

Let J_p be minus the physical derivative of H_p for the local colored
flux `sum_ij D_(L,i)D_(L,j) N_(i,ij)`. There is no backward copy in this
formula. Direct integration by parts gives

    J_p=p int h_p [
       (p-1) g^T D g +(p-2)g^T Delta d/4-d^T D d/4
       +(p-1)(div_L D).g-(div_L Delta).d/4 ].          (PBC1)

For each potential entry, common heat of all fixed-label numerators gives

    partial^L_kl (M_p)_ij = int h_p [
       -p(p-1)D_ij g_k g_l+(p/4)D_ij d_k d_l
       +(1-p)(g_k D_l D_ij+g_l D_k D_ij)
       +(1/4)(d_k D_l Delta_ij+d_l D_k Delta_ij)].    (PBC2)

Consequently the whole coefficient-divergence term cancels in

    J_p+(p/2)Div_L M_p
      =p(2-p)/8 int h_p [
           4(p-1)g^T D g-2g^T Delta d-d^T D d ].    (PBC3)

For a derivation, write `l_0=g-d/2`, `l_1=g+d/2` and differentiate the
first variation `(p/2)h_p/P_i`. Its gradient is
`(p/2)(h_p/P_i)[(p-1)g+(-1)^i d/2]` (with i=0 giving the plus sign).
Pair this with `grad(P_i A_i)` to obtain PBC1. Under common heat,
`partial P_i=Delta_L P_i` and
`partial A_i=Delta_L A_i+2 l_i.grad_L A_i`.
The integrated Hessian term of h_p is
`p(p-1)h_p g tensor g-(p/4)h_p d tensor d`.
The cross derivatives of D give PBC2. Summing k=i,l=j and adding
`p/2` times that divergence to PBC1 leaves PBC3.

At p=1 this is exactly MHD6 with Theta=0. At p=2 it is the exact identity

    J_2+Div_L M_2=0.                                (PBC4)

A backward constant copy matrix Theta adds exactly

    partial_Theta H_p
       =-p(p-1)int h_p g^T Theta g
                              +(p/4)int h_p d^T Theta d

on the left current J_p. It must be retained. PBC4 does not say that
an arbitrary shrinking covariance copy is free.

## 3. The bilinear identity includes every actual even mark

Let an existing actual conservative kinetic law have its immutable
original bit, and original even row `lambda<=q_s(z,w)<=Lambda` against
`nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`. Retained predictable history is
allowed. Work in free kinetic coordinates, so a mark is `L_s w`.
For fixed s,C,w define

    A_w phi(y)=[phi(y+L_s w)+phi(y-L_s w)-2phi(y)]/2,
    N_i^w=(q_s(.,w)mu_s^i)*g_(2C),
    M_w=(1/2)int [N_0^w P_1+N_1^w P_0].             (PBC5)

The actual colored physical equation after observation is

    partial_s P_i|marks = int A_w N_i^w nu(dw).

This statement keeps the original row at its original sender; no
source-receiver symmetry is assumed. Auxiliary time `tau_w` applies
THE SAME self-adjoint translation generator A_w to all four arrays
P_0,P_1,N_0^w,N_1^w, with the latent row label frozen. Then

    partial_(tau_w) M_w
       =int [N_0^w A_w P_1+N_1^w A_w P_0]
       =partial_s H_2|the actual w-mark.            (PBC6)

Indeed differentiate both products in PBC5 and use self-adjointness of
A_w; the two copies of each term cancel its factor 1/2. Thus

    partial_s H_2|marks
           =int partial_(tau_w)M_w nu(dw).          (PBC7)

This holds for the FULL even row, not merely a small-mark Taylor
approximation. On a positive covariance floor all terms are finite:
`||A_w P_i||_infinity<=C_C min(|w|^2,1) mass(mu_i)`, and
`mass(N_i^w)<=Lambda mass(mu_i)`. The majorant is integrable against
nu. Paired compensation and every actual receiving tail are retained.
The proof works for arbitrary finite priors; no prior moments are used.

PBC7 is an exact continuum of mark-parameter derivatives. It is NOT a
single Gaussian-covariance derivative: the operator A_w is a symmetric
translation generator. Collapsing all its auxiliary parameters to a
single noise amplitude needs a further identity. For a local matrix
flux it reduces to PBC4, but arbitrary q(w) is not replaced by a scalar
multiple of one reference generator.

An actual source or killing measure contributes its literal bilinear
first variation `int P_(1-i) d(source_i)` after observation. A bound by
mass has the covariance-dependent constant `||P_(1-i)||_infinity`.
No exit value or source record is relabeled, and that floor dependence
cannot be omitted.

## 4. Exact collision representation and bounded normalization

At actual Gaussian covariance 2C, convolution gives

    H_2(C)=(8pi)^(-n/2)(det C)^(-1/2)
       int exp[-(z_0-z_1)^T C^(-1)(z_0-z_1)/8]
                                      mu_0(dz_0)mu_1(dz_1). (PBC8)

Set `U(C)=(8pi)^(n/2)(det C)^(1/2)H_2(C)`. Then

    0<=U(C)<=pi_0 pi_1<=1/4,
    C_1<=C_2 implies U(C_1)<=U(C_2),
    U(C)<=2^(n/2) B(C),
    B(C)=int P_0P_1/(P_0+P_1).                       (PBC9)

The covariance order follows pointwise in PBC8. For the Brier comparison,
`H_2<=||P_0+P_1||_infinity B` and total mass at most one gives
`||P_0+P_1||_infinity<=(4pi)^(-n/2)(det C)^(-1/2)`.
Thus a native linear B width budget also bounds U, with its actual weights.

The normalization is essential for arbitrary priors: if both colors are
atoms at the same location, then
`H_2=pi_0pi_1(8pi)^(-n/2)(det C)^(-1/2)` exactly. No C-independent
multiple of unnormalized H_2 is bounded as C decreases to zero.

It also changes the interpretation of the fine face. By bounded convergence,

    lim_(epsilon->0) U(epsilon C)
           =(mu_0 tensor mu_1){z_0=z_1}.            (PBC10)

In particular, if `mu_0=mu_1=(1/2)mu` for ANY diffuse probability mu,
then U tends to zero, although `B(C)=1/4` for every C. The vanishing
normalized collision face is therefore compatible with maximal color
ambiguity. PBC9 is an upper bound, not a comparison in both directions.
This is a diagnostic of the functional, not a counterexample to the
kinetic target.

## 5. The determinant clock and positive mixtures

For the local matrix flux let

    psi(C)=(8pi)^(n/2)(det C)^(1/2),
    N(C)=psi(C) M_2(C).

At fixed C and physical map L, PBC4 and the product rule give the exact
normalized equation

    partial_s U
       =Div_L N -(1/2) tr[C^(-1)L N L^T].           (PBC11)

Since `lambda U Id<=N<=Lambda U Id`, the second term is a true
nonnegative killing clock, between
`(lambda/2)tr(L^TC^(-1)L)U` and
`(Lambda/2)tr(L^TC^(-1)L)U`. At kinetic covariance scale its size is
critical. This conclusion does not rely on an estimate of the PBC3
residual; that residual is exactly zero at p=2. A moving covariance,
physical map, mark label or covariance domain retains its additional
chain-rule, shear and boundary terms as in CAS27.

For any positive differentiable scalar normalization psi the same formula
is

    partial_s(psi H_2)=Div_L(psi M_2)
                 -L(psi M_2)L^T : grad_C log psi.    (PBC12)

Thus changing a positive covariance weight does not discard its derivative.
A fixed positive mixture of bilinear functionals also remains homogeneous
of degree two in the original prior: replacing both colored priors by
m times themselves multiplies the mixture by m^2. It cannot be uniformly
comparable from below to a nonzero degree-one risk over all subprobability
priors. A density-dependent weight avoids this simple homogeneity test,
but adds its actual physical and covariance derivatives; no such weight
has been constructed or paid here.

For the actual coefficient-dependent covariance adjoint, writing
`A_eff=N/U` in PBC11 gives transport velocity
`-L A_eff L^T` and the displayed positive clock. A characteristic
constructed backward from an all-fine terminal covariance stays inside
kinetic Loewner bounds by ellipticity, but its Jacobian and this clock
remain. This observation is not a claimed adjoint construction at the
singular terminal point and does not yield a positive coarse mass uniform
in the fine covariance.

## 6. Verified finite-edge Hellinger algebra

The unfinished calculation preserved in the morning window is correct.
For one symmetric two-node exchange, write
`P_0(y)=h/r, P_1(y)=hr, P_0(z)=t/s, P_1(z)=ts`, and `R=r/s`.
Let the coefficient labels at y be A_0,A_1, at z B_0,B_1, and put
`D_y=(A_0+A_1)/2`, `D_z=(B_0+B_1)/2`,
`Delta_y=A_1-A_0`, `Delta_z=B_1-B_0`.
For `M=hD_y+tD_z`, actual physical coefficient exchange J_H and
unit common auxiliary exchange satisfy exactly

    J_H+(1/2)partial_aux M
       =-(hD_y+tD_z)(R+R^(-1)-2)/4
          +(t-h)(Delta_y+Delta_z)(R-R^(-1))/8.      (PBC13)

This follows by the four scalar first variations, or the independently
executed symbolic expansion below. Its cross term remains unpriced.
The identity `(R-R^(-1))^2=(R+R^(-1)-2)(R+R^(-1)+2)` shows why
Young's inequality leaves an extra likelihood-ratio factor. PBC13
therefore does not itself supply an all-contrast finite-mark estimate.

## Verification, provenance and next action

`experiments/product_power_and_edge_identity.py` independently expands
PBC3's scalar contractions and all eight variables in PBC13. Its actual
output `outputs/product_power_and_edge_identity.json` reports exact zero
residuals, including at p=2. This is symbolic algebra verification only.
The matrix tensor contractions and analytic scope are proved above and
still require independent written review.

Inherited source versions: MHD27
`c2e0d07b80642e25a6ac6931f9572e9bb28002da`; TCH27 v2
`23c4a61bf3d7e1a924e3880cc9b2c9ed1e13631a`; CAS27
`0c2ff526ce761e9809a6dc9e3e0a24a1252fac06`; unfinished finite-edge record
`4bb0bdd77290672dc37be7f3fe18ac69adabeafd`.

Next executable action: test an ACTUAL coefficient-dependent covariance
weight or prior-dependent normalizer in PBC12, retaining its derivatives,
coarse mass, determinant clock, all covariance faces and original full marks.
A fixed positive scale mixture alone does not create a degree-one entropy.
No target conclusion follows from PBC1--13.

Fixed new window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
