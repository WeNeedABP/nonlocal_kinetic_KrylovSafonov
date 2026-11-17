# Weighted mixed jump currents below the absolute fold curvature

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **WMC26**, version 1.
Status: complete auxiliary estimate; independent audit requested.
It is a literal-product-source estimate, not a fresh curvature payment.

The mixed jump term in FPT26 can be made an arbitrarily small
multiple of an AVAILABLE absolute second-increment curvature. The
remainder uses the same source's near-bit error. The proof works for
every 0<sigma<2, keeps all natural receiving tails, and uses no
derivative of the actual row. In particular it does not ask for a
fresh quadratic Gamma(F,F), which the receiving-energy examples
exclude. A canceled curvature reserve is not made available again.

## 1. Exact weights and source

Fix d>=1, 0<sigma<2, m=d+sigma, and

    nu(dw)=|w|^(-d-sigma)dw,
    g(v)=c< v >^(-m),       eta(v)=c_eta g(v)^2,
    Q(v,w)=q(v,w)g(v+w)/g(v),       0<q<=Lambda.

Dependence on physical time, position and the retained original
birth fiber is allowed and suppressed. The increment row may be
the actual NLA row. Evenness is not used in the absolute mixed
estimate; the canonical natural drift is unaffected because Gamma
contains only jump increments. The source is exactly

    B_i(dt,dx,dv)=m_i(dt,dx) eta(v)dv.

The bit I=i is independent of v conditional on this same parent
source. There is no assumption that m_i has a Lebesgue density.

For one fixed (t,x,i) put F(v)=W(v)-i and define

    e_eta= int eta(v)|F(v)|dv,
    D_eta= int eta(v) int_(|w|<1)
                         |delta_w^2 W(v)|nu(dw)dv.       (WMC1)

Start with smooth bounded W and finite displayed quantities.
Truncation and Fatou extend the nonnegative estimate whenever its
right side is finite. No uniform individual derivative norm enters.
Let A(v) satisfy ||A||_infinity<=1 and Lip(A)<=M, with M>=1.

## 2. Weighted dyadic first-difference inequality

For 0<|w|<1/4 choose K>=1 so that 1/2<=2^K|w|<1.
The exact identity

    Delta_w F(v)
      =2^(-K)Delta_(2^K w)F(v)
       -sum_(j=0)^(K-1) 2^(-j-1)
                       delta_(2^j w)^2 F(v+2^j w)       (WMC2)

follows by iterating 2 Delta_w F=Delta_(2w)F-delta_w^2F(v+w).
The Student weight is uniformly comparable under every shift of
size at most one. Consequently

    int eta|Delta_wF|
       <=C |w| e_eta
         +C sum_(j=0)^(K-1)2^(-j)
                    int eta|delta_(2^j w)^2F|.           (WMC3)

Let 0<r<=1/4. Multiply by |w|nu(dw), integrate |w|<r,
and put u=2^j w in the jth summand. The coefficient becomes
2^(j(sigma-2)). After exchanging nonnegative integrals, the weight
in front of |delta_u^2F|nu(du), for |u|<1, is bounded by

    C |u| sum_(j>=max(0,ceil(log_2(|u|/r))))
                           2^(j(sigma-2))
       <=C |u| min(1,(r/|u|)^(2-sigma))
       <=C r^zeta,
    zeta=min(1,2-sigma)>0.                             (WMC4)

The terminal term in WMC3 integrates to C r^(2-sigma)e_eta.
Therefore the fully weighted interpolation is

    int eta(v) int_(|w|<r)
                     |w| |Delta_wF(v)|nu(dw)dv
       <=C r^zeta D_eta+C r^(2-sigma)e_eta.             (WMC5)

This is an INTEGRATED velocity estimate. It is false as a general
pointwise estimate in terms of delta_w^2F at one sender: a bounded
odd oscillation about that sender can have every second increment
zero there. The actual product eta measure is essential in WMC3.

## 3. Complete natural tails

For 0<r<=1 one has the truncated Student convolution estimate

    int_(|v-v'|>=r) g(v)|v-v'|^(-m)dv
                          <=C r^(-sigma)g(v').         (WMC6)

Indeed set R=<v'>. On |v-v'|<=R/2, g(v)<=C g(v') and
the radial tail integral is C r^(-sigma). On its complement,
|v-v'|^(-m)<=C R^(-m), and int g is finite. This proof
retains arbitrarily large receiving velocities.

Since eta(v)Q(v,w)=c_eta q(v,w)g(v)g(v+w), WMC6 and
q<=Lambda imply

    int eta(v) int_(|w|>=r) Q(v,w)
                     (|F(v)|+|F(v+w)|)nu(dw)dv
                         <=C r^(-sigma)e_eta.         (WMC7)

For |w|<r<=1/4, the natural ground ratio is bounded by a
structural constant. Combining WMC5 and WMC7 yields

    int eta(v)|Gamma_Q(A,W)(v)|dv
       <=C M r^zeta D_eta
         +C [M r^(2-sigma)+r^(-sigma)]e_eta.            (WMC8)

Here Gamma_Q(A,W)=int Q Delta_wA Delta_wW nu(dw).
The loss of the sign is only in this displayed mixed term; no
physical square or source sign has been discarded elsewhere.

For any 0<epsilon<=1 choose
r=min(1/4,(epsilon/(C M))^(1/zeta)), decreasing the structural
constant if necessary. A convenient nonsharp polynomial version is

    int eta|Gamma_Q(A,W)|
       <=epsilon D_eta
          +C epsilon^(-sigma/zeta)
                    (1+M)^(1+sigma/zeta)e_eta.          (WMC9)

Integrate this over the ACTUAL m_i(dt,dx), and over original birth
fibers if present. The same inequality and constants remain valid.
The current source posterior tests A_Z from FPT/JMK have such M
with a global polynomial copy-floor/period dependence.

## 4. Ground correction and its different large-tail norm

For the ORIGINAL even row q let

    C_g W=g^(-1)int q Delta_wg Delta_wW nu(dw),
    A_Q W=A_q W+C_g W.                                (WMC10)

On |w|<1, |Delta_wg|/g<=C|w|, so WMC5 pays its small
marks by epsilon D_eta+C_epsilon e_eta. The complete marks
|w|>=1 are different: eta |Delta g|/g is bounded by a
constant times gg'+g^2. The first term is handled by WMC6;
for the second, the incoming convolution eta*nu_(|w|>=1)
is bounded by C g. Thus, writing e_g=int g|F|,

    int eta|C_g W|
       <=epsilon D_eta+C_epsilon(e_eta+e_g).           (WMC11)

The e_g term has NOT been silently replaced by e_eta. If |F|<=L,
split at radius R>=1. On the ball, g<=C R^m eta; outside,
int g<=C R^(-sigma). Optimizing gives

    e_g<=C L^(1-a)e_eta^a,
    a=sigma/(d+2sigma),                               (WMC12)

with the trivial case e_eta comparable to L absorbed in C.
The same conclusion after integration against a finite source uses
Holder/Jensen. For unbounded raw sharp fields use the explicit
growth/moment argument in RFO26, not a hidden uniform L bound.

## 5. What this does and does not pay in the folded ledger

At the exact native source, WMC9 pays Gamma_Q(A_Z,W) against a
small multiple of the absolute second-increment curvature of W.
WMC11 likewise handles the natural correction for W and the raw
fold H, retaining their appropriate weighted near-bit errors.
The exact folded coercivity controls both |delta^2H| and the
nonnegative fold-crossing remainder, hence also |delta^2W|,
ON ITS ORIGINAL GOOD-SENDER/BOX SCOPE.

These estimates do not prove that the fresh integral of that
curvature is small. They also do not remove the source's gray or
outside-box curvature by their small mass. Most decisively, the
literal product commutator still contains minus the same receiver
generator, as FPT20--23 records. If a coercive term was canceled
there, WMC9 cannot spend it a second time. The useful conclusion
is an exact lower-order estimate for mixed terms under a product
receiving measure, independent of raw quadratic jump energy.

## 6. Sources and review scope

- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9: exact natural
  generator, full tails, original source, and canonical drift.
- FPT26 v2, 52a197b9a4504b19e272aa8375aeb26b85d99c35: exact current
  source test and the retained product commutator.
- CPB, 9c264371414cff9e6206dfe9c9abb6c36147c00d, and GSM v2,
  56bc611c05c4d75045a0b37a1f0ff2e354fced1a: precise scope of the
  available original folded curvature.

The dyadic identity and full-tail estimates above are derived here.
No external regularity theorem or source-current sign is imported.
A separate written audit is required before checked status.
