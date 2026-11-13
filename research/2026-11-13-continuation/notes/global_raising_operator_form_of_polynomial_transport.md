# A global raising-operator form of the polynomial transport current

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **RGT**, version 1.
Status: exact auxiliary identity; independent audit requested.
The unresolved score-weighted raising estimate is stated explicitly.

## 1. Same experiment and definitions

Use exactly PGRS version 1, blob
3c8c348a7e3b15516f1748669c431284c87ee92b.
The actual ordinary natural population, original birth S, and immutable
I are unchanged. With c=L-tau,

O=X_c+tau Y+epsilon Z, D=V_c-Y,

where Y has the fixed Student density eta and epsilon Z is a fixed
independent Gaussian error. The positive epsilon and positive tau
floor are held fixed in this identity. For each original birth/output
fiber let Pi_N be the conditional orthogonal projection onto polynomials
in D of total degree at most N. Set

g=g_N=Pi_N I, R=I-g,
S_i=tau^{-1} partial_i log eta(Y),
h_i=Pi_N(R S_i).

PGRS proves

partial_(o_i)g-tau^{-1}partial_(D_i)g=h_i.                 (RGT1)

All appearances of S_i retain its actual correlation with the parent
phase, I, and the observation. In particular S_i is not replaced by
its unconditioned mean.

Define the conditional raising remainder

A_i=(Id-Pi_N)(D_i g).                                    (RGT2)

It has degree at most N+1 and is orthogonal to all degree-N polynomials.
For N>=1, it depends only on the top homogeneous degree of g: multiplying
any degree-(N-1) polynomial by D_i remains in the projected space.
This assertion does not give a norm bound for A_i.

## 2. Exact global identity

The actual polynomial transport current has the second exact expression

T_N=2 E[R D dot grad_o g]
   =-2 E[R sum_i S_i A_i].                              (RGT3)

The first expression is PGRS11 before use of its score reduction.
The second is GLOBAL in the output variable o; it is not asserted
as a pointwise conditional identity.

### Proof

Work first with compact output cutoffs, retaining the original birth
coordinate. Integrate the output derivative of the unnormalized quantity
E[R D_i g | S,O=o] times the output density. The derivative of the two
factors R and g gives

-E[D_i g partial_(o_i)g]
  +E[R D_i partial_(o_i)g].

For the derivative of the colored joint density, use PGRS6,

partial_(o_i) density
=tau^{-1}partial_(D_i) density + S_i density,

separately on each color. Integration by parts in D yields

tau^{-1}E[D_i g partial_(D_i)g]
 -tau^{-1}E[R g]
 -tau^{-1}E[R D_i partial_(D_i)g]
 +E[R D_i g S_i].

The middle two expectations vanish: g and D_i partial_(D_i)g
both belong to the degree-N polynomial space. On removal of the output
cutoff, therefore,

0=-E[D_i g(partial_(o_i)g-tau^{-1}partial_(D_i)g)]
  +E[R D_i partial_(o_i)g]+E[R D_i g S_i].

Use RGT1 and conditional projection symmetry:

E[D_i g h_i]
 =E[Pi_N(D_i g) h_i]
 =E[Pi_N(D_i g) R S_i].

Rearrange the preceding identity and sum over i. This proves RGT3
with the displayed minus sign.

The cutoff removal is covered by the same fixed-degree legality
condition n+2sigma>4N+2 as PGRS Section 6. More explicitly,
E[|R D_i g|] is finite by the coefficient and moment estimates
used there, so the output boundary term tends to zero. The integrands
with h, S, and derivatives of g are controlled by the same estimates.
D integration by parts can first be performed with polynomial velocity
cutoffs and then passed to the limit. No derivative of the physical
coefficient row or of a conditional phase density is used.

## 3. What the new expression offers, and what it does not

The old PGRS expression projects the score-weighted residual and then
multiplies h by D. RGT3 instead multiplies the predictor by D, removes
its already projected part, and pairs the remaining raising term
with the same residual and actual score. Thus

|T_N| <= (C_eta/tau) E[ |R| (sum_i |A_i|^2)^(1/2) ] .    (RGT4)

A conditional Cauchy--Schwarz version is immediate. This does not
bound the raising norm by the physical energy. The factor 1/tau
and the full dependence of A_i on the actual conditional law remain.

The N=0 identity is valid, but then A_i=g_0(D_i-E[D_i|S,O]).
There is no physical energy of g_0 to control this nonzero raising
component. For N>=1 only the top-degree part raises, as stated above.

The independent scaling diagnostic supplied by /root/native_communication
must be retained: under a broad Gaussian conditional D of variance R^2,
an affine predictor aD has raising norm squared of order a^2 R^4,
whereas its physical linear energy can remain of order a^2 with a fixed
parent/source scale. Consequently a norm inequality uniform under
auxiliary broadening cannot be inferred from RGT3. A possible estimate
must use the actual score, additional native structure, or a paid scale
factor.

## 4. Degree increments and the retained negative physical squares

There is a simple exact comparison which may be useful in a later
degree-average argument. Write u_N=g_N-g_(N-1), with g_(-1)=0.
For the SAME actual physical row and the SAME observation variables,

sum_(N=0)^(K-1) E Gamma_Q u_N
 <=4 sum_(N=0)^(K-1) E Gamma_Q g_N.                     (RGT5)

For each physical mark this follows from
|Delta u_N|^2<=2|Delta g_N|^2+2|Delta g_(N-1)|^2,
and summing. The omitted initial and final terms only improve the
constant. Thus an average of the retained full negative physical
squares controls the physical energies of degree increments as well.

No estimate in this note connects the score-weighted raising operator
in RGT3 to the left side of RGT5 with a closing constant. PGRS's
conditional multiplication cost, or an alternative signed payment
using this identity, remains open. The complete original target
remains unresolved.

## Exact supporting sources

- PGRS v1: 3c8c348a7e3b15516f1748669c431284c87ee92b.
- Independent PGRS audit:
  082a9fb4e49e19aefd229ac1caafc0d0e1c008e4.
- AFRP and its full joint coarse-kernel audit:
  f31a2356620d6f3e968296b109cfd0504fb1183f and
  ef6b3b051c02868c3549f9d5d43ebafac80e0655.
- RKU's stronger physical constant, not needed for RGT3 itself:
  8b01af2e73168634b05d9cdff1469b252cb72211.
