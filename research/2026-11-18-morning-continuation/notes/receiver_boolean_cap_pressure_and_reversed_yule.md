# Exact boundary pressure for Boolean slots and a reversed cap comparison

18 November 2026. BQP29 v1. This uses EUG29's complete one-slot physical inequality on the same soft native populations. A single cap increase pays a phase-dependent pressure without a factor of \(k\) in its transition rate.

At a fixed color, positive width and actual output, set \(P=\prod_bP_b\), \(s_b=S_b/P_b\), where \(S_b\) is the actual jointly successful density and \(P_b\) is the full density of one independent conditional slot in EUG29. Sample independent Bernoulli success declarations with these probabilities. This is exactly their conditional law given the output, since all original paths, marks and observations factor conditional on the immutable bit. Let \(N\) count failures and \(Y_q=P\Pr(N<q)\), \(1\le q\le k+1\). Let \(D_{-b}\) be the density of the other slots with exactly \(q-1\) failures, and \(C_{-b}\) the density with at most \(q-2\). Thus \(Y_q=C_{-b}P_b+D_{-b}S_b\) for every \(b\).

Write \(w_b=D_{-b}S_b/Y_q\) and \(W_q=\sum_b w_b\). For \(1\le q\le k\),
\[
 W_q=(k-q+1)\Pr(N=q-1\mid N<q),\qquad
 \sum_b w_b(s_b^{-1}-1)=q(Y_{q+1}/Y_q-1).                          \tag{1}
\]
In the first identity mark one success in each exact-\((q-1)\)-failure configuration. For the second, \(D_{-b}(P_b-S_b)\) is the density with slot \(b\) among exactly \(q\) failures; summing distinguishes each of those configurations \(q\) times. The zero-\(W_q\) case is interpreted by its zero weights. At positive floors \(S_b,P_b\) are positive on the stated experiment.

Concavity of \(\log\) with weights \(w_b/W_q\) gives
\[
 \sum_b w_b\log(P_b/S_b)\le
 W_q\log\!\left[1+{q\over W_q}(Y_{q+1}/Y_q-1)\right]
 \le q(Y_{q+1}/Y_q-1).                                               \tag{2}
\]
This also allows bounded pressure whenever the actual pivotal probability is small. A separate entropy bound is
\[
 \sum_b w_b\log(P_b/S_b)\le k\log2+\log(P/Y_q).                      \tag{3}
\]
Indeed the left is the conditional expectation of the nonnegative sum of the negative log success probabilities on the exact boundary event. It is bounded by the conditional expectation of the negative log probability of the whole realized configuration. Under truncation to \(N<q\) the latter is its conditional Shannon entropy plus \(-\log\Pr(N<q)\), proving (3).

Let \(t=T-h\) be the common increasing physical time. EUG29 (10), \(C_{-b}P_b+D_{-b}S_b=Y_q\) and (2) imply its genuine one-color, unnormalized density satisfies, on the positive age strip,
\[
 \partial_tY_q\ge -[A(h) k/h]Y_q -[Cq/h](Y_{q+1}-Y_q),\quad
 A(h)=C[1+\Phi_\sigma(B)+\log^2(2+L_*(h))].                         \tag{4}
\]
The untruncated state \(Y_{k+1}=P\) has the conservative full comparison \(\partial_tP\ge-CkP/h\) in EUG29. Increase \(A\) to cover it. The inequalities are interpreted using the indicated canonical positive-floor traces. The direction of the next comparison is important: (4) is an **upper bound from fine to coarse**.

For \(0<h_f<H\) in that strip let \(J\) be the pure-birth chain, starting at \(q\), with rate \(Cj\) for \(j\to j+1\) in reverse logarithmic age time and with state \(k+1\) absorbing. At each output,
\[
 Y_q(T-H)\le
 \exp\!\left[k\int_{h_f}^H A(h)\,{dh\over h}\right]
 \mathbb E_q Y_{J_{\log(H/h_f)}}(T-h_f).                            \tag{5}
\]
This follows from the positive finite-state semigroup after dividing out the scalar integrating factor. Equivalently test the fine-to-coarse distributional inequalities against its nonnegative matrix entries. For initial \(q=1\), before the absorbing cap the distribution is geometric with parameter \(p_*=(h_f/H)^C\). In particular \(\Pr(J>Q)=(1-p_*)^Q\), \(1\le Q\le k\). The formula concerns the real density for each fixed color; applying a nonlinear functional to a mixture still needs its actual inequality direction.

The possible cost of indices beyond the honest supermajority is material. Even when \(k\) is large, the logarithm of the displayed tail divided by \(k\) is of order \(p_*\) when \(Q\) is a fixed positive fraction of \(k\) and \(p_*\) is small. At the same time the scalar factor per slot in (5) accumulates at least the stated structural logarithmic-age cost. Coarse supply of the actual soft population, the full or intermediate terminal experiment when \(J>Q\), and this scalar factor cannot be replaced by independent fixed-\(k\) qualitative positivity claims. This does not settle the endpoint comparison.

Sources are EUG29 v1 c6b6dfa7a173269a5457365964d05a5a62ed26dc, SNC29 v1 2e5129acf719076be7fdfc176b08223a96e9a9eb (matching review 6024ac0020063ddd195a7fc608b66f30b15c3809), and the elementary finite-state Yule facts also used in ECI29, which treats the different hierarchy in the number of original copies. The conditional identities (1)–(3) and the reversed comparison (4)–(5) are for the actual Boolean failure cap.
