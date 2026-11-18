# Polynomial first-mark window supply, genuine phase synchronization and quantitative native curvature

**QFS29 v1, 18 November 2026.** In \(d=1\) the same first-mark law in CFM29 supplies at least \(c h^{1+\delta}\) density in the two exact characteristic coordinates on *every* time window of length \(h\) in a fixed positive interior strip, with \(0<\delta<\sigma\) the SFB29 excess ball exponent. This yields two original stopped laws on the same grid time with \(c h^\delta\) coupled mass within the natural \(h\)-duration full phase scale. On a sharp classical family the signed spacetime actions from CFM29 are bounded below by \(c\alpha^{-1/\delta}\) after the fixed-\(\alpha\) classical limit.

## Fixed-tag lower bound uniform in time-window width

Use the existing actual even predictable rows, velocity characteristics and compact initial phase of CFM29 `300da3dc9fe8ce72a4d2d010201172e3b0152c86`. Normalize to a fixed physical strip with initial time zero. Fix \(I_0\Subset(0,H)\), bounded intervals \(K,J\) of positive length and reference time \(t_0\). Let \(Y_\tau=X_\tau-(\tau-t_0)V_\tau\), and put \(\gamma=1+1/\sigma\). One symmetric finite tag, one prior compact gate, and constants \(c,h_0>0\), all independent of \(h\), work for any interval \(I\subset I_0\) of length \(0<h\le h_0\):
\[
 P\{\tau\in I,\ G_{\tau-},\ (Y_\tau,V_\tau)\in E\}
             \ \ge\ c h^{1+\delta}|E|,\qquad E\subset K\times J.     \tag{1}
\]
The tag is followed from the common start until its first occurrence throughout the entire horizon. The probability is not restarted with each observation window.

First work for *every* possible survival row in \([\lambda/2,\Lambda]\), before selecting the finite tag. Fix \(v_f>\sup J+4\), and give a prospective receiving velocity \(v'\in J\) and characteristic center \(y_*\in K\). Write \(m\) for the midpoint of \(I\) and \(b=y_*+(m-t_0)v'\). The next argument is uniform in \(m,y_*,v'\).

1. In the unit Galilean chart centered at velocity \(v_f\), SFB29 `f59f3ef98ad76cebb2c74072f73eb5d89923dd6e`, (1), provides \(\delta=\sigma-\varepsilon\in(0,\sigma)\) and a fixed bound \(B\) for normalized initial \(|x|,|v|\le1\), time one and output position zero. Choose one *fixed* \(\ell>0\) with \(B\ell^{1/\sigma}<1/4\) and \(\ell<\operatorname{dist}(I_0,0)/2\). At time \(s=m-\ell\) there is a uniform positive probability that
\[
 |V_s-v_f|<\tfrac12\ell^{1/\sigma},\qquad
 |X_s-(b-\ell v_f)|<\tfrac12\ell^\gamma,
\]
with the past in a fixed compact. To verify this from any bounded initial state, use two proposed velocity increments at two times separated by fixed fractions of \(s\). Their sums produce the target velocity change and their distinct remaining-time-weighted sums the required position change after removing the initial ballistic shift. The two increments remain in a fixed compact uniformly for this bounded positive range of \(s\). Omit tiny increments and choose fixed tolerances to respect the two prescribed margins. PKE29 `f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525`, §1, proves a uniform true probability for one mark in each retained small window and uniformly small remaining motion, including for fully predictable rows through the finite exterior likelihood. Its argument is identical for any fixed bound on the two increments. The selected event also bounds the whole prior position and velocity. All costs here depend on \(\ell\) but not \(h\).

2. From the successful start at \(s\), use the actual conditional SFB estimate over length \(\ell\) in that centered moving chart. It gives probability at least \(c(h/\ell^\gamma)^{1+\delta}\ge c' h^{1+\delta}\) that \(|X_m-b|<h/16\) and \(\sup_{s\le t\le m}|V_t-v_f|\le B\ell^{1/\sigma}<1/4\). The radius is admissible by choosing \(h_0\) sufficiently small. The power and fixed cap come from the same true continuation. After \(m\) the conditional maximal estimate over time \(h/2\) keeps \(|V_t-V_m|<1/4\) with probability at least \(1-Ch\), at least \(1/2\) for this fixed choice of \(h_0\). Decrease \(h_0\) so \(h/2<\ell\). Thus on a single event of probability at least \(c'h^{1+\delta}\), all of \(I\) has \(V_t-v'>3\) and a fixed velocity upper bound. The continuous coordinate \(X_t-(t-t_0)v'\) is within \(h/16\) of \(y_*\) at the midpoint, and traverses \((y_*-h/4,y_*+h/4)\) entirely within \(I\). Its time occupation there dominates a fixed multiple of Lebesgue measure by the pathwise Lipschitz bound. No additional scale-dependent steering-jump rate has been spent.

3. All previous events fit one deterministic compact independent of \(h,m,y_*,v'\). Choose the finite symmetric first tag and gate of ACR29 `0814c0635459d5a4c966c81b67a8e61aff1ade2e` using this compact and \(J\). Its original first-tag identity has weight \(je^{-\rho t}\), uniformly positive on \(I_0\), times ordinary survival-law time integral and \(dv'\) on \(J\). For each fixed \(v'\) cover \(K\) by finitely many disjoint pieces of length at most \(h/2\) about centers \(y_*\in K\). Apply the one-piece crossing lower bound to each piece of the nonnegative test, then sum and integrate in \(v'\). The mass is summed on disjoint outputs, with no division by the number of pieces. This proves (1). The true initial/tagged law is fixed independently of \(I\) and the selected output; the target-dependent events only bound the integrals. Reflection gives the other kinetic orientation. On normalized compact initial history sets the same argument can start conditionally after a genuine earlier record.

## Original stopped laws synchronize at the succeeding mesh point

Partition an interval of fixed positive length inside \(I_0\) into equal windows \(I_n\) of length \(h\) (or choose a subinterval of such length times an integer). Use two original laws with their own copy of this one common tag and compact. Within each window couple the flat submeasures from (1) over the identical \((Y_\tau,V_\tau)=(y,v')\). The sum of the record couplings over disjoint windows has submarginals dominated by the original first-tag laws and mass at least \(c h^\delta\). The two selected times in each window may differ.

For each record pair extend its two original paths conditionally and independently from their own complete marked stopping histories to the deterministic right endpoint \(b_n\) of their common window. With a probability at least \(1/2\), uniformly conditionally on the two first records, both original velocities stay within \(A h^{1/\sigma}\) of their common \(v'\): the two failure probabilities sum to at most \(2C A^{-\sigma}\) by the true maximal bound. At \(b_n\) their velocities then differ by at most \(2A h^{1/\sigma}\); their positions both differ from \(y+(b_n-t_0)v'\) by at most \(A h^{1+1/\sigma}\). Hence their intrinsic full-phase distance is at most \(C h^{1/\sigma}\). The common mass of such **same physical time** paired true phases is at least \(c h^\delta\).

For each original marginal \(b_n\) is exactly the original first-tag time rounded up to its window edge; use terminal \(H\) if its tag is outside the prescribed windows. This is a genuine bounded stopping time since every completed qualifying-window event belongs to the filtration at its right endpoint. Each independently extended submarginal is still dominated by that original stopped law by disintegration and the tower property. Compact prehistories, true postvelocities and the successful short continuations stay inside a fixed slightly enlarged compact, which must lie inside the native comparison box before invoking that application. No coadapted pair of the independent first tags or pathwise common jump is required. OCC28 therefore pays each optional deficit on the original marginal. Its logarithmic small-\(\alpha\) phase approach cost is still multiplied by the power \(h^\delta\).

## A single bad receipt budget across the entire time grid

For the actual BSH28 sharp populations, choose thresholds \(\eta<\min(\delta_{\rm hinge},u_0,1-u_1)\) for fixed \(0<u_0<u_1<1\); here \(\delta_{\rm hinge}\) is the independently fixed hinge cap, not the exponent in (1). In each window let \(B_{i,n}\subset K\times J\) be phases with **no** own near-color witness on the characteristic in that window. All their original true records in that window are costly, with stopped own deficit at least \(\eta\). By (1) and optional sampling at the *same one first tag* for all disjoint windows,
\[
       c h^{1+\delta}\sum_{i,n}|B_{i,n}|
           \le \sum_i P_i\{\tau\in\cup_n I_n,\,
                                      D_i(\tau)\ge\eta\}
           \le (C_H\alpha+o_j(1))/\eta .                            \tag{2}
\]
This charges the total costly probability once, including both fixed original color masses in the constants. It does not charge that amount once per window. Each window outside its two bad sets gives at least \(u_1-u_0\) variation of the clipped raw value along its genuine characteristic. Summing before discarding phases therefore gives a lower bound on the integrated clipped variation by
\[
 (u_1-u_0)\big[N|K||J|-C_{\eta,H}(\alpha+o_j(1))h^{-1-\delta}\big].
\]
Choose the mesh so \(N\asymp h^{-1}\), \(h\asymp C_{\eta,H,K,J}\alpha^{1/\delta}\) with a sufficiently large fixed multiplier. For each fixed \(\alpha\) all windows, limits and time-gated events are fixed before \(j\to\infty\). For sufficiently small \(\alpha\) a fixed positive fraction of the leading \(N|K||J|\) remains. As in CFM29, each characteristic has absolute net clipped change at most \(u_1-u_0\) over the containing interval. Positive and negative action integrals thus separately gain the same order after subtracting a fixed constant.

In particular, with \(\mathcal C\) the fixed characteristic tube of CFM29, and sign chosen either way,
\[
 \liminf_{\alpha\downarrow0}\alpha^{1/\delta}\liminf_{j\to\infty}
  \int_{\mathcal C}1_{\{u_0<W_j<u_1\}}
     [(\partial_t+v\partial_x)W_j]_\pm\,dt\,dx\,dv>0.               \tag{3}
\]
The same bound holds with the sign-reversed paired curvature on any fixed range \(0<|w|<r\), and hence separately for either sign. These transfers use the original comparison equation and the uniform large-mark bound proved in CFM29. On the lower or upper active height strips the same lower bound holds for the corresponding two shifted SBR15 integrands with its fixed chosen auxiliary rates, against spacetime Lebesgue measure. Their original stopped sender budgets remain \(O(\alpha)\). These limits are conditional native sharp-family consequences; none identifies a same-time Lebesgue phase transition density or an unrestricted classical theorem.
