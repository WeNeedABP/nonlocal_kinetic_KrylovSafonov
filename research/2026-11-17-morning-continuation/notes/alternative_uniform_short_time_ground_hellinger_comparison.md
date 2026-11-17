# Uniform short-time Hellinger comparison for the complete natural ground transform

Date: 2026-11-17 UTC. Author: /root/alternative_route.
Identifier: **GHC27**, version 1.
Status: complete auxiliary lemma; independent audit requested.

The natural row is not increment-even, and its canonical drift cannot
be deleted. The correct complete ground transform nevertheless differs
from the original even process by O(sqrt(h)) in path total variation
over a time interval of length h, uniformly over the starting velocity.
This is a finite-time comparison of the SAME original and natural
paths with the exact ground likelihood. It gives no density or spatial
trace estimate for either process separately.

## 1. Exact setting and claim

Let the constructed original common law have generator

    A_t F=V dot grad_X F+L_(q_t)F,
    0<lambda<=q(t,X,V,W)<=Lambda,
    q(t,X,V,W)=q(t,X,V,-W),
    nu_D(dW)=|W|^(-D-sigma)dW,  0<sigma<2.            (GHC1)

Use the natural ground

    g(V)=c< V >^(-(D+sigma)),
    H_g(t,X,V)=L_(q_t)g(V)/g(V),  |H_g|<=C.         (GHC2)

The full natural generator is

    A_t^g F=g^(-1)A_t(gF)-F g^(-1)A_t g.           (GHC3)

Thus its velocity row is Q=q g(V+W)/g(V), with the full canonical
drift specified in NLA10. Let P_(s,z) and P^g_(s,z) be the original
and natural path laws from the SAME fixed phase z=(x,v), over
[s,s+h]. Then, with total variation defined as sup over events,

    BOX:
    ||P^g_(s,z)-P_(s,z)||_TV
            <=sqrt(1-exp(-C h))<=sqrt(C h).        (GHC4)

The constant is uniform in s,x,v, the original row and its individual
derivative norms. The estimate also holds for any common starting
mixture, including an arbitrarily broad velocity law.

## 2. The relative Hellinger jump rate is uniformly bounded

Put r(v,W)=g(v+W)/g(v). The relevant rate is

    H(t,z)=int (sqrt(r(v,W))-1)^2 q(t,z,W)nu_D(dW). (GHC5)

For |W|<=1, bounded logarithmic derivatives of g give

    |sqrt(r(v,W))-1|<=C|W|,

uniformly in v. Thus this part of GHC5 is bounded by
C int_(|W|<=1)|W|^2 nu_D(dW)<infinity.

For |W|>1 use (sqrt(r)-1)^2<=2(r+1). The full receiving-tail
bound is

    sup_v int_(|W|>1) g(v+W)/g(v) nu_D(dW)<=C.       (GHC6)

Here is its direct proof. Bounded v is immediate. For |v|>2 split
the receiving region into |v+W|<=|v|/2 and its complement. In the
first region |W| is comparable from below to |v|, and
|v|^(-D-sigma)/g(v) is bounded; integrability of g pays the receiver
integral. In the complement, g(v+W)/g(v)<=C, so the finite
|W|>1 stable rate pays it. Consequently

    0<=H(t,z)<=C                                      (GHC7)

uniformly over the ENTIRE phase space. No source-receiver symmetry
of q or Q is used.

## 3. Exact square-root likelihood, including its drift

For the original process starting at z=(x,v), the complete ground
likelihood is

    L_t=g(V_t)/g(v)
          exp[-int_s^t H_g(r,X_r,V_r)dr],  s<=t<=s+h. (GHC8)

This is a true martingale: for each fixed starting v its nonnegative
local martingale is bounded on a fixed finite horizon by
g_max exp(C h)/g(v). It is the likelihood of GHC3, not a likelihood
for the row Q with its drift suppressed.

Apply the original jump Ito formula to sqrt(g(V_t)) and include the
finite-variation exponential in sqrt(L_t). The predictable drift
divided by sqrt(L_t) is exactly

    L_q sqrt(g)/sqrt(g)-(1/2)L_q g/g
      =int [sqrt(r)-1-(1/2)(r-1)]q nu_D
      =-(1/2)H(t,Z_t).                              (GHC9)

The canonical first-order compensations cancel in the first equality.
The remaining small-mark integrand is O(|W|^2), so the equality is
legitimate with the full paired/principal-value convention. Large
marks are paid by GHC6 and boundedness of g and sqrt(g) at each
fixed starting state. Localization and bounded convergence therefore
give the exact affinity identity

    A(t):=E_P sqrt(L_t),
    A'(t)=-(1/2)E_P[sqrt(L_t)H(t,Z_t)]>=-(C/2)A(t),
    A(s)=1.

Hence A(s+h)>=exp(-C h/2). Cauchy--Schwarz gives

    (1/2)E_P|L_(s+h)-1|
      <=(1/2)sqrt(E_P(sqrt(L)-1)^2 E_P(sqrt(L)+1)^2)
      =sqrt(1-A(s+h)^2),                             (GHC10)

which proves GHC4 on the whole path sigma-field. Mixing the same
starting distributions preserves the bound by convexity of total
variation. No initial eta factor or compact velocity support is
required for this same-start comparison.

## 4. Removing the one genuine finite reset

Let J_eta F=a_*[int eta_D(v')F(X,v')dv'-F(X,V)] be the actual
constant-rate natural product reset reserved inside the full row.
The residual generator A^g-J_eta is a genuine conservative process;
its row need not be even. Let R_(s,z) denote its path law over the
same interval. Construct the complete natural law by interlacing
this residual process with its independent rate-a_* reset clock.
Until the first reset, the two paths coincide. Therefore

    ||R_(s,z)-P^g_(s,z)||_TV<=1-exp(-a_*h)<=a_*h,

and

    BOX:
    ||R_(s,z)-P_(s,z)||_TV<=sqrt(C h)+a_*h.           (GHC11)

The removed operator is the complete finite jump operator, including
its loss term and whichever canonical drift correction is needed
when rewriting it in a compensated representation. The remainder
is not treated as an even original row. This comparison keeps all
other physical jumps and receiving tails.

GHC11 is useful on an actual short inter-reset interval. It does
not justify conditioning the original native cohort on a future
event and then replacing its observation prior. In a last-reset
calculation it must be applied inside the exact full-law renewal
identity, with its true incoming distribution and reset clock.

## Provenance and limitation

- NLA v2, natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, especially NLA7,
  NLA10--13: complete natural likelihood, canonical drift and full
  receiving-tail convolution bound.
- NML v2, sharper_natural_path_moments_and_fixed_dimension_lift.md,
  4e3c82f3e99140dcb5623cce6f500514d923e758: original and natural
  law conventions and the exact product channel.

The Hellinger calculation and uniform-start conclusion are proved
directly above. No external change-of-measure theorem is imported.
This lemma does not compare an arbitrary kinetic law with a free
flight in total variation, and it does not resolve the Holder target.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
