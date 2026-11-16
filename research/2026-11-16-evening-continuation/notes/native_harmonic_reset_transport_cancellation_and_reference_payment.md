# Harmonic reset multiplication cancels the full transport commutator

Date: 2026-11-16 UTC. Author: `/root/native_information`.
Identifier: **HRC26**, version 2.
Status: complete exact identity and low-order reference consequence;
independent audit requested. The actual cross-propagator remains unpaid.
Version 1 is preserved in versions/ at exact blob
6acc6e5897fe5bb1ef8e52429d61feb608568e5b. This revision uses root's
terminal-ground semigroup estimate to keep endpoint errors linear
in the original weighted native fidelity.

The HVR commutator contains a spatial current and a derivative of the
source marginal. They cannot be dropped. They DO cancel in the combined
harmonic/color expression below, through an exact product-rule identity.
For 0<sigma<1, PCF/GDC then pay the resulting reference expression against
arbitrary bounded compactly supported spatial tests. This is still not
the HVR source-minus-square estimate: its actual backward loss leg and
additional recent-rate prefactor remain explicit.

## 1. Same native laws and the small literal product error

Work at one native classical stage before the fixed later reward. Let

    A^g=v partial_x+L^g

be the SAME natural Markov generator of NLA, including its canonical
drift. The parent phase laws mu and mu_I satisfy

    partial_t mu=(A^g)^*mu,
    partial_t mu_I=(A^g)^*mu_I,
    mu_I=E[I delta_Z],

where I is the immutable binary birth tag. The original observed birth
coordinate can be retained as a parameter throughout. No additional
history-dependent gate is inserted into these evolution equations.

Let Pi replace velocity by the genuine natural receiver eta_g, and put

    B=Pi mu,            B_I=Pi mu_I,
    C=[(A^g)^*,Pi]mu,   C_I=[(A^g)^*,Pi]mu_I.             (HRC1)

These are the FULL commutators, including their HVR transport parts.
Their exact product balances are

    (partial_t-(A^g)^*)B=-C,
    (partial_t-(A^g)^*)B_I=-C_I.

Let the common 0<=U<=1 satisfy (partial_t+A^g)U=0. Define

    E_B=U B-B_I
       =sum_(i=0,1) m_i(dx)eta_g(v)(U(t,x,v)-i)dv.       (HRC2)

This is a signed LITERAL product amplitude over the actual colored
spatial parent measures. Native receiving fidelity gives

    int_0^H ||E_B(t)||_TV dt <=delta_g,
    delta_g=int_0^H sum_i int m_i(dx)eta_g(v)|U-i|dv dt.   (HRC3)

NLA19 gives delta_g<=C d_j on the genuine source strip; its constant
reset rate is fixed and may be divided out. At the product initial
birth the ordinary initial fidelity similarly gives
||E_B(0)||_TV<=C d_j. Neither statement is an instantaneous work bound.

## 2. Exact multiplication identity, with all transport retained

Define the product jump cross source

    <C_B^U,phi>=int B(dx,dv)int Q(t,x,v,w)
                     Delta_w U(t,x,v) Delta_w phi(x,v)nu(dw).
                                                               (HRC4)

For smooth tests, the full generator has the exact product rule

    A^g(U phi)=U A^g phi+phi A^g U+Gamma_Q(U,phi).

The first-order transport and canonical natural drift have no extra
quadratic term. Applying this rule to U B gives

    (partial_t-(A^g)^*)(U B)=-U C+C_B^U.

Here multiplication of the distribution C means
<U C,phi>=<C,U phi>; derivatives of U inside its transport action
are therefore retained. Subtracting the B_I equation yields

    BOX:
    (partial_t-(A^g)^*)E_B=C_B^U-U C+C_I.                (HRC5)

This proves the cancellation directly. For example the uncolored
commutator contains eta_g div_x j-v eta_g partial_x m, but HRC5
does not estimate or remove those distributions separately. Their
action is included in U C and canceled by the derivative of E_B
and the colored commutator, with the displayed signs.

The identity is valid in every sigma range where the stated
classical/full-tail product formulas exist. The estimates below use
0<sigma<1. Fixed-stage bounded derivatives justify the localized
algebra; no derivative norm enters those estimates.

## 3. Exact actual-leg reduction

Let R^g be the causal actual propagator on this same classical law.
Duhamel applied to HRC5 gives

    int_0^t (Q^g_(s,t))^*[U C-C_I]_s ds
      =int_0^t (Q^g_(s,t))^*(C_B^U)_s ds
                           -E_B(t)+(Q^g_(0,t))^*E_B(0).  (HRC6)

The two endpoint terms are small in total variation on the actual
space-time strip, by HRC3 and contraction of the conservative actual
propagator. Thus the unmultiplied actual combined commutator reduces
EXACTLY to the actual propagated product cross source. There is no
separate current j left in this identity.

However PCF/GDC concern a constant REFERENCE propagation of C_B^U.
They do not bound the first term on the right of HRC6. This is the
precise actual-propagator obligation exposed by the cancellation.

## 4. The reference equation has only literal small product remainders

Use the native ground g=epsilon0 r, eta_g=r g/a_*, and put

    e_B=E_B/g
       =(1/a_*)sum_i m_i(dx)r(v)(U-i)dv.

The exact ground identity gives

    (partial_t-A_q^*+V_g)e_B
                        =(C_B^U-U C+C_I)/g,
    V_g=L_q g/g,       |V_g|<=C.

Let A0=v partial_x+a0 L0. Rearranging, with no transport remainder,

    (U C-C_I)/g
      =C_B^U/g-(partial_t-A0^*)e_B
                           +(L_(q-a0)^*-V_g)e_B.        (HRC7)

The last source is different from the actual evolved remainder in
GDC12: e_B remains an explicitly small PRODUCT amplitude, not an
arbitrary signed evolved measure. Transport cancels because A_q
and A0 have the same v partial_x term.

Write R0 for convolution with S_(t-s)^*. Then

    R0[(U C-C_I)/g]
       =R0[C_B^U/g]-e_B+S_t^*e_B(0)
                            +R0[(L_(q-a0)^*-V_g)e_B].    (HRC8)

All signs follow by integration by parts in physical time. The initial
term is retained; no zero initial error is presumed.

## 5. Sender-error collision and potential sources are paid

Let delta_r=int sum_i m_i(dx)r(v)|U-i|dv dt. GDC6 gives

    delta_r<=C delta_g^kappa,
    kappa=sigma/(1+2sigma),                              (HRC9)

for the fixed source mass. The same tail estimate applies at time zero
with its own explicit delta_(0,g).

The collision source L_(q-a0)^*e_B pairs a test increment with
(1/a_*)r(v)(U-i)(q-a0). On |w|>=rho, one Cauchy--Schwarz with the
reference stable mark measure, followed by the GPE/GWT trace, pays it
by C rho^(-sigma/2)sqrt(delta_r). The source energy here is simply

    int sum_i m_i r(v)|U-i|^2
                    int_(|w|>=rho)|q-a0|^2nu(dw)dv dt
                                  <=C rho^(-sigma)delta_r.

This use of the trace needs only a square-integrable source amplitude;
its proof does not require that the amplitude itself be Delta U.
On |w|<rho, the bounded-label FIRST-difference estimate PCF11--15
applies, with no parity shortcut. It gives
C rho^((1-sigma)/2)sqrt(log(e/rho)). Therefore, after terminal g,

    ||proj_x g R0[L_(q-a0)^*e_B]||_2
          <=C delta_r^((1-sigma)/2)sqrt(log(e/delta_r)).    (HRC10)

The fixed source normalization 1/a_* is included in C. The result
uses actual parent activity and literal receiving errors; no current
derivative or hypothetical density of m_i is used.

The potential source -V_g e_B has a bounded product envelope and
total variation at most C delta_r. The WAC zero-order bound and the
low-frequency total-mass estimate, exactly as GDC8--9, give

    ||proj_x g R0[V_g e_B]||_2
                <=C sqrt(delta_r)(log(e/delta_r))^(3/2).  (HRC11)

GDC10 pays R0[C_B^U/g] with the same dominant power as HRC10.
Thus the three reference source terms in HRC8 have a genuine L2
density f_err satisfying, for small delta_g,

    ||f_err||_2<=C delta_g^p sqrt(log(e/delta_g)),
    p=sigma(1-sigma)/(2(1+2sigma))>0.                    (HRC12)

The remaining endpoint terms are signed measures whose spacetime
total variation is bounded by

    C[delta_g+delta_(0,g)].                              (HRC13)

Indeed proj_x(g e_B)=proj_x E_B. The constant-reference Student
potential bound |A0 g|<=C g gives, by positivity and Gronwall,

    S_h g<=exp(C h)g,        0<=h<=H.

Consequently the WEIGHTED propagated initial term satisfies

    ||proj_x g S_h^*e_B(0)||_TV
         <=int S_h g d|e_B(0)|
         <=C_H int g d|e_B(0)|=C_H||E_B(0)||_TV.

Integrating over the fixed horizon proves HRC13 without an
unweighted receiver-tail loss. An initial product measure at an
atomic x need not give an L2 density down to age zero; it is therefore
kept as a small measure, not silently included in HRC12.

Consequently the WHOLE left side proj_x g R0[(U C-C_I)/g] pairs
to zero, as the native errors vanish, against any uniformly bounded
spatial-time test supported in a fixed finite-volume region. No
regularity of that test is needed: use its L-infinity norm on the
small measure and its L2 norm on f_err.

## 6. Recent killing and the still-unpaid rate prefactor

Let R_(0,k) denote the reference convolution with
exp[-k(t-s)]S_(t-s)^*, k>=0. Its exact variant of HRC8 is

    R_(0,k)[(U C-C_I)/g]
       =R_(0,k)[C_B^U/g]-e_B+e^(-kt)S_t^*e_B(0)
                  +R_(0,k)[(L_(q-a0)^*-V_g+k)e_B].        (HRC14)

The additional k e_B is REQUIRED. The previous reference estimates
remain uniform under the extra nonnegative age damping: the trace
Schur kernel is dominated by the un-killed one, and the age-Fourier
bounds absorb polynomial factors of k b into exp(-c k b).

The extra term, AFTER the required terminal ground multiplication,
has spacetime total variation at most

    int_0^H int_0^t k exp[-k(t-s)]
                          int S_(t-s)g d|e_B(s)| ds dt
       <=C_H int_0^H ||E_B(s)||_TV ds<=C_H delta_g.

Here S_h g<=C_H g and the mass-one-or-less exponential age kernel
are both retained. Thus the unmultiplied projected expression in
HRC14 has the SAME weighted small-measure bound HRC13 and L2-function
bound HRC12, uniformly in k. It does not require replacing delta_g
by the unweighted delta_r rate in these endpoint terms.

HVR23, however, uses k R_(0,k)C with k=1/h, followed by its current
variance-loss test and, in fact, the ACTUAL propagator. Multiplying
all of HRC14 by k can cost k delta_g in the weighted endpoint terms
and k times the displayed L2 error. HRC14 does not claim that these
remain small at HVR's
exponentially small recent width. Nor does its spatial terminal
test cover that full velocity-dependent variance loss.

The exact cancellation therefore narrows the source problem but
does not close HVR26. The remaining executable task is to control
the actual product cross leg in HRC6, or to combine its native
age-bracket work with HVR's retained full square so that the extra
recent-rate cost cancels under the actual loss test.

## Source bindings and provenance

- HVR v1, 39f5d7e13dbbb32466bbae912a7c1c5a05834c14:
  exact full reset commutator and the retained source-minus-square.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  the common harmonic U, same natural law and literal product fidelity.
- PCF26 v1, 04313bd31886cab2982c16b73f21984c629cb22f,
  independently audited in root_audit_low_order_product_cross_trace_from_fidelity.md,
  14e9cbd5f533c422346afa1941a1d504ed8b7d25.
- GDC26 v1, 573484c923a8ad8edb56c3dbaafb04e0ee76ca0b:
  exact ground-divided cross source and its small product remainder.
- GPE/GWT and ACP/WAC exact sources and independent audit hashes are
  recorded in PCF and GDC. Their full-tail and same-parent hypotheses
  are retained here.

HRC5--8 are reconstructed here directly from the harmonic product
rule. No complete novelty claim relative to every historical mixed
current identity is made. The combined cancellation, low-order
reference payment and explicit recent-rate obstruction require a
written independent audit before checked status.
