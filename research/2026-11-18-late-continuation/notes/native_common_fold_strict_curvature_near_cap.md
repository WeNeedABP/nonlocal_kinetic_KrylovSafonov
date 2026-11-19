# Strict curvature for common folded exponentials and the exact near-cap current

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NFC31**, version 1.
Status: proved auxiliary same-law strengthening and exact near-cap
current interface; independent audit requested. The complete stopped
current remains unproved.

The common folded law can carry the strict absolute-curvature inequality
previously used for bounded endpoint hinges. This follows by strengthening
only its deterministic barrier. No new physical row, hidden own-color
generator, or output-dependent receiving value is introduced.

## 1. The amplified barrier and the actual common fold

Use CPB v2's actual common even row q, with

\[
 q_0=\lambda/2\le q\le \Lambda'=\Lambda+\lambda/2,
 \qquad c=q_0/2=\lambda/4.
\]

Write H=min(W,1-W), A_f=\int|\delta_w^2 f|\nu(dw), and let R_w>=0
be CPB's full fold remainder. Its genuine pre-exit inequality is

\[
 bH\le-c(A_W+\int R_w\nu(dw))+e_j,
 \qquad b=T+L_q.                                      \tag{NFC1}
\]

The pointwise second-difference identity gives
\(A_H\le A_W+\int R_w\nu\). It includes opposite receivers. Thus
\(bH\le-cA_H+e_j\), with the favorable fold-corner measure retained.

Take DFB28 v2's time-independent range/cutoff part B_j^0, with the
same global overshoot domination as CFR31. Its full absolute estimates
give

\[
 TB_j^0+L_qB_j^0+cA_{B_j^0}
 \le C_H\alpha+C_{\rm cut}M_jR_j^{-\sigma}               \tag{NFC2}
\]

inside the true box. Here R_j is the corresponding velocity scale;
using CPB's box convention merely changes its stated cutoff constant.
The spatial cutoff has no velocity increment. All large marks in
A_B are retained. NFC2 uses only the allowed uniform upper row bound.

Choose a deterministic nonnegative d_j(t) large enough for the right
side of NFC2 plus e_j(t), and set

\[
 B_j(t,z)=B_j^0(z)+\int_t^H d_j(s)\,ds,\qquad F=H+B_j.
 \tag{NFC3}
\]

The new time term is phase constant, hence has no velocity curvature.
It costs \(C_H\alpha+o_j(1)\) at the original compact entrance, just as
SAC28's barrier strengthening did. It follows that

\[
 bB_j\le-e_j-cA_{B_j},\qquad
 F\ge0\ \hbox{globally},\qquad
 \boxed{\quad bF\le-cA_F.\quad}                         \tag{NFC4}
\]

Indeed \(A_F\le A_H+A_B\). The true box receivers keep their full
nonnegative F value; the inherited range barrier still tends to
infinity there at fixed alpha. The actual law is precisely CPB's law.
In particular \(E_PF_0\le C_H\alpha+o_j(1)\), and SFC31's genuine
fold cap and branch stops remain valid with enlarged fixed constants.

## 2. Every exponential inherits the same strict curvature constant

For any finite k>0 put h=exp(-kF). Then 0<h<=1 globally. Define the
nonnegative paired convex remainder

\[
 {\cal R}_h(w)=h_++h_--2h+kh\,\delta_w^2F\ge0.
 \tag{NFC5}
\]

Consequently

\[
 |\delta_w^2h|
 \le kh|\delta_w^2F|+{\cal R}_h(w).                    \tag{NFC6}
\]

The complete chain formula and NFC4 imply

\[
\begin{split}
 bh&\ge kch A_F+\tfrac12\int q{\cal R}_h\nu(dw)\\
   &\ge c\int[kh|\delta_w^2F|+{\cal R}_h]\nu(dw)
    \ge cA_h .
\end{split}                                          \tag{NFC7}
\]

The constant c is independent of k. At the fold corner, the negative
finite-variation contribution to F becomes a nonnegative contribution
under the decreasing exponential; it is retained. One can first use
the inherited fixed-classical-stage Tanaka approximation and finite
mark annuli. Large-mark integrability follows from the actual small
power range barrier; near zero the grouped convex remainder is
quadratic at each classical stage. No separate divergent first
difference is used.

This proves the useful same-law statement

\[
 \boxed{\quad 0<h\le1,\qquad bh\ge(q_0/2)A_h.\quad}       \tag{NFC8}
\]

The same assertion applies directly to exp(-nkF) for every finite n.
More generally, if u=(h-a)_+ or u=max(h,a), the usual paired convex
remainder of the positive part and q>=q_0 show \(bu\ge cA_u\).
For max(h,a), its global positive floor changes the fine face and must
not be forgotten. This last operation is not asserted to preserve
CFR's vanishing-feature boundary data.

## 3. The genuine near-cap stop

For a fixed 0<a<1, keep h frozen at its literal box receiver. It is a
bounded submartingale, so 1-h is a nonnegative supermartingale. At

\[
 \zeta_a=\inf\{t:h(t\wedge\tau_j,Z_{t\wedge\tau_j})\le a\}
\]

the actual receiving value satisfies 1-h>=1-a, including overshoots.
Hence

\[
 P(\zeta_a\le H)
 \le {1-E_Ph_0\over1-a}
 \le {k\,E_PF_0\over1-a}.                             \tag{NFC9}
\]

For k=theta/alpha this is \(C_H\theta/(1-a)+o_j(1)\).
A simultaneous box/branch/cap exit is counted once. On the live law
h>a. A Brier finite-removal secant costs at most the actual removed
h^n mass, and therefore at most the probability in NFC9. This is an
unweighted receiving estimate. It is not a bound after multiplication
by an arbitrary singular observation-age factor.

Equivalently one can use SFC's unscaled F cap alpha L. The two cap
thresholds agree when \(a=\exp(-k\alpha L)\). The original-bit branch
stop is still needed: a jump between opposite near-bits can have small
fold at both endpoints.

## 4. Exact near-cap source inequality for an arbitrary positive observer

Let n>=2 be an integer. Use original-bit measures, common h^n weight,
and an arbitrary positive smooth normalized observer G. At one true
source and physical mark put

\[
 x={h_+\over h},\quad y={h_-\over h},\quad D=x+y-2,
 \qquad R_\pm={G(y_{\rm out}-\Xi(z\pm(0,w)))\over
                    G(y_{\rm out}-\Xi z)}.
\]

Before any output first variation, the full physical/live power
current is

\[
 G n h^{n-1}bh+
 {Gh^n\over2}\int q[R_+x^n+R_-y^n-2-nD]\nu(dw).
 \tag{NFC10}
\]

Using NFC8 gives exactly

\[
 {Gh^n\over2}\int
 \{q[R_+x^n+R_-y^n-2-nD]+q_0 n|D|\}\nu(dw).           \tag{NFC11}
\]

At a near-cap sender h>=a, the true global receiver bound is
0<=x,y<=a^{-1}. A common Brier functional of the two original-tag
populations has nonnegative first variations beta_i<=1, so NFC11 may
be multiplied by those actual frozen beta_i and integrated. No
minimization is done separately over actual receiver fields at
different outputs.

For a Gaussian with injection L, write
R_\pm=exp[-w^TAw/2 +- b.w],
A=L^T Gamma^{-1}L, b=L^T Gamma^{-1}(y_out-Xi z).
NFS28 applies verbatim to NFC11, with its ell=q_0 and U=Lambda':
there is a structural eta_*>0 such that for a>=1/(1+eta_*),

\[
 J_{\rm physical/live}
 \ge c_*\sum_i\int\beta_i Gh^n|b|^\sigma\,d\mu_i\,dy
      -C_*\Psi(A)E,                                  \tag{NFC12}
\]

where Psi(A)=\int min(w^TAw,1)\nu(dw). Every live source is now in the
near-cap range; there is no omitted low-source integral. Literal
cap/branch/box receiving measures must still be subtracted from the
population current, and Gaussian covariance differentiation is a
separate term. This is a complete near-cap source inequality, not
yet a propagation theorem with those receiving faces.

## 5. What exact tempered-generator cancellation actually leaves

For TKH29 v2 set r=T_*-t and
\(m_r(w)=a_0\exp(-|w|/r^{1/\sigma})\), \(0<a_0<q_0\).
Its exact shape equation subtracts
\(\frac12G\int m_r(R_++R_--2)\nu\).
Thus the full near-cap physical-plus-observer integrand supplied by
NFC11 is

\[
\begin{split}
 {\cal T}_{r,w}={}&
 q[R_+x^n+R_-y^n-2-nD]+q_0n|D|\\
 &-m_r(w)[R_++R_--2].
\end{split}                                          \tag{NFC13}
\]

This formula, multiplied by Gh^n/2 and the actual beta_i, is the
precise remaining geometry-dependent comparison. Positivity of
q-m_r does not make NFC13 nonnegative.

For example, even with the stricter cap x,y<=1, fixing y=1 and
letting R_+ grow while taking x sufficiently small leaves the
negative term -m_r R_+ unbounded in this scalar expression. This
observation only rules out a markwise assertion with unconstrained
independent scalar ratios. It is not a native-history counterexample:
the actual TKH ratios, the common field at all outputs, the native
drift, and the actual source law remain linked.

NFC13 retains exactly what a direct tempered comparison would need
to use. A Gaussian fractional-score estimate cannot be silently
substituted for it, and the direct-law PBS covariance current has
not been proved positive by this argument.

## 6. Current scope and next obligation

The strict common-fold inequality NFC4 and common exponential
inequality NFC8 are established on the original CPB law. NFC9 is a
genuine literal-receiver stop estimate. NFC12 is a valid full live
near-cap Gaussian score bound with the separately retained receiving
measure. NFC13 is the exact tempered alternative.

FLC28's conditional Gaussian propagation weights receiving errors by
an integrating factor of size
exp[C(log(1/r))^(2/sigma)]. Neither O(theta/(1-a)) nor SFC's O(1/L)
unweighted receipt bound pays that factor. Max(h,a) avoids low
senders but leaves a nonvanishing global feature floor and therefore
does not restore the original native fine face. These are precise
limitations, not a resolution or a target counterexample.

## Frozen sources

- CPB v2, classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- DFB28 v2, material_deterministic_fold_range_barrier.md,
  blob 9c1127952e835436345db351fdbb8f8df5760c76.
- SAC28 v1, material_bounded_hinge_strict_absolute_curvature_drift.md,
  blob 0a22dbb8a01d3f61706da22733dc219b4af7ee5f, fully read.
- NFS28 v1, product_near_cap_fractional_gaussian_score_reserve.md,
  blob 9495f8d5f316ed7a139eb4075090b355b61a8dbe, fully read.
- FLC28 v2, receiving_fractional_score_logarithmic_covariance_closure.md,
  blob 293c164493fe52c2a5ad313c9d32cfc1dc6e42a0, fully read.
- CFR31 v1, root_common_fold_bounded_exponential_current.md,
  blob f90baeb3bc9fbc4d07eb387a0014198c73a03b51.
- SFC31 v1, root_stopped_fold_original_law_brier_current.md,
  blob 24bd3f7d59611b6ee95cb570e597268a128a5a6a, fully read.
- TKH29 v2, native_tempered_kinetic_horizon.md,
  blob 5ed5d24c8d0f77d25510feb963c16cd8cf63296e.

