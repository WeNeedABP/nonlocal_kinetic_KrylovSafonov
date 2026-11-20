# Complete all-mark source freezing on a fixed-height core law

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **CAS34**.
Status: exact same-carrier all-mark action estimate, and its use on a
freshly declared two-global-constraint fixed-height law. This does not
supply a sign for the optimized current or make the PYR row satisfy
the new source constraints.

Complete inputs read: SFS34 **a9c9753262eb1293720ed86f525a573c889c582e**;
GBC34 **b349493d309a996f9d8be89564b88637489ceec6** and its independent
audit **852ee381b96e781f94565d4534aaff6d4781abf3**; FHK34
**7b81965cc5ec5ba73192298b41fda9f6c459033a** and audit
**a1eb55f2016535dd18cffdc149b28dcdc77ee1bc**; TDP34
**301a78ee51cf9631920dd14fe1927989dab99e2d**; QMT34
**7bf5c6334bb2b4c6e899d802caa505eacb2f694b**; SFT34
**a78684d3e91389a9ccc6af7344cdf0954485da12**.

## C1. The complete source pairing

Let mu_t be one actual live incoming parent, of mass at most M_*. It
may retain its immutable label. Let q(t,z,w) be its actual complete
increment-even stable row, bounded above by Lambda_*. Let r be any declared nonnegative even subrow of q, including q itself
or the full residual q-lambda_b. Both actual
height features g_i=G(H_i) use this SAME parent and physical row,
where G is the capped inverse-power function from GBC. Write

    n_i=K_h*(g_i mu_t),
    T_0=[n_1/(n_0+n_1)]^2, T_1=[n_0/(n_0+n_1)]^2,
    phi_i=K_h^*T_i,                    0<=phi_i<=1.

All tests here are the same PRE-tests. For the literal receiver
z'=z+(0,w), put

    X_fr(t,h)=sum_i int mu_t(dz) int r g_i(z)
                              [phi_i(z')-phi_i(z)]nu(dw),
    Y(t,h)=sum_i int mu_t(dz) int r {
          g_i(z')phi_i(z')-g_i(z)phi_i(z)
          -G'(H_i(z))[H_i(z')-H_i(z)]phi_i(z)}nu(dw).  (C1)

The full integrals use the original even-compensated convention.
At finite classical stages they exist by paired Taylor expansion.
They are not a finite post-population entropy difference.

Set

    B(t)=sum_i int mu_t(dz) int q D_G(H_i(z'),H_i(z))nu(dw),
    D_G(H',H)=G(H')-G(H)-G'(H)(H'-H)>=0.              (C2)

This is the original FULL cap-composition birth; it includes cap
concavity. SFS gives |g_i'-g_i|^2<=4D_G. Its exact algebra now over
ALL original marks is

    Y-X_fr
      =sum_i int mu_t r (g_i'-g_i)(phi_i'-phi_i)nu
           +sum_i int mu_t r D_G(H_i',H_i)phi_i nu.   (C3)

No finite-rate estimate is used below.

## C2. The squared test increment has the right complete stable rate

TDP's L1 derivative estimate and bounded T_i imply

    |phi_i(z+w)-phi_i(z)|
                  <=min(2,C h^(-1/sigma)|w|).

Consequently

    sum_i int mu_t r |phi_i(z+w)-phi_i(z)|^2nu(dw)
                         <=C M_*/h.                 (C4)

Indeed split at |w|=h^(1/sigma): the inner second moment and outer
stable rate both equal a constant times h^-1. This uses no colour
floor, no source density, and no derivative of q. The observation
kernel is the actual common triangular stable kernel.

Cauchy on the ORIGINAL parent/mark/colour measure in C3 gives

    |Y(t,h)-X_fr(t,h)|
           <=C sqrt(M_* B(t)/h)+B(t),               (C5)
    Y(t,h)>=X_fr(t,h)-C sqrt(M_* B(t)/h).            (C6)

The positive tested D_G term was only dropped in C6. Its r-birth is
bounded by the full q-birth B(t), since 0<=r<=q. These estimates
do not assert separate absolute bounds on the uncompensated terms
X_recv-X_fr or the first-order signed height source. At sigma>=1
those separate absolute integrals need not exist; the compensated
action C1 and the integrable difference C3 are what are estimated.

For any measurable subset of 0<t<T, e<h<H, any 0<=psi<=1, and
w_delta(h)=(H/h)^delta with 0<=delta<=1/4, C5 implies

    int psi w_delta |Y-X_fr| dhdt
       <=C sqrt(M_* T H B_tot)+2H B_tot,
    B_tot=int_0^T B(t)dt.                            (C7)

Here int_e^H w_delta h^-1/2 dh<=C sqrt(H), uniformly in e.
Thus complete-action freezing has NO small-tail parameter and NO
fine-age loss. The same once-born source is not charged separately
at every age.

## C3. An actual fixed-height law carrying this birth

One may declare FHK's height-killed domains

    tau_I=tau_box wedge inf{H_I>=M0}

before the construction, and declare BOTH GBC constraints on that
same live flow:

    A_H=int_0^T_* (T_*-t) M(1-2r_1)L_uW dt<=d_H,
    A_B=-int_0^T_* M
             [G'(H_0)-G'(H_1)]L_uW/alpha dt<=d_B.    (C8)

The fixed-stage construction is the two-vector GST/TGS penalty
used by GBC with FHK's componentwise killed baseline and exit
measure. The row is still a common state-only row after freezing
the deterministic flow and multipliers. The two analysis cohorts
have different killing sets; they are not claimed to be the
marginals of one conservative Markov continuation.

The GBC birth proof applies to this stop without a change of sign.
At each path's actual tau_I, evaluate BOTH features at its true
crossing receiver. The deterministic global bound

    H_0+H_1>=c_alpha/alpha,
    g_0+g_1<=1+C alpha^p

holds there as well. The initial own feature tends to one j-first.
The chain rule is integrated only on the live parent, and its
controlled source is exactly -A_B. Therefore

    limsup_j B_tot<=C(p+alpha^p)+d_B.                (C9)

Stopping for the own height does not remove a crossing birth or
set its receiving height to the threshold. This is a fresh
two-constraint law; C9 is not imported onto a previously selected
one-constraint law.

FHK's stopped own-height occupation and sink bounds still follow
from A_H. Thus its fixed positive-age negative-current gate holds
on this law too, for the parameters chosen from those budgets.

## C4. Fixed-band passage to the passive current

On every surviving component, H_I<M0. With cap
M_cap=alpha^-K, K>1, and alpha M0 sufficiently small,

    sum_i int |g_i-1_(I=i)|dmu_t
                      <=C p theta M0+C alpha^p.     (C10)

There is no exit-probability term in C10: both the feature and
passive populations here are the SAME LIVE parent. The exited
mass is accounted for by the literal sink in the wedge balance.

Fix 0<h0<H and one finite receiving cutoff V. The signed-kernel
argument of QMT/SFT, with the complete paired small marks included,
gives a deterministic finite constant C_(h0,H,V) times the C10
error for marks |w|<=V. Small w is controlled by the second
derivative of K_h, and bounded shifts by TDP's relative comparison.
For |w|>V, bounded quadratic first variations bound each complete
current separately by C V^-sigma times incoming mass. Consequently

    limsup_(alpha->0) limsup_j
      int_0^T int_(h0)^(H_t)
               |X_fr-X_passive| dhdt <=C T H V^-sigma,       (C11)

provided p->0 and alpha^p->0. V is sent to infinity only in this
numeric upper bound; physical large marks are never removed from
the law or the action.

If d_B->0, C7 and C9 combine with C11 to give

    lim_(alpha->0) limsup_j
      int_0^T int_(h0)^(H_t)
                  |Y_native-X_passive| dhdt=0.      (C12)

Here H_t<=H is any predetermined measurable band endpoint,
including H-zeta t. The first j limit retains every finite cap,
feature, positive age and penalty parameter.

This identifies the COMPLETE actual-subrow source-subtracted native
tangent with its passive fixed-band current on one precise law.
It does not make the source control favourable after arbitrary
posterior testing. In particular the constrained law in C8 need
not be PYR's unconstrained Young selector, and the additional
global birth constraint contributes its own scalar dual multiplier.

## What remains

For r=q-lambda_b, the fixed-band action in C12 has a forced negative
value under the FHK residual-current gate. Proving that the same-source constrained optimizer
prevents that value would close this particular route. PYR supplies
a favourable unconstrained action, but no argument here transfers
its row onto the two-constraint law. The remaining source-compatible
kinetic comparison is not replaced by the vanishing transfer error.


### The original PDE row is a different signed source pairing

In C1 the subtracted source is r G'(H)delta H, on its actual
subrow. PYR instead subtracts the original PDE comparison-row
source k G'(H)delta H from the FULL selected q receiving action.
For that full action the exact extra term relative to Y_q is

    sum_i int mu (q-k)G'(H_i)delta H_i phi_i nu.   (C13)

C8 does not give a sign to C13: its birth constraint is untested,
whereas phi_i is the moving actual posterior test. Thus neither
C12 nor the added birth budget silently identifies these two
source conventions. This tested controlled-source term is another
explicit part of the remaining PYR/constrained-law interface.
