# The full residual current has a finite native budget and a scalar dual

Date: 20 November 2026. Author: `/root`.
Identifier: **FUC34**.
Status: exact full-current balance, overlap-relative negative bound,
uniform actual coefficient budget, and an explicit global scalar dual.
No favorable sign of the optimized current is proved.

Inputs read completely: TDP34, TQB34, HLC34, SWQ34, GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd** with its audit
**fe905a25c972fe4c8605949c536f0f1beed8f2ed**, RDI34
**4903daad66fdd056082233bfc6006885d3450e89**, and UNW34
**2d1e85ff61a98175e0d50bb1bea9cb209cef7c60**. UNW already
proves an unweighted fixed-split TAIL gate and its absolute
coefficient bound. Here the source-relative kernel estimate extends
the latter to ALL original marks and permits a direct full-current
organization without introducing a flux split parameter.

## 1. Positive backprojected tests have relative derivatives

For one actual passive pair mu_i, put

    a_i=K_h*mu_i,   a=a_0+a_1,   pi=a_1/a,
    M(h)=int a pi(1-pi),
    T_0=pi^2,      T_1=(1-pi)^2,
    phi_i=K_h^*T_i >=0.

The exact identity is sum_i int phi_i dmu_i=M(h). TDP's
relative derivatives and translations for the triangular K_h
pass through convolution with the bounded nonnegative T_i:

    |D_v^2 phi_i(z)|<=C h^(-2/sigma)phi_i(z),
    phi_i(z+(0,w))<=C(1+|w|h^(-1/sigma))^M_* phi_i(z).
                                                               (F1)

Consequently, for |w|<=h^(1/sigma),

    |delta_w^2 phi_i(z)|
                   <=C h^(-2/sigma)|w|^2 phi_i(z).            (F2)

Taylor's integral formula uses F1 along the segment; its relative
shift factor is bounded on this particular mark ball. These are
full receiving estimates, not compact-output estimates.

## 2. A full measurable residual row has an overlap-relative lower bound

Let 0<=r_z(w)<=C_r be the actual even residual row and let

    L_r phi(z)=(1/2)int delta_w^2 phi(z) r_z(w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.

On |w|<=h^(1/sigma), F2 bounds the absolute integral by
C h^(-1)phi_i(z). On the complement, the genuine unpaired
gain is nonnegative, so

    int_(|w|>h^(1/sigma))
          [phi_i(z+w)-phi_i(z)]r_z(w)nu(dw)
                                      >=-C h^(-1)phi_i(z).

Evenness identifies the two conventions. Thus the full physical
tested residual obeys

    C_r(h):=sum_i int L_r phi_i dmu_i
                                      >=-C M(h)/h.          (F3)

No row derivative, reference density or finite activity is used.
At positive h its complete paired integral is absolutely defined.
The bound is not small; it is a native finite-budget estimate.

## 3. The ALL-mark coefficient has an absolute native budget

Let r_i=dmu_i/dmu and define the literal paired coefficient

    c_h(z,w)=sum_i r_i(z)delta_w^2 phi_i(z).

For the small mark ball, F2 gives

    (1/2)int mu(dz)int_(|w|<=h^(1/sigma)) |c_h|nu
                                                <=C M(h)/h.

For its complement, use phi_i>=0 and
|delta^2 phi_i|<=phi_i(z+w)+phi_i(z-w)+2phi_i(z).
The exact common constant-kernel quadratic action A_E on any
symmetric mark region E is nonnegative. Therefore

    (1/2)int mu int_(|w|>h^(1/sigma)) |c_h|nu
                          <=A_(|w|>h^(1/sigma))+C M(h)/h
                          <=A_0(h)+C M(h)/h,

where A_0 is the full unit common stable action. Altogether,

    (1/2)int mu int |c_h|nu<=A_0(h)+C M(h)/h.       (F4)

For the exact full age objective c(t,z,w)=int_e^(H-zeta t)c_h dh,
triangle inequality and F4 give

    (1/2)int_0^T int mu_t int |c|nu
       <=int_(Omega_e) A_0 dhdt
                              +C int_(Omega_e)M(t,h)dhdt/h. (F5)

This concerns the complete coefficient and retains both signs.
Its proof is different from using a divergent all-mark outgoing
rate. It is valid for arbitrary finite passive source measures.

## 4. A direct unweighted full-current wedge

Take the actual selected row q in [ell,U]. Reserve
lambda_b=ell/2 and choose the triangular amplitude b=lambda_b/2.
Write r=q-lambda_b. BEFORE introducing any finite-flux split,
the exact TDP transport identity and quadratic common-action
identity give

    (partial_t-partial_h)M
       =(lambda_b-b)A_0+(1/h)A_(Jcal_h)
                                   +C_r+Source.             (F6)

All terms use the same physical source and observer. At positive
age the complete signed physical operator is legitimate by TDP's
L1 second-difference estimate and the flight-frame argument of
TNF. In particular sigma<=1 causes no unproved first-velocity-
moment step.

Integrating over the same unweighted shrinking wedge as SWQ gives

    Initial+(1-zeta)Sloping
       +(lambda_b-b)int_(Omega_e)A_0
       +int_(Omega_e)A_(Jcal_h)/h
             =Fine-int_(Omega_e)C_r-int_(Omega_e)Source.      (F7)

For any actual ODP/GOT/GST-type law with the verified native
own-height occupation bound, HLC's unweighted layer cake gives
int M/h<=B_* in the declared j-first/native limit. The fine and
true-exit debts vanish as in UNW. By F3 and F7,

    limsup int_(Omega_e) A_0 <=C B_*,
    limsup (1/2)int_0^T int mu_t int |c|nu <=C B_*.            (F8)

Constants may include the fixed physical horizon and reserves.
Initial overlap is uniformly positive, so the exact same balance
also forces

    liminf_(alpha->0) liminf_j
                    [-int_(Omega_e)C_(q-lambda_b)]>=c_init>0. (F9)

This is an ALL-mark residual-current gate. It does not assert
that the full current and the finite tail are the same object.
UNW's positive-flux allocation yields the stronger localized tail
gate separately. F9 is convenient when a full-current dual is
needed, because it has no tail mask and no split parameter.

## 5. Declare a fresh full-current GST objective

GST's construction applies with exactly this c, replacing PTS's
tail mask by one. Its finite preliminary bound is C log(H/e),
which is sufficient for the fixed-stage penalty and compact-map
construction. The full-current output cutoff/padding removal is
the L1 second-difference envelope argument already checked in
RDI. After the actual occupation budget is proved on THAT new
law, F8 gives the stronger uniform actual objective bound.

No tail-optimized law is relabelled as a full-current optimizer.
The control annulus A and every actual mark outside it remain.
The outside row is the constant ell baseline, whose tested
full residual current is nonnegative on that complementary
symmetric mark set.

Here is a useful explicit form of the finite global dual. Use
GST's source coefficient

    b_M(t,z,w)=(T-t)s_M(t,z)delta_w^2 W_j(t,z),
    m_c=(ell+U)/2,      d_c=(U-ell)/2,
    C_A=int_0^T int M_t int_A c nu,
    B_A=int_0^T int M_t int_A (k_*-m_c)b_M nu.

If the source allowance is A_M(u)<=d_alpha, the exact optimal
full residual objective is

    E_out+(m_c-lambda_b)C_A/2
      +inf_(tau>=0){ tau(B_A/2+d_alpha)
           +(d_c/2)int_0^T int M_t int_A |c-tau b_M|nu }.
                                                               (F10)

E_out>=0 is the literal constant-ell action on A's complement.
Also C_A>=0: it is twice the integrated quadratic action of the
state-independent common annular generator. Derive F10 by writing
q=m_c+v, |v|<=d_c, in the exact one-sided dual. The original
source target supplies tau int(k_*-m_c)b_M/2; the interval support
function supplies d_c|c-tau b_M|/2. All factors refer to the
paired-generator convention.

Thus the following sufficient condition is exact:

    B_A/2+d_alpha>=0  ==> optimal residual objective>=0.      (F11)

It simply says that the constant midpoint row is feasible for the
global source constraint. When this scalar is negative, F10
identifies the remaining competition between the negative original
source imbalance and the distance from the ONE positive ray
{tau b_M:tau>=0}. Neither F8 nor small source curvature alone
establishes F11 or controls that competition.

## 6. Scope and next mathematical action

The full-current organization eliminates coefficient derivatives
from the statement of the remaining gate, but not the need to
prove its sign. The actual full coefficient is uniformly L1
bounded in the native limit; an arbitrary bound for the global
dual multiplier does not follow when b_M degenerates.

The next action is to exploit the ORIGINAL own-field/time source
in F10, or obtain a quantitative native restriction on its positive
parallel mode. Exact all-increment rigidity, if used, must retain
its global-centre and full-mark hypotheses and cannot be inferred
from a merely small weighted distance under concentrating priors.
The unrestricted target remains open.
