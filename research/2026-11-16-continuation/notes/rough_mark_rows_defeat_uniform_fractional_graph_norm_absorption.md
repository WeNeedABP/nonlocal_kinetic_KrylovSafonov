# Smooth finite-shell rows defeat uniform fractional graph-norm absorption

Date: 2026-11-16 UTC. Author: /root.
Identifier: **RGA**, version 2.
Status: written proof; independent review requested.
Scope: an operator-norm obstruction, not a counterexample to Target v1.

## 1. Exact statement

Fix an order `0<sigma<2`, a contrast `0<epsilon<1`, and a finite exponent
`1<=p<infinity`. Let `nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw` be normalized
so that the full symmetric stable generator `L_0` has Fourier symbol
`-|eta|^sigma`. There are smooth bounded periodic functions `f_N(v)` and
smooth, increment-even full-tail rows `q_N(v,w)` with

    1-epsilon <= q_N(v,w) <= 1+epsilon,
    sup_N ||f_N||_infinity < infinity,
    ||L_0 f_N||_(L^p(T)) <= C_p sqrt(N),                       (RGA1)

but

    ||(L_(q_N)-L_0)f_N||_(L^p(T)) >= c epsilon N.              (RGA2)

Here `T=R/(2pi Z)` has normalized Haar probability measure; the operators
themselves integrate ALL real increments, not a truncated or discrete
velocity model. All constants in RGA1--2 are independent of N. Each row
is independent of physical position and time and has only N disjoint
perturbation shells. It equals the original stable baseline at every
other mark, including all sufficiently small and all large marks.

Consequently no finite structural constant can bound the perturbation
from `H^(sigma,p)` into `L^p`, even at an arbitrarily small fixed positive
contrast. More precisely, the estimate

    ||(L_q-L_0)f||_p <= C epsilon (||L_0f||_p+||f||_p)         (RGA3)

fails uniformly over these rows. This is a failure of the specific
graph-norm estimate RGA3. It does not rule out a different Lp theory,
an estimate on actual solutions, or the target Holder theorem.

## 2. One original row and exact mean amplification

Choose once a nonzero even `kappa in C_c^infinity(R)` satisfying

    0<=kappa<=1,       supp kappa subset {1<|w|<2}.

Put `k_j=2^j` and define

    f_N(v)=sum_(j=1)^N k_j^(-sigma) cos(k_j v),
    q_N(v,w)=1-epsilon sum_(j=1)^N kappa(k_j w) cos(k_j v).
                                                               (RGA4)

The physical mark supports are pairwise disjoint. Therefore the
ellipticity bounds in RGA1 hold pointwise. The row is smooth jointly
in v,w, including at w=0 after setting q_N(v,0)=1; for each finite N
the perturbation vanishes on a neighborhood of zero. No uniform bound
on its individual derivatives is claimed or needed. Also

    ||f_N||_infinity <= sum_(j>=1)2^(-j sigma)
                      =1/(2^sigma-1).                       (RGA5)

Let

    A_j(eta)=integral [1-cos(eta w)] kappa(k_j w)nu_sigma(dw),
    a_kappa=integral [1-cos u]kappa(u)nu_sigma(du)>0.

Evenness removes the sine term in the genuine full-line generator.
For every l,

    integral [cos(k_l(v+w))-cos(k_l v)]kappa(k_jw)nu_sigma(dw)
                           =-A_j(k_l)cos(k_lv).

It follows exactly that

    (L_(q_N)-L_0)f_N
       =epsilon sum_(j,l=1)^N
              k_l^(-sigma) A_j(k_l)cos(k_jv)cos(k_lv).        (RGA6)

Orthogonality on T and stable scaling give

    integral_T cos(k_jv)cos(k_lv)dv = (1/2)1_(j=l),
    A_j(k_j)=k_j^sigma a_kappa,

so the mean of the perturbation has the exact value

    integral_T (L_(q_N)-L_0)f_N dv
                                =(epsilon a_kappa/2)N.       (RGA7)

The mean of L_0f_N is zero, so the same positive mean is the mean
of L_(q_N)f_N. Holder's inequality on a probability space gives
RGA2 with c=a_kappa/2, for every p>=1. Cross-frequency terms were
not discarded pointwise; their exact integral is zero.

## 3. The reference graph norm grows only as sqrt(N)

By the normalization of the stable measure,

    L_0 f_N=-sum_(j=1)^N cos(2^jv).                           (RGA8)

At p=2, orthogonality already gives the exact norm `sqrt(N/2)`.
For completeness the bound for every finite p has an elementary
martingale proof, avoiding an unproved lacunary-sum assertion.

Let V be uniform on T and `F_j=sigma(exp(i2^j V))`. These sigma-fields
decrease with j, and

    E[cos(2^j V) | F_(j+1)]=0.                               (RGA9)

Indeed, conditional on a doubled phase its two square roots are
equiprobable and have opposite real parts. For fixed N, reverse the
finite filtration: `G_k=F_(N+1-k)`, `0<=k<=N`, and put
`D_k=cos(2^(N+1-k)V)`, `1<=k<=N`. Then D_k is a bounded martingale
difference relative to G_k, with |D_k|<=1.

For any mean-zero random variable D in [-1,1], the convex chord bound
gives `E exp(tD)<=cosh(t)<=exp(t^2/2)`. The same calculation holds
conditionally. Iterating it through G_k and using exponential Markov
therefore gives

    P(|sum_j cos(2^jV)|>u) <= 2 exp(-u^2/(2N)).              (RGA10)

Integrating this tail proves

    E|sum_j cos(2^jV)|^p
                    <=p (2N)^(p/2) Gamma(p/2),              (RGA11)

and hence RGA1. Together with RGA5 and RGA7 this disproves RGA3:
its left side grows at least linearly, its proposed right side
at most as sqrt(N). Every p and epsilon are fixed before N tends
to infinity.

## 4. Relation to the exact kinetic problem and the inherited results

The rows in RGA4 are legitimate original rows on real velocity space
and are independent of x and t. Thus they belong to an inherited
Holder-closed proper class. For sufficiently small epsilon they also
belong to the unrestricted small-contrast theorem SH1--SH6. There
is no conflict: those results estimate f by its ACTUAL source,
whereas RGA compares two different operators on arbitrary tests.

For example the stationary bounded classical function f_N solves
the kinetic equation with source `h_N=-L_(q_N)f_N`. Its source is
bounded for each N. The torus mean alone is not a local velocity bound.
For the exact target use v=0 instead: f_N has its global maximum there,
so every receiving increment is nonpositive. The stable lower bound gives

    L_(q_N)f_N(0) <= (1-epsilon)L_0f_N(0)=-(1-epsilon)N.      (RGA12)

The full generator is continuous for each finite N, so this point value
also bounds the essential source supremum on the target ball |v|<1.
These functions therefore do not violate the target normalization.

The calculation concerns the finite p reference perturbation route:
constant-coefficient maximal kinetic regularity cannot be combined
with RGA3 to absorb arbitrary bounded measurable mark dependence.
The failure already occurs without kinetic transport, at finite
physical perturbation activity, with one fixed ellipticity tuple.
It is not caused by a weak-limit ambiguity or a tail omission.

The preceding repository's critical mark Sobolev notes CMS/CMN
concern reciprocal change-of-law entropy, a different norm. RGA
does not replace those criteria. Its exact mean computation supplies
a direct test for any proposed uniform fractional graph-norm bound.

## 5. Dependencies, verification and next action

The proof uses the full symmetric stable Fourier symbol, elementary
orthogonality, a change of variables in one annular integral, and
the bounded-martingale exponential calculation written above.
No numerical computation or external delicate theorem is used.

Inherited scope sources inspected in this run:

- `research/legacy-root/notes/undated/small_contrast_holder.md`,
  blob `7aef75dccbcd68275be69ba320bcf6bf25f04c4b`, SH1--SH6.
- Its two preserved audits at blobs
  `140846a8facdb28d190459830405740007db4e03` and
  `4176efe66d8c2d2ed047a287c9c049930e76fc2f`, for frozen proof
  `4962c5331f142199a498714e2e0ec9a2bd78e2bb`.
- `research/2026-10-28-continuation/coupling_small_contrast_exact_holder.md`,
  blob `0f53e5ae1f3c7eb9cde60b778873d485fc5065d1`, statement SCH1.

Next action: retain source-sensitive native estimates or a genuinely
different norm; do not retry RGA3 with a smaller fixed contrast.
An independent review should reconstruct RGA7 and RGA9--11 and
verify the distinction between operator tests and target solutions.

Version 2 incorporates the independent reviewer /root/target_challenge's
local-source correction RGA12. Version 1 is preserved byte-for-byte in
`../versions/rough_mark_graph_norm_v1.md`; RGA1--11 are unchanged.
