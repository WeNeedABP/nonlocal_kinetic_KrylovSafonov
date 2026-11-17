# Localized reciprocal ground change and Gaussian natural path tails

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **GLG27**, version 1.
Status: complete auxiliary law argument and Gaussian corollaries;
independent audit requested. No unrestricted Holder theorem is claimed.

This removes the endpoint L^(1+delta) requirement from the reciprocal
ground change. The decisive estimate is on the ORIGINAL stopped law,
after an exact stopped change of measure which keeps the exit overshoot.
It therefore applies to a Gaussian ground, where a higher reciprocal
endpoint moment is unavailable. The resulting Gaussian path tails do
not make its unbounded physical drift harmless in an affine-current
estimate.

## 1. Full generators and the actual law

Fix D>=1, 0<sigma<2 and 0<lambda<=Lambda. Put

    nu(dw)=|w|^(-D-sigma)dw.

Let q_t(w) be the actual predictable multiplier along a given kinetic
path; a Borel q(t,X_t,V_(t-),w) is included. Assume

    q_t(w)=q_t(-w),       lambda<=q_t(w)<=Lambda.

No continuity in the physical state or Markov uniqueness is assumed.
Let g:R^D->(0,infinity) be bounded and C2, with its derivatives through
order two bounded on every compact. It need not have bounded logarithmic
derivatives globally. Define

    H_t=(L_(q_t) g)(V_(t-))/g(V_(t-)),
    Q_t(dw)=q_t(w)g(V_(t-)+w)/g(V_(t-)) nu(dw).       (GLG1)

Here L_q is the full ORIGINAL increment-even principal-value operator.
For every R, H is uniformly bounded on |V_(t-)|<=R. Pair the small
marks, use compact second derivatives of g on B_(R+1), and use bounded
g on the complete large tail to see this directly. This bound is
uniform in every other physical variable and in the chosen q.

Assume an ACTUAL conservative cadlag natural law P is given, with
X_t=X_0+integral_0^t V_s ds, no continuous velocity martingale, jump
compensator Q, and the canonical natural drift for truncation at one:

    b_Q(t)=integral_(|w|<=1) w q_t(w)
                    [g(V_(t-)+w)-g(V_(t-))]/g(V_(t-)) nu(dw). (GLG2)

This integral is absolutely convergent. It is the drift of the full
paired natural operator, not an extra physical force. The stopping
and change of measure below do not delete any receiving marks.

## 2. The reciprocal density and its local stochastic equation

For the moment leave the initial distribution unchanged. Set

    Z_t=g(V_0)/g(V_t) exp(integral_0^t H_s ds).        (GLG3)

Every finite-time path has bounded V, so Z_t is finite and strictly
positive. For h=1/g the exact full-tail identity is

    L_Q h=-(L_q g)/g^2=-H h.                         (GLG4)

The large receiving integral in GLG4 is legitimate: after multiplication
by Q, its unbounded factor h(v+w) cancels g(v+w), leaving q/g(v)
against the integrable large-mark measure. Small marks are paired.
Localizing the sender and then truncating the positive h at large
receivers justifies Ito's formula; dominated convergence uses this
same cancellation, not a hypothetical bounded overshoot.

With N the actual jump measure, the resulting positive local martingale
has stochastic differential

    dZ_t=Z_(t-) integral [phi_t(w)-1](N-Q dt)(dt,dw),
    phi_t(w)=g(V_(t-))/g(V_(t-)+w).                  (GLG5)

Small and large compensated integrals have their usual separate
interpretations. The bounded-variation term is zero by GLG4. In
particular no globally bounded-potential assumption has entered.

## 3. Stopping includes the true large-jump overshoot

Let tau_R=inf{t>=0:|V_t|>R}, with tau_R=0 when |V_0|>R. Fix a finite
horizon T. BEFORE tau_R, both H and 1/g(V_(t-)) are bounded by constants
depending on R,g. Since g(V_0)<=||g||_infinity,

    1_(t<=tau_R) Z_(t-)<=C_(R,T,g).                  (GLG6)

At the exit itself Z may be arbitrarily large. We do not bound it by
GLG6. Instead, for pre-exit senders,

    integral_(|w|<=1)|phi-1|^2 Q(dw)<=C_R,
    integral_(|w|>1)|phi-1| Q(dw)<=C_R.              (GLG7)

For the first estimate, compact positivity and first derivatives of g
give |phi-1|<=C_R|w| and Q<=C_R nu on small marks. For the second,

    |phi-1| Q <= q nu + Q

on the entire large-mark region. Both rates have a uniform finite
bound on the compact sender set. This identity is the essential
unbounded-receiver cancellation.

Consequently the stopped small integral in GLG5 is square integrable,
and the stopped large compensated integral has integrable total
variation. Their expectations vanish. Thus, INCLUDING its actual exit
jump, Z_(t wedge tau_R) is a true martingale on [0,T], with expectation
one. The assertion is conditional on initial information as well:
the stopped martingale starts at Z_0=1 and preserves that information's
law. No Novikov estimate involving a divergent large-mark entropy and
no L^(1+delta) terminal bound are required.

## 4. The stopped changed law is the original even law

Define P_R^o on the time-T sigma field by density Z_(T wedge tau_R).
The stochastic product identity with the jump measure gives its
pre-exit compensator as

    phi_t(w)Q_t(dw)=q_t(w)nu(dw).                    (GLG8)

The small canonical drift changes by
`integral_(|w|<=1) w(phi-1)Q`, which cancels GLG2 exactly.
Thus V_(t wedge tau_R) under P_R^o has zero canonical drift, no
continuous martingale part, and the ORIGINAL even multiplier until
the stop, followed by zero activity. The true exit mark remains.
X retains its original kinetic integral before stopping.

This assertion follows equally by testing the stopped product Z F
for compact smooth F and passing the same small/large integrability
bounds. It does not assume the existence, uniqueness, or a chosen
Markov transition function of an unstopped original law.

Choose any 0<p<min(1,sigma). The original upper row bound gives

    E_(P_R^o) sup_(t<=T)|V_(t wedge tau_R)-V_0|^p
                                             <=C_(T,p,D,sigma,Lambda), (GLG9)

uniformly in R and g. Indeed the compensated marks |w|<=1 have a
uniform L2 maximal bound; for marks |w|>1 use p<=1 and
`|sum w_j|^p<=sum |w_j|^p`, whose compensator is bounded by
`Lambda T integral_(|w|>1)|w|^p nu(dw)`. Evenness supplies zero drift
on the actual active interval, not just in an unrelated reference law.

The initial distribution under P_R^o is unchanged. Therefore

    P_R^o(tau_R<=T)
      <=P(|V_0|>R/2)+C_T R^(-p) ->0.                (GLG10)

Only tightness of the initial velocity law is needed here. An initial
p-th moment is not required. At exit the displacement really is at
least R/2 on |V_0|<=R/2, including a large overshoot.

## 5. Removing the stop gives an exact equivalent original law

A positive local martingale has E_P Z_T<=1. On {tau_R>T}, the stopped
and unstopped densities coincide, so

    E_P Z_T >=E_P[Z_T; tau_R>T]
              =P_R^o(tau_R>T) ->1.                  (GLG11)

Hence E_P Z_T=1 for every finite T. Z is a true martingale, uniformly
integrable over bounded stopping times on each fixed finite horizon.
The law P^o with density Z_T is an actual original even-row law by
the stopped identities and exhaustion. P^o and P are mutually
absolutely continuous on that horizon because Z_T is finite and
strictly positive. This is an equality of actual path laws under
likelihoods, not a passage of a Borel decoder through weak convergence.

This proves the reciprocal change for ANY given conservative natural
law satisfying Section 1. In particular it applies to superposed
colored/Palm continuations, without a common Markov selection. A
marked reset's count need not remain a constant-rate Poisson count
after changing to the original law; its own compensator is changed
by the same receiver ratio. Only events and the full path are
transferred here, not an assertion of unchanged mark intensities.

## 6. Exact product start and the one-sided forward estimate

Suppose additionally 0<Z1=int g<infinity and put

    Z2=int g^2,   A=Z2/Z1,   r=g/Z1,   eta=g^2/Z2.

If the given natural law starts with one original spatial/color/history
measure and an independent eta receiver, the initial density A/g(V_0)
changes only that receiver to r. Combining it with GLG3 gives

    dP^o/dP |_F_t = A/g(V_t) exp(integral_0^t H_s ds),
    dP/dP^o |_F_t = g(V_t)/A exp(-integral_0^t H_s ds). (GLG12)

The first density is a true martingale: multiply the true Z martingale
by its integrable initial-information density and use conditional
expectation. This is the literal same-path product-start identity.
At a Palm birth, condition on the incoming location/color/history and
time while keeping the fresh eta velocity mixed, as in RGL v2.

If H>=-C_g uniformly, GLG12 gives for EVERY stopping time tau<=T

    E_P F(V_tau)
      <=e^(C_g T)/A E_(P^o)[g(V_tau)F(V_tau)]
      <=e^(C_g T)/A ||g F||_infinity                 (GLG13)

for nonnegative measurable F with finite displayed supremum. The
estimate is valid for this actual natural law by the reciprocal proof;
one does not first replace it with a preferred constructed law.

Conversely, from any existing original law with receiver r, the second
density in GLG12 is a bounded positive local martingale when H>=-C_g.
Its initial mean is one, so it directly constructs a conservative
natural law with receiver eta. The same statement holds from a fixed
velocity, with its corresponding g(V_0) normalization. These transforms
give no uniqueness statement for either martingale problem.

## 7. Gaussian ground: exact lower potential and maximal tails

Take g(v)=exp(-a|v|^2), with a>0 fixed. For each symmetric pair,

    [g(v+w)+g(v-w)]/(2g(v))
                  =exp(-a|w|^2)cosh(2a v.w)
                  >=exp(-a|w|^2).

Original evenness and q<=Lambda therefore imply

    H>=-Lambda integral [1-exp(-a|w|^2)]nu(dw)=-C_g. (GLG14)

The integral is finite at both zero and infinity. No uniform upper
bound for H is true or needed in GLG13. The original receiver r is
Gaussian and the natural receiver eta is its squared-ground Gaussian;
keeping a Student original receiver would be a different construction.

Choosing F(v)=exp(a|v|^2) in GLG13 gives

    sup_(tau<=T) E_P exp(a|V_tau|^2)<=e^(C_g T)/A.    (GLG15)

Stopping at the first exit of B_R and then T yields the full-path bound

    P(sup_(t<=T)|V_t|>R)<=C_T exp(-aR^2).           (GLG16)

Again the exit overshoot is retained. Integrating this tail gives

    E_P exp(b sup_(t<=T)|V_t|^2)<=C_(T,a,b),
                                              0<b<a. (GLG17)

All polynomial maximal moments follow. Initial positions need not have
any moment for the velocity claims. If a declared initial spatial
subpopulation is compactly supported, the kinetic integral also gives
the corresponding Gaussian displacement/position tails. Such a
restriction must actually be made at birth, retaining both original
color masses; it cannot be asserted for an unrestricted original source.

## 8. What these tails do and do not pay

For a bounded Cb2 velocity test F, the full algebra is

    g L_Q F=L_q(gF)-F L_q g.                         (GLG18)

Gaussian g and its first two derivatives are bounded, so paired small
marks and the full original large tail give

    ||g L_Q F||_infinity<=C ||F||_Cb2,
    ||g Gamma_Q F||_infinity<=C ||F||_Cb1^2.         (GLG19)

Together with GLG12--14 this yields UNIFORM EXPECTATION bounds for
these two full natural quantities at bounded stopping times where the
test is fixed. It is not a pointwise bound on L_Q F or Gamma_Q F.

For unbounded polynomial F the same assertion does not follow merely
from GLG17. For example the term F L_q g in GLG18 may have a growing
polynomial tail; the original transformed law has stable, rather than
Gaussian, uncontrolled endpoint tails. The Gaussian natural drift and
its rate from a distant sender into a fixed receiving ball are
unbounded. Thus a previous pointwise bound of the form
`|L_Q V|^2 <= C Gamma_Q(V)` cannot be transplanted without checking its
weight and integrability. All physical drift/work and source terms in
an affine or determinant ledger remain to be paid separately.

The theorem supplies exact laws, equivalent zero events, and stronger
velocity moments. It does not supply a classical global Gaussian-ground
flow, a native source/current closure, spatial absolute continuity,
two-color communication, or the unrestricted target.

## Provenance and next action

RGL27 v2 (`b3b40494fff2b22ac458bd0d1bffb3608d5ab0ff`) proves the Student
reciprocal using a higher polynomial endpoint moment. GLG instead uses
the exact stopped stochastic integral and original-law nonexplosion,
so it does not require that higher reciprocal moment. NRS27
(`583ed9a90d7b500a2c45f8335e213ff59512fdad`) provides actual natural
superpositions in its stated Student setting; GLG is conditional on an
existing natural law and does not transplant NRS growth checks silently.

The Gaussian reopening was proposed by `/root/joint_current`, who is
checking its genuine original product source, conditional moment bounds
and physical-current tradeoffs separately. Root derived the localized
reciprocal proof, one-sided stopping identity, and maximal-tail
corollaries here. Next: independently audit the stopped overshoot proof
and combine it only with a separately justified Gaussian native source
construction and the complete new drift/current ledger.

Fixed authorized window: 2026-11-17 08:04:46--18:04:46 UTC.
