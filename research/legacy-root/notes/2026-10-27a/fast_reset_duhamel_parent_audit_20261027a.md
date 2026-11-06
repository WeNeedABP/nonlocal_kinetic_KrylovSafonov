# Parent reconstruction of the actual free-reset Duhamel estimate

Date: 2026-10-27. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the stated auxiliary actual-law comparison.**
This is a mathematical reconstruction, not formal verification. The exact
unrestricted Holder target and its uniform changing-law label trace remain
unresolved.

Frozen source: `fast_reset_free_semigroup_duhamel_20261027a.md`, 11228 bytes,
Git blob `f707303a6a8f89f3b3022b80274f23391c1a3e6b`.
Root independently derived its first-reset clock estimate in parallel with
the author, then read and checked the COMPLETE frozen proof, including the
separate zero/one/multiple-reset simplification.

## 1. The backward test has the required actual-law domain

The terminal payoff is an arbitrary bounded Borel spatial function, first
convolved with a Gaussian of width r>0. Its derivatives of every order are
bounded. The free reset construction therefore gives a locally C1 time,
smooth phase test u_h. Its velocity derivatives bring powers of the first
flight length A, bounded by h. On finite h intervals all required derivative
bounds are uniform in phase, except the explicit transport factor v, which
is handled locally before cancellation.

Apply the actual bounded-test martingale identity to u_(t-s)(X_s,V_s).
The kinetic transport and the genuine rate-q reset generator cancel the
backward free equation exactly. What remains is the original L_K u drift.
The stable upper bound and the smooth test give a deterministic integrable
bound on that remainder. Stops can be removed: the paths are conservative,
the test is bounded, and the drift integral is bounded deterministically.
The resulting local martingale is a true bounded martingale on the fixed
horizon. No raw first moment of V at sigma<=1 was used. Initial tag
indicators are measurable at time zero and may multiply the identity.

## 2. Gaussian smoothing pays the entire predictable original generator

Given the FREE future clock, the test is a spatial Gaussian convolution
with variance R^2=r^2+Q, evaluated at x+A v. Its centered difference at a
velocity mark w is bounded by C min(1,A^2|w|^2/R^2). Increment evenness
turns L_K into the centered integral. Integration against the stable upper
bound gives C(A/R)^sigma, pointwise uniformly in the actual state and its
entire predictable coefficient. No derivative of K occurs. The original
process is never conditioned on a future clock, so no false independence
assumption enters this conditional FREE-semigroup calculation.

## 3. Clock edges and the uniform all-order bound

With no future reset, A=h and Q=0, giving exactly the upper cost
C r^(-sigma)int exp(-qh)h^sigma dh
<=C q^(-1-sigma)r^(-sigma). This singular observation edge is retained.

If the first reset occurs at s, its weight is q exp(-qs)s^sigma.
The integral of this weight is C q^(-sigma). During the remaining
u=h-s, the fresh receiving Gaussian contributes to EVERY remaining flight,
including the flight immediately after that first reset. Thus

    Q_fresh=q sum ell_j^2 >=q u^2/(N_u+1),

where N_u is Poisson(qu). For N_u=0, discarding the positive variance and
integrating its probability exp(-qu) costs r^(-sigma)/q. For N_u>=1,
E[(N_u+1)^(sigma/2)1_(N_u>=1)] is at most Cqu when qu<=1 and
C(qu)^(sigma/2) when qu>=1. The resulting u-integrands are
Cq^(1-sigma/2)u^(1-sigma) and C u^(-sigma/2), respectively. Their
integrals are uniformly finite because sigma<2. Multiplying the first-
reset weight proves exactly

    int_0^T sup_(x,v,K)|L_K u_h|dh
       <=C_T[q^(-sigma)+q^(-1-sigma)r^(-sigma)].

The candidate's separate casewise calculation yields the same result.
For sigma>1 its extra term q^(-sigma-1/2)r^(1-sigma) is absorbed by
q^(-1-sigma)r^(-sigma) when r<=q^(-1/2), and by q^(-sigma) otherwise.
For sigma=1, log_+(1/(r sqrt(q)))<=1/(r sqrt(q)) gives the same absorption.
This independently checks the cleaner reset-count decomposition.

## 4. Tagged total variation, overlap and the exact limitation

Bounded-payoff duality gives the L1 difference of the two unnormalized
Gaussian-convolved tag densities. The bound is uniform in the terminal
payoff and deterministic physical time, so it also controls the joint law
with an exactly observed independent uniform time U. Initial state moments
are unnecessary for this comparison. FRF's separate free-reference overlap
step still uses compact initial positions, positive tag masses and a
positive initial velocity moment; the LSP launch supplies all of these.

If r_q q^(1+1/sigma)->infinity, the comparison tends to zero. The Lipschitz
binary-risk integrand ab/(a+b) therefore transfers the reference's positive
risk to the ACTUAL observed tag law. This proves positive smoothed overlap
at every power q^(-kappa), kappa<1+1/sigma, and more generally at all the
stated supercritical noise sequences.

At the endpoint r comparable to q^(-1-1/sigma), the retained no-future-reset
term is not small. No claim is made at that endpoint or at zero noise.
Exact visibility for each fixed reset law does not furnish a uniform trace
at the changing observation scales. That is still the target-closing
obligation; this audit does not supply it.
