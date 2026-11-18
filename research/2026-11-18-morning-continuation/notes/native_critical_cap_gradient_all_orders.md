# Critical logarithmic cap derivatives for every stable order

**MCP29 v2.** 18 November 2026. For every $0<\sigma<2$ the
counted-outer observer of CCP29 admits normalized log derivatives
of order $m$ at cost $(\log(Y_{q+4}/Y_q)+C)^{m/\sigma}$. The
inner pre-deletion application is exactly CLG29 (7), now linear
in the cap gap in the entire order range. This uses an original
integration by parts in independent compact auxiliary packets.
It does not estimate the additional true receiving term.

## Setting and assertion

Use CCP29's normalized horizon, compact uncounted dyadic packets,
four separated outer count bins, their finite threshold upper
bound $L_*$, and $K_n,Y_q$ as there. The exponentially scaled and
fixed-compact-cutoff version (1) of CLG29 is also suitable. We
use packets centered by symmetry with a smooth scaled density of
the form $2^{jd}\rho(2^jv)$, where $\rho$ is strictly positive
and smooth on some open ball strictly inside its small compact
support. This is the original compact support choice of CCP29.
The available uncounted row may be split into any fixed number
of independent such banks by reducing their Poisson amplitudes.
The full auxiliary row and counted law are kept fixed. Constants
below may depend on the fixed number of banks and the order $m$.

For a derivative in the moving normalized phase, at every positive
output and for any fixed $|\beta|=m\ge1$,
$$
 \frac{|D^\beta Y_q|}{Y_q}+|D^\beta\log Y_q|
 \le C_m\left[1+\log(q+3)+\log^2(2+L_*)+
                     \log(Y_{q+4}/Y_q)\right]^{m/\sigma}.           \tag{1}
$$
For a single count kernel replace $q+3$ by $n+4$ and the last
logarithm by $\log_+(K_{n+4}/K_n)$, where $\log_+t=\max(0,\log t)$.
The original cap laws are nested. For arbitrary positive input
collections in CCP29 without nesting, use the positive part on
the last logarithm in (1) as well. The nonmonotone individual
count masses do not permit removing that positive part from a
bracket with coefficients normalized as displayed. Use a common
dominating measure on nonmoving variables for multi-axis
disintegrations.

## A regular packet level and its derivative formula

Reserve one independent compact packet bank solely to supply
CCP29's local normalized mean bound
$f(y)\le C\int_{B_1(y)}f$. This continues to hold after any
independent convolution, in particular after an entire level of
another bank has been removed. For each required derivative
direction use another independent bank. It has two separated
time bins $a=1,2$ with phase map $L_uv=(uv,v)$. At level $j$ put
$b_j=2^{j\sigma}$. In each bin there are Poisson counts of mean
$\lambda_a b_j$ with fixed $\lambda_a>0$. Pick a smooth
$0\le\zeta\le1$, positive on a set of positive $\rho$-probability
and compactly supported in an open region where $\rho$ is smooth
and strictly positive. For individual mark $l$ set
$\zeta_l=\zeta(2^jv_l)$ and let $S_a=\sum_{l\in a}\zeta_l$,
$N_a=\#\{l\in a\}$. The mean $S_a$ is a fixed positive multiple
of $b_j$ in either bin.

For fixed small $c_0>0$, large $C_0$, choose a smooth cutoff
$\psi$ equal to zero on $[0,c_0]$, one on $[2c_0,\infty)$ and
valued in $[0,1]$. Set
$$
 H_j=\prod_{a=1,2}\mathbf1_{\{N_a\le C_0 b_j\}}\psi(S_a/b_j).
$$
The Poisson upper tail for $N_a$ and the lower tail of the number
of marks with $\zeta_l\ge\zeta_*>0$ give
$\Pr(H_j\ne1)\le C e^{-c b_j}$. The latter number is Poisson of
mean a fixed positive multiple of $b_j$; choose $c_0$ sufficiently
small first. Hence $J_*=\min\{j:H_j=1\}$ is finite almost surely.
No amplitude differentiation of a discontinuous count condition
is used.

Fix a unit endpoint derivative $e=(e_x,e_v)$. At an eligible
level set $\bar u_a=S_a^{-1}\sum_{l\in a}\zeta_l u_l$.
These two mean slopes lie in the separated bins. Define
$$
 b^{(1)}={e_x-\bar u_2 e_v\over\bar u_1-\bar u_2},\qquad
 b^{(2)}=e_v-b^{(1)},\qquad
 V_l=H_j\,{\zeta_l\over S_a}\,b^{(a)}\quad(l\in a).                 \tag{2}
$$
Extend the products by zero outside the positive soft cutoff, so
there is no division near $S_a=0$. The smooth cutoff is flat at
the ends of its transition. By construction
$\sum_{a,l} L_{u_l}V_l=H_j e$. For a smooth compact endpoint
test $\phi$, the directional derivative $H_j e\cdot\nabla\phi$
is thus the sum of $V_l\cdot\nabla_{v_l}\phi$ on that level.

On support of an amplitude derivative in (2), the denominators
in use satisfy $S_a\ge c_0 b_j$, and both counts are at most
$C_0 b_j$. Each $|b^{(a)}|\le C$,
$|\nabla_{v_l}\bar u_a|\le C2^j/b_j$, and
$|\nabla_{v_l}H_j|\le C2^j/b_j$. Only amplitudes inside the
fixed safe scaled support of $\zeta$ enter the term
$V_l\cdot\nabla\log\rho_j(v_l)$; there
$|\nabla\log\rho_j|\le C2^j$. The first-derivative product rule
gives for either bin
$$
 \sum_l \big(|\operatorname{div}_{v_l}V_l|
             +|V_l\cdot\nabla\log\rho_j(v_l)|\big)\le C2^j .         \tag{3}
$$
For instance differentiating $\zeta_l/S_a$ costs
$C2^j/b_j$ per summand; differentiating the other bounded factors
cannot increase that order. At ineligible counts all terms vanish.

Let $W_j=\prod_{k<j}(1-H_k)$. Then $\sum_j W_jH_j=1$
almost surely and $W_j$ involves none of the level-$j$ amplitudes.
Integrate (2) by parts over its chosen independent packet amplitudes,
conditional on the counts, times and other banks. The vector
fields are compactly supported in each differentiated amplitude
and vanish before any boundary where the density is zero. The
result represents the distributional directional derivative of
the endpoint density by a conditional expectation of a signed
score $S^{(e)}$ with the unconditioned pathwise bound
$$
 |S^{(e)}|\le \sum_{j\le J_*}C2^j\le C'2^{J_*}.                     \tag{4}
$$
For a formal derivation sum the finite level identities first;
the remaining probability of no full success goes to zero.
The unconditional exponential tail for $J_*$ gives domination for
the integrated first derivative. With $m$ independent derivative
banks, repeat the same calculation once per bank. Previously
obtained scores depend only on their own bank, so the next
derivative never differentiates those scores. The resulting
higher derivative is represented by their product, bounded by
$C_m 2^{J_1+\cdots+J_m}$. This argument also applies to each
fixed outer count and independent original latent input.

## The bad-level probability at an observed output

The unconditional tail of $J_*$ alone would not bound the score
under the observed posterior. Fix one derivative bank and level
$j$. Temporarily remove that entire level and let $f_n$ be the
remaining unnormalized density conditional only on outer count
$n$ (in the subprobability convention of CCP29). The reserved
local-mean bank is still present. Let $W$ be the removed level's
total normalized phase displacement. It is independent of $f_n$.
Its two bins together have Poisson mean $C b_j$ and centered
second moment at most $C2^{-j(2-\sigma)}$. Thus an independent
unrestricted replacement $W'$ satisfies $\Pr(|W'|\le1)\ge c>0$
uniformly at large $j$. The bad event is $B_j=\{H_j\ne1\}$;
it depends only on the removed level.

Write $P_4$ for the measure of the four genuine outer insertion
bins of CCP29. Its density on $B_2(w)$ is bounded below by
$c\exp[-C\log^2(2+L_*+|w|)]$ for every $w$, by the same proof
as on $B_1(w)$. Convolution with $W'$ preserves this lower
bound on $B_1(w)$ up to a constant. The positive Poisson count
identity with that unrestricted replacement gives
$$
   f_n*P_4*\mathcal L(W')\le(n+4)^4 K_{n+4}.
$$
Together with the reserved local-mean estimate for $f_n$, this
implies, for every $w,y$,
$$
 f_n(y-w)\le C(n+4)^4
             e^{C\log^2(2+L_*+|w|)}K_{n+4}(y).                      \tag{5}
$$
All auxiliary parts in $K_{n+4}$ are the full original ones. On a
shared count in a product, insertion and replacement are only in
the moving block. Inequality (5) is a density statement on that
block after the common disintegration in the other coordinates.

Each mark has bounded normalized support, so $|W|\le C N$ with
$N$ Poisson of mean $C b_j$. For every fixed $C$ and any
$\epsilon>0$, $e^{C\log^2(2+CN)}\le C_\epsilon e^{\epsilon N}$.
Choose $\epsilon$ small in comparison to the Poisson bad-event
exponent. Cauchy--Schwarz, the Poisson exponential moment, and
the upper bound on $\Pr(B_j)$ then give
$$
 {\mathbb E}\left[\mathbf1_{B_j}e^{C\log^2(2+|W|)}\right]
                                                        \le Ce^{-c' b_j}.
$$
Separate $L_*$ from $|W|$ in the exponent using the square
triangle inequality for logarithms. Averaging (5) on the actual
bad event proves that its endpoint subdensity is at most
$$
 C(n+4)^4e^{C\log^2(2+L_*)}e^{-c'2^{j\sigma}}K_{n+4}(y).            \tag{6}
$$
This step allows unrestricted displacement on atypical high-count
configurations; it does not compare such a displacement with a
bounded one at the same probability.

Since $J_*=l\ge1$ implies $B_{l-1}$, summing (6) over $l$ with
weight $\exp(\tau 2^{l\sigma})$ gives a finite bound for sufficiently
small $\tau>0$. The $l=0$ contribution also needs $K_n$ on the
right; CCP29's zero-shift insertion bound pays it by the same
factor times $K_{n+4}$. Finitely many low $j$ in (5)--(6) can
be covered by a positive lower bound for
$\Pr(|W'|\le1)$, e.g. the no-packet event at each such fixed level.
For the cap population sum over $n<q$ after convolution with the
actual input $y_{q-n}$. The term of count $n+4$ has this same
input in $Y_{q+4}$. The positive posterior therefore satisfies
$$
 {\mathbb E}_y\exp(\tau 2^{\sigma J_*})
 \le C(q+3)^4e^{C\log^2(2+L_*)}Y_{q+4}(y)/Y_q(y).                  \tag{7}
$$

For $m$ distinct derivative banks, their posterior need not
factor. Use the elementary inequality
$2^{\sigma(J_1+\cdots+J_m)/m}\le m^{-1}\sum_j2^{\sigma J_j}$
and the convexity of the exponential, then apply the marginal
bound (7) to each bank. Integrating the resulting tail yields
$$
 {\mathbb E}_y 2^{J_1+\cdots+J_m}
 \le C_m[1+\log(q+3)+\log^2(2+L_*)+
                              \log(Y_{q+4}/Y_q)]^{m/\sigma}.
$$
The score representation proves the density-derivative part of
(1) almost everywhere. CCP29's independent compact local-mean
bank gives smooth versions in the moving coordinates at positive
floors; all cap sides are continuous there. Hence the inequalities
hold throughout the positive set for these versions. The product
rule gives the estimate for the logarithm. The single-count
formula follows without the final mixture over $n$, keeping the
actual positive moment envelope in (7) until the last step. The
envelope logarithm is at most a structural multiple of the
stated bracket with $\log_+$, regardless of count mass.

## The inner physical application

Let $q\ge5$ and use the positive-cap assumption, full-observer
comparison for the conservative dominant row, and genuine even
pre-deletion coefficients of CLG29. Its two endpoint shifts
bound the cap gap on every unit segment by a fixed multiple of
$$
 A_q^*=1+\log(q+7)+\log^2(2+L_*)+
                                    \log(Y_{q+8}/Y_{q-4}).
$$
Use (1) with $m=2$. In the directed logarithmic entropy of the
original pre-deletion physical rows, the angularly paired small
part is bounded from below by $-C x\eta^2(A_q^*)^{2/\sigma}$.
The pointwise bound before signed pairing is $-Cx$ on larger
marks in the unit range, from
$\inf_t[a t+b(e^{-t}-1)]\ge-C$. The annulus split at
$\eta=(A_q^*)^{-1/\sigma}$ is even at every sender, so integration
with $\nu$ gives for **every** $0<\sigma<2$
$$
 J_{q,\rm inner}^{\rm original}\ge
                         -C h^{-1}\int x(y)A_q^*(y)\,dy .            \tag{8}
$$
All stated finiteness, positive-floor and multi-axis qualifications
of CLG apply. The cap differences in (8) telescope over consecutive
integer levels. It does not estimate the actual negative inner
receipt (or any extra term produced by a soft weighted latent
population); those retain their true physical terms. This is an
observer estimate and pre-deletion current inequality, not
unrestricted classical Hölder continuity.

Inputs: CCP29 v1 30dd8df2a37c231b4a4395b34cb16c663e88316f; CLG29
v1 0f639642ef4130d5db6204811dd22e250d8ee8e4; CFR29
371c7be7359aa8f99ec63236c334336db43aa5de. The independent
packet vector fields, integrated bad-level insertion and all-order
critical exponent are established here.
