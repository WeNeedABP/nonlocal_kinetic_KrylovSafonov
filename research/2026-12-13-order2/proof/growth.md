# Quantitative large-contrast failure at low orders

Use the same hypotheses as the [restart theorem](restarts.md) (R),
with [S](startup2.md), [W](explicit2.md) and [Q] as there. Write
$R_c(d,s)$ for the critical ratio from the
[threshold theorem](../../2026-12-13-thresholds/proof/thresholds.tex).

**Claim.** There is an absolute finite $C$ such that
$$
       R_c(d,s)\le \exp(C/s^2),\qquad d\ge2,\quad 0<s\le 1/20.
$$
The same bound, with a different absolute $C$, holds through
$s=3/5$ by R on $[1/20,3/5]$. Thus for large fixed ratio $R$
in every dimension at least two there is failure on the entire
interval $[\sqrt{C/\log R},3/5]$. This need not be the whole
bad set. The constants here are existence constants, without
a numerical optimization.

## Uniform choices

It suffices to take $d=2$ by the whole-space lift of [Q] §7.4.
We use R with one large integer base $b$ independent of $P=1/(2s)\ge10$.
Take
$$
\begin{gathered}
 \beta=0.53,\quad\ell_0=0.60,\quad\gamma=0.05,\quad\chi=0.01,
 \quad a=0.85P,\quad\delta=0.90P,\\
 T_0=1.70P+0.05,\quad C_*=3.02P,\quad\rho=0.02P,\quad
 \omega=0.005,\quad\kappa=0.51/T_0,\quad q=1.01.
\end{gathered}
$$
All strict inequalities of R §1 hold. In particular
$\kappa dT_0(1-\omega)=1.0149$, $q\kappa T_0=0.5151$,
$z_*=q\kappa(C_*+\rho)<0.93$ and $q'=101$.

Set
$$
 L=\lceil10^3 P\rceil,\quad B=\lceil10^6 P\rceil,\quad
 F=10^{10}P^2,\quad \lambda_0=b^{-10^{10}P}.
$$
Use $P$ itself as $P_{\max}$. These satisfy the lower bounds
on $L,B,F,D_*$ in R and [W] with $\varepsilon=0.02P$.
Use $m=\lceil10^4\log b\rceil$ signs per array and mean
$10^5\log b$ on each potential slot. In particular we **drop**
the optional requirement in R for the array length to exceed
$(a+5)\log_2 b$. The probability of no plus is at most
$b^{-6900}$, and the probability of too few rings is at most
$b^{-10^4}$ by the exponential Poisson bound. When a long-run
threshold exceeds the array length, no such flag is needed,
since absence of a plus is already charged. The implications
from absence of flags to a successful pulse are unchanged.

## Checking uniformity

Maintain the independent shifted blocks and clocks of R §2.
The moment bounds now simplify.

* In R §3, bound all squared pulse jumps deterministically using
  $m$ jumps of size at most $3r_i$ in each slot, even during
  repeated recovery. For a selected cell at level $j$, at most
  $2+b^p$ slots per axis of level $i=j+p$ meet the cell.
  Thus the weighted sum for all finer pulses is at most
  $C(\log b)b^{2\delta+1-2P}\le C(\log b)b^{-1}$. The
  geometric-series constant is absolute. The small background
  integral has bound $C\lambda_0 b^{2\delta+1-2P}$ with
  absolute constant since $2-\sigma\ge1.9$, and the maximal
  contribution of one mark across selected cells is
  $C b^{2\delta-2P}\le C b^{-2}$.
  Hence [W]'s exponential estimate with parameter $10^4\log b$
  costs at most $(6dH)^k b^{-5000k}\exp(o_b(1)k)$ for any
  $k$ specified failed levels. The exponent needed in the
  subset expansion is only $2q'\kappa dT_0<207$. The
  clock-count estimate with exponent $2q'\kappa T_0$ follows
  likewise. The errors are uniform.
* In R §4, use simply $H$ as an upper bound for the number of
  scheduled recoveries in the sign defect estimate. Even
  $C H b^{-a+\gamma+\chi}$ is $o_b(b^{-\beta})$ uniformly.
  The two grid event estimates are unchanged, with absolute
  constants since each cell carries the same clock mean.
  For the short background, integrating the stable density on
  a bin costs at most $C P b^{i+1}$ before the lower multiplier.
  Thus the log moment at $\beta d$ per bin is at most
  $C P B \lambda_0 H b^{2+0.06 B}=o_b(1)$ uniformly.
  For long points the conditional log moment per source index is
  bounded by
  $C P H(\log b)\sum_{p>B} b^{L+2-0.07p}=o_b(1)$ uniformly.
  These follow on the same disjoint time and size regions as
  in [W], using the peak proposal rate and counting unused
  points as well. This verifies the joint moment with uniform errors.
* On the retained pairs of R §5, the short and same-level
  jitter in level units is bounded by
  $C m(B+H)b^{-F+PB}=o_b(b^{-\delta})$ uniformly, by counting
  at most two coarser slots per axis and level and $H$ own-level
  cells in the block. The slot error $C m b^{-L}$ is also
  negligible. All cap checks use only powers bounded by
  $b^{a-\delta}$ times constants, including
  $K b^{a-\gamma-\chi-\delta}\le2b^{a-\delta}$.
  The factor in the rounding sum is at most two. The per-index
  list price sum above the empty option uses
  $2\sum_{p>B}b^{-0.01Pp}$ before summing multiplicities, since
  $3(a+5)<0.01PB$. The independent-offset false-score bound
  has factor $5^{2n}$. Thus the strictly positive margin $0.0149$
  suffices for one absolute base $b$, with stage $n$ then
  sufficiently large at each $P$.

## Size of the multiplier

At a fixed time each level and axis has rate at most
$10^5(\log b)b^{j+L}$. At a jump the smooth jitter density
is bounded by $C b^{2F} r_j^{-2}$ with a fixed smooth
two-dimensional profile. Sum over $j$ with $3r_j\ge|w|$.
The ratio in this geometric sum is $b^{1+2P}$, so the excess
multiplier is at most
$$
              C(\log b)b^{2F+L}
$$
with an absolute constant. This bound passes through the
stopped projection and the smooth approximation. The omitted
large background costs $2\pi P\lambda_0<1/8$ uniformly.
All other PDE steps only need fixed $P$ and the fixed base.
The ratio needed is at most $1+C(\log b)b^{2F+L+10^{10}P}$.
Taking logarithms proves the claim, since absolute scaling and
projection to passive coordinates preserve the ratio.
