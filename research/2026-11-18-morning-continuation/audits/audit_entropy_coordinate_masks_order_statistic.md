# Independent review of the coordinate-mask Brier square and the order-statistic trace

**Frozen item.** CMP29 v1, *Coordinate masks with the dominant path and the full order-statistic trace*, Git blob `a08be64df531fa139706f3460be8c7a4a0690bcf`. I checked PBS29 `208b71a3c871059dfeadddb36c26dec525af736c`, TKH29 v2 `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`, OTR29 v2 `5780e52b21a7af809adce18deb7db5d09d29389e`, and KBG29 `336340df57112d9f8a325ad88fac9104fffc021a`.

**Verdict.** Equations (2)–(6) hold for the stipulated independent original paths, the declared unconditional dominant path in each masked slot, and positive observation ages. Each previously failed status is charged at full probability and the actual triggering time law enters to power one. The elementary binomial observation concerns the true order statistic or an expressly quantified upper bound. A threshold arbitrarily close above the mean need not compensate every upper-bound multiplier.

## The physical square and the moving weights

Fix an age and \(\epsilon>0\). Given the true color, the independent dominant path recorded in slot \(d\in B\) is independent of the entire target stop and all other recorded paths. Its joint present law factors as \(p_d(y_d)\) times the other-slot law. Its original marked numerator, convolved with the same TKH observation, factors the same way with the \(w\)-weighted dominant numerator in place of \(p_d\). This also holds for the declared conservative fully masked component. Consequently
\[
 A_Y^{d,w}-A_x^{d,w}
   =t_d(A_{Y^{u,d}}^{d,w}-A_x^{d,w})
\]
at the actual receiving-output coordinate, with exactly the same deterministic horizon subtraction on both sides. A stopped whole mask contributes its genuine selected terminal measure; completing the full mask removes only its own sink. There is no jump of the observed path due to changing the analysis weights.

In the PBS square at any prior tilt, \(W=PUt_d(A_{Y^{u,d}}-A_x)\). The two densities in \(t_d\) are positive convolutions and their log changes under the single physical inner shift cost at most \(2L\eta\) in the ratio. Centering the two conditional mark coefficients by the same fixed-mark infimum gives \(|A_{Y^{u,d}}-A_x|\le R\) and \(|\delta(A_{Y^{u,d}}-A_x)|\le C R\eta\). The PBS small-shift comparison for \(PU\) now gives \(|\delta W|\le C R\eta PU t_d\). Its square divided by \(AP+A'P'\) has precisely the claimed \(t_d^2\). For the outer range, bound \(W\) and \(W'\) separately and apply weighted Cauchy. The primed integral translates to the same unprimed integral over full phase. All per-direction constants concern a single kernel factor. The remaining radial integral is \(C/h\).

Mellin integration has
\[
 \int e^{-\theta a}PU^2\,da
  =\tfrac12\theta(1-\theta)\frac{\pi}{\sin\pi\theta}
      x^{1-\theta}Y^\theta .
\]
The factor \(t_d^2\) is independent of \(a\), and each resulting covariance integral is nonnegative. This yields (2) with \(c=C R^2(1-\theta)/\ell\). The rare Euler gradient is \(\theta(x/Y)^{1-\theta}\le\theta\epsilon^{-k(1-\theta)}\) at each positive floor. OTR's true positive-time receipts have no deterministic atom, including possible continuous threshold hits. Initial thinning is part of the initial mass.

Write \(F=\int A\). Each mask contributes once to \(\sum_d(1-t_d)\) for each of its recorded dominant slots. Hence \(\epsilon F_\epsilon/\theta=\sum_d\int A(1-t_d)\). The subtracted term \(E=\epsilon^{k\theta}\) satisfies \(\epsilon E_\epsilon/\theta=kE\); this proves (3) exactly after \(t_d^2\le t_d\). Along the displayed schedule \(\epsilon'=-c\epsilon/h\). Its chain term cancels \(+c\epsilon J_\epsilon/h\) from (2)–(3), regardless of sign. The logarithmic derivative of \(N=(1+\epsilon)^{-k\theta}\) is \(+ck\theta\epsilon/[h(1+\epsilon)]\), yielding the coefficient \(-ck\theta/[h(1+\epsilon)]\) of \(NJ\). These statements are local on positive ages and remain valid as measure inequalities against the original true sink.

## Exact normalization of the receipt bound

Fix a trigger \(d\) and the actual set \(S\) of \(q-1\) other failed slots. Positive-time ties have zero probability by OTR's independent thresholds and atomless positive-time marginals. Set \(H=S\cup\{d\}\), \(O=[k]\setminus H\), and \(r=1-\theta\). By adding the stopped full-mask receipt to the upper bound, one may sum the masks before integrating. The resulting positive product measure has factors
\[
 \xi_d+\epsilon|\xi_d|p_d,\qquad
 b_j+\epsilon a_jp_j\ (j\in S),\qquad
 v_j=g_j+\epsilon m_jp_j\ (j\in O).
\]
Here \(\xi_d\) is the actual time-and-phase receipt, including overshoots. For the surviving denominator retain only all-good target tuples in the masks containing every \(H\) coordinate, and sum over all choices in \(O\). This gives (5) even when \(O=\varnothing\); completing the full mask dominates its own all-good term. Thus
\[
 (x/Y)^r\le\epsilon^{-qr}\prod_{j\in H}m_j^{-r}
                    \prod_{j\in O}(p_j/v_j)^r .
\]
The trigger integrates to \((1+\epsilon)|\xi_d|\) and each \(j\in S\) to \((1+\epsilon)a_j\), with no receiver-phase estimate. For \(j\in O\) the integral is \([(1+\epsilon)m_j]^\theta f_\theta(p_j,\bar v_j)\). The exponent of \(1+\epsilon\) after the Bernoulli normalization is \(q+(k-q)\theta-k\theta=qr\). These factors give exactly (6), with every \(a_j\) and \(|\xi_d|\) to power one. There is no residual factor counting all mask patterns.

For every fixed \(q\)-element set \(H\), continuity of each individual failure distribution function on positive times gives
\[
 \sum_{d\in H}\int_{(0,T]}\prod_{j\in H\setminus\{d\}}a_j(s)\,da_d(s)
 =\prod_{j\in H}a_j(T)-\prod_{j\in H}a_j(0).
\]
The first product is the probability that all these independent target slots have failed by \(T\). This proof allows singular-continuous marginals. If \(a_j\le C/K\), Hölder gives \(f_\theta(p_j,\bar v_j)\le1\); relative to the actual good factors, the omitted powers of the \(m_j\)'s cost at most \(\exp(C'k/K)\). The true receipt probability for a threshold a fixed proportion above the mean admits the usual independent Bernoulli tail bound. The cruder product-rule union bound is \(\binom{k}{q}(C/K)^q\le(eCk/(qK))^q\), which by itself gives exponential gain for, e.g., \(q>(1+\delta)eCk/K\). A net gain after the complement and \(((1+\epsilon)/\epsilon)^{qr}\) have been included requires its own constants. No such coarse-to-fine comparison or unrestricted Hölder result follows from CMP29 alone.
