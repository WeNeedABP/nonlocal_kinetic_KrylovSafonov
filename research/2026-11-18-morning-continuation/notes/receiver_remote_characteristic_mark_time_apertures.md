# The exact short-window price of a remote common characteristic mark

**CFP29 v1, 18 November 2026.** Two original starts separated in space can receive the same characteristic coordinate and the same velocity at different honest first-mark times. For short windows and preflights that preserve their spatial separation, summing over every remote receiving velocity gives a sharp logarithmic moment of order \(H^{1+\sigma}(1+|\log H|)\). The lower result uses one fixed finite tag from the start, including every dyadic precision. This does not bound a genuine spatially bridging path with an arbitrarily small time difference.

Take the convention \(X'=V\), original bounded increment-even rows in \([\lambda,\Lambda]\), and two deterministic initial phases in a compact set. Put \(D=|x^1_0-x^0_0|\in[d_*,D_*]\), \(d_*>0\). A receiving event at time \(\tau_i\in(0,H]\) carries its true postvelocity \(c_i\) and its free intercept \(b_i=X^i_{\tau_i}-\tau_i c_i\). A joining of the two original path marginals may use any history. A marked pair selection must be a sublaw of actual recorded jumps on each margin. The estimates also apply to many-to-many subcouplings dominated by the respective genuine intensity measures.

## 1. All gated receiving speeds, with an upper bound in every dimension

On the retained records suppose \(\sup_{s<\tau_i}|V^i_s|\le D/(8H)\) for both paths and \((b_0,c_0)=(b_1,c_1)=(b,c)\). Then
\[
 \tfrac34D\ \le |X^1_{\tau_1}-X^0_{\tau_0}|
             = |c|\,|\tau_1-\tau_0|\ \le\tfrac54D.                 \tag{1}
\]
Position has no jump even when the endpoint mark is large. Thus for \(0<h\le H\) the event \(|\tau_1-\tau_0|\le h\) requires \(|c|\ge3D/(4h)\) and a true landing mark of size \(|w|\ge5D/(8h)\) on each side. The whole original compensator on either margin gives
\[
 \operatorname{mass}\{|\tau_1-\tau_0|\le h,\ \text{gated common record}\}
                               \le C H h^\sigma.                    \tag{2}
\]
No independence between the two margins is needed. Likewise the mass-weighted integral of \(1+\log^+(1/|\tau_1-\tau_0|)\) over the entire gated common record is at most
\[
 C H\int_{|w|\ge c_*/H}\big(1+\log(2+|w|)\big)|w|^{-d-\sigma}dw
                         \le C' H^{1+\sigma}(1+|\log H|),            \tag{3}
\]
since \(|c|\le C|w|\) there. A truncated logarithm or the log of the intrinsic time distance changes only the upper constant. The estimate holds for the union of all possible dyadic speeds and all admissible time differences, not merely for a chosen velocity band.

## 2. One genuine tag attains the power at all precisions in \(d=1\)

After swapping the two sources or a spatial reflection suppose \(x^1_0=x^0_0+D\). Label one common density \(j(w)=j_*(1+|w|)^{-1-\sigma}\,dw\) in each original law, with \(j_*>0\) small enough that the residual row after removing this density still has lower multiplier \(\lambda/2\). Set \(\rho_j=\int j\). Each marginal record uses its first tag, followed from the start, or a distinguished unsuccessful outcome if there is no such tag by \(H\). It may stop at that record. As in CFM29, its receiving intensity at time \(s\) against the no-prior-tag law equals \(e^{-\rho_js} j(c-V_{s-})\,dc\,ds\). Equivalently this law is the deterministic-rate no-tag suppression with all its residual jumps preserved. A no-tag survival process can be taken on the whole interval because the conditional future survival probability is \(e^{-\rho_j(H-s)}\). The argument below restricts entire residual histories to a measurable good event only for a lower bound.

Choose fixed \(V_*>1+\max_i|v^i_0|\). The original upper stable maximal estimate on each actual survival row gives probability \(1-O(H)\) to \(\sup_{s\le H}|V^i_s|\le V_*\). Take \(H_0\) small so this probability is at least \(1/2\), \(V_*H\le D/8\), and the far speeds below exceed \(2V_*\). For each \(c\ge 8D/H\) consider
\[
                  x^0_0-Hc/2 < b < x^0_0-Hc/4 .                    \tag{4}
\]
Along any good residual path, \(s\mapsto X^i_s-sc\) is strictly decreasing, has a.e. derivative between \(-c-V_*\) and \(-c+V_*\), and crosses all of (4) during \((0,H)\). Its inverse time measure is at least \(db/(c+V_*)\). On the same path \(j(c-V^i_{s-})\ge c_1 c^{-1-\sigma}\) at the selected times. For either original law the genuine first-tag submeasure with this speed gate therefore dominates
\[
 c_2\,c^{-2-\sigma}\,{\bf1}_{c\ge8D/H}\,
       {\bf1}_{x^0_0-Hc/2<b<x^0_0-Hc/4}\,db\,dc.                   \tag{5}
\]
This is a joint measure inequality by Tonelli, and the constants are uniform for the stipulated compact data and \(H\le H_0\). Each gated first-tag sublaw dominates the residual good-event submeasure used in the proof. Disintegrate the two gated first-tag laws over the common measure (5). This matches the labels without bound on \(c\); the two actual receiving times need not be equal. The remaining marginals can be coupled arbitrarily to recover the genuine stopped marginals.

For every \(0<h\le H\) restrict the same joined sublaw to \(8D/h\le c\le16D/h\). Its mass is at least \(c_3 H h^\sigma\) since the \(b\)-interval in (4) has length \(Hc/4\). By (1) the actual time gap lies between constant multiples of \(h\) and is at most \(h\). Thus (2) is sharp in every time aperture on this single experiment. Taking \(h=H\) also proves a lower bound \(c_4 H^{1+\sigma}(1+|\log H|)\) for the integral in (3), after decreasing \(H_0\). No terminal density of either original process and no equality in the unobserved residual paths is used.

## 3. A distinct second-flight branch

For any one of the original laws with bounded initial velocity, the probability that its speed exceeds \(c/H\) before \(H\) is \(O(H^{1+\sigma})\) for each fixed \(c>0\). One obtains this maximal estimate by counting jumps larger than a fixed multiple of \(1/H\) and applying the compensated second-moment maximal inequality to the smaller jumps. It also holds conditionally from any stopping time and includes the true first overshoot. If the path subsequently reaches speed at most \(c/(2H)\) before \(H\), it must make a further displacement of at least \(c/(2H)\) in velocity. Applying the same conditional estimate after the genuine first entrance to the large-speed region gives
\[
 P\{\sup_{s\le t\le H}|V_s|>c/H,\ |V_t|\le c/(2H)
                      \text{ for some such }s,t\}
                      \le C_c H^{2(1+\sigma)}.                     \tag{6}
\]
One may first use open thresholds with a fixed smaller margin and pass to the indicated event. This includes exits caused by many moderate jumps. The two factors come from actual successive conditional probabilities on one law, and require no independence.

ECP29 and MAP29's honest endpoint logarithmic reserve from an exact contact is \(O(H)\) with fixed structural constants. The entire common-characteristic mechanism in (1)–(5) has \(o(H)\) logarithmic reward as \(H\downarrow0\). Weighting different short horizons by a positive measure does not improve this relative estimate on a horizon set tending to zero. These conclusions concern separated compact preflights only. The large-speed branch (6), or a common landing at two much closer times after a large preflight, can have a far greater *conditional* logarithm. A probability bound multiplied by an unbounded logarithm does not settle that branch.

Internal sources: DSC3, research/legacy-root/notes/2026-10-27a/direct_same_time_contact_overlap_reduction_20261027a.md; AHB2 1f03dfed40ed048469ae409ca9921d6bc36be82c; QFS29 a522a2a85312dba59349b899a6bde9d53052db0c and CFM29 300da3dc9fe8ce72a4d2d010201172e3b0152c86 for the first-tag compensation convention; ECP29 8f7aa8f37b533f560db019d4e0947e0b87cd16aa; MAP29 e9f02d2a93d73c5b5c2eb4af031deccbac603d63.
