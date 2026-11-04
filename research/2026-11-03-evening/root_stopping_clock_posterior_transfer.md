# Heavy-tail posterior fidelity on actual weighted stopping clocks

Date: 2026-11-04. Author: `/root`.
Status: auxiliary corollary of audited HOC; independent audit requested.
Abbreviation: WPT. This gives a precise sufficient clock condition.
It does not establish that condition for an unpaid singular crossing
or receiving clock in the unrestricted problem.

## WPT1. One terminal observation, many original stopping births

Use HOC's original actual law, immutable bit I, deterministic terminal
time tau, strip length h_0, and
`ell=h_0^((1+sigma)/sigma)`. Fix `0<beta<=sigma`, the original terminal
posterior b for the independent observation with density p_(beta,ell),
its Bayes risk r, and the common smooth test `F=p_(beta,ell)*b`.

Let `(rho_j)_(j>=1)` be a finite or countable collection of stopping
times in `[tau-h_0,tau]` for a filtration in which the original actual
characteristics remain valid. Each nonnegative weight W_j is
F_(rho_j)-measurable. Births not used on a history are represented by
weight zero. The collection need not consist of independent stopping
times or Poisson events. Put

\[
                         A=\sum_j W_j.                 \tag{WPT1}
\]

For each j attach an honestly constructed future from that original
tagged stopping prefix, with an even upper-stable row, zero symmetric
drift, no continuous velocity martingale, and kinetic transport.
All these futures have one common fixed upper characteristic bound.
They may be constructed on different extensions and may depend on W_j
or the retained prefix. Write E_j for expectation on that extension;
it keeps the original stopped-prefix law and its original weight.

The terminal observation noise used to define the ORIGINAL posterior
and the loss below is independent of the entire original probability
space. It has not been revealed in any birth filtration or weight.

Then HOC gives

\[
 \boxed{\quad
 \sum_j E_j[W_j|F(X_\tau^{j})-I|]
 \le C E\left[A\,|b(X_\tau+\ell Z)-I|\right],
                    \qquad Z\sim p_\beta\text{ independent}.
 \quad}                                                 \tag{WPT2}
\]

The right side is on the ORIGINAL actual future, with its fixed
terminal posterior. It is not evaluated on a newly selected receiver
population without a charge.

## WPT2. Proof and explicit integrability charges

HOC9 compares the conditional new and original terminal observed
densities at the j-th birth by the same fixed factor C. Multiply that
conditional inequality by the nonnegative F_(rho_j)-measurable weight
`W_j 1_(I=i)`, integrate against `|b(y)-i|`, and average the unchanged
original prefix. Binary linearity identifies the left side as the
j-th term of WPT2. Summation and Tonelli give WPT2. For unbounded
weights, first truncate each W_j and pass monotonically; for infinitely
many births, pass through finite sums. These operations change no
physical compensator.

Since the original observation loss L lies in `[0,1]` and `E L=2r`,
Holder's inequality gives, for `1<p<infinity`,

\[
 \sum_j E_j[W_j|F(X_\tau^{j})-I|]
                  \le C\|A\|_{L^p}(2r)^{1-1/p}.        \tag{WPT3}
\]

For p=infinity the bound is `2C||A||_infinity r`. More generally, for
any M>0,

\[
 \sum_j E_j[W_j|F(X_\tau^{j})-I|]
          \le C\{2Mr+E[A1_{\{A>M\}}]\}.               \tag{WPT4}
\]

Thus uniform integrability of a family of total clock weights A is
enough for this particular weighted future transfer to vanish when
the ORIGINAL risks tend to zero. A uniform first-moment bound alone
does not imply that conclusion. As a purely measure-theoretic
illustration, on a uniform sample z in [0,1], take
`A_n=n 1_(z<1/n)` and `L_n=1_(z<1/n)`. Then `E L_n->0` and
`E A_n=1`, but `E A_n L_n=1`. This illustration is not an actual
kinetic counterexample or a claim about a specific geometric clock.

If an accepted birth experiment is normalized to a probability,
divide both sides by its original total mass. No normalization of a
rare cohort is free.

## WPT3. Optional and entropy consequences

For one fixed deterministic additive reference, HOC's uniform
stopping-time purity and SCT's first-excursion argument give

\[
 E\sup_{\tau-h_0\le t\le\tau}|u^a(t,X_t,V_t)-I|
                      \le\eta[1+\log(1/\eta)],\qquad
                         \eta=\min(1,Cr),              \tag{WPT5}
\]

with value zero at eta=0. The argument stops the cadlag wrong-label
process at its first excursion above a threshold; the uniform bound
at EVERY original stopping time bounds that excursion probability by
eta/threshold. Integrating this bound proves WPT5. It does not take a
supremum over reference rows.

For `0<delta<=1/2`, the inherited convex entropy chord

\[
 0\le\phi_i^\delta(z)
             \le\delta+|z-i|\log((1+\delta)/\delta)
                                                        \tag{WPT6}
\]

and WPT3 imply the weighted terminal entropy estimate

\[
 \sum_jE_j[W_j\phi_I^\delta(F(X_\tau^j))]
 \le\delta E A+C\|A\|_p(2r)^{1-1/p}
                                 \log((1+\delta)/\delta).
                                                        \tag{WPT7}
\]

Weights are carried from their original prefixes. No claim is made
that a random-bound integral can drop its actual stopping indicators
or that its positive heat is separately small.

## Provenance and unresolved interface

HOC: `root_heavy_tail_conditional_density_comparison.md`, frozen
`f48f8b8558ed459614e476a29af5af268e0f3ce5`, independently audited in
`defect_audit_heavy_tail_future_comparison.md`, frozen
`487fdc228ffbef0b26cd984e8566cd56edddebbb`.

SCT: `comm_stopping_birth_continuation_trace.md`, frozen
`80c4f946edcb5c09caf5edc2f5f36aec0225bea2`, independently audited in
`defect_audit_stopping_birth_continuation.md`, frozen
`c4b26e74ba2a62b8aaf7c00ac3ff0d334659924f`. SCT's deterministic bounded
prefix-weight charge and optional argument are retained. WPT makes
the total random clock weight and its integrability charge explicit
for many stopping births using HOC's stronger observed-law comparison.

The earlier TCC stopping-clock fidelity for the original sharp field
is a different already established input. WPT concerns the ONE smooth
terminal posterior under genuinely changed short futures; it does not
replace TCC or infer a receiving trace for its rough field.

To use WPT for a singular geometric clock, one must first represent the
desired experiment by these actual stopping prefixes, verify the
required moment or uniform-integrability bound for A, and keep the
terminal time fixed as in HOC. A random unobserved terminal time or
an arbitrarily normalized crossing source is not covered by fiat.
Even a paid transfer must still be matched to a positive incoming
communication mass. None of those remaining unrestricted premises is
asserted here.
