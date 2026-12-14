# Periodic full resets and capped intermediate resets

For each fixed $\sigma=2s\in(0,3/2)$ the counterexample extends to all sufficiently large $d$ (depending on $\sigma$) and some fixed positive ellipticity pair in each of those dimensions. The argument below modifies the 11 December proof. All probability estimates hold uniformly over the initial state and the label. Frequencies and spatial scales can be real. The geometric parent–child ratio of periods is an integer $b$.

## Choice of constants

Let $P=1/\sigma>2/3$. For $P\le1$ choose $P/2<a<2P-1$. For $P>1$ choose $P/2<a<P-1/2$ and use the special case $K=1$ below. In either case put $\kappa=a$ when $P\le1$ and $\kappa=0$ otherwise. Choose $\eta>0$ so that
$$
\kappa+2\eta<1,\qquad 2a+4\eta+1-\kappa<2P.
$$
Here $K=\lceil b^\kappa\rceil$, $\epsilon=b^{-\eta}$, $\theta=b^{-a}$, $\xi=b^{-a-\eta}$, $\zeta=b^{-10(P+a+1)}$. Take $\tau_j=b^{-j}$, $r_j=b^{-Pj}$, $\ell_j=\tau_j r_j$. Choose $\gamma>0$ small enough that
$$
2a(1-\gamma)>(1+\gamma)P .
$$
Fix $d$ sufficiently large that the first side times $d$ exceeds $(1+\gamma)P(d+1)+5$ and the four axis-pair loss budgets below, totaling $O_\eta(1)n$, are less than $\gamma dn/4$. Require $0<\gamma<1/10$. Fix a large integer $B$ after $d,\gamma,P,\eta$. Take $\rho_j=b^{-P(B+10)}r_j$, $\lambda=b^{-100d(B+1)}$. The implied constants can depend on all parameters preceding $b$, uniformly in $n$. Take $b$ large once, then let $n$ grow.

## Controls and independent upper bounds

Use the same independent uniform phases and label-specific offsets $A,D$ as in the December proof. In period $q\in\mathbb Z$, starting at $u=\phi_{jh}+q\tau_j$, use position offset $A+qD$ and velocity offset $D$. As usual $T=u+\epsilon\tau_j$. The two pulses begin at $u,T$ and have duration $\zeta\tau_j$. Each has independent Poisson proposals with mean $100\log b$ and the rescaled bump intensity of the original construction. The process keeps at most $m=\lceil20\log b\rceil$ proposals per pulse and stops accepting them after the first positive sign, including the successful proposal itself. The per-proposal sign is independent and fair. Extend the array of signs to $m$ independently of all proposal times. For partial pulses at the left endpoint simply start anew, taking $N=0$ for a missing first pulse. All bounds include those partial pulses.

The two dimensionless variables $y$ and scales $q_*$ are the original ones,
$$
y=(x_h+(T-s)v_h)/\ell_j-A-qD,\quad q_*=\ell_j/(T-s)
$$
in the first pulse, and $y=v_h/r_j-D$, $q_*=r_j$ in the second. For the $k$th kept proposal, numbering from zero, let $L$ be a nearest integer to $y$, breaking ties deterministically. If $K$ divides $q$, let $H_k=1$. Otherwise set $H_k=\min(1,2^k\theta)$ in the first pulse. In the second pulse of a period not divisible by $K$ take $H_k=\min(1,C_*2^{k+N}\theta)$ where $N$ is the number of negative proposals kept during the first pulse and $C_*$ is a sufficiently large absolute constant. This accommodates the change in velocity during the position correction. With $[z]_H=\max(-H,\min(z,H))$, the velocity increment is
$$
w=S q_* [L-y]_{H_k}e_h+\nu ,
$$
with an independent centered smooth even perturbation supported in the ball of radius $\rho_j$. Each predictable proposal law before the new sign is symmetric. Its density, the total rate and the supremum of the mark density obey the same bounds as in (3), with a new $C(b)$, since $|w|\le 3b^\eta r_j$. Ignored proposals have no effect and are omitted from the jump rate. Every auxiliary control uses only its own offsets and independent randomness.

Group the two pulses of one axis and period as one packet $\pi$. Write $N_1$ for the number of initial negatives in the first pulse's extended sign array, so $N_1\ge N$. In the following upper bound use $N_1$ in place of $N$ for the second caps. Attach to each packet the independent upper bound
$$
Y_\pi=\sum_{p=1}^2\sum_{k=0}^{m-1}\mathbf 1_{\{S_{p,0}=\dots=S_{p,k-1}=-1\}} H_{p,k}^2 + 2m b^{-2P(B+10)}.
$$
The squared norms of all its marks sum to at most $C b^{2\eta}r_j^2Y_\pi$. We have $0\le Y_\pi\le 4m$. Its expectation is at most $5$ for a full packet and at most $C m\theta$ for every regular one, since $\sum_{k\ge0}2^{-k}\min(1,4^k x^2)\le Cx$ and $\mathbb E 2^{N_1}\le m+1$. The crucial point is that the upper bounds are independent even when the realized increments are dependent.

The background is a compensated Poisson martingale with intensity $\lambda\mathbf 1_{|w|\le1}|w|^{-d-\sigma}\,dw\,dt$. When $\sigma<1$ this is also the ordinary Poisson sum by symmetry. Its second moment is finite. The total expected squared jumps up to time one are bounded by $C(b)(1+\sum_{i\ge1}b^{(1-2P)i})$. In particular the velocity started at zero satisfies $\mathbb E\sup_{s\le1}|V_s|^2\le C(b)$ by Doob's inequality.

## Windows and the small-noise estimate

Fix the observation time $t\in[b^{-\gamma n/16},1]$. Test the levels with $(K+2)\tau_j\le t$ and use the enlarged lookback windows $W_j=[t-(K+2)\tau_j,t]$. At all other levels truncate the windows at zero. In each tested level the most recent period and all preceding periods back to the latest multiple of $K$ fit inside $W_j$. Split $W_j$ into at most $K+2$ cells of length $\tau_j$, counting backwards from $t$.

At level $j$ let $M^{(j)}$ be the sum of all actual finer impulses $i>j$ and the compensated background with $|w|\le r_{j+1}$. We may omit the perturbations of all levels $i\le j$ from this martingale. In the survival test those within $B$ levels have total variation at most
$$
C_d m (K+3) b^{-10P} r_j=o(\xi r_j)
$$
in $W_j$, by counting periods and summing geometric weights. Coarser perturbations farther than $B$ levels are treated as part of the corresponding long mark.

**Claim.** Except on a set of probability at most $b^{-2n}$, at most $\gamma n/8$ levels have a cell in which some coordinate of $M^{(j)}$, measured from the left endpoint, exceeds $\xi r_j$ in absolute value.

To prove the claim select a deterministic subset $I$ of $k$ levels, a cell $C_j$, a coordinate $h_j$, and an exit sign $e_j\in\{-1,1\}$ at each selected level. Stop each cell increment at the first exit from $(-\xi r_j,\xi r_j)$ or at the end of the cell. Let $M$ be the sum of these stopped scalar increments, weighted by $e_j/(\xi r_j)$. On the prescribed simultaneous exit event $M_1\ge k$. All increments are predictable combinations of symmetric jumps, in the sense that the coordinate choices, inclusion by level, stop indicators and weights are fixed immediately before each jump and the background inclusion by size is even. Thus for every $u>0$,
$$
\mathbb E[\exp(uM_1-u^2[M]_1/2)\mid\text{phases}]\le1 .
$$
Indeed $e^{-z^2/2}\cosh z\le1$ and each conditional jump drift of this exponential is nonpositive by symmetry. For the compensated background the linear term is subtracted before integration and cancels by symmetry. This also follows by the jump formula and localization, since the compensated remainder is $O(z^2)$ near zero and the exponential is nonnegative. This uses the optional quadratic variation $[M]_1=\sum(\Delta M)^2$.

For a single mark the sum of the absolute weights over eligible $j$ is bounded by a constant times the largest eligible weight, by geometric growth. Consequently $[M]_1$ is bounded by the sum of the following independent costs conditional on the phases:
$$
\begin{split}
& C b^{2\eta}\xi^{-2}\sum_{i=1}^n\sum_{\pi\text{ at }i}Y_\pi
\sum_{\substack{j\in I,\,j<i\\ \pi\cap C_j\ne\varnothing}}(r_i/r_j)^2,\\
& C\xi^{-2}\sum_{(s,w)\text{ background}}
\sum_{\substack{j\in I,\ s\in C_j\\|w|\le r_{j+1}}}|w|^2/r_j^2.
\end{split}
$$
The pulse bound uses the entire packet cost whenever either pulse intersects the cell. A single packet cost is at most $C m b^{2a+4\eta-2P}$ and a single background cost at most $C b^{2a+2\eta-2P}$. Both bounds vanish as fixed negative powers up to logarithms. For one selected cell the expected pulse cost is bounded by
$$
 C b^{2a+4\eta}\sum_{l\ge1} b^{-2Pl}\left(1+b^l/K+m\theta(1+b^l)\right)
 \le C m b^{2a+4\eta+1-\kappa-2P}=o(1).
$$
Indeed at level $i=j+l$ at most $C_d(1+b^l/K)$ full packets and $C_d(1+b^l)$ other packets intersect the cell, uniformly over phases. The expected background cost is at most $C\lambda b^{2a+2\eta+1-2P}=o(1)$ by integration of $|w|^2$ on the smaller ball. All expectation bounds vanish as fixed powers of $b$.

For $u=A_0\log b$ with any fixed $A_0$, independence and $e^x-1\le 2x$ for small $x\ge0$ now give
$$
 \mathbb E[\exp(u^2 [M]_1/2)\mid\text{phases}]\le \exp(o_b(1)k).
$$
For the background use the Poisson exponential formula. By Cauchy–Schwarz applied to the two exponential bounds,
$$
\mathbb P(M_1\ge k\mid\text{phases})\le b^{-A_0 k/2}\exp(o_b(1)k).
$$
The number of choices is at most $2^n(2d(K+2))^k$. Taking $k=\lceil\gamma n/8\rceil$ and $A_0>100/\gamma$ proves the claim. On each retained level, over any interval of length at most $\tau_j$ inside $W_j$, every coordinate increment of this martingale is bounded by $4\xi r_j$. Its integral against $T-s$ is bounded by $C\xi\tau_jr_j$ when $|T-s|\le2\tau_j$, by integration by parts. Both conclusions also hold on random subintervals, including one-sided limits at proposals.


## Other exceptional pairs and long marks

Define the affected interval and its length exactly as in §4.1 of the December proof using the new $W_j$. For pulse-type marks use all proposal times, including ignored ones, in the upper bounds, and only actual marks in the true list. Condition throughout the following count estimates on the prescribed time, averaging over phase choices as needed.

* Delete the pairs whose latest start satisfies $t-u\le3\epsilon\tau_j$. This costs at most $6n/\eta$ pairs except with probability $b^{-3n+o_b(1)n}$ by the independent phase moment at exponent $\eta/2$ in base $b$.
* Delete the other pairs with a pulse from the latest multiple of $K$ through their current period failing to achieve a positive sign. The probability per pair is at most $2K(2^{-m}+\mathbb P(\operatorname{Pois}(100\log b)<m))\le b^{-10}$. Conditional independence given phases and the base-$b$ moment at exponent $3$ allow at most $n$ such losses with the same exceptional probability.
* For each short pulse proposal ($1\le m'\le B$, writing $m'$ for its affected length) delete the affected pairs on its own axis. The union per source pair has size at most the largest such length. Its tail at $l\ge1$ is bounded by $C(\log b)(K+2)b^{-l}$ by averaging the intensity over the phase. The maxima are independent over source pairs. The base-$b$ moment at exponent $\eta$ and $\kappa+2\eta<1$ allow at most $3n/\eta$ losses with exceptional probability $b^{-3n+o_b(1)n}$.
* A short background mark deletes all axes at the affected levels. For each bin $i$ the expected number at exact length $l$ is at most $C\lambda(K+2)b^{2-l}$. The Poisson exponential formula thus yields $\mathbb E b^{3d\sum_{\mathrm{short}}m'}\le\exp(o_b(1)(n+1))$ for the background. The omitted pairs cost at most $n$ outside the same kind of exceptional set. This last $n$ is included in choosing $d$ large, together with the three preceding budgets.
* Put $L=\sum_{m'>B}m'$. Given phases, a level-$i$ proposal process has peak rate at most $C(\log b)b^{i+10(P+a+1)}$. The expected number of long proposals with exact length $l$ is bounded by $C(\log b)(K+2)b^{10(P+a+1)-l}$ at each level. The background uses the preceding mean. With $B$ sufficiently large in terms of $P,a,\gamma$, the Poisson exponential formula at exponent $1-\gamma/4$ gives $\mathbb E b^{(1-\gamma/4)L}\le\exp(o_b(1)(n+1))$. Thus $L\le(1+\gamma)n$ except with probability at most $b^{-(1+\gamma/2)n}$ for all sufficiently large $b,n$.

For each actual long mark delete all axes on the final affected level $e$. At a remaining affected $j<e$ the age of the mark is at most $(K+2)\tau_{j+1}<\epsilon\tau_j$, so by the first deletion the mark is strictly after both latest pulses. In particular previous periods need no correction for long marks. The number $N$ of listed marks is at most $(1+\gamma)n/B$.

## Why the surviving capped resets succeed

For a surviving pair, write
$$
Y_q(s)=\frac{X_h(s)+(T_q-s)V_h(s)}{\ell_j}-A-qD,
\qquad R(s)=V_h(s)/r_j-D .
$$
Along free flight these are constant, and $Y_{q+1}(s)=Y_q(s)+R(s)$. The exact stochastic increment rules are $dY_q=(T_q-s)dV_h/\ell_j$ and $dR=dV_h/r_j$. On the full period from $u_q$ to the next start, apart from the two own main impulses and the long corrections strictly after the latest pair of pulses, the increments of either variable on any subinterval are bounded by $C\xi$. Indeed the preceding martingale and perturbation bounds apply there. A short coarser impulse on this axis would have deleted the pair. Those on other axes have only perturbations in this coordinate, and the same holds for the other axes at level $j$. Large background marks are either short and excluded or long and explicitly corrected. Compensators of all cut annuli vanish by symmetry.

At the latest multiple of $K$ the first positive sign in the first pulse resets $Y_q$ modulo one with only the error due to $\nu$. Subsequent own first proposals are absent. The main impulses of the second pulse alter $Y_q$ by at most $m\zeta$ because $|T_q-s|\le\zeta\tau_j$ there. The successful second pulse resets $R$, again with only the perturbation error. Thus at the next start both variables, using the old index $q$, have distance at most $C_0\xi$ from integers. This statement uses the increment bound from each success to the next start, so $C_0$ is independent of the number of periods and the number of negatives. Here $m\zeta=o(\xi)$.

Inductively the new first target has initial error at most $2C_0\xi$, by $Y_{q+1}=Y_q+R$. At the $k$th first-pulse proposal its distance from the integers is at most $C_1 2^k\xi$: this follows by doubling after each preceding negative sign and summing the geometrically weighted interproposal disturbances, each bounded by $C\xi$, including the perturbations at the proposals. As $C_1\xi<\theta$ and the nearest integer lies within $1/2$, no first-pulse cap binds. If there are $N$ negatives before success, the total absolute velocity displacement from its main impulses is at most
$$
 C_2\epsilon^{-1}2^N\xi r_j=C_2 2^N\theta r_j.
$$
At the $k$th proposal of the second pulse the analogous doubling argument gives distance at most $C_3 2^{N+k}\theta$ for $R$. Choosing $C_*>C_3$ ensures the second cap also never binds. The constants $C_0,C_1,C_2,C_3$ depend only on the disturbance bounds, independent of the choice of $C_*$, because every main impulse of the second pulse has size at most $r_j$ before perturbation. Both successes therefore restore exactly the induction hypothesis, without propagation of previous errors. This applies to every period through the latest one. In that final period the conclusions hold at $t$ once the long marks are subtracted in full, since these marks are subsequent to the two pulses. The resulting two congruences from (7) in §5 of the December note have error at most $C_0\xi<\theta/4$, with $A$ replaced by $A+qD$.

## List and testing costs

For each long mark there are $|w|\le3b^\eta r_i$ and $0\le t-s\le(K+2)\tau_e$. Take net errors
$$
\theta r_e/1000,\qquad \theta\tau_e r_e/(1000b^\eta r_i)
$$
for the velocity and age. The number of choices is bounded by $b^{(d+1)(P(e-i)+C_4)}$ with $C_4=a+\eta+\kappa+10$. As in the original proof, delete levels with $\sum_{\mathrm{long}:e\ge j}r_e/r_j>1$. The number of additional lost levels is at most $2N$. Rounding then costs less than $\theta/10$ on the remaining tests, since $|T_q-s|\le2\tau_j$ there and $\tau_e\le\tau_j$. Take $B$ large enough that $3N\le\gamma n/8$ and $(d+1)C_4(1+\gamma)/B<1/2$. Multisets of initial indices, compositions for the lengths and the choice of type cost $2^{O(n)}$. The total number of lists is therefore at most
$$
 b^{((d+1)(1+\gamma)P+1)n}.
$$

At most $d(\gamma n/16+O_b(1))$ pairs are untested by the time cutoff. All losses above leave at least $\lceil(1-\gamma)dn\rceil$ passing pairs for the true label outside a set of probability $O(b^{-(1+\gamma/2)n})$. At any specified tested pair, $(A+qD,D)\bmod1$ is uniform on the two-torus, independently over the other label's pairs and independently of the realized trajectory conditional on its own design and the phases. A fixed list and a subset of $p=\lceil(1-\gamma)dn\rceil$ pairs therefore pass for the false label with probability $(2\theta)^{2p}$. Multiplying by the number of lists and $2^{dn}$ costs at most $b^{-2n}$. Decode exactly as in the original proof. Averaging over designs and then selecting one deterministic design yields the desired integrated error $o(b^{-n})$ and terminal error $o(1)$ simultaneously for both labels.

## Projection and the PDE

Take $t_0=b^{-\gamma n/16}$, $\delta_n=b^{-\gamma n/32}$. The uniform second moment bound of velocity gives $\mathbb P(T_c<1)\le C(b)t_0^2/\delta_n^2=o(1)$ for the original early stopping rule. Replace the decoder on this early interval by proximity to the two initial positions.

For a history-dependent auxiliary excess density $p_{c,s}(w)$ let $\mu_c$ be the stopped occupation in §6 of the original proof. The measure
$$
\mathbb E_c[\mathbf 1_{s<T_c}\delta_{Z_{s-}}(dz)p_{c,s}(w)]\,ds\,dw
$$
has a Borel density $\bar p_c(s,z,w)$ relative to $\mu_c(ds,dz)\,dw$. It inherits the original pointwise bound, evenness, support and total rate bound almost everywhere by domination, symmetry and integrating in $w$. Choose representatives satisfying these conditions everywhere by symmetrizing, clipping to the pointwise bounds, and setting rows violating the integrated bound to zero. This does not change the measure. Every stopped expected jump-generator integral against bounded phase tests equals the corresponding integral with $\bar p_c$. Thus the single-row selection uses these projected densities, with the original integrated rate penalty only on decoding errors. No absolute difference between an individual history and its projection is needed.

The same annular smoothing works because $d>\sigma$. In the transformed background use compensated small jumps and replace the generator by its symmetric second difference. It maps the spatial space of order $m+2$ continuously to order $m$ since $\int_{|w|\le1}|w|^2J(dw)<\infty$. Independent increments, the compensated jump formula and strong continuity give the same backward derivative. The Duhamel argument uses two more spatial derivatives, available at every fixed $n$. The stopped formula also uses these second-order bounds. The extra row has finite total rate and is even, so its compensation contributes no drift. The full exterior background costs $\lambda|\mathbb S^{d-1}|/\sigma$ as before. All conclusions, including $0\le f_n\le1$ and the one-sided top face, follow by the same transformations.

## Limitation of this argument

The estimates require $2a>P$ to enumerate the long marks and $2a+1-\kappa<2P$ for the simultaneous finer noise estimate, with $\kappa\le a$ because regular resets have expected cost of order $b^{-a}$ up to logarithms. These inequalities imply $P>2/3$. This is an obstruction to these estimates only.
