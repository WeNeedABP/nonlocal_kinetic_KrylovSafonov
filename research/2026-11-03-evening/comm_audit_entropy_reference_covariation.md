# Independent audit: entropy-weighted original/reference covariation

Date: 2026-11-03. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

Audited exact source:

- `defect_entropy_reference_covariation.md` (ERC), Git blob
  `3c65c685dbe01af88bb7e1f2a88f34154569e7af`.
- Its entropy/moving-cutoff prerequisite
  `defect_entropy_moving_cutoff_residual.md` (EMR), Git blob
  `badd6e46f0e7380cf14d952d7efcbc87311aee0f`.

I independently reconstructed the entropy, finite-rate receiving-mass
bootstrap, age exponents, all-order optimization and signed product
identity. I previously read and audited the exact PSC and MRP
dependencies cited by these files. The conclusions below concern the
actual original laws, with their original receiving states and continuous
finite-variation source.

## 1. Entropy and moving cutoff prerequisite

For either wrong-color process `C`, let `M=m+S`, where
`m=E C_0` and `S=E TV(A)`. The true martingale decomposition gives
`sup_t E C_t <= M`. The convex function in EMR satisfies
`Phi''_delta(r)=1/(r+delta)`, and Taylor's integral formula gives

\[
 B_\delta(C,C')\ge
 { |C'-C|^2\over2(\delta+\max(C,C'))}
 \ge { |C'-C|^2\over2(\delta+C+C')}.
\]

The expected convex product formula retains its nonnegative continuous
martingale contribution. The continuous source contributes only its
ordinary Stieltjes integral, whose absolute expectation is at most
`S log(1+1/delta)`. Since `Phi_delta>=0` and
`Phi_delta(r)<=r log(1+1/delta)`, this proves EMR8 with
`D_delta <= 2(m+2S) log(1+1/delta)`.

On a deterministic finite-intensity mark region of upper intensity `A_E`,
the original absolute receiving work `B_E` is finite first, because
`|C'-C|<=1`. Weighted Cauchy--Schwarz and
`C'<=C+|C'-C|` then give

\[
 B_E^2\le D_\delta\{(2M+\delta)A_E+B_E\},
 \qquad
 B_E\le D_\delta+
       \sqrt{D_\delta(2M+\delta)A_E}.
\]

This argument uses only the actual source expectation and upper row
bound; it does not replace a receiving occupation by a departure
occupation. With
`r_alpha(h)=rho h^((2-alpha)/(2 sigma))`, the coarse intensity is
`C rho^(-sigma)/alpha`. Taking `delta=alpha` recovers exactly

\[
 B_E\le C\{\alpha L_\alpha+
       \rho^{-\sigma/2}\sqrt{\alpha L_\alpha}\}.
\]

The same moving radius gives the fine generator exponent
`-1+alpha/2`, so EMR's full-horizon absolute generator integrability
holds for every fixed positive alpha and rho, including sigma at or
above one. Its subsequent *vanishing generator-error optimization* is
correctly restricted to sigma below one. The radius can exceed the usual
reference smoothing scale near the terminal time: the global second
derivative bound still implies the Taylor estimate on the entire ball.

## 2. Mixed receiving work and its all-order exponent

The coarse mixed product is at most the preceding `B_E`, since
`|Delta u|<=1`. For the fine product, the exact current-phase derivative
bound `|D_v u|<=C h^((alpha-1)/sigma)` gives

\[
\begin{split}
 2(\alpha-1)/\sigma
  +(2-\sigma)(2-\alpha)/(2\sigma)
       &=-1+\alpha/\sigma+\alpha/2,\\
 E\int\!\int_{|w|<r_\alpha(h)}|\Delta_wu|^2 k\,d\nu dt
       &\le C\rho^{2-\sigma}/\alpha.
\end{split}
\]

The true original full jump energy of `c` is `O(alpha)`. Applying
Cauchy--Schwarz on that same law, clock and mark compensator therefore
gives the fine mixed bound `C rho^(1-sigma/2)`.
Balancing it against the coarse term uses
`rho=sqrt(alpha L_alpha)`. Both are then
`C(alpha L_alpha)^((2-sigma)/4)`. The remaining `alpha L_alpha` is smaller.
The exponent is positive for every fixed `0<sigma<2`, exactly as ERC6
states. No estimate for the entire original-law bracket of `u` follows
from this mixed estimate.

## 3. Terminal product and signed label replacement

For each fixed positive alpha, EMR's splitting also makes the full
original-law generator drift of `u` integrable. Its reference terminal
continuation converges to the bounded continuous terminal payoff along
the actual phase law. The fine estimate above and the finite coarse
intensity supply, if desired, finite full expected jump bracket of `u`
for this fixed alpha; no uniform smallness is required for admissibility.

On every pre-terminal compact time interval, smooth `u(t,X_t,V_t)` has
no continuous martingale part because the velocity covariance has no
continuous part and the position has finite variation. Thus the possible
continuous martingale part of clipped `c` contributes no cross bracket.
The jump cross bracket is the literal product
`Delta c Delta u`; ERC6 supplies its absolute full-horizon integrability.
The continuous source contributes no jump cross term.

Applying the stopped product formula and passing to the terminal limit
therefore gives, with `G=(L_k-L_a)u` and terminal `f=c(1,.)`,

\[
\begin{split}
 E_i\int(i-c)G\,dt
 &=E_i[(i-f)f]-E_i[(i-c_0)u_0]
   +E_i\int u\,dB\\
 &\qquad+E_i\int\!\int\Delta_wc\,\Delta_wu\,k\,d\nu dt.
\end{split}
\]

The signs, the true terminal receiving value, and the continuous BV
source term are all correct. The first three terms have size `O(alpha)`;
the last has the mixed bound above. This proves ERC9 as a **signed
expected drift identity**, not a bound for its absolute integrand.

For a balanced retained-label mixture,
`2 E integral (2I-1)G = d_1-d_0`. Replacing `I` by `c` changes this by
`4 E integral (I-c)G`, which is small by the branch estimates. This is
exactly ERC10, with its factor two and sign unchanged.

## 4. Scope of the receipt

The weighted generator defect involving `2c-1` is not paid. Its product
identity contains initial and terminal boundary terms of order one and
can reproduce the original comparison. This audit supplies no common
occupation estimate, row identification, reference terminal fidelity or
unrestricted kinetic Holder estimate. ERC's stated unresolved gate is
preserved.
