# Full-current dual invariance exposes an original regression square

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **RDI34**.
Status: exact coefficient identity, original-source error estimate and
an equivalent constrained objective up to a vanishing native error.
No sign of the remaining nonnegative-square curvature is asserted.

Complete inputs read: PTS34
**1f42952965916a45d0d37cd245a8e80580bb04c9**; NTR34
**3b46e22df72dd6ae53dce9107407bc1a080b4ef9**; ODP32 and its matching
audit; TDP34, TQB34 and TNF34. NTR already gives the finite-TAIL
regression identity. The point here is the FULL-current coefficient:
without a mark-dependent tail mask its natural W coefficient is a
single scalar, and the exact ODP constrained dual is invariant under it.

## 1. Same-law quantities and the exact second-difference identity

Fix the actual conservative passive ODP law, a classical stage j,
physical time t, and finite ages `0<e<H`. All expressions below are
formed from this SAME law. Let

    mu_i=Law(Z_t;I=i),   mu=mu_0+mu_1,
    r(z)=dmu_1/dmu(z),
    pi_h=(K_h*mu_1)/(K_h*mu),
    A_h=K_h*pi_h,        B_h=K_h*pi_h^2.

The symmetric kernel is the declared triangular observer. Use the
RAW classical W_j, not its clipping, and set

    R_h(z)=B_h(z)-2W_j(z)A_h(z)+W_j(z)^2
          =int K_h(y-z)[pi_h(y)-W_j(z)]^2dy >=0,

    Rbar(z)=int_e^H w_age(h) R_h(z)dh,
    tau_nat(z)=2int_e^H w_age(h)[W_j(z)-A_h(z)]dh,
    w_age(h)=(H/h)^delta.                          (D1)

The raw W_j is bounded at each finite classical stage, but no uniform
pointwise bound for tau_nat in j is asserted. Its finiteness is enough
for the exact dual invariance below.

Let `a(z,w)=delta_(0,w)^2 W_j(z)`. The FULL age-integrated passive
current coefficient, with no SFG tail mask, is

    c_full(z,w)=int_e^H w_age(h)
                    [delta_w^2 B_h(z)-2r(z)delta_w^2 A_h(z)]dh.
                                                            (D2)

Here `delta_w^2 f=f(z+(0,w))+f(z-(0,w))-2f(z)` and

    G_w(f,g)=Delta_+w f Delta_+w g
                         +Delta_-w f Delta_-w g.

The exact product formula is

    c_full=delta_w^2 Rbar-tau_nat a+E,

    E= -[int_e^H w_age dh] G_w(W_j,W_j)
       +2int_e^H w_age G_w(W_j,A_h)dh
       +2int_e^H w_age [W_j-r]delta_w^2 A_h dh.    (D3)

To verify it, expand `delta^2(W A)` by the two signed increments
and `delta^2(W^2)=2W delta^2 W+G_w(W,W)`. This gives

    delta_w^2 R_h
       =delta_w^2 B_h-2W_j delta_w^2 A_h
          +2(W_j-A_h)a+G_w(W_j,W_j)-2G_w(W_j,A_h),

and D3 follows after adding the literal source-posterior difference.
No derivative of the row or of the posterior in physical time is taken.

## 2. The complete error is paid on the original live carrier

TDP and `0<=pi_h<=1` imply

    int |delta_w^2 A_h(z)|nu(dw)<=C/h,
    Gamma_nu(A_h)(z)<=C/h.                         (D4)

For example combine the bounded range with the first/second derivative
bounds at velocity scale `h^(1/sigma)`, and integrate the two stable
mark regions. These estimates hold for EVERY source z and retain both
tails.

Let the actual original row satisfy `q>=ell`. On live sources,
the Cauchy--Schwarz bounds are therefore

    int G_w(W_j,W_j)nu(dw)
                         <=(2/ell)Gamma_q W_j,
    int |G_w(W_j,A_h)|nu(dw)
                         <=C h^(-1/2)sqrt(Gamma_q W_j).     (D5)

Define the honest original resources

    E_j=int_0^T E[1_(t<tau_j)Gamma_q W_j(t,Z_t)]dt,
    f_j=sup_(t<=T) E[1_(t<tau_j)|W_j(t,Z_t)-r(t,Z_t)|],
    J_crit=int_e^H w_age(h)dh/h.

For `0<=delta<1/2`, integrating D3--5 first in the original physical
source/time measure gives

    int_0^T E[1_(t<tau_j)int |E(t,Z_t,w)|nu(dw)]dt
       <=C H E_j/(1-delta)
         +C sqrt(T H E_j)/(1/2-delta)
         +C T J_crit f_j.                         (D6)

There is NO inverse SFG split parameter here because this is a full
kernel derivative estimate. The same bound holds on any smaller
age wedge by restriction before applying these nonnegative bounds.

The physical source posterior in f_j is legitimate. Conditional
Jensen gives `E|I-r(Z_t)|=2int r(1-r)dmu`. This is at most twice
the error of the actual clipped-W classifier, hence `O(alpha)`
plus the true exited mass by the ODP/PCA native estimates. The raw
live W square fidelity is `O(alpha)+o_j(1)` by ODP, so

    f_j<=C_T sqrt(alpha)+o_j(1)+C P(tau_j<=T).      (D7)

In particular E_j=O(alpha)+o_j(1), and D6 tends to zero on the
QFF diagonal or the slower fine diagonal under discussion, whenever
`sqrt(alpha) J_crit ->0`, with j taken first. All receiving jumps
in E_j are the original ones, including crossings of the true stop.

No raw post-exit square-work estimate is assigned. When using the
original bounded c_full current, sources after the first exit cost
at most `C J_crit P(tau_j<=T)` because D4 also bounds the absolute
full coefficient integral. The regression representation D3 and its
source estimate are used only on the live carrier. This prevents an
unjustified estimate of an unbounded raw-W regression current after
exit or after a re-entry into the source box.

## 3. Exact scalar invariance of the original-drift dual

On any finite control annulus A, ODP's primal gain is

    D_A(c,a)=sup{(1/2)int_A c u nu:
                    l<=u<=r_control, int_A a u nu=0}.

For every finite source scalar tau_0,

    D_A(c+tau_0 a,a)=D_A(c,a).                     (D8)

This is an exact identity on the primal feasible set. It does not
require estimating or selecting an optimal dual multiplier. Also,
because every admissible control is uniformly bounded,

    |D_A(c+E,a)-D_A(c,a)|<=C int_A |E|nu.          (D9)

Combining D3, D8 and D9 gives

    |D_A(c_full,a)-D_A(delta^2 Rbar,a)|
                                       <=C int_A |E|nu.    (D10)

Thus, after integration over the ORIGINAL live source/time carrier,
the constrained transverse gain for the full passive current differs
by a vanishing native error from the gain for curvature of the ONE
nonnegative test Rbar. In particular the prior exact dual lower bound
becomes

    D_A(c_full,a)
       >=(lambda/4)inf_tau int_A
                    |delta^2 Rbar-tau delta^2 W_j|nu
                                          -C int_A |E|nu. (D11)

The scalar tau_nat is eliminated exactly, even if its pointwise size
depends on j. This is different from proving that the OPTIMAL scalar
tau in D11 is bounded; no such conclusion follows.

## 4. Relation to the actual optimized law and its regularizations

PTS's finite-stage construction extends to c_full by setting the
tail mask theta_h identically one. Its previous crude finite-tail
bound is replaced by

    int |c_full(z,w)|nu(dw)<=C J_crit,             (D12)

which follows from D4 and the same estimate for B_h. The annular
projection and integrated source-posterior TV proof are unchanged.
The corresponding positive-renewal construction and actual W-drift
budget must be performed for this full-current objective. A law
optimized only for PTS's masked tail is NOT asserted to optimize D2.

For completeness the output cutoff/padding can still be removed in
the original scalar comparison. The positive kernel envelope

    G_h(z)=int |delta_(0,w)^2 K_h(z)|nu(dw)

belongs to L1 by TDP and has norm at most C/h. For h in a fixed
positive compact interval its tails are uniformly integrable: split
the mark integral into small, intermediate and large marks; use the
uniform L1 second-derivative bounds for the first, L1 translation
continuity/tightness of the fixed kernel family for the second, and
the integrable stable mark tail for the third. Convolution with the
uniformly tight upper-row source laws then controls the omitted
output part even in the ABSOLUTE coefficient norm of D9. On output
compacts, the uniform positive observed-density lower bound from
PTS removes padding. The unchanged actual law need not converge in
total variation as these regularizations are removed.

Rbar also has the right mass interpretation on live sources. Expanding
the two squared losses gives

    |E[1_(t<tau_j)R_h(Z_t)]-M(t,h)|
       <=2sqrt(E[1_live|W_j-I|^2])
           +E[1_live|W_j-I|^2]+P(tau_j<=T).        (D13)

Thus its integrated mass is the observed overlap up to a vanishing
native error. Positivity and this mass comparison do NOT control its
signed receiving curvature against the actual nonstationary law.

## 5. What remains after this reduction

The full-current scalar invariance is unavailable for the literal
tail coefficient alone, since theta_h(w) makes its natural W
multiplier depend on the mark. NTR still pays that explicit tail
term directly by source Cauchy--Schwarz; it cannot silently identify
it with one scalar in ODP's equality constraint.

In the full-current organization, D10--11 narrow the genuine dual
gate to `delta^2 Rbar` modulo the original W curvature. A nonnegative
test can have a negative generator at some sources, and its
constrained optimized adjoint action need not have a declared sign.
No generic nonnegative-square argument, unrestricted multiplier
bound, or independent extra gain is asserted. The optimization
comparison is an alternative representation of the SAME actual
physical current and must not be added a second time to that
current's decomposition in TQB.
