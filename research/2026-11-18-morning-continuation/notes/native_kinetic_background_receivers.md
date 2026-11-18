# True kinetic background copies give age-independent receiver odds

**KBG29 v1.** 18 November 2026. This note proves a change of observation
for the original finite-copy stopped experiment. At a masked coordinate
one records a fresh kinetic path from the original uncolored mixture
and applies the same declared observation to it. This removes the
single-coordinate determinant loss from the true receiving estimate.
The quantitative complete-history comparison remains open.

## A genuine projected process

Take the fixed original conditional paths and thresholds of OTR29
under its single deterministic SBR classical row. Conditional on the
immutable true color $I=i$, the $k$ complete target path records are
independent as in OTR. In addition draw $k$ independent background
paths from the half-half mixture of the two full one-block ordinary
conditional laws, independently of the target, its thresholds, and
its true color. A background path is continued with the very same
physical row and mark map, including after its box exit. At a fixed
mask $B\subset\{1,\ldots,k\}$ choose its *entire* observed path in
slot $b$ to be the background path for $b\in B$ and the target path
otherwise. The stopping rule still uses all the real target records.
The observed phase at a true receiving time is the presently selected
tuple of actual path phases. When a hidden target slot triggers the
stop the corresponding recorded phase is the independent background
at that physical time.

In the filtration containing all paths and thresholds, the selected
coordinates are genuine kinetic paths with their actual even mark
compensators. Their jumps lie on the physical block axes. Stopping
this enlarged process at the original target stop, testing only its
selected phases, and subtracting its actual terminal measure gives
the usual forward equation with the genuine selected receiving
measure. No physical change of phase at the stopping time is
introduced. Constant mixing over exogenous masks commutes with this
linear forward equation. Therefore a fixed mask distribution obeys
the full PBS29/TKH29 positive-square physical estimate on the
unnormalized surviving colors, plus the selected actual receiving
measure, exactly as for the pure target. The TKH observation noise is
sampled independently on the selected block paths. If the external
mask distribution varies with the analysis width, its derivative must
be included separately.

At the specified time and width write $p_i$ for the one-block full
observed conditional probability density and $p_*=(p_0+p_1)/2$.
With the original true good and failed subdensities $g_i,b_i$,
their observed factors in a masked slot are exactly
$|g_i|p_*, |b_i|p_*$, respectively. Absolute bars on a measure
denote its total mass. In an unmasked slot they are $g_i,b_i$.
In particular every conditional ordinary factor, for every status
and either choice of mask, is at most $2p_*$. This upper bound is
global in phase and uniform over the observation width. A masked good
factor of color $i$ is at least $g_*p_*$ whenever $|g_i|\ge g_*>0$.
The latter holds on OTR's declared cap range.

## Exact full receiver products and the single-slot bound

Use the same requirement of at least $t_*$ true good coordinates,
with $q=k-t_*+1$. At the true positive-time $q$-th failure let $d$
be its unique terminal slot and $S$ the set of $q-1$ other failed
slots. Denote by $u_{i,S,j}^B$ the good or failed observed
one-block factor just defined for slot $j$ in mask $B$.
For mask $B$, the receipt measure is, including its original prior,
$$
 \pi_i w_B\,\xi_{i,d}^{B}(ds,dy_d)
                  \prod_{j\ne d} u_{i,S,j}^B(s,y_j)\,dy_j .          \tag{1}
$$
Here $\xi_{i,d}^B$ is the original true convolved slot receipt if
$d\notin B$. If $d\in B$ it is $|\xi_i|(ds)p_*(s,y_d)dy_d$.
In particular both alternatives have the same true time marginal.
Independence conditional on the true color and OTR's non-atomic
positive-time individual failure law justify (1), including the
actual overshoots and continuous hits. Initial thinning belongs to
the initial surviving laws.

Assume the mask weights $w_B$ are strictly positive on the patterns
used and on their one-slot promotions $D=B\cup\{d\}$. The denominator
of the same original color's full surviving posterior contains its
mask-$D$ term with the same other statuses $S$ and $d$ good. At
every receiving output this term equals
$$
 \pi_i w_D |g_i|\,p_*(y_d)\prod_{j\ne d}u_{i,S,j}^B(y_j).           \tag{2}
$$
For the opposite color's surviving density, expand over masks $B'$
and admissible failed sets $S'$. Its factor in slot $d$ is at most
$2p_*(y_d)$, regardless of the opposite status or mask. Hence for
$0<r<1$ the complete integral of $(P_{1-i}/P_i)^r$ against (1)
is bounded by the sum over $B,B',S,S',d$ of
$$
 C_{\pi,g_*} w_B (w_{B'}/w_D)^r
 \int |\xi_i|(ds)\prod_{j\ne d}
   \int (u_{i,S,j}^B)^{1-r}(u_{1-i,S',j}^{B'})^r\,dy_j .           \tag{3}
$$
The formula includes the sum in (1) and uses
$(\sum_c a_c)^r\le\sum_c a_c^r$. Factors and weights in (3) may
be evaluated at their actual receipt time; frozen-width versions
are immediate. The critical ratio in slot $d$ is bounded by
$2/g_*$ before integration against its true phase. Thus (3) has no
factor of $h^{-d(1+2/\sigma)}$, even for a masked denominator and
unmasked genuine one-slot overshoot. All remaining slots are ordinary
conditional products. Opposing good slots that are both unmasked
still have TKH's actual light-tail separated-support affinity bound.
This is compatible with the earlier pattern counting in CBP29, with
the external broad floor in its terminal slot replaced by $p_*$.

## A uniform whole-tuple alternative and a moving term

One may instead take one independent full background tuple: draw a
fresh fair common bit and then $k$ independent full ordinary paths
conditional on that bit. Its observed density is
$Q=(P_0^{\rm full}+P_1^{\rm full})/2$, where each full density is
conditional and has unit mass. If $P_i$ are the target's conditional
surviving subdensities, $0\le P_i\le2Q$. Add an unnormalized fixed
amount $\epsilon>0$ of this conservative tuple to each surviving color:
$\widetilde P_i=P_i+\epsilon Q$. These positive measures are again
genuine same-row laws with the original target receipt as their only
sink. For $F_\theta=\int\widetilde P_0^{1-\theta}\widetilde P_1^\theta$
the true sink price, integrated over the entire physical history
at fixed $\epsilon$, is bounded by
$$
 (1-\theta)((2+\epsilon)/\epsilon)^\theta m_0+
       \theta((2+\epsilon)/\epsilon)^{1-\theta}m_1,                 \tag{4}
$$
where $m_i$ is the *full* true conditional target exit mass, with
its original time and receiving phases. The same estimate holds
for time-atom secants since the intermediate original measures also
lie between zero and $2Q$. Convolving or replacing the true receiving
phase by a convenient point is unnecessary for (4).

For a differentiable moving $\epsilon$ there is additionally the
exact contribution
$$
 \epsilon'\int Q\big[(1-\theta)(\widetilde P_1/\widetilde P_0)^\theta
              +\theta(\widetilde P_0/\widetilde P_1)^{1-\theta}\big].
\tag{5}
$$
Both powers in the bracket matter when the background is removed.
Weighted AM--GM bounds it below by one, and the two factors in (4)
bound it above. A frozen background gives a terminal affinity floor
at least $\epsilon$. Cross terms in an upper fine-face bound can have
size $\epsilon^\theta$ or $\epsilon^{1-\theta}$. Formula (4) by
itself cannot justify deletion of the background or dismissal of (5).
An explicit joint schedule or a signed subtraction paying these
terms, together with the coarse lower face, remains necessary.

Sources: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c;
TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49;
OTR29 v1 28004b5d430372115f827be856dee0fe159d54aa and its v2
random-threshold/positive-time non-simultaneity clarification; GTR29
v1 ea80aaf701aa8819c1ae91c52b792d6c55d5f1bc for comparison with
the independent free-phase broad displacement. The replacement paths
and the age-free one-slot domination in (1)--(4) are derived here.
