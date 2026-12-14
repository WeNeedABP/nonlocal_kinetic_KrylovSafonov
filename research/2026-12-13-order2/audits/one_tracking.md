# Independent review of one-dimensional pulse tracking

**Verdict — NO_GAP_FOUND in the limited scope below, version 2.** This is a written mathematical review. It does not certify the theorem.

I checked the exact target at the end of `checkpoint.md` against the text in `research/2026-12-13-order2/audit_packet.md`. My first reading covered `work/one_start.tex`, Git blob `c49a82527829aaaaeaccf31480622ce871ff4434`. I compared all changes and checked `work/one_start_v2.tex`, Git blob `f413ff1f7a1d8bd3ab85b7f9e70f04adc5cae904` (18,959 bytes, SHA-256 `48ac3aa95f32afb9fec6b6c6aff0e0ff5af89e0bbc47c05299ad567cae3aa4ca`). All line numbers refer to version 2.

The first fragment left the mode selection rule unstated, so that version alone did not specify the proposal law. Version 2 supplies the rule and separates the design from future driver information. It also resolves the ambiguity between the stopped sums called $M$ and $Z$ and removes a blank paragraph inside a display. The conclusion here covers the numerical inequalities, grid and pulse construction, predictable intensity, second moment, small disturbances, flags, clean tracking and individual fixed-list test probabilities through line 433. The error estimate called `risk` is a goal in this fragment. List construction, costs of exceptional histories, selection of a design, conversion to classical solutions and dimension transfer remain outside this review.

## Parameters, grids and endpoints

For $100\le P\le P_+$ the four relevant expressions are
$$
 (1+z)\frac{16.5}{2P+0.14},\qquad
 (1+z)\frac{P+8.32}{2P+0.14},\qquad
 (1+z)\frac{2P}{2P+0.14},\qquad
 (1+z)\frac{P/2-14.27}{2P+0.14}.
$$
The first two decrease and the last two increase in $P$. At $P=100$ the first two are below $0.083$ and $0.542$, and the fourth exceeds $0.178$. For the third, $2P_+z<0.14$ follows from $z<1/(100M)$ and the chosen $A_0$. Thus the extreme order $s=1/200$ is included. Throughout, $q-a=0.01$, $2q-2P=-0.34$, $b^{1/2}\le K<2b^{1/2}$ and $b^{3/4}\le H\le6b^{3/4}$. Both $L$ and $F$ exceed $P_+$ by ample margins. The concentration argument uses fixed $0<\eta<1$ before taking $b$ sufficiently large. None of these bounds needs $b$ to grow with $n$.

For the shifts in lines 152–171 each coarser grid has one residue of starts modulo $\tau_j$. The new uniform shift covers exactly $H$ periods, so the union of the excluded fractions is at most $2Lb^{-3}$ for each successive choice. This proves the claimed lower bound for joint separation. Independence of the discrete index and continuous age follows by division of a uniform phase modulo $H\tau_j$ by $\tau_j$. The independent law applies before conditioning. At $t\ge b^{-\eta n}$ omission requires $j<\eta n+\log_b H$, and on retained levels the current block starts at or after zero. This argument includes $t=1$. At a fixed deterministic observation time boundary coincidences are null even after conditioning on separation. Full windows can be generated beyond the time horizon for the flags. Tracking only uses the observed portion through $t$ and completed slots.

## Adaptation, jump law and flags

* The revised switch uses actual coarser jumps already observed at cell start. A jump precisely at such a start has probability zero conditional on the grids. Once a switch is made, no later line pulse in this block can require a missing reset. In a normal prefix with failed pulses the stipulated fallback targets make requests defined. Clipping bounds even those requests.
* The first window begins at the cell start and successive windows are strictly ordered and disjoint since $b^{-G_{p+1}}<b^{-G_p}/2$. Clock activity through the first arrival is predictable using the count strictly before the time in question. An empty window is known at its end, before the next window. Pulse stopping therefore uses no future sign or clock information. Predictability of the request follows from continuity of $X$, the use of $V_{s-}$ and Borel nearest rounding. The array can be sampled in advance for estimates while kept hidden from this filtration. For fixed $b,n$ the forward construction uses finitely many candidate windows on the horizon and can interlace their rings with the independent background.
* Given the past, a request clipped to $y_c$ gives the mark density $[g_{\rho_j}(w-y_c)+g_{\rho_j}(w+y_c)]/2$, with $g_{\rho_j}$ even. The rate on a live window is $400(\log b)b^{G_p}b^j$. For fixed $b$ the maximum over $p\le2m$ is finite, uniformly in $j,n$. Each density is at most $C/\rho_j$ and supported in $|w|\le3r_j<1$. The sum over $j\le n$ with $3r_j\ge|w|$ is bounded by $C(b)$ times its largest geometric term $r_j^{-1-\sigma}$, giving both pointwise bounds in lines 139–142. The integrated rate is at most $C(b)b^n$. The compensated background is separate from this finite pulse density. The predictable squared-jump integral is at most $2\lambda/(2-\sigma)+C(b)\sum_{j\ge1}b^{(1-2P)j}$. Centering and the $L^2$ martingale maximal inequality give the stated supremum bound independently of the start.
* In each full window the conditional law of the potential time is the same under either value of the empty indicator. The replacement draws are independent. Given grids and potential times, independence of empty indicators and signs survives across levels. With $m=\lceil40\log b\rceil>4\log_2 b+1$, each sign array has probability at most $2^{-\lfloor4\log_2 b\rfloor-1}\le b^{-4}$ of being flagged, and each empty indicator has probability $b^{-200}$. The union over $2H$ arrays and $2Hm$ windows proves the flag estimate. Counting unused and future arrays avoids selection by an adaptive history. The martingale argument below only conditions on the design.

## Small disturbances

The main challenge is simultaneous control when one jump contributes to many stopped martingales and the modes depend on previous jumps.

1. Charge all possible recovery and reset windows deterministically. There are $O((\log b)^2)$ used rings at most in these pulses per block. All possible weak pulses together cost $O(Hb^{-16}\log b)$ in squared units of $r_i$. For every possible line pulse use the independent array bound
   $$
     U=2\sum_{p=0}^{m-1}\mathbf1_{\{\text{first }p\text{ signs negative}\}}
           \min(1,4^p b^{-2a})+2m b^{-2F}.
   $$
   This dominates the cost even if the pulse was skipped, interrupted by an empty window, or truncated. Splitting the expectation at $\lfloor a\log_2 b\rfloor$ and extending the series to infinity gives $\mathbb EU\le Cb^{-a}$ and $U\le C\log b$. Charging every possible line array restores independence of these upper bounds despite adaptive mode selection. The resulting block bound has the two sizes claimed in lines 278–287.

2. Fix the selected cells and signs before observing the drivers. The stopped signed sum $Z$ has simultaneous coefficients at a jump. The time gates through the stopping jump are predictable, and background mark eligibility is even in $w$. The conditional jump law of $Z$ is symmetric. The drift of the localized exponential divided by its pre-jump value pairs the two signs into $e^{-u^2y^2/2}\cosh(uy)-1\le0$. The linear compensation terms cancel. The paired remainder is $O_u(y^2)$ near zero. At fixed $n,b$ there is finite integrated squared intensity and no continuous martingale part. Localization and Fatou thus give line 297 with the actual optional sum of squared jumps.

3. The eligible absolute coefficients $b^q/r_j$ grow by at least $b^P$, so squaring their sum costs at most $(1-b^{-P})^{-2}$ times the sum of squares. Drop the stopping gates for an upper bound. Each level $i=j+p$ has at most $2+b^p/H$ blocks meeting the selected cell. The expectation per selected cell for pulses is bounded by
   $$
     C(\log b)^2 b^{2q-2P}(1+b/H)\le C(\log b)^2 b^{-0.09}.
   $$
   When an array from level $i$ is counted for more than one selected level, its combined coefficient is bounded by $C\sum_{j<i}b^{2q-2P(i-j)}\le Cb^{-0.34}$. Its total random contribution is therefore at most $C(\log b)b^{-0.34}$. The deterministic charges need no such maximum.

4. The corresponding background expectation per selected cell is
   $$
   \frac{2\lambda}{2-\sigma}\,\tau_j b^{2q}r_j^{-2}r_{j+1}^{2-\sigma}
      =\frac{2\lambda}{2-\sigma} b^{2q-2P+1}.
   $$
   The $+1$ is necessary and is absorbed by the specified $\lambda$. The largest eligible weight times $|w|$ is at most $b^{q-P}$, so the combined squared contribution of any one mark is $O(b^{-0.34})$. After all these replacements the Poisson upper bound has deterministic integrand conditional on the design and is independent of the array bounds. With $u=C_1\log b$, each individual random exponent tends to zero, and $u^2$ times the sum of all expectations is $o_b(1)N$ uniformly in $n$. The independent product and Poisson exponential formulas now give line 325.

5. Cauchy–Schwarz applied to $e^{u Z_1/2}$ gives an expectation at most $\exp(o_b(1)N)$ by the two exponential bounds. On the indicated exits $Z_1\ge N$, even if different components exit at different times. Multiplying by $2^n(2H)^N$ gives exponent in base $b$ at most
   $$
     n\log_b2+N(3/4+\log_b12-C_1/2+o_b(1))<-3n
   $$
   for $C_1>20/\eta$ and large enough $b$, since $N=\lceil\eta n\rceil\ge\eta n$. If a subinterval violates the factor-two bound then at least one of its endpoint prefixes exceeds the factor-one bound. Thus a violation on too many levels is included in this union. The estimate is for each fixed $t$, uniformly in that choice.

## Clean tracking and prices of individual tests

For a fixed boundary $t'$ let $Y_s=X_s+(t'-s)V_s$. Integration by parts on a cell subinterval with the disturbance velocity measured from its left endpoint bounds $\int (t'-s)\,dV_s^{\rm small}$ by the supremum of that increment times the sum of the terminal distance and subinterval length. This gives $Cb^{-q}\ell_j$ locally, and summation over $O(f)$ cells at distance $O(f\tau_j)$ gives $Cf^2b^{-q}\ell_j$. Here $\sigma<1$ even permits the finite variation calculation for the symmetric background. The total jitter per cell is at most $2m b^{-F}r_j$.

* Weak nearest rounding requires at most $b^{-8}r_j/[2(1-\zeta)]$. The plus fixes the right forecast up to jitter, with no later own pulse that cell. When the preceding cell had a successful weak pulse, its right boundary is the current left boundary. Own marks in the current slot change this backward forecast by at most $6m\zeta\ell_j$. This argument requires only local cleanliness for those two pulses and their intervening times. No left test is obtained from an arbitrary entering position.
* At $f=K$ nearest rounding at **every** ring costs at most $Kr_j/[2(K-\zeta)]$, regardless of past negatives. In subsequent dyadic steps the weak jumps over $O(f)$ cells cost $O(f^2m b^{-8}\ell_j)$ in forecast units. For nearest rounding a negative doubles the distance to the previously chosen point at worst, before jitter, and fresh rounding can only improve that distance. Through $p$ negatives, normalized by $2^p$, successive disturbance and jitter errors sum with geometric weights. Since $2^p\le b^4$ in unflagged arrays and the duration is at least $(f-\zeta)\tau_j$, the request divided by $r_j$ is at most $Cb^4 f(b^{-q}+m b^{-8})=o_b(1)$ for all subsequent dyadic $f\le K/2$. This excludes a first clipping. At $f=1$ there is no trailing weak pulse and the error at $v_0$ is $O(b^{-q}\ell_j)$.
* Velocity nearest rounding always costs at most $r_j/2$. Before its successful reset ring the velocity relative to the final $V_*$ is bounded by the sum of the slot changes and the error just after success. This yields $O(m\zeta\ell_j)$ integrated error without an absolute bound on the incoming velocity. After the reset the errors in velocity and position are $O(b^{-q}r_j)$ and $O(b^{-q}\ell_j)$ through the next boundary.
* In the line induction choose the boundary position constant first. At a successful ring the right forecast is exact up to jitter, so the new boundary position bound depends only on the remaining disturbances and jitter. During the slot, absolute caps and an entering velocity error at most $r_j$ change the position error by $O((m+1)\zeta\ell_j)$. The velocity error immediately after success is the negative current position error divided by the remaining duration, plus jitter. Hence one fixed velocity constant then suffices, without growth over the $H$ cells. To justify success, a first potential clipping after $p$ negatives must have request at most $C2^pb^{-q}r_j$ from the entering bounds and geometrically weighted intermediate errors. Both $Cb^{4-q}<1$ and $Cb^{a-q}<1$ hold for large $b$. This closes the induction including the final cell. These estimates concern completed slots, with no assertion through a disruptive coarser jump.
* For a fixed corrected observation independent of the other offsets, the full test costs at most $(2\theta)(2\theta/K)\le4b^{-T}$, testing $D$ first. The two weak phases have joint uniform law since the displayed integer matrix has determinant one, giving $(2b^8\theta)^2=4b^{-T_w}$. The single tests cost $2b^8\theta$ or $2\theta/K$, both at most $2b^{-T_1}$. In a clean normal cell with $h\ge K$ after the slot, the velocity test recovers the actual $V_*$ uniquely for large $b$. Subtraction of $(t-v_0)V_*$ introduces no factor $H$ in the position error. Across levels the product bound is for a fixed choice of tests and list under the stated conditioning. It does not price maximization over lists.
