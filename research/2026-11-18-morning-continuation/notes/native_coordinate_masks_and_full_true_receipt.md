# Coordinate masks with the dominant path and the full order-statistic trace

**CMP29 v1.** 18 November 2026. This is an all-mark positive-square
result for the genuine common-bit copy experiment. A changing odds
floor is implemented separately in the physical coordinates. The
decrease rate of its individual mask weight has no copy-count
factor. Its honest true sink estimate retains the full probability
of the previously failed statuses.

## The projected laws

Use OTR29 v2 at one fixed cap, the actual shared physical time, and
TKH29 v2's compatible observation along $h=T-s$. In slot $j$ let
$p_j$ be the full conservative observed conditional law of color zero,
and $g_j,b_j$ the color-one ordinary good and already failed
subdensities. Write $m_j=|g_j|$, $a_j=|b_j|$, and $\xi_j(ds,dy_j)$
for the true observed individual receipt from that good population.
On this unthinned notation $m_j+a_j=1$. Independent initial thinnings
with the corresponding retained masses can instead be normalized first.
Assume $m_j\ge m_*>0$ on the chosen time horizon. Let
$x=\prod_jp_j$ be the conservative, dominant color.

For every subset $B$ of the $k$ slots, draw independent full paths
with the actual color-zero conditional law in its marked slots.
At a recorded mask use these paths in $B$ and the original color-one
target trajectories elsewhere. Except for the fully masked component,
stop the component at the $q$-th genuine individual target failure.
This is KBG29's within-filtration path construction, using $p_j$ in
place of the half-half reference. In particular the target stop still
uses all real original trajectories, including those hidden by a
mask. Denote the observed surviving law by $y_B$. For the full mask
declare a conservative independent dominant tuple $y_{[k]}=x$.
It dominates the output of the stopped fully masked experiment at
each time and carries no sink. There are no replacing transitions
inside a recorded path.

For $0<\epsilon\le1$ set
$$
 Y=\sum_{B\subset[k]}\epsilon^{|B|}y_B,\quad
 A=x^{1-\theta}Y^\theta,\quad
 J=\int A-\epsilon^{k\theta},\qquad 0<\theta<1.                     \tag{1}
$$
Because $Y\ge\epsilon^k x$, $J\ge0$. Set
$\bar J=(1+\epsilon)^{-k\theta}J$ for the separately normalized
Bernoulli mask law. Its fully masked subtraction is
$[\epsilon/(1+\epsilon)]^{k\theta}$ and its total rare mass is at
most one.

## An exact cancellation in all physical directions

Let $Y^{u,d}$ be the partial sum in (1) from masks not containing
$d$, and $t_d=Y^{u,d}/Y$. In every mask containing $d$, the observed
$d$-th coordinate is independent of the target, its stopping or
ordinary status, and the other recorded paths. Its effective
coefficient for each physical mark $w$ is exactly the dominant
conditional row $A_x^{d,w}(y_d)$. Its post-observation density is
$p_d(y_d)$ times a measure in the other variables. Thus the
coefficient contrast of $Y$ against $x$ in the physical $d$-th
direction is exactly
$$
 t_d(A_{Y^{u,d}}^{d,w}-A_x^{d,w}).
$$
For the unit-inner range of PBS29, both numerator and denominator
of $t_d$ have its two-sided relative translation bound. Thus
$|\delta\log t_d|\le 2L h^{-1/\sigma}|w|$ when its numerator is
nonzero. In the tilted harmonic Brier paired square the covariance
increment accordingly costs at most $C R^2\ell^{-1}\eta^2 P U^2
t_d^2$. For the outer marks the same factor multiplies each of the
two unshifted or primed terms of PBS29's weighted Cauchy bound.
Here $P,U$ are the tilted sum and posterior product, $\eta=
h^{-1/\sigma}|w|$, $R$ is the original row contrast and $\ell$ the
residual positive floor. Translating the outer primed term and
performing the positive Mellin integration in the tilted prior
is legitimate since $t_d$ is independent of that prior. Thus,
at frozen $\epsilon$, the integrated physical derivative of (1)
is bounded from below by
$$
 -{c\theta\over h}\sum_d\int A t_d^2\,ds - dD,                       \tag{2}
$$
where $c=C R^2(1-\theta)/\ell$ and $D$ is the true rare Euler
debit. The fixed-floor $Y\ge\epsilon^kx$ makes this debit finite.
The subtracted term is a constant times the full conservative
mass of $x$. Optional retained positive physical productions were
dropped in (2).

Pointwise $\epsilon\partial_\epsilon Y/Y=\sum_d(1-t_d)$. Hence
$$
 \sum_d\int A t_d^2\ \le\ \sum_d\int A t_d
                       = kJ-{\epsilon\over\theta}\partial_\epsilon J.
                                                                         \tag{3}
$$
Choose $\epsilon(s)=\epsilon_0[h(s)/h(s_0)]^c$. Its real derivative
in (2)--(3) cancels the last term without requiring a sign for
$\partial_\epsilon J$. With $d\bar D=(1+\epsilon)^{-k\theta}dD$
this proves
$$
  dJ\ge-{ck\theta\over h}J\,ds-dD,\qquad
  d\bar J\ge-{ck\theta\over h(1+\epsilon)}\bar J\,ds-d\bar D.          \tag{4}
$$
The second formula includes differentiation of the Bernoulli
normalization. Only the remaining homogeneous clock has a factor
$k$. There is no extra uncontrolled derivative of the changing
mask law. If $c=0$ keep $\epsilon$ fixed throughout.

## Promoting the trigger and every previously failed slot together

At a true positive-time receipt let $d$ trigger and
$S\subset[k]\setminus\{d\}$ be the $q-1$ already failed slots.
Let $H=S\cup\{d\}$ and $O=[k]\setminus H$. OTR29 v2 justifies the
product decomposition including continuous threshold hits and
actual overshoots. In $O$ the target is good; put
$v_j=g_j+\epsilon m_jp_j$ and let
$\bar v_j=v_j/[(1+\epsilon)m_j]$ be a probability density.
For $j\in S$ the two recording choices give
$b_j+\epsilon a_jp_j$; this measure has mass
$(1+\epsilon)a_j$. At the true receiving slot both choices have
combined mass $(1+\epsilon)|\xi_d|(ds)$, with their actual respective
outputs $\xi_d$ and $|\xi_d|p_d$. Including the fully masked
receipt only for this upper estimate enlarges a positive measure.

A simultaneous set of terms in the surviving denominator $Y$ has
all physical targets good and every slot in $H$ recorded by its
independent dominant path. Sum both mask choices in each $j\in O$.
The resulting lower bound is
$$
      Y\ge\epsilon^q
           \prod_{j\in H} m_jp_j(y_j)
           \prod_{j\in O}v_j(y_j).                                   \tag{5}
$$
The completed conservative full-mask term dominates its all-good
submeasure as required. The comparison (5) is pointwise, including
at any unbounded original triggering output. The Euler gradient
of the unnormalized $Y$ is $\theta(x/Y)^{1-\theta}$. Write
$r=1-\theta$ and $f_\theta(p,v)=\int p^{1-\theta}v^\theta$.
Cancellation of $p_j$ in each $H$ slot, integration of the ordinary
product in $O$, and the Bernoulli normalization in (4) yield
$$
 {d\bar D(s)\over\theta}\ \le\
 \left({1+\epsilon\over\epsilon}\right)^{qr}
 \sum_{d,S}|{\xi_d}|(ds)\,
 \prod_{j\in S}a_j
 \prod_{j\in H}m_j^{-r}
 \prod_{j\in O}m_j^\theta f_\theta(p_j,\bar v_j).                    \tag{6}
$$
Thus the true probability of every one of the $q-1$ already
failed statuses is retained to power one. The observed trigger
contributes its full time marginal at power one. There is no
pattern factor $2^k$ and no observation determinant. Relative to
the actual density of the $q$-th receipt with those same statuses,
(6) trades $\prod_{j\in O}m_j$ for the explicitly displayed
factor. Integrating $d|\xi_d|\,\prod_{j\in S}a_j$ over time, and
summing $d,S$, is also bounded by the sum over all $q$-subsets of
their probability of having failed by the terminal time. This is
the product rule for their independent individual failure
distribution functions; it includes initial failed masses as
nonnegative terms on the right. Thus (6) preserves the binomial
rare-event gain before its explicit odds and complement factors.

For example, a common upper bound $a_j\le C/K$ at cap $K\alpha$
makes the false-survival normalization cost from omitted $m_j$
at most $\exp(C'k/K)$ for $K$ large. A choice $q$ comparable to
$k/K$ is then allowed if its proportion constant exceeds the true
failure-rate constant. The promotion in (6) costs
$\epsilon^{-q(1-\theta)}$, which can still grow as
$\exp(cq(1-\theta)|\log h|)$. An unmatched one-slot promotion can
replace this by a smaller odds price, but its previously failed
status probabilities need not remain at power one. A quantitative
comparison of (6), the true initial signal and the separated fine
face over the intermediate ages is open. The formulas do not
resolve the original all-contrast target.

Sources: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c;
TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e;
KBG29 v1 336340df57112d9f8a325ad88fac9104fffc021a; OTR29 v2
5780e52b21a7af809adce18deb7db5d09d29389e. The scalar one-sided
attenuation that motivates this coordinate construction is OSR29.
