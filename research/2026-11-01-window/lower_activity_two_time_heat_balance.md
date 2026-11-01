# Two-time moving-clock balance and the exact directional heat difference

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: finite-clock/positive-observation identity and explicit remaining
term. The infinite-activity and zero-spatial-blur limits retain the bounds
listed below. This is not a proof of the target Holder estimate.

## TTH1. The common two-time family

Fix current time s and terminal time t>s. Let omega be the non-A clock
on (s,t], kept as a label. At the current state use the actual terminal
Doob weights G_s^t and B_s^t from NAC/PWH. Observe through

    K_(s,t,omega)=gamma_(diag(e I,0)+theta Gram(s,t;omega))
                                         * (delta_0^x p_R^v),
    Gram(s,t;omega)=sum_(s<r<=t) q_r L_(r-s)L_(r-s)^T,
    L_l=(-l I,I)^T.

Let U(s,t;omega)=(m,n) be the resulting pair and

    F(s,t)=E_omega H(U(s,t;omega)).

All calculations can first be made with a finite non-A clock, positive
spatial observation e, and a positive entropy regularization. In the
original infinite-activity law, a partial-revelation or finite-interval
approximation must retain its remaining exact state operator until the
RAC/FPB summability bounds justify its limit. No measurable coefficient
is replaced by its value under a weakly converged law.

For a direction matrix L define Gaussian heat G_q^L of covariance
theta q L L^T and the loss

    L_q^L(U)=H(U)-H(G_q^L U)>=0,
    mathcalL_L(s,t)=E_omega integral L_q^L(U(s,t;omega))nu(dq).

The clock insertion at a specified deterministic time has probability
zero, so excluding that one time from omega does not change its law.
This lets the current and terminal insertion terms below use the SAME
no-extra-atom pair U(s,t;omega).

## TTH2. Current-time derivative, with the MFC survival terms retained

At an impending q atom at current s, let

    tildeU_q=U+(0,e_q),       U_q^-=G_q^(L_0) tildeU_q,

as in MHI. Let U_q^+ be its actual postweighted endpoint pair, with
the impending q observation removed. MFC4 gives the exact contribution

    DH(U)[U_q^+-U_q^-]-B_H(U_q^-||U).

Split U_q^+-U_q^- into

    (U_q^+-tildeU_q)+(I-G_q^(L_0))tildeU_q.

Writing J_q=DH(U)[U-G_q^(L_0)U] and B_q=B_H(G_q^(L_0)U||U), the
identity J_q-B_q=L_q^(L_0)(U) yields

    partial_s F
       =P_R + A + J_state + mathcalL_(L_0) + E_resp.   (TTH1)

Here A is the actual finite-A postweighted state operator, J_state is
the integral of `DH(U)[U_q^+-tildeU_q]`, and

    E_resp=E integral {
       DH(U)[(I-G_q^(L_0))(0,e_q)]
       -B_H(G_q^(L_0)(U+(0,e_q))||U)
       +B_H(G_q^(L_0)U||U)}nu(dq).                    (TTH2)

The physical range current P_R is RAC21, retaining its exact rational
Stein kernel rather than replacing it by a Gaussian mixed derivative.
The common Gaussian covariance characteristic cancels its own transport
commutator. This is why only P_R remains between clock atoms.

MHI proves an UPPER bound on E_resp by the summable current-velocity
error `C_R K integral q nu(dq)`, with `K<=a_max min((t-s)/h,1)`; the
discarded convex remainder has the favorable sign in that upper bound.
It does not prove an absolute bound on the entire E_resp. This distinction
matters when solving TTH1 for an UPPER bound on P_R: that rearrangement
needs a LOWER bound on E_resp, or must retain the actual Bregman term.

At finite positive observation parameters TTH1 is an identity. The
existing RAC full-bridge bounds control the combined current-atom
entropy changes, not automatically each separate Bregman term after
unregularized decomposition. No infinity-minus-infinity operation is
being licensed by TTH1.

## TTH3. Terminal-time derivative has exact common tilted heat

At fixed current s, insert a non-A atom at terminal t. It changes neither
G_t nor Z_h(t), since those weights jump only at A births. Causality
keeps the entire pre-t history fixed. Its only change to U is the common
Gaussian observation G_q^(L_(t-s)). Thus Poisson addition, including the
no-event probability, contributes exactly `-mathcalL_(L_(t-s))`.

Between terminal non-A additions, the future covariance has no explicit
t dependence in current coordinates. The actual terminal-weight derivative
is

    partial_t m=O_in^(s,t),
    partial_t n=(S_in^(s,t)-n)/h,

where O_in^(s,t) and S_in^(s,t) are the observed current-state projections
of the actual terminal incoming flag/birth rates. These are future-source
VALUES at time s, not receiving source measures at time t. Consequently

    partial_t F=T_weight-mathcalL_(L_(t-s)),            (TTH3)

    T_weight=E DH(U)[O_in^(s,t),(S_in^(s,t)-n)/h].

For the logarithmic perspective,

    T_weight=E integral
       {(1+log r)(S_in^(s,t)-n)/h-r O_in^(s,t)}.       (TTH4)

For the power p it is
`E integral {p r^(p-1)(S_in^(s,t)-n)/h-(p-1)r^p O_in^(s,t)}`.
At the diagonal these become exactly the incoming terms in ZTD, whose
postweight A correction replaces incoming by receiving sources. They
must not be replaced by receiving sources at nonzero lag without proof.

## TTH4. The diagonal-direction integration identity

At fixed lag l=t-s, differentiation along physical time is
`d/dt F(t-l,t)=partial_s F+partial_t F`. Combining TTH1 and TTH3 gives

    d/dt F(t-l,t)
      =P_R+A+J_state+T_weight+E_resp
                             +mathcalL_(L_0)-mathcalL_(L_l). (TTH5)

After integrating t over an interior interval, the left side is just
two time endpoints. Solving this identity for the spatial current leaves
the signed heat difference

    mathcalL_(L_l)(s,t)-mathcalL_(L_0)(s,t),            (TTH6)

evaluated at the SAME no-extra-atom pair U(s,t;omega), together with the
signed source and response terms displayed above. A static HSR theorem
within one direction does not compare the two quantities in TTH6.

In particular, in the current derivative before combining J and B,
the deletion term is `-B_in`. When solving for an upper P_R it appears
with a PLUS sign. The exact combination is `-J_heat+B_in=-L_heat`
in the zero-response case. One may not count the deletion loss as an
additional favorable term after that cancellation has already been used.

At fixed e>0, TTH6 tends to zero as l tends to zero under the standard
fixed-parameter dominated passages. The unresolved estimate is uniform
after e has already decreased to zero. This is precisely the ordered
limit required by RDG; changing its order is not justified by TTH5.

## TTH5. Terminal free-flow coordinates do not remove the difference

Use y=F_l(x,v)=(x+l v,v), with l=t-s. This linear map has determinant
one, so integrated relative entropies are unchanged. Set

    A_a=(a I,I)^T.

The observation factors become:

* the current rational noise p_R lies along A_l;
* the spatial Gaussian remains horizontal;
* a future atom at r contributes theta q_r A_(t-r)A_(t-r)^T.

For fixed terminal t, actual free transport cancels the s derivative of
F_l. Between atoms the future Gaussian directions are fixed. The remaining
range current is the rotation of the rational factor A_l as s changes;
it is the same P_R as in current coordinates.

An impending current atom r=s is along A_l, aligned with the rational
factor, so its log scores are bounded. A new terminal atom r=t is along
A_0=(0,I), which is NOT aligned with the rational factor when l>0.
For terminal differentiation the motion of the transformed state and
all existing observation factors produces a common free-transport term;
its full-phase entropy contribution is zero. What remains is the same
terminal weight term and vertical terminal heat loss from TTH3.

Thus TTH5 in these coordinates compares mathcalL_(A_l) with
mathcalL_(A_0), evaluated at the transformed pair. The unavailable spatial
score has moved into the mismatch between two directions. No coordinate
change has supplied a new bound.

## TTH6. An exact derivative of the directional difference

For a fixed smooth positive pair U, fix q and write U_a=G_q^(L_a)U,
with ratio r_a. Constant-coefficient generators commute, so

    partial_a U_a=theta q(-grad_x.grad_v+a Delta_x)U_a.

For logarithmic entropy, integration by parts gives

    partial_a H(U_a)
      =theta q integral n_a grad_x log r_a
                               .(grad_v-a grad_x)log r_a.

Therefore

    L_q^(L_l)(U)-L_q^(L_0)(U)
      =-theta q integral_0^l integral n_a grad_x log r_a
                               .(grad_v-a grad_x)log r_a da. (TTH7)

For power p replace the integrand multiplier by
`p(p-1) n_a r_a^(p-1)`. This is the exact mixed spatial/velocity
information term created by rotating the heat direction. Its sign is
not fixed. The rational factor controls grad_v log r but not grad_x
log r uniformly in e. Cauchy--Schwarz introduces an unpaid spatial
Fisher term. Integrating by parts in a has therefore exposed the
missing quantity rather than paid it.

Even for positive bounded-color pairs, a spatial oscillation can make
current-v heat loss zero while tilted heat loss is positive: take a
product prior m(x,v)=m_x(x)m_v(v) and n=r(x)m. Current-v heat preserves
the ratio r(x) exactly. Tilted heat mixes x and generally decreases its
nonconstant-color entropy. Choosing spatial frequency comparable to 1/l
prevents a uniform small-l estimate over arbitrary pairs. This is an
auxiliary static diagnostic, not an admissible original-solution example.

## TTH7. What the source gauge does and does not pay

TCP makes the PHYSICAL receiving-source negative logarithm negligible
relative to a preserved physical entropy divergence. It can be used after
the actual incoming/receiving cancellation at the physical diagonal.
It does not bound T_weight at nonzero lag by itself: those source terms
are conditional future-source values on earlier histories. Nor does it
bound TTH7, which contains a spatial derivative of the current posterior.

An attempt to move these terms to the actual receiving source must prove
the relevant same-law conditional transport/adjoint identity and its
uniformity in spatial blur. The source gauge does not authorize that
replacement merely because both quantities originate from births.

The remaining concrete task is therefore a SIGNED estimate for the
combination of TTH6, T_weight off the diagonal, and E_resp, or a direct
temporal frame bound for the actual family U(s,t;omega). Separate static
HSR coercivity and small physical source cost do not establish it.
