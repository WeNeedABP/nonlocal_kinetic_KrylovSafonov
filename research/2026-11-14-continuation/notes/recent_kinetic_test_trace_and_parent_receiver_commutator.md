# A recent kinetic test trace and the exact parent/receiver commutator

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **RTC**, version 2.
Status: positive fixed-test statement on actual recent descendants;
the instantaneous-source transport trace remains open. This note
records the full source-family derivative rather than suppressing it
in a dynamic-average substitution.

## 1. Objects, chronology, and two distinct traces

Fix one native classical stage and the SAME natural law Q. Let N_t
be its ordinary immutable-bit population, before the reward strip.
If original first births are still being accumulated, retain their
parent source S^par in

    partial_t N_t=A_t^*N_t+S_t^par.

For a fixed original birth fiber, or on a strip starting after all
original first births, S^par=0. Source-family identities below state
the additional parent source face explicitly rather than silently
using the source-free convention.
Write d_j for its native linear error. The transport operator at
velocity v is T_v=partial_t+v.grad_x, and D_Q=T_v+L_Q.

Let H_u be DGS's velocity-smoothed field. For Student smoothing
u=l_dyn^sigma; for exact stable smoothing u is the stable age.
Fix u>0 before taking the native classical limit. Both families obey

    0<=H_u<=1,
    |L_Q H_u|+Gamma_Q H_u
        <=C(1+u^(-1))|H_u-i|,       i in {0,1}.          (RTC1)

The constants use a fixed finite upper scale. For Student smoothing
this is PSW. For the stable family, SVS's near and far kernel bounds
give |L_b p_u|<=C u^(-1)p_u for every frozen signed even |b|<=1:
use the L-infinity bound near |y|<=u^(1/sigma), the full tail bound
outside, and SVS's matching lower bound for p_u. The positive-numerator,
complementary-numerator, and ground-conversion proofs of PSW/VWT
then give exactly RTC1. No receiver row is replaced by a parent's row.

Two measures must be kept distinct:

* the instantaneous receiving source B_t=N_t Pi;
* its genuine same-Q recent descendants C_t^h, defined in Section 3.

RTC proves a kinetic current of H_u against a fixed smooth test on
C^h. It does not identify that current with its value on B.

## 2. Fixed-scale receiving fidelity at a Student source

The normalized Student receiving kernel is

    Pi_l(v,dw)=r_l(w-v)g(w)dw/g_l(v),       0<l<=L.

For a fixed smoothing parameter u with velocity length a=u^(1/sigma)
in a fixed bounded range, positivity and binary affinity imply

    Pi_l |H_u-i|(v) <= C Pi_(l+a)|F-i|(v).              (RTC2)

Here and below a stable H_u may be bounded using the comparable
Student kernel of length a. To prove RTC2, write both positive
numerators explicitly. The ratios g/g_a and g_(l+a)/g_l are bounded
above and below on the fixed range, and

    r_l*r_a <= C r_(l+a).                              (RTC3)

For completeness, assume l<=a. On |y|<=2a the convolution is at most
sup r_a<=C a^(-d). On |y|>2a split the convolution into the sets
|z|>=|y|/2 and |y-z|>=|y|/2. On each set use the tail bound for that
factor and integrate the other factor. The result is
C(l^sigma+a^sigma)|y|^(-d-sigma), which proves RTC3. All tails remain.

VSC's centered identity gives

    Pi_b |F-i| <= |F-i|+C b^sigma A_g F.

Consequently, after integration over the original population and
ordinary time,

    int B_t(|H_u-I|)dt <= C d_j.                       (RTC4)

This is uniform in each allowed fixed u and each premark predictable
l_t. A single u may also be selected from the parent's available
history before drawing the receiver. RTC4 does NOT move a supremum
over u inside the receiving integral: postreceiver all-scale maxima
need RDI's distinct argument. The genuine product source with receiver
eta proportional to r_0 g has RTC4 directly from VWT's positive
convolution identity.

## 3. Exact weak kinetic trace on actual recent descendants

For simplicity take an exponential age and retain the initial face:

    C_t^h=e^(-(t-a)/h) C_a P^Q_(a,t)
          +(1/h)int_a^t e^(-(t-s)/h) B_s P^Q_(s,t)ds.  (RTC5)

Each child follows the unchanged full law from its actual receiver.
Choose C_a=0, or choose the genuine initial source and retain its
endpoint and initial near-bit contribution. Thus, distributionally,

    partial_t C^h=A_t^* C^h+(B-C^h)/h.                (RTC6)

Here A_t=v.grad_x+L_Q is the phase generator. RDI gives, for a fixed
u=kappa_ref delta with delta<=D on the common buffered strip,

    int C_t^h |H_u-I|dt <= C(1+D/h)d_j,               (RTC7)

plus the separately retained initial-source contribution when present.
In the following formulas that contribution is included in d_j.

Let phi be a fixed smooth test, compactly supported in the interior
of the time strip and in phase, with two bounded velocity derivatives.
Time-space mollification of H_u, at fixed u and fixed native stage,
defines the canonical weak kinetic trace

    J_(h,u)(phi)=lim_e int C_t^h phi T_v(H_u)_e dt.     (RTC8)

The limit exists, is independent of the mollifier, and is exactly

    J_(h,u)(phi)
      =-int C^h (H_u-I)D_Q phi
       -int C^h phi L_Q H_u
       -int C^h Gamma_Q(phi,H_u)
       -(1/h)int (B-C^h)phi(H_u-I).                  (RTC9)

All integrals are in physical time. For tests nonzero at endpoints,
add [C_t^h(phi(H_u-I))]_a^b to the right. No endpoint is discarded.

Proof: apply the product formula to phi((H_u)_e-I) in RTC6. Fixed-u
relative velocity derivative bounds and the full-tail bounds dominate
L_Q(H_u)_e and the mixed bracket; continuity of F gives pointwise
convergence. The right side therefore converges by dominated
convergence. This proves the weak trace without claiming that T_v H_u
is a function or a measure on this source family.

The absolute mixed bracket also has the pointwise bound

    int Q|Delta phi Delta H_u|nu
          <=C_phi(1+u^(-1))|H_u-i|.                  (RTC10)

Indeed |Delta phi|<=C_phi min(|w|,1), and VWT's first-increment
estimate followed by PSW applies. The same proof uses SVS's relative
derivatives for stable H_u. Near zero the two first increments give
the integrable |w|^2 factor for every sigma<2. Thus RTC10 does not
replace the full bracket by a one-sided small-mark truncation.

Equations RTC4, RTC7, RTC9, and RTC10 prove the explicit estimate

    |J_(h,u)(phi)|
      <=C_phi{(1+u^(-1)+h^(-1))(1+D/h)+h^(-1)}d_j.   (RTC11)

For u=kappa_ref delta, D=delta<=c h, this is at most
C_phi(1+u^(-1)+h^(-1))d_j. Test derivative constants remain visible;
a test whose derivatives grow like inverse horizon powers must pay
those powers. A fixed positive h is essential in this theorem.

## 4. What the exact dynamic-average substitution says

Set G=G_(delta,u), E=G-H_u, and

    K=D_Q G=[P^Q_(t,t+delta)H_u(t+delta)-H_u(t)]/delta.

DGS gives this extended-generator identity on the same law. Applying
the exact product formula to phi E under RTC6 yields, for compact
time support,

    J_(h,u)(phi)
      =int C^h phi K-int C^h phi L_Q H_u
       +int C^h E D_Q phi+int C^h Gamma_Q(phi,E)
       +(1/h)int(B-C^h)phi E.                         (RTC12)

For general endpoints also subtract [C_t^h(phi E)]_a^b. This is the
complete identity, including the literal receiving birth term.

For u=kappa_ref delta and delta<=D, DGS/NCT/RDI give

    int C^h |K| <=C d_j/h,
    int C^h sup_(delta<=D)|E_delta| <=C D d_j/h.        (RTC13)

The fixed-delta receiving value term has int B|E|<=C d_j, by RTC4
and DAF's positive Bellman majorants. It is NOT known to be C delta d_j.
The mixed bracket in RTC12 must also be retained. It can be bounded
by the paid future bracket and Cauchy--Schwarz on actual descendants,
but RDI's small value mismatch alone is not a small absolute bracket.
In particular replacing H_u by G does not silently erase
h^(-1)B(phi E), a mixed bracket, or an endpoint.

On a band r<=T-t<=2r, RDI pays a single 1/(T-t) times the value
mismatch by C D d_j/(h r). Choosing D<=c h r is legitimate for
THAT value term. It does not supply a missing derivative trace on B.

## 5. The full instantaneous-source family derivative

Now retain the parent's incoming velocity V and the fresh receiver W.
Allow a smooth time-dependent positive kernel pi_t(V,dW), with all
integrals finite at the fixed stage, and define the joint source

    mathcal B_t(dx,dV,dW,di)=N_t(dx,dV,di)pi_t(V,dW).

Let phi(t,x,V,W) be smooth. It may retain the latent parent V. Put

    Psi_i(t,x,V)
      =int pi_t(V,dW)phi(t,x,V,W)(H_u(t,x,W)-i).

For a classical approximation of H_u, the parent Dynkin formula gives
the EXACT identity

    int mathcal B phi T_W H_u
      +int mathcal B phi(V-W).grad_x H_u
      =[N_t(Psi_I)]_a^b
       -int mathcal B(H_u-I)(partial_t+V.grad_x)phi
       -int N_t int(partial_t pi_t)(V,dW)phi(H_u-I)
       -int N_t L_Q^V Psi_I-int S_t^par(Psi_I).       (RTC14)

The full physical generator in the last line is frozen at the
ORIGINAL parent V. Its action includes changes of the receiving
kernel and of any V-dependence of phi. The second line on the left
is the parent-versus-receiver transport commutator. Every term
on the right, including the parent-birth face when present, are
required. If the smoothing parameter itself varies
with time, its chain-rule term must also be retained.

For a fixed product pi=eta and phi independent of V, the kernel-time
derivative and parent-generator terms vanish. RTC14 then reads

    source(T_W H_u tested by phi)
      +int N_t eta(dW)phi(V-W).grad_x H_u
      =endpoint-int N_t eta(dW)(H_u-I)T_V phi
       -int S_t^par int eta(dW)phi(H_u-I).            (RTC15)

The SUM on the left has a canonical weak limit even when the two
terms separately do not. For a source-free parent strip, compact
time support, RTC4, and an ordinary natural velocity moment of order
p_*>1 bound it by

    C_phi(d_j+d_j^(1-1/p_*)).                         (RTC16)

The moment is used only for the parent V in T_V phi. Holder is
applied to the actual joint source; no phase density is assumed.
If parent births are still present, add the absolute value of the
last face in RTC15 to RTC16. The bound remains as stated only when
that genuine parent-birth receiving loss is separately paid. One
can instead integrate source-free original birth fibers with their
literal initial endpoints; this is the equivalent bookkeeping.
For Student pi_l, the L_Q^V Psi_I term in RTC14 is also a legitimate
velocity-smoothed parent action at fixed l. Positive kernel bounds
pay it at a scale-dependent constant times receiving loss. It is
not the physical generator at the receiver W.

Thus RTC14--16 do NOT prove an instantaneous-source trace bound for
T_W H_u alone. They locate its precise remaining signed term.

## 6. Finite-h Duhamel formula exposes the same term

Take a fixed kernel Pi and C_a=B_a in RTC5. Define the source-family
commutator, distributionally,

    R_s=partial_s B_s-A_s^* B_s
       =(Pi^*A_s^*-A_s^*Pi^*)N_s+Pi^*S_s^par.       (RTC17)

For any smooth test f,

    R_s(f)
      =N_s[Pi((V-W).grad_x f)
             +L_Q^V(Pi f)-Pi(L_Q^W f)]
       +S_s^par(Pi f).                               (RTC18)

For time-dependent Pi_s one must add N_s((partial_s Pi_s)f).
The receiver row in Pi(L_Q^W f) is the actual row at W; it is not
identified with the parent's row.

Differentiating B_s P^Q_(s,t), with the derivative of the backward
transition included, and integrating the exponential age gives

    (B_t-C_t^h)(f_t)
       =int_a^t e^(-(t-s)/h)R_s(P^Q_(s,t)f_t)ds.     (RTC19)

This exact finite-h identity holds first at the classical stage and
then wherever its full paired expression has a weak limit. Inserting
f_t=phi_t E_delta(t) identifies a signed small-potential action only
when BOTH sides and all source terms are retained. It does not
separately estimate the first term in RTC18. Differentiating that
potential again, or calling it a source transport trace, would
discard precisely the parent-velocity term one is trying to bound.

## 7. Relation to the established obstruction and usable conclusion

HSF's common flux is the product-source form of RTC18 after the
conditional color-velocity remainder has been paid. HPT already
shows how a small aggregate finite-h potential and both endpoints
can be integrated against a tight scalar horizon clock. RTC19 is
consistent with that statement; it does not improve its common-flux
sign. NKT's native kinetic variation is a path functional on actual
occupation and does not provide the missing instantaneous Pi-trace.

The positive new interface is RTC8--13: a genuine weak kinetic test
trace for the velocity-smoothed same field on actual recent
descendants, with explicit h and u costs and exact dynamic-average
bookkeeping. It can be used if a complete current is formulated on
that population and keeps its source equation. It cannot be used
to substitute an instantaneous receiving trace in a different current.

The remaining mathematical obligation is to control the signed
parent/receiver transport term in RTC14 or RTC18 using additional
same-law fixed-future information, or to arrange an exact cancellation
of that term in the complete native current. No such cancellation or
bound is proved here. The target remains unresolved.

Version note: v1 was blob
`229550c0a052d994eee9cdac66a093a6466da6a2`. Root's independent audit
identified that the ordinary population could include accumulated
first births. Version 2 explicitly retains S^par in RTC14--18 and
states when the source-free RTC16 bound applies. The recent-population
trace RTC8--13 and all other signs and source terms are unchanged.

## Exact sources

- RDI v1, `9fb5f3f16250a8f5f2550ab6a57bdb02332512f2`.
- DGS v1, `a83e01c97a39d8a8b9fe012d2f33c076008c6418`.
- DAF v1, `5ab9e7347759e0ceb81538c13a290a2d068fc5f6`.
- NCT revised, `9b23fb066a3b466bf412bba2e0d57dbf05e37aef`.
- VWT v1, `d3409471c116cdc61cd6f310fcf0deee84278c2b`.
- PSW v1, `92364577a92b7b8071714e253fb1ef6ed742b162`.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`.
- HSF, `b8ba41dbaba041e45205784d955c6bd6b9aab4ea`.
- HPT, `58c0ca3bff86cb10b14414d3a658d63b5d6dd98f`.
- NKT, `67572740022fb34a27c07e033f4f4d6797876b72`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.

