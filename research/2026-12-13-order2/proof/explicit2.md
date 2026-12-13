# Weighted decoding and explicit sufficient dimensions

13 December 2026. Addendum to the longer spatial periods construction
[S], work/startup2.md, Git blob d02700501ad960e2e60c42d6264a67a5de4bf81b.
Use [Q] = research/2026-12-13-order-transition/proof/order_transition.tex
(blob 7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b).
The claims are for the original increment-even measurable kernel problem
and the full exterior, with the classical solutions of [Q] §7.

**Theorem.** Fix an integer $d\ge4$. For every compact interval
$$
                 I\subset \left(0,\frac{5d-1}{6d+10}\right)
$$
there is a finite $R_0=R_0(I,d)$ such that for all $s\in I$ and every
$0<\lambda\le\Lambda$ with $\Lambda/\lambda\ge R_0$,
the full counterexample conclusion of [Q] Theorem 1 holds in dimension
$d$. In particular for $d=4$ this applies through any compact interval
in $(0,19/34)$. For $d=8$ the upper endpoint is $39/58$. As $d$ grows
it tends to $5/6$. This gives only a sufficient dimension for failure
at large ratios.

## Parameters

Use $P=1/(2s)$ throughout, so
$(5d-1)P>3d+5$. First choose constants
$\beta'>\beta>1/d$, $\ell_0$, $a$, $\delta$, $\chi>0$ satisfying
$$
 \begin{aligned}
  &\beta'<\ell_0<\min(1-2\beta,2P-1-2\beta),
       \qquad\gamma=\ell_0-\beta',\\
  &\ell_0+\beta+\chi<a<\delta<P-\tfrac12+\tfrac12\ell_0,\\
  &T_0=2a+\gamma,\qquad dT_0>(d+1)P .
 \end{aligned}
$$
Here $T_0$ is the score per passing pair, distinct from the recovery
time $T$ in [S]. Indeed take the limiting choices
$\beta'=\beta=1/d$, $\ell_0=\min(1,2P-1)-2/d$,
$a=\delta=P-1/2+\ell_0/2$, $\chi=0$.
Then $\ell_0>1/d$ since for $P\le1$ the hypothesis implies
$2P-1-3/d>(d-1)(d-3)/(d(5d-1))>0$, and for $P\ge1$ use $d\ge4$.
At these limits
$$
 dT_0-(d+1)P =
 \begin{cases}
 (5d-1)P-3d-5,&P\le1,\\
 (d-1)P+d-5,&P\ge1 ,
 \end{cases}
$$
strictly positive. Perturb $\beta,\beta'$ upward and $\ell_0$ downward
to leave room for $a,\delta,\chi$.

Choose $C_*=(d+1)P+\varepsilon$, $\varepsilon>0$ sufficiently small.
Take $0<\omega<1$ and exponents $0<\kappa<1$, $q>1$ with
$$
          \kappa dT_0(1-\omega)>1,\qquad
          q\kappa T_0<\beta,\qquad q\kappa C_*<1.
$$
These exist because $(d+1)P<dT_0$, $d\beta>1$ and $dT_0>1$.
Write $q'=q/(q-1)$. Further take $\rho>0$ with
$q\kappa(C_*+\rho)<1$. The inequalities are open in $P$. One may
make the choices on each of finitely many sufficiently small closed
subintervals covering the compact $P$ range, with uniform strict
margins, keeping $C_*=(d+1)P+\varepsilon$ variable. All subsequent
constants may be taken uniformly on each such subinterval. Write
$P_{\max}$ for the maximum there.

## Construction and high-cost errors

Keep the construction of [S], including the velocity pulse at $T$
and the single forecast pulse in each subsequent regular cell. Use
$K=2^{\lceil\log_2 b^\gamma\rceil}$, $J=\lceil b^{\beta'}\rceil$,
$H=(J+1)K\asymp b^{\ell_0}$,
$\theta=b^{-a}$ and $\xi=b^{-\delta}$.
Take $\zeta=b^{-L}$ with $L>100(P_{\max}+2)$.
Choose the short-length cutoff $B$ sufficiently large in terms of the
fixed parameters as specified below, then $F>100(P_{\max}+2)(B+L+10)$
and the background lower multiplier $\lambda_0=b^{-D_*}$ for a
sufficiently large fixed $D_*$. In place of $m$ in [S], take
$m=\lceil A_0\log b\rceil$ with large constant $A_0$ and a Poisson
mean of $10A_0\log b$ per pulse. The number $A_0$ is chosen before
$b$, and we can make the per-pulse probability of fewer than $m$
proposals or of an all-negative sign array smaller than $b^{-C_0}$
for any prescribed $C_0$. This follows by the exponential moment
of a Poisson variable and $2^{-m}$ for the array. The clock count and
sign array are kept separate below.

Fix $t\in[b^{-\omega n},1]$ and one label. The cutoff $H\tau_j>t$
omits at most $d(\omega n+O(1))$ pairs. Test only the other levels,
using $W_j=[(t-2H\tau_j)_+,t]$ as in [S]. At each such pair the
current block is complete on the left. Generate all proposal times in
this block and signs for all its slots, even beyond $t$ and time one.

Let $U$ count the tested pairs with a current-block slot having
fewer than $m$ potential proposals. The clocks are independent over
pairs conditional on phases, and there are $O(H)$ slots per block.
Choosing $C_0>q'\kappa T_0+\ell_0+3$ gives
$$
              \mathbb E b^{q'\kappa T_0 U}\le\exp(o_b(1)n).
$$

Let $V$ count levels on which the small disturbance estimate of [S]
fails, so that all axes at those levels are sacrificed. We need
$$
              \mathbb E b^{q'\kappa T_0 dV}\le\exp(o_b(1)n).
$$
The proof in [S] applies with the following changes. Regular pulse
costs are still dominated by independent variables $r_i^2Y$
with $Y\le C\log b$ and $\mathbb EY\le C\theta$, while the recovery
packet costs at most $C(\log b)^2 r_i^2$. For a selected level, the
sum bounding expected normalized squared jumps is therefore at most
$$
 C(\log b)^2 b^{2\delta}
      \sum_{p\ge1} b^{-2Pp}\big(1+b^p/H+b^p\theta\big)
 + C\lambda_0 b^{2\delta+1-2P}
 \le C(\log b)^2 b^{2\delta+1-2P-\ell_0}
      +C\lambda_0 b^{2\delta+1-2P}.
$$
This tends to zero by a fixed negative power up to logarithms. The
bound per individual packet or background mark remains
$C(\log b)^2 b^{2\delta-2P}=o(1)$ by a fixed power. For any *specified*
$k$ levels, including any subset of eligible levels, the exponential
argument in [S] with parameter $A_1\log b$ thus bounds their joint
failure probability by
$(6dH)^k b^{-A_1 k/2}\exp(o_b(1)k)$.
The constant $A_1$ can be arbitrarily large, chosen before $b$.
Expanding the product
$\prod_j(1+(b^{q'\kappa T_0d}-1){\bf1}_{\rm failure\ at\ }j)$
over subsets now proves the desired bound. To bound the **sum**
$U+dV$ without assuming independence, use the same argument with
twice each required exponent, choosing $C_0,A_1$ accordingly,
and apply Cauchy–Schwarz.

## Joint moment of the other losses

Assign one defect flag $D_{jh}$ to a pair $(j,h)$ if it is eligible
by the time cutoff and at least one obstruction below occurs.

* The current time lies in recovery, in the first regular cell or
  within $4H\tau_{j+1}$ after its latest regular cell began.
* A sign array for any current-block pulse has no plus, some regular
  pulse has a run of initial negatives longer than
  $(a-\chi)\log_2 b$, or some refining recovery pulse ($q_0<K$
  in the dyadic schedule $T-q_0\tau_j$) has an initial run longer
  than $(a-\gamma-\chi)\log_2 b$.

These flags use only phases and independent preassigned sign arrays,
without clock counts. Their marginal probabilities satisfy
$$
 \Pr(D_{jh}=1)\le C\left(
 b^{-\beta'}+b^{\ell_0-1}+H b^{-C_0}
 +b^{\ell_0-a+\chi}+(\log b)b^{-a+\gamma+\chi}
 \right)=o_b(b^{-\beta}).
$$
On pairs with no flag or clock-count failure, all necessary slots have
finished strictly before $t-2H\tau_{j+1}$, since $\zeta<2H/b$.
The run limits suffice for all the deterministic arguments of [S].
Indeed both $b^{a-\chi}\xi$ and
$b^{a-\gamma-\chi}K\xi$ tend to zero, and $\xi/\theta\to0$.

For each emitting pair let $L_{jh}$ be its largest short proposal length
as in [S], zero if there is none. Count potential proposals regardless
of whether their marks are executed. Each such source erases at most
$L_{jh}$ pairs along its axis. Uniform phases give
$$
        \Pr(L_{jh}\ge p)\le C(\log b)H b^{-p}\quad(1\le p\le B).
$$
The pair variables $D_{jh}+L_{jh}$ are independent over source
pairs. They require **no** independence between their two summands.
For $L_{jh}=0$ the flag alone contributes an increment at most
$b^\beta\Pr(D_{jh}=1)$. For $L_{jh}\ge1$ use $D_{jh}\le1$.
Consequently
$$
 \mathbb E b^{\beta(D_{jh}+L_{jh})}
 \le 1+o_b(1)+
       C(\log b)b^{\ell_0+\beta}
                  \sum_{p=1}^B b^{-(1-\beta)p}
 =1+o_b(1)
$$
by $\ell_0+2\beta<1$. Put $M=\sum_{jh}(D_{jh}+L_{jh})$.

For the background let $W$ be the sum of its short lengths. Let $Z$
be the sum of **all** long lengths for both background and potential
proposal marks. Their definitions and lengths are those of [S].
The actual list will use only realized long marks, with total length
at most $Z$. As in [S] the bound on expected count per bin of short
background length $p$ is $C\lambda_0 H b^{2-p}$, so
$$
     \mathbb E b^{\beta d W}\le
     \exp\left(C(n+1)\lambda_0 H\sum_{p=1}^B b^{2-p+\beta dp}\right)
     =\exp(o_b(1)(n+1)).
$$
Take $D_*>100d(B+L+P_{\max}+10)$, also sufficient for the preceding
small-background estimate.

Put $z_*=q\kappa(C_*+\rho)<1$.
Conditional on the phases and sign arrays, long and short potential
counts are independent because the corresponding clock-time and
background-bin regions are disjoint. Conditional on the phases and
sign arrays and all short points,
$$
 \mathbb E[b^{z_* Z}\mid{\rm phases,\ arrays,\ shorts}]
 \le\exp\left(C(n+1)H(\log b)
           \sum_{p>B} b^{L+2-(1-z_*)p}\right)
 \le \exp(o_b(1)(n+1)),
$$
choosing $(1-z_*)B>L+5$. Here the peak proposal intensity per level
is at most $C(\log b)b^{i+L}$. No conditioning on clock-count failures
or on the state is made. Integrating this bound and using independence
of the short background from $M$ proves
$$
 \mathbb E b^{q\kappa[T_0(M+dW)+(C_*+\rho)Z]}
                      \le \exp(o_b(1)(n+1)).
$$
Hölder with the preceding high-moment bound on $U+dV$ now gives
$$
 \mathbb E b^{\kappa[T_0(M+dW+U+dV)+(C_*+\rho)Z]}
                      \le \exp(o_b(1)(n+1)).                   \tag{1}
$$

## Scoring the two labels

Use lists, mesh bounds and corrected pair tests exactly as in [S],
but with no restriction on total length. For mathematical finiteness
one can restrict to length at most $T_0 d n/C_*$ as explained below.
For label $c$ and candidate list $l$ let $N_c(l)$ denote the number
of passing pairs. These must be outside the time cutoff and after
the pulse slot of a regular cell. Define
$$
 \operatorname{score}_c(l)=T_0 N_c(l)-C_* |l|,\qquad
 \operatorname{score}_c=\max_l\operatorname{score}_c(l),
$$
where $|l|$ is the sum of the affected lengths. The empty list scores
nonnegatively. Every list outside the proposed cutoff scores negatively,
so the finite maximum dominates even the score of such a list.
Return the label with the higher score, breaking ties deterministically.

For the true label take the actual rounded long list. If it has $N$
entries, the final-index and rounding losses cost at most $3dN$
pairs by the geometric estimate of [S], and $N\le Z/B$. Increase
$B$ so $3dT_0/B\le\rho$. The deterministic proof of [S] applies to
every pair except the actual losses, irrespective of their number.
All small error comparisons still hold since
$F>100(P_{\max}+2)(B+L+10)$ and $L>100(P_{\max}+2)$.
Consequently
$$
 \operatorname{score}_{\rm true}\ge
 dT_0(1-\omega)n-O(1)
 -T_0(M+dW+U+dV)-(C_*+\rho)Z.
$$
By (1),
$$
        \mathbb E b^{-\kappa\operatorname{score}_{\rm true}}
      \le b^{-\kappa dT_0(1-\omega)n+O(1)}
               \exp(o_b(1)(n+1)).                             \tag{2}
$$

Conditional on all phases, the true design and drivers, the wrong
offsets remain independent uniform variables. For each fixed list
the passing indicators are conditionally independent over pairs and
have probabilities at most $4\theta^2/K\le4 b^{-T_0}$. Hence
$$
      \mathbb E[b^{T_0 N_{\rm false}(l)}\mid{\rm true\ data}]
                      \le 5^{dn}.
$$
The mesh choices per entry of length $p$ are at most
$b^{(d+1)(Pp+a+5)}$ as in [S], since $H\le b$. Increase $B$ so
$(d+1)(a+5)<\varepsilon B/2$. After multiplication by
$b^{-C_*p}$ the sum for a fixed initial index over types, lengths and
meshes is bounded by $2\sum_{p>B} b^{-\varepsilon p/2}=o_b(1)$.
Enumerate a list by ordered entries within each of its initial
indices $0,\ldots,n$. Summing arbitrary multiplicities uses a
geometric series per index, giving
$$
                   \sum_l b^{-C_*|l|}
                           \le \exp(o_b(1)(n+1)).
$$
This bound counts more lists than necessary, but independent of the
wrong offsets. Summing before taking the maximum yields
$$
 \mathbb E[b^{\operatorname{score}_{\rm false}}\mid{\rm true\ data}]
               \le 5^{dn}\exp(o_b(1)(n+1)).
$$
An error requires the false score at least the true score. Conditional
Markov and $0<\kappa<1$, with the nonnegative true score measurable
in the true data, bound its probability by
$5^{dn}\exp(o_b(1)(n+1)) b^{-\kappa\operatorname{score}_{\rm true}}$.
Combining with (2) gives at most $b^{-(1+c)n}$ for some $c>0$
uniformly at every deterministic observation time in the required
range, by first fixing sufficiently large $b$ and then taking $n$
large. This uses $\kappa dT_0(1-\omega)>1$.

Integrating, choosing a deterministic design per stage, and projecting
the history-dependent intensities against the stopped occupations
proceed as in [S]. Use $t_0=b^{-\omega n}$ and initial position
separation $b^{-\omega n/2}$ in [Q] §7. All row bounds, full stable
tail costs and smooth approximation steps remain valid, since
$d>\sigma$ and all constants other than the proposal-rate bound and
mark-density cutoff are fixed uniformly in $n$. As in [Q], absolute
scale changes then give every fixed pair with ratio above the threshold.
Taking the maximum of the finite collection of thresholds proves the
claim.

The necessary margins above concern this construction only. They are
neither a proof of regularity below the displayed dimensions nor a
sharp characterization of the critical ratio.

