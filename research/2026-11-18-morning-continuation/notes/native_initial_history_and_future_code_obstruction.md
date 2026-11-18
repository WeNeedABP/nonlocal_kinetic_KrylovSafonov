# Initial-history prediction and future-code cost on a native strip

**FRC29 v2.** 18 November 2026. The result gives a necessary condition for persistent bit separation. A reference coefficient may use all information available at the beginning of the strip. A code from its future pays its actual conditional information.

## The two costs

Work separately under each original conditional bit law $P_i$, $i=0,1$, on $[s_0,T]$. Assume the pure-jump kinetic conventions of RKT29 v2, including zero continuous velocity covariance, zero symmetric drift and an even predictable mark multiplier $q_s(w)\in[\lambda,\Lambda]$. Set $H=T-s_0$ and $\nu(dw)=|w|^{-d-\sigma}dw$. One may first select and normalize by an event at $s_0$ of positive probability, retaining that selection's source and fidelity hypotheses.

Let $J$ be standard Borel initial information, including the starting phase, for which regular conditional path laws preserve the original characteristics. It may be the complete initial natural history. Let $C$ be a finite code of the path through $T$, possibly randomized with independent auxiliary noise. For each bit, initial record $j$ and code $c$, select a deterministic measurable even row $a_{i,j,c}(s,w)\in[\lambda,\Lambda]$, jointly measurably in the records. Let
$$
 {\cal E}_i={\mathbb E}_i\int_{s_0}^T\!\int
 \min(1,|w|^2/(T-s)^{2/\sigma})
 |q_s(w)-a_{i,J,C}(s,w)|^2\,\nu(dw)\,ds,\qquad
 {\cal I}_i=I_i(C;\mathcal F_T\mid J).                              \tag{1}
$$
Here $\mathcal F_T$ is the original path filtration, including all variables governing its characteristics, excluding any independent coding noise. For a deterministic code $\mathcal I_i=H_i(C\mid J)$. A code known from $J$ has no cost regardless of its number of values. If an initially revealed tag is missing from $J$, adjoin it first, subject to the stated conditional-characteristics premise.

For given $i,j,c$ start the genuine independent-increment kinetic process with mark row $a_{i,j,c}$ at the same initial phase. Write $\rho_{i,T}$ for the mixture of its endpoints under the actual initial/code distribution, and $\mu_{i,T}$ for the ordinary true endpoint. Then
$$
       \|\mu_{i,T}-\rho_{i,T}\|_{\rm TV}
                             \le C\sqrt{{\cal E}_i+{\cal I}_i}.       \tag{2}
$$
TV is the supremum of the difference on events for probability measures. A frozen initial code also gives (2) directly by RKT29 and Pinsker. Future conditioning in (2) is not assigned an even physical row.

## Accounting for the conditioning

Fix $i,j$ and a code with $p_c=P_i(C=c\mid J=j)>0$. Its path law $Q_c$ relative to the ordinary conditional initial law $P_j$ has terminal density $D_T=P_i(C=c\mid\mathcal F_T,J=j)/p_c\le1/p_c$. The density martingale's directed CHB29 correction has predictable likelihood $Y_c(s,w)$. Its physical mark entropy satisfies
$$
 e_c={\mathbb E}_{P_j}\int D_{s-}q_s(w)\Phi(Y_c)\,\nu(dw)\,ds
                  \le {\mathbb E}_{P_j}D_T\log D_T=D(Q_c\Vert P_j),
 \qquad \Phi(r)=r\log r-r+1.                                         \tag{3}
$$
This is CHB's convex martingale jump remainder and conditional Jensen. Its localization at zero pre-density applies to this bounded terminal density as well. Summation with $p_c$ and averaging over $J$ gives at most $\mathcal I_i$ by the conditional mutual information identity.

Use the TKH29 observation along the horizon $T$. Write $x$ for the current positive-floor conditioned output, $y$ for its prescribed-row comparison, $P=x+y$, $u=y/P$, $U=u(1-u)$ and $\mathcal B=\int PU$. In the reference part of the $Q_c$ equation, keep its actual original even $q_s$ and center by $a_{i,j,c}$. The comparison's centered row is zero. If $M$ is the $Q_c$-conditional expectation of $|q_s(w)-a_{i,j,c}(s,w)|$ given the observed output, RKT29's inner and outer estimates bound the paired-square negative term by the integral of
$$
 C\min(1,|w|^2/(T-s)^{2/\sigma})\,P U^2 M^2 .
$$
Since $P U^2=x u^2(1-u)\le x$, Jensen pays this by the true conditioned sender's squared error in (1). Keep the positive $\ell/2$ Brier production from PBS29. The directed likelihood correction uses the first-coordinate slope $u^2$, with $|\delta(u^2)|\le2|\delta u|$. CHB's inequality $2|\delta u||Y_c-1|\le\kappa|\delta u|^2+C_\kappa\Phi(Y_c)$ absorbs the squared term in that retained production; the other term costs $C e_c$. Actual physical receptions and the drift correction stay in the directed formula.

The conditional initial states and observations agree, giving initial $\mathcal B=1/2$. As the observation floor vanishes, upper semicontinuity of the harmonic overlap carries the lower bound to the actual endpoint, as in TRA29. For two probabilities $\int (x-y)^2/(x+y)=4(1/2-\mathcal B)$ and Cauchy gives $\mathrm{TV}(x,y)\le\sqrt{2(1/2-\mathcal B)}$, also for measures via domination by their sum. Hence the squared component TV costs at most a constant times the sum of its conditional squared-error integral and $e_c$. Jensen and convexity of TV under mixing give (2).

## What persistent bit decoding costs

Suppose the starts of both colors lie in a common fixed compact in the kinetic units $H^{1/\sigma}$ in velocity and $H^{1+1/\sigma}$ in position after the common free shear and recentering. Every conditional deterministic comparison endpoint has density bounded below by a fixed positive constant on one common unit output ball in the normalized coordinates. Indeed its deterministic time/mark row contains TKH29's independent tapered kinetic component with amplitude less than $\lambda$. The remainder has bounded upper multiplier and uniform probability in a fixed larger normalized compact by the symmetric jump split and velocity maximal estimate; its flight integral has the corresponding spatial bound. The TKH density has positive minimum on translates of the output ball by this compact. This is uniform over the initial code, its row, and its cardinality.

There is also a projected version. It is enough that the deterministic starting forecasts $X_{s_0}\pm H V_{s_0}$ lie in one fixed $H^{1+1/\sigma}$-scale ball when only spatial endpoint overlap is required. The increments of the remaining homogeneous motion still have the same uniform tightness. Use the positive TKH position marginal, obtained for instance by integrating its phase density over a fixed velocity ball of increment variables. No independent bound on the initial velocities is needed for this conclusion.

Thus the two actual baseline mixtures share at least $b_*>0$ mass in the applicable phase or spatial projection. Let one measurable terminal decoder for the original bit have error $e_i$ under each true law, using only the position in the projected version. Its two decision regions imply that the true endpoint common mass is at most $e_0+e_1$. Common mass of probabilities is $1-\mathrm{TV}$. The triangle inequality, (2), and contraction under projection give
$$
 \sum_{i=0}^1({\cal E}_i+{\cal I}_i)
                        \ge c\,[b_*-e_0-e_1]_+^2 .                  \tag{4}
$$
In particular, different deterministic rows in each original color, or arbitrarily many different rows previewed in the initial phase, cannot explain a well-decoded endpoint at small error in (1). A future code is charged only for information beyond the starting record.

With no future code and a jointly measurable choice, take $a_{i,J}(s,w)=\mathbb E_i[q_s(w)\mid J]$. At each mark (1) then charges the least quadratic prediction error, the expected conditional variance given that initial record. If the normalized compact and decoder error hypotheses hold uniformly for $T\in[s_0+H/2,s_0+H]$ with $e_0+e_1\le b_*/2$, use **the same** predictor over the band. Integrating (4) and then the weight as in RKT29 (4) gives
$$
 \sum_i \mathbb E_i\int_{s_0}^{s_0+H}\!\int
 \min(H,|w|^\sigma)\,|q_s(w)-a_{i,J}(s,w)|^2\,\nu(dw)\,ds
                                                    \ge c_* H.       \tag{5}
$$
The constants in (4)--(5) have the original structural and normalized compact dependencies. A code chosen separately for each future $T$ cannot be held fixed in this Fubini passage without additional information.

The original sharp family supplies macroscopically accurate phase decoding when its own source-compact and fidelity premises are invoked. For the forecast-only version the particular spatial error must itself be justified, including for any selected population. Arbitrary measurable feedback may carry substantial or infinite unexplained variance in (1). No upper bound contradicting (4) on the full target class is proved here.

Sources: PBS29 208b71a3c871059dfeadddb36c26dec525af736c; TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e; RKT29 v2 e658cf414df86900256b3e6c967cc0ed38f0e57e; CHB29 v1 9b98e47240abd426029b7097b24ac028823cd1d3 and its independent review 27c300154318fce8a2e5c012e13bdcabb0a04b2e.
