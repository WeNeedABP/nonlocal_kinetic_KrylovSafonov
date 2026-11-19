# The positive perspective family behind the receiver-weighted logarithm

Date: 2026-11-19 UTC. Author: /root.

Status: auxiliary reconstruction of the standard concave geometric-mean
chain rule with the exact current receiver costs retained. It is useful
through a vanishing source floor, but it does not close the native
source/communication gate. Independent audit requested.

Input: the actual one-sided coupling and reference potential in
duality_source_relative_overlap_and_joint_colour_criterion.md, version 1,
41885f125ad21bfa9293d693ca9d3cd44e2a6a29. The relative-log companion is
root_receiver_weighted_relative_log_source.md,
bbca53f83c37f8be46bdf38c0aadc28d4f451c8c.

## 1. Exact same-law statement

Keep one actual pure-jump kinetic law Q with ell<=q<=u, no continuous
velocity martingale or extra drift, and its finite expected activity

    d=u-q,  A_t=int_0^t int d nu,  xi_t=exp(-A_t).

Let 0<=F<=M have the legitimate original-source inequality

    (partial_t+v.grad_x+L_q)F<=a(t)F-R,
    a>=0 deterministic and integrable, R>=0.             (P1)

Let psi=S^u_(T-t)rho with 0<=rho<=1, psi(0,z0)=b>0, and put
Dpsi=int d(w)psi'nu. Thus drift(xi psi)=-xi Dpsi. The first-added-mark
coupling identifies this with the reference receiver loss.

Fix 0<p<1 and define

    W_p=F^p psi^(1-p),      B(t)=int_0^t a(s)ds.

Initially take F,psi positive. The jointly concave function
Phi(f,g)=f^p g^(1-p) has the exact nonnegative jump remainder

    J_p=int q(w) W_p [
             p r_F+(1-p)r_psi-r_F^p r_psi^(1-p)]nu,
    r_F=F'/F,       r_psi=psi'/psi.                       (P2)

Weighted arithmetic-geometric mean proves the sign for EVERY mark.
The generator product/chain rule therefore gives

    drift(xi W_p)<=xi [
        p a W_p-p W_p R/F-J_p
        -p W_p int d nu
        -(1-p) F^p psi^(-p) Dpsi].                       (P3)

In particular, all terms other than the stated source have the
favorable sign. The last term contains the LITERAL receiver psi',
not the sender potential.

Multiplying by exp(-pB(t)) and integrating gives

    E xi_T exp(-pB(T)) F_T^p rho_T^(1-p)
      +E int_0^T xi_t exp(-pB(t)) [
          p F^(p-1)psi^(1-p)R+J_p
          +p F^p psi^(1-p)int d nu
          +(1-p)F^p psi^(-p)Dpsi]dt
         <=F(0,z0)^p b^(1-p).                           (P4)

This is one joint budget. There is no separate worst-case estimate
for height, activity, and the receiver loss.

## 2. Reconstruction of the finite perturbation terms

For the reference potential,

    (partial_t+v.grad_x+L_q)psi=-int d(psi'-psi)nu.

The psi derivative in the concave chain contributes
-(1-p)W_p int d(r_psi-1)nu. The killing derivative of xi contributes
-W_p int d nu. Their sum is exactly

    -(1-p)F^p psi^(-p)Dpsi-p W_p int d nu.

The remaining source and jump terms give P3. This check prevents
silently replacing a reference-conditioned source by the original
unweighted one.

## 3. Vanishing floors and literal terminal traces

A fixed positive lower bound on F is NOT required for P4. Apply the
positive calculation to F+epsilon. Since a>=0, P1 remains valid with
the SAME R and the same q. The endpoint converges boundedly. Every
cost in P4 is nonnegative, so nonnegative Fatou defines and retains
its extended limit as epsilon decreases to zero. A positive reserve
on a set where the limiting weight would be infinite is ruled out
by the finite budget itself; it is not removed by convention.

At a fixed semiconcave source stage use the audited fixed-row
convolution passage, 1a8d2f565af07108adc231acdea6e15f523a0f61,
before epsilon decreases. The finite perturbation commutator tends
to zero on the SAME law, and the concave jump remainder passes by
Fatou. In the static full-metric case all activity is finite through
T, so this passage is available at the literal terminal endpoint.
A singular-focusing construction needs its separately proved
preterminal/common-continuation argument instead.

For a measurable rho, the reference potential has its usual
bounded terminal martingale trace under P. The coupling gives
exp(-A_T)Q<=P and A_T<infinity Q-almost surely, hence Q<<P. Its
terminal trace is therefore rho(Z_T) under Q as well. Positive
regularizations and nonnegative Fatou retain P4. No endpoint
density estimate is being invented here.

## 4. Relation to the logarithmic ledger and exact limits

For a declared positive floor m, subtract the identity for xi psi
from the identity for xi psi(F/(m psi))^p, divide by p, and let
p decrease to zero. Its pointwise derivative is
psi log(F/(m psi)); the derivative of the jump remainder is the
relative logarithmic dissipation in the companion's L7.
The signed deletion term there is the corresponding derivative
of the two positive deletion costs in P4. At a regularized fixed
stage this is an ordinary differentiation; no unproved
uniform-in-p limiting theorem is needed to establish P4 itself.

The right side F0^p b^(1-p) retains a genuine rarity dependence.
Nor does the weighted deletion term control the entire unweighted
reference loss when F is very small. These are the same low-height
states isolated by the logarithmic companion. Consequently P4
supplies a positive full-horizon source family, not an automatic
minorization or a resolution of the exact Holder target.
