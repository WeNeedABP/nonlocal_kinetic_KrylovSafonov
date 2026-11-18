# Logarithmic cap gradients from compact uncounted packets

**CLG29 v1.** 18 November 2026. For $0<\sigma<1$ the counted-outer
observer has a critical local log-gradient estimate. Its even
pre-deletion logarithmic current on inner marks costs a first power
of a log cap difference. The genuine marked and continuous sinks
are separate.

## Compact packets and a pointwise score moment

Use CCP29's standardized horizon, four outer count bins, cap
populations $Y_q$, and their threshold bound $L_*$. In two separated
interior small-packet time bins now use the independent uncounted
level-$j$ density
$$
 \rho_j(v)=c_j2^{jd}e^{-\sqrt{1+|2^jv|^2}}\chi(v),\qquad
 \chi(v)=\exp[-(1-|v|^2/\delta_0^2)^{-a}]
                       \mathbf1_{\{|v|<\delta_0\}},                   \tag{1}
$$
with the interior formula interpreted only inside the support.
Use Poisson rates $c2^{j\sigma}$ and small fixed $\delta_0,c$.
The normalizers $c_j$ are bounded above and below: the fixed
support contains a structural ball after the $2^jv$ scaling.
Summing $2^{j(d+\sigma)}e^{-2^j|v|}$ gives an upper stable row;
thus the packets can be split from the original uniformly positive
small normalized mark range. All packets lie strictly inside the
uncounted range. They are centered and their second moments are
at most $C2^{-2j}$. The smooth cutoff is on **one fixed physical
normalized support** at every level.

Choose $0<\kappa\le\sigma$ with $\kappa<1$ and $(a+1)\kappa\le a$.
At $Y_q(y)>0$ put $A_q(y)=1+\log(q+3)+\log^2(2+L_*)+
\log[Y_{q+4}(y)/Y_q(y)]$. For a moving-phase multi-index $\beta$
of order $m\ge1$ we claim
$$
 \frac{|D^\beta Y_q(y)|}{Y_q(y)}+|D^\beta\log Y_q(y)|
                                     \le C_\beta A_q(y)^{m/\kappa}.   \tag{2}
$$

Let $j$ be the first level with both packet bins occupied, $f_j$
its unnormalized subdensity, and $M_j(y,r)$ its mass in $B_r(y)$.
Any independent convolution or auxiliary count can be included.
Instead of promoting an empty bin of level $j-1$ by one packet as
in CCP29, promote it by a positive Poisson cloud whose net normalized
phase increment is at most $C2^{-j(1-\sigma/2)}$. For large $j$
this event has probability bounded below: its unconditional centered
second moment is at most $C'2^{-j(2-\sigma)}$, and the empty
probability is $\exp[-c_a2^{(j-1)\sigma}]$. Its relative mass
gain compared with zero count is at least $\exp(c_1 2^{j\sigma})$.
Promote both bins if both were empty; the occupied bin in a
one-missing record is kept. There are at most three previous
missing patterns. The promoted first good level is $j-1$ and,
for all sufficiently large $j$,
$$
 M_j(y,r)\le C e^{-c_1 2^{j\sigma}}
       M_{j-1}(y,r+C2^{-j(1-\sigma/2)}).                            \tag{3}
$$

Conditional on the two times of one chosen mark from each occupied
bin and all remaining positions, the two-packet density $G$ is the
product in (1) under a uniformly invertible linear map. Its support
lies in $B_{C\delta_0}(0)$. On that support let
$S_\beta=|D^\beta G|/G$, zero elsewhere. For the two mark vectors
write $U_l=(1-|v_l|^2/\delta_0^2)^{-(a+1)}$. Each log derivative of
order $b$ of the exponential factor is bounded by $C_b2^{jb}$;
the log cutoff derivative of order $b$ is bounded by $C_b U_l^b$.
The product rule gives $S_\beta\le C_m(2^j+U_1+U_2)^m$. Consequently
for some $\tau_m>0$,
$$
 G e^{\tau_m S_\beta^{\kappa/m}}
 \le C_m2^{2dj}e^{(c_1/2)2^{j\sigma}}
                            \mathbf1_{B_{C\delta_0}(0)}.              \tag{4}
$$
The cutoff absorbs $e^{cU_l^\kappa}$ by the choice of $a$.
The level factor uses $2^{j\kappa}\le2^{j\sigma}$. Crucially
the scaled exponential and the fixed cutoff contribute additively
to the score.

Every remaining center contributing to the right side at $y$ has
all its two-packet outputs in $B_{2C\delta_0}(y)$. Integrating
(4) over the centers therefore bounds that level's unnormalized
exponential moment at $y$ by the coefficient in (4) times
$M_j(y,2C\delta_0)$. For large $j$ apply (3); its exponential
gain pays $2^{2dj}$. All other levels have bounded constants.
Choose $2C\delta_0<1/2$ and take $j$ large enough that the single
cloud enlargement is below $1/2$. The sum is bounded by $C_m$
times the unit-ball mass of the observed density. These estimates
justify the ordinary fixed derivatives by absolute summability,
as in CCP29. They hold after positive convolution and mixing.

Normalize the mixture of these packet representations, including
its count and original latent centers, at an output $y$ by $Y_q(y)$.
CCP29's four-count insertion of its local unit-ball mass yields
$$
 \mathbb E_y e^{\tau_m S_\beta^{\kappa/m}}
 \le \frac{C_m\int_{B_1(y)}Y_q(z)\,dz}{Y_q(y)}
 \le C_m(q+3)^4e^{C\log^2(2+L_*)}\frac{Y_{q+4}(y)}{Y_q(y)}.         \tag{5}
$$
For multiple axes the ball is only in the moving phase. The
inequality $\mathbb E e^{\tau S^p}\le e^A$, $A\ge1$, implies
$\mathbb E S\le C_{\tau,p}A^{1/p}$ by integrating
$\Pr(S>r)\le\min(1,e^{A-\tau r^p})$. This does not require
convexity of the exponential of a fractional power.
Since $|D^\beta Y_q|/Y_q\le\mathbb E_y S_\beta$, (5) proves
the first estimate of (2). Products of the relative derivatives
of total order $m$ give the second by differentiating the logarithm.

For $q\ge5$, $|e|\le1$, apply CCP29 (8) in both directions to
bound $A_q(y+e)$ by a fixed multiple of
$$
 A_q^*(y)=1+\log(q+7)+\log^2(2+L_*)+
                                 \log\frac{Y_{q+8}(y)}{Y_{q-4}(y)}.  \tag{6}
$$
Specifically bound the numerator at $y+e$ by level $q+8$ at $y$,
and bound level $q-4$ at $y$ in terms of the denominator at $y+e$.
This conclusion requires a positive denominator in (6).

## The even logarithmic current before its true receiving term

Assume the conservative dominant density $x$ has bounded first
two log directional derivatives on the normalized physical axis.
For example its full observer may contain an entire exponential
TKH channel, even when the rare observer counts all the outer
packets of that channel. Use the same total auxiliary generator
for a physical comparison. On $|w|\le h^{1/\sigma}$ after the
uncounted observer subtraction assume the pre-deletion even
coefficients of $x,Y_q$ have $\ell\le a(y,w),b(y,w)\le C$.
Put $l=\log(Y_q/x)$ and $t=l(y+Dw)-l(y)$.

For the original pre-deletion arrivals the directed logarithmic
integrand is $x[a t+b(e^{-t}-1)]$. Its minimum over $t$ is at
least $-C x$ by the coefficient range. For smaller marks,
$e^{-t}-1+t\ge0$ leaves $x(a-b)t$ from below. The latter pairs
on the two mark signs to $x(a-b)\Delta_w^2l/2$ since both
coefficients are even at the *same* sender. At
$\eta=h^{-1/\sigma}|w|\le1$ this is bounded below by
$-C x\eta^2(A_q^*)^{2/\kappa}$ from (2) and (6).
Split the centered annulus at $\eta_0=(A_q^*)^{-1/\kappa}$,
which depends only on the sender. Radial integration gives
$$
 J_{q,\mathrm{inner}}^{\mathrm{original}}\ge
       -\frac C h\int x(y)[A_q^*(y)]^{\sigma/\kappa}\,dy.           \tag{7}
$$
Indeed $\int_0^1\min(1,r^2 A^{2/\kappa})r^{-1-\sigma}dr
\le C A^{\sigma/\kappa}$. First use positive floors, finite
displayed integrals and symmetric annuli, then pass by the
displayed lower bounds. An infinite upper cost gives no finite
conclusion.

For $0<\sigma<1$ choose $\kappa=\sigma$ in (1)--(7). The cap gap
in (6) is now linear in the loss. Summing its logarithm over
consecutive caps leaves only up to twelve final and twelve initial
boundary levels by telescoping. For $\sigma\ge1$ the available
power $\sigma/\kappa$ exceeds one. In every case the true additional
marked term $-\int x\kappa_{\rm kill}e^{-t}$ and possible
continuous receipts are still required; (7) does not charge
either one. The outer sizes and time faces also keep their
separate terms.

Inputs: CCP29 v1 30dd8df2a37c231b4a4395b34cb16c663e88316f;
CFR29 371c7be7359aa8f99ec63236c334336db43aa5de and DMC29 for
the original marked cap convention.
