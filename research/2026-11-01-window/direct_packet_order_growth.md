# What the fixed-order argument pays as interaction order grows

Date: 2026-11-01. Author: `/root/direct_route`.
Status: explicit bookkeeping for FOP's proved positive majorant.
This is an upper bound on that proof's constants, not a lower bound on
actual corrections and not a divergence theorem for the Neumann series.

Fix beta<1/[2(1+sigma)], the buffered interval [a,b], dimension, sigma,
and a0. Put p=1+sigma and q=epsilon/a0. Constants C,A below can depend
on those fixed parameters, but not on interaction order r or packet data.

The FOP proof can be bounded in the form

    ||T^rF0||²_(L²_t H^beta_x)
       <=C^r (r+1)^A (r-1)! q^r epsilon^r,   r>=1.    (POG1)

Here is sufficient bookkeeping for this assertion.

1. A free interval of length at least delta=a/(r+1) supplies
   exp[-c(delta|Y|^sigma+delta^p|X|^sigma)]. Its h-line and spatial
   localization volumes cost at most a fixed power of delta^(-1),
   hence a polynomial in r. Using the weaker common coefficient
   c delta^p costs no more than delta^(-p(d+1)/sigma), still polynomial.
2. All actual middle-flight damping coefficients are fixed positive
   structural constants. Dividing the reserved outer exp(-c z^p) among
   r-1 flights puts lambda comparable to 1/r in FOP1. That lemma's
   cost is logarithmic in 1/lambda. The cumulative normalized time is
   at most rb R^(sigma/p), so each flight costs at most
   C[1+log R+log(r+1)].
3. The innermost-first iteration multiplies at most r-1 such factors.
   Each coefficient contributes epsilon, and the Jensen word mass is
   q^r. A long-flight suffix contributes powers of q in place of the
   corresponding epsilon powers; replacing q=epsilon/a0 costs only
   C_(a0)^r. There are at most r+1 long-flight locations. All remaining
   prefactors are therefore bounded by C^r(r+1)^A.

Consequently the complete rth shell bound is no larger than

    C^r(r+1)^A q^r epsilon^r R^(-1/p)
                         [1+log R+log(r+1)]^(r-1).     (POG2)

To sum with the H^beta weight put d_beta=1/p-2beta>0. The dyadic sum
is bounded, up to C^r factors, by

    integral_0^infinity exp(-d_beta x)
                       [x+1+log(r+1)]^(r-1)dx
      <=exp(d_beta[1+log(r+1)]) d_beta^(-r) Gamma(r).

The bounded first shell is controlled by the same factorial bound after
enlarging C. Absorbing the additional polynomial (r+1)^d_beta proves
POG1. The bounded-frequency region follows directly from q^(2r), which
also fits POG1 after including an a0-dependent exponential constant.

The corresponding available norm bound is of order
C^(r/2)(r+1)^(A/2) sqrt((r-1)!) (q epsilon)^(r/2).
It is not summable in r for any fixed positive q epsilon. This means
the present estimates cannot justify an L² Neumann sum even by choosing
a fixed small perturbation. It does not mean the true norms attain this
growth; cancellations and compatibility of one coefficient field across
all word variables were lost in forming the positive majorant.

At the normalized one-flight level a logarithmic duration loss is real:
the fixed choices M=N=-1 in one dimension, with e=1 and
z=1+tau^(-1/sigma) in the allowed supremum, give a constant flight
velocity tau^(-1/sigma) and stable mark integral comparable to 1/tau.
That sharpness does not realize independent optimal choices simultaneously
for every flight of one actual coefficient field. Retaining that missing
compatibility is one possible next route to a stronger summation bound.
