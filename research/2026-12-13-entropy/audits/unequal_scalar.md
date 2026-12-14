# Independent review of the unequal Gaussian scalar bound

**VERDICT NO_GAP_FOUND** in the scalar argument, including the submitted
finite certificate. The same left side in (5) is strictly below
$[1+2(s+2/11)]^2$ on $[7/25,1]$. This implies the proposed replacement
$[1+2(s+3/16)]^2$ on $[8/25,1]$. With [P] on the lower interval the
stronger sufficient condition is
$$
                 (s+2/11)(R-1)\le1,\qquad 0<s<1.
$$

## Scope and provenance

I worked from the local files under `research/2026-12-13-*`. I computed
each Git blob identifier as SHA-1 of the header and bytes. These match
the pinned versions where supplied.

| File suffix | Blob |
|---|---|
| entropy/audit_packet.md | `3af6ddc1c92c16749987fab417b0c39aa2cfd2ca` |
| entropy/proof/newlower.md | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| entropy/code/newlower.py | `13a8ed430e44bd122447b6c9d726d2bec70b776c` |
| entropy/code/newlower.txt | `3fec47da1317b1b11b40141d7885a4f1e3efcf5f` |
| [C] explicit/proof/covariance.tex | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| [P] explicit/proof/pairing.tex | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| explicit/code/verify_pairing.py | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| [O] characterization/proof/overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| explicit/proof/directional.tex | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| [T] thresholds/proof/thresholds.tex | `50b7746bb5cd83f07008a261c2822928fb35a93c` |

I checked the modifications from the covariance contact through strict
jump dissipation, including the inequalities, coefficient test, interval
arithmetic, endpoint convention and use of the small-order result. I read
[C] and [P], checked the input required by [C] §§4–5, and consulted [O]
Theorem 1, the directional argument §§6–7 and [T]'s critical-ratio
convention. The downstream occupation and PDE implications, and the
earlier small-order theorem, are inputs to this scalar review. I did not
independently reprove them or review the separate entropy argument.

## Reconstruction

At an interior maximum for a fixed rule, the perturbation
$C+yE_{22}/r_v^2$ is positive definite for $y>-1$ by the leading
minor and determinant. Dividing the perturbed objective by the maximum
gives $(1+y)^k H(y)\le1$. Equality and differentiation at zero give
$\mathbb E U=k$. Taking $y=-a$ already controls all polynomial moments.
Both factors $C_\pm$ are positive definite, and
$W_{C_-} W_{C_+}=W_C$. Moving one factor through the pairing commutes
with velocity translations, irrespective of the covariance tilt. The
multiplier stays with the source measure before smoothing. Positivity
gives the two-sided multiplier bound and both copies give the same
integral. The source norm squared is $H(-a)$. For the response the
factor is $e^{-aU}$ and the squared difference multiplier averages to
$$
 L(yU)=3/2-2e^{-yU}+e^{-4yU}/2.
$$
The mixed difference has average $-l(y)$. The Gaussian mixture has
density proportional to $r_v^{-2s}|w|^{-d-2s}$, giving the stated
power $r_v^{2s}$ on inversion. Absolute convergence follows, for example,
from the weighted Cauchy–Schwarz estimate below applied first on finite
subintervals.

With $d\nu=y^{-1-s}dy$, put $b_s=\Gamma(1-s)/s$. Then
$I=b_s\mathbb E U^s\ge B_0$ by comparison with the shape-$k$ Gamma law
in $1-H(y)$. Since $L(z)=2(1-e^{-z})-(1-e^{-4z})/2$, its first
integral is $A b_s U^s$. For the second use
$L(z)=-2(e^{-z}-1+z)+(e^{-4z}-1+4z)/2$. Two integrations by parts
give $b_s/(1+s)$ for the first compensated exponential at unit scale
against $z^{-2-s}dz$. The coefficient becomes
$-2+4^{1+s}/2=2(4^s-1)$, so the second integral is $F b_s U^{1+s}$.
All integrations here use $0<s<1$. The weighted squared response
integrates to $I(AJ+t_* FM)$, and the inverse-weighted source integrates
to $H(-a)t_*^{-s} B_0 E_0$. The mixed absolute value integrates to
$I+2\int P_a\,d\nu$. Squaring and dividing by $I^2$ proves (1).

The tangent to $e^{aU}$ at $h$ gives
$(1-ah)J+aM\le e^{-ah}$. Here $A\ge0$, $1-ah>0$ and $M\ge0$,
so discarding a negative coefficient of $M$ is valid in (2).
For (3), the Taylor step is valid even if the truncated first factor
is negative. First decrease $e^{au}$ to $T_8(au)$ with the exact
nonnegative first factor, then decrease the first factor with the
positive polynomial $T_8(au)$. The submitted binomial transform
has coefficient $\sum_{i\le j}p_i(11/10)^i\binom{50-i}{j-i}$
at degree $j$. This covers the closed right endpoint via its leading
coefficient. The large-$u$ branch follows from $u e^{-au}\le1/(ae)$.

Integrating (3) gives $D\le\bar D$ with the stated sign because
$H(5)\le6^{-k}$. Under the $U/k$ tilt, use Hölder on
$(Ue^{-aU})^s(e^{-aU})^{1-s}$ and the second tangent at $j$.
The logarithmic derivative of the resulting bound in $D$ is
$(sw-aD)/(D(w-aD))$, hence its maximum up to $\bar D$ occurs at
$D_*=\min(\bar D,sw/a)$. The conversion back to $M$ costs at most
$k\Gamma(k)/\Gamma(k+s)=kE_0/\Gamma(1+s)$, proving (4).

In the Euler product for $E_0$, the omitted fractions sum to at least
$sk\sum_{m\ge6}m^{-2}\ge sk/6$, so the omitted product is at most
$1/(1+sk/6)$. In $\log\Gamma(2-u)$ the coefficient of $u$ is
$\gamma_E-1$ and the higher coefficients are positive. The trapezoid
bound and $\log20<2.995733$ give $\gamma_E>0.577$. The quadratic
coefficient exceeds $0.3$ by the displayed sum and integral bound.
Thus $g_*$ is a valid majorant. All replacements preserve direction
since $A\ge0$ and the coefficient on $C_{**}$ is a positive part.

## Submitted calculation and a direct improvement

I reran `python3 -B research/2026-12-13-entropy/code/newlower.py`
under Python 3.9.6. The minimum transformed coefficient and the
minimum certified squared margin matched `newlower.txt`. The latter was
$20244987356276/10^{14}$ at cell $1816/2000$.
I checked the floor and ceiling multiplications, positive reciprocal
test, interval minimum and maximum, the two Horner recurrences and the
closed partition. The three stated remainders are below $10^{-14}$
by exact rational comparison. An interval extending slightly below
zero for $A$ at $s=1$ is harmless in the interval enclosure. This endpoint
is used only for the continuous majorant.

Even without a new partition, the loss on replacing $1/5$ by $3/16$
is at most $(1/40)(17/5+27/8)=0.169375$ on the whole submitted
interval. This leaves a certified squared margin at least
$0.03307487356276$. On $0<s\le3/10$ the difference
$(4-s)(s+3/16)-6s$ decreases to $3/800>0$, so [P] joins the improved
bound there. A switch at $8/25$ would leave a gap if [P] were used
alone below it. The submitted margin covers that transition. I also
reran `python3 -B research/2026-12-13-explicit/code/verify_pairing.py`
and recovered zero constant and positive coefficients 1 through 100.

## Independent calculation and the stronger bound

Run `python3 -B work/unequal_independent.py` from the workspace root.
The checker uses rational arithmetic and integer square roots. It
imports neither earlier script. For $0\le x\le1$ it encloses $e^{-x}$
between the degree 11 and 10 Taylor sums. Positive exponentials use
reciprocals. The degree 19 lower sum for $e^{2.995733}$ exceeds 20.
For (3) divide by $u^2$ on $(0,11/10]$. The right side becomes
$(27/10)\int_0^1(1-z)e^{-5uz}\,dz$, decreasing in $u$.
On intervals of width $1/250$ compare the left expression at the left
endpoint with the right expression at the right endpoint. Reducing
$5u$ by eight and raising the lower bound to the eighth power keeps
the Taylor argument in range. At zero the original (3) is equality.

For $x^y$, $0\le y\le1$, round $y$ to a multiple of $2^{-24}$ in
the direction increasing the power. Starting from 1 and consuming
numerator bits from least to most significant, multiply by $x$ for
a set bit and take an upper square root at every step. Each step maps
the previous exponent $b$ to $(b+\text{bit})/2$. Integer square root
after scaling by $2^{80}$ and flooring, then adding one and dividing
by $2^{40}$, is an upper bound. Monotonicity carries the rounding
direction through all steps.

For a cell $[L,H]$, $k$ decreases and $sk$ increases. In each factor
of $E_*$ use the smallest $sk$ and separately maximize both denominator
factors. Maximize the quadratic in $g_*$ at its clamped vertex.
The bound $\bar D$ increases with $k$ since
$(1-6^{-k})/k=\int_0^{\log 6}e^{-vk}\,dv$. Taking endpoint minima
with $sw/a$ gives lower and upper bounds $d_-,d_+$ for $D_*$. If
$V_+=(w_+-ad_-)/(1-aj)$, the code verifies $ad_+<w_-$ and
$0<d_-\le d_+\le V_+$. Consequently
$$
 D_*^s\left(\frac{w-aD_*}{1-aj}\right)^{1-s}
 \le d_+^L V_+^{1-L}.
$$
Also $F$ increases since $4^s((1+s)\log4-1)+1>0$, $A$ decreases,
$h$ increases weakly and $t_*$ decreases weakly with $t_*>1$.
The function $e^{-x}/(1-x)$ increases on $[0,1)$. These facts give
the two separate upper bounds in `upper_cost`, using the smallest
possible subtracted term before taking the positive part. The target
is evaluated at $L$. Bisection continues until the certified squared
margin on each closed interval reaches $10^{-4}$. The script checks
adjacent endpoints and coverage.

The run produced the following values.

| Quantity | Result |
|---|---:|
| Lower margin in (3) divided by $u^2$ on the small interval | $74185/10^8$ |
| Covered interval for (5) with $2/11$ | $[7/25,1]$ |
| Accepted intervals | 2274 |
| Maximum depth | 15 |
| Lower squared margin | $1016448/10^{10}$ |

The difference $(4-s)(s+2/11)-6s$ is decreasing and equals
$261/6875>0$ at $7/25$, so [P] covers the remaining orders.
For each fixed order in the upper interval, continuity in $k$ permits
$k<1/(4+4s)$ with strict slack. This gives
$\int P_a\,d\nu\le(s+2/11-\varepsilon_s)I$ and strict dissipation
also at equality of the new ratio bound. At $R=1$ the gain term
vanishes directly. The covariance objective and off-contact estimates
in [C] have not changed. The required phase exponent remains strictly
below one. With the cited downstream inputs this gives every order
for $R\le24/13$ and $R=2$ through $s=9/11$. Under [T] it yields
$R_c(d,s)>1+1/(s+2/11)$ and, by attainment when finite,
$R_*(d)>24/13$. No necessity or uniform exponent over varying orders
is asserted.
