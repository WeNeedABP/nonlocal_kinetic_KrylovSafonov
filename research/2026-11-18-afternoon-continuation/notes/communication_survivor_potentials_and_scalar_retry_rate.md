# Mass-sensitive survivor potentials and the exact scalar retry rate

**DRS30 v1, 18 November 2026.** This note gives two actual-law statements useful for the rejected-support identity RSC30. First, BCP30's two-scale concentration estimate yields a sharper normalized potential bound for every genuine rejected subpopulation. Second, in dimension one an arbitrary compact part of the true survivor populations admits another genuine first-tag common-label experiment, with its mass and physical lag quantified. The latter bound exposes the horizon cost of this particular retry construction. Neither statement closes the unrestricted target.

Dependencies are frozen BCP30 v1, Git blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`, independently audited in COM-BCP30-A1, and RSC30 reconstructed v3, blob `9e01a8c37eeed914a5c49e4d1c831992c81b355b`. All constants may depend on the fixed original structural tuple. The scalar retry is proved below from the original mark compensator and does not require BCP30.

## 1. A mass-sensitive potential bound for actual rejected cohorts

Let a BCP30 normalized terminal cohort `mu` have, for `0<epsilon<=1`,

\[
 \mu(B_r(y))\le
 \begin{cases}
 C\varepsilon^{d-\kappa}r^\kappa,&0<r\le\varepsilon,\\
 Cr^d,&\varepsilon\le r\le1,
 \end{cases}
 \qquad 0<\kappa<d.
 \tag{1}
\]

Take any positive submeasure `nu<=mu` of mass `0<delta<=1`. In particular, `nu` may be the actual original terminal law restricted to paths that remain unmatched after any finite collection of honest accept/reject experiments. No law for a future-conditioned process is being asserted.

For every `0<gamma<kappa`,

\[
 \sup_y\int |z-y|^{-\gamma}\frac{\nu(dz)}{\delta}
 \le C_\gamma\left[
       \delta^{-\gamma/d}
       +\varepsilon^{(d-\kappa)\gamma/\kappa}
                  \delta^{-\gamma/\kappa}\right].
 \tag{2}
\]

The same right side bounds the self-energy of the probability `nu/delta`.

To prove this, positivity and total mass give

\[
 \nu(B_r(y))\le
 \min\{\delta,C[r^d+\varepsilon^{d-\kappa}r^\kappa]\}
 \quad(r>0).
 \tag{3}
\]

For `r>1` this remains true after increasing `C>=1`. Split the minimum on the right by

\[
 \min(1,a+b)\le\min(1,2a)+\min(1,2b).
\]

For `p>gamma` and `A>0`,

\[
 \gamma\int_0^\infty r^{-\gamma-1}\min(1,Ar^p)\,dr
 =\frac{p}{p-\gamma}A^{\gamma/p}.
 \tag{4}
\]

Apply (4) with `p=d, A=2C/delta` and with `p=kappa,
A=2C epsilon^{d-kappa}/delta`. This proves (2). Integrating its pointwise bound against the probability `nu/delta` proves the self-energy statement.

Up to fixed constants, (2) is

\[
 \begin{cases}
 C_\gamma\delta^{-\gamma/d},
       &\delta\ge\varepsilon^d,\\[2mm]
 C_\gamma\varepsilon^{(d-\kappa)\gamma/\kappa}
                      \delta^{-\gamma/\kappa},
       &\delta\le\varepsilon^d.
 \end{cases}
 \tag{5}
\]

In particular the fine-scale divergence exponent is `gamma/kappa<1`. This is better than the direct bound `C_gamma/delta` obtained by normalizing the unnormalized potential estimate. It holds for the complete rejected submeasure; no additional extraction is needed.

The gain does not provide a lower overlap. The rejected populations can have different spatial locations, different restrictions of their common broad birth parameters, or different fine measurable distributions. Formula (2) constrains their concentration and leaves those possibilities open.

## 2. Original survivor populations at one physical stage start

For the rest of the note take `d=1`. At a common deterministic physical time `s`, let the two unaccepted populations have equal mass `delta`. Each is a positive restriction of its own original path law to an event measurable at `s` in the enlarged filtration carrying earlier independent marking coins.

Select from each a compact part of the same mass `r>0`, supported on

\[
 |X_s|\le R,\qquad |V_s|\le M_0.
 \tag{6}
\]

The selection may use the current original history and an independent coin. If the compact masses differ, thin the larger one to their minimum. All omitted paths remain actual unmatched paths; they are not discarded from the final RSC30 accounting.

Let `h>0` be the next stage length. The original conditional maximal inequality supplies a constant `C_max` such that

\[
 {\mathbb P}\{\sup_{s\le t\le s+h}|V_t-V_s|>a
                    \mid{\cal F}_s\}
 \le C_{\max} h a^{-\sigma}.
 \tag{7}
\]

Choose

\[
 a=(4C_{\max}h)^{1/\sigma},\qquad
 M=M_0+a,\qquad Q=R+hM.
 \tag{8}
\]

For either selected compact population, the event `G` of staying within `a` of its own starting velocity throughout the full stage has mass at least `3r/4`. Before its first excursion every velocity has magnitude at most `M` and every position has magnitude at most `Q`.

## 3. An exact new first-tag overlap with prescribed lag

Prescribe an absolute physical time lag `ell>0`. Choose

\[
 C\ge
 \max\left\{4M,\ \frac{4R}{h}+2M,\ \frac{2Q}{\ell}\right\}.
 \tag{9}
\]

During the stage, only on the predictable quiet prehistory gate and before the first selected tag, reserve original jumps landing at `c in[C,2C]` with postvelocity intensity

\[
 \beta c^{-1-\sigma}\,dc\,dt,\qquad
 \beta=2^{-1-\sigma}\lambda.
 \tag{10}
\]

This is dominated by the original landing density: `|V_{t-}|<=M<=c/4` implies `|c-V_{t-}|<=2c`. The channel has finite rate. Selecting such a mark does not modify the original jump or the subsequent original law.

For a quiet path, consider its exact scalar local intercept

\[
 F_c(t)=X_t-(t-s)c.
\]

It is absolutely continuous with derivative `V_t-c`, between `-(c+M)` and `-(c-M)`. It is strictly decreasing. Its image over the stage contains

\[
 J_*(c)=[-R-hc/2,-R],
 \tag{11}
\]

because `F_c(s)>=-R`, while

\[
 F_c(s+h)\le R+hM-hc\le -R-hc/2
\]

by (9). The pushforward of ordinary time therefore dominates

\[
 \frac{1}{c+M}\,1_{J_*(c)}(b)\,db
 \ge \frac1{2c}\,1_{J_*(c)}(b)\,db.
 \tag{12}
\]

This is the elementary change of variables for a bi-Lipschitz monotone absolutely continuous map. It uses the actual path derivative `X'=V`.

The predictable first-tag alive indicator dominates `1_G` at ordinary sender times. Indeed a selected tag would land outside the quiet velocity range. Applying first-point compensation first, and then restricting its positive integrand to `G`, proves that each actual first-record law, projected onto `(b,c)=(X_t-(t-s)c,c)`, dominates the same measure

\[
 \eta(db,dc)=
  \frac{3r\beta}{8}\,c^{-2-\sigma}
       1_{[C,2C]}(c)1_{J_*(c)}(b)\,db\,dc.
 \tag{13}
\]

Its exact mass is

\[
 m=a_\sigma\lambda r h C^{-\sigma},\qquad
 a_\sigma=\frac{3}{16}\,2^{-1-\sigma}
                         \frac{1-2^{-\sigma}}{\sigma}>0.
 \tag{14}
\]

The full physical characteristic label is `(X_t-tc,c)=(b-sc,c)`. This deterministic transformation preserves the common measure because the two experiments have the same physical start `s`.

To realize (13) as retained genuine stopped records, use the Radon--Nikodym density of `eta` relative to each actual projected first-record law as an acceptance probability at that record. It is a deterministic measurable function of the observed `(b,c)` and lies in `[0,1]`. This retention is therefore measurable at the real stopping time. The earlier positive-compensator restriction to `G` does not claim that a received tagged path itself satisfies `G`; such a claim would be false. It is only a lower-bound calculation for the actual record measure.

Disintegrate each retained original record history over the common `eta` and join the two histories over their common label. This joining is only a joining of output records, not a coadapted coupling with prescribed joint compensators.

Every actual eligible receipt used by this retention has `|X_t|<=Q`. Thus equal labels and equal `c` imply

\[
 |t_0-t_1|
 =\frac{|X_{t_0}^0-X_{t_1}^1|}{c}
 \le\frac{2Q}{C}\le\ell.
 \tag{15}
\]

Both receipts also lie in the same stage, so their lag is at most `h`. These are absolute physical times; no clock is reset by the label change.

Equations (14)--(15) prove the exact scalar conditional retry statement. It applies after arbitrary previous rejection decisions, provided the compact selected masses in (6) are retained honestly.

## 4. Compact extraction from actual rejected original paths

Suppose the original starting phases obey `|x_i|,|v_i|<=1`, and the entire protocol is restricted to `[0,H]` with `H<=1`. At any deterministic stage start `s<=H`, each actual survivor population has mass `delta`.

Put

\[
 R_v=1+(8C_{\max}H/\delta)^{1/\sigma},\qquad
 R_x=1+H R_v.
 \tag{16}
\]

The original maximal estimate shows that the mass of survivors outside the full-path event `sup_{t<=H}|V_t|<=R_v` is at most `delta/8`. On that event `|X_s|<=R_x`. Hence both compact parts in `|X_s|<=R_x, |V_s|<=R_v` have mass at least `7delta/8`; taking their common minimum gives a selectable equal mass `r>=7delta/8`.

For `h<=H` the value `a` in (8) is at most `R_v`, so `M<=2R_v` and `Q<=3R_x`. One admissible concrete choice in (9) is

\[
 C=\frac{16R_x}{\min(h,\ell)}.
 \tag{17}
\]

Indeed `R_x>=H R_v` and `h<=H` verify all three requirements of (9). Consequently the next accepted equal mass can be at least

\[
 m\ge c_\sigma\lambda\,
       \delta\,h\,\min(h,\ell)^\sigma R_x^{-\sigma}.
 \tag{18}
\]

Since `H<=1` and `0<delta<=1`, formula (16) also gives the simpler structural estimate

\[
 m\ge b\,\delta^2 h\min(h,\ell)^\sigma,
 \tag{19}
\]

for some fixed `b>0` depending only on the original tuple. One may decrease `b` so that the right side is at most `delta/2` in all uses.

All discarded compactness exceptions, no-tag paths, and rejected first tags remain inside the actual unmatched complement. At the end of the stage they continue their original paths. A first accepted record ends that path's final stopping experiment; otherwise the next stage begins at the next deterministic boundary. This is exactly the own-stopping-time convention needed by RSC30.

## 5. What finite-horizon repetition of this certified offer proves

The estimates above furnish real positive conditional communication, including an explicit physical lag. They do not provide a stage success probability independent of the remaining physical duration.

For example, run a conservative protocol that retains exactly the guaranteed mass

\[
 m_k=b\,\delta_k^2 w_k,\qquad
 w_k=h_k\min(h_k,\ell)^\sigma,
 \tag{20}
\]

by thinning any excess common measure. Its actual survivor mass then satisfies the exact recurrence

\[
 \delta_{k+1}=\delta_k(1-b\delta_k w_k).
 \tag{21}
\]

With the stated `b delta_k w_k<=1/2`,

\[
 b w_k\le
 \frac1{\delta_{k+1}}-\frac1{\delta_k}
 =\frac{b w_k}{1-b\delta_k w_k}
 \le2b w_k.
 \tag{22}
\]

If `sum_k h_k<=H`, then

\[
 \sum_k w_k
 \le H\min(H,\ell)^\sigma.
 \tag{23}
\]

In particular this explicit guaranteed-offer protocol satisfies

\[
 \delta_N\ge
 \left[\delta_0^{-1}
       +2b H\min(H,\ell)^\sigma\right]^{-1}>0.
 \tag{24}
\]

Refining the time partition cannot drive the survivors of this conservative construction to zero. When all `h_k<=ell`, each offer pays `h_k^{1+sigma}`. For `N` equal windows, their total certified time factor is `H^{1+sigma}N^{-sigma}`.

This is a limitation of the displayed guaranteed construction. It is **not** an upper bound on the optimal amount of true communication, and does not rule out a better protocol using additional information about the actual survivor laws.

For a fixed small lag satisfying `A ell<1`, RSC30 would close if a genuinely achieved survivor mass were small enough to make its residual support integral less than

\[
 (1-\delta)\,[1-(A\ell)^{\alpha/\sigma}].
\]

The all-order survivor-potential bound (2) and the guaranteed rate (18) do not presently show that this threshold is reached within `H<=1` at every tuple. In particular, the estimate does not turn a one-shot positive overlap into geometric decay at arbitrarily fine stages.

## 6. Higher-dimensional scope and next obligation

The pointwise potential estimate (2) holds in every dimension under BCP30. The true first-tag retry construction in Sections 2--5 is scalar: one-dimensional time parametrizes the full scalar intercept. In higher dimension this argument does not supply density in the full `d`-dimensional intercept. BCP30 by itself may have `kappa<=d-1`, so the previously audited full-intercept Fourier projection argument cannot simply be invoked either.

A useful next advance would be a stronger retained-record lower bound whose gain survives shrinking physical intervals, or a mechanism showing that the actual rejected spatial separations and velocities shrink enough to compensate the factor in (18). Such a mechanism must act on the true survivor measures and must preserve their original subsequent laws. The estimates proved here do not establish that additional fact.
