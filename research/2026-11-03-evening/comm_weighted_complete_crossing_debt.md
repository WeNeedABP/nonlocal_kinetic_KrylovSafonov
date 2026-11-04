# A natural original-velocity weight strengthens the full-crossing debt

Date: 2026-11-04. Author: `/root/communication2`; `/root` identified
the further uncapped TSC-law specialization.
Status: complete auxiliary consequence; independent audit requested.
Abbreviation: WCD.

This uses a fixed weight of the ORIGINAL current velocity and never
changes a physical law. It avoids paying a velocity moment tail in
the spatial-proxy fidelity estimate. The price is retained explicitly
in the short-interval occupation exponent. On the TSC law's own
population, its uncapped receiver estimate removes the remaining
recording logarithm.

## WCD1. The exact weighted occupation and proxy deficit

Work in dimension one. Put q=1+sigma and

\[
                 a(v)=(1+|v|)^{-q}.                         \tag{WCD1}
\]

Let (I,X,V) be an existing conservative actual kinetic law, with X'=V,
no continuous velocity martingale, zero symmetric-truncation drift,
and a predictable even stable-comparable row in fixed positive bounds.
Both immutable tag masses are at least p_*>0. On a fixed horizon,
assume a uniform positive beta moment of the phase, as supplied by
the original and controlled sharp packages. No first moment is used.

Define the two finite measures

\[
 \mu_i^a(dt,dx)=dt\,E[1_{I=i}a(V_t)\delta_{X_t}(dx)].          \tag{WCD2}
\]

These are weighted occupations of the same law, not the occupations
of an asserted new conservative process. Their time marginals are
bounded above by dt.

For a jointly Borel proxy m(t,x) in [0,1] with continuous time
sections, a fixed compact time interval J of length in (0,1], and a
bounded nondegenerate spatial interval B, set

\[
 e^a(m)=E\int_J1_{X_t\in B}a(V_t)|m(t,X_t)-I|dt.              \tag{WCD3}
\]

## WCD2. The weighted short-slab lower bound

Under the preceding uniform moment and tag assumptions, OJD applies
after every deterministic restart s, on one common compact incoming
phase event of tag mass at least p_*/2. For any time subinterval
H=[s,s+h] of the horizon, h<=1, and Borel E subset B, its successful
event has probability at least

\[
                   c h L^{-\sigma},\qquad L=C_0/h,
\]

and its final monotone segment covers at least half of E with
|V|<=3L. Its unweighted occupation there is at least |E|/(6L).
All constants, including C_0>=1, are fixed before h is chosen.

On this same segment,

\[
                  a(V)\ge(1+3L)^{-q}\ge4^{-q}L^{-q}.
\]

Multiplying these three actual quantities proves

\[
 \boxed{\quad
       \mu_i^a(H\times E)
           \ge c h L^{-\sigma-1-q}|E|
           =c' h^{3+2\sigma}|E|,
                    \qquad i=0,1.
 \quad}                                                       \tag{WCD4}
\]

The witness may depend on E as in OJD. Its law and its velocity
weight remain unchanged. This is a direct weighted path estimate,
not an application of OJD to a reweighted process. The positive
moment is used only for the compact tagged restart; it does not
enter the displayed power of h.

## WCD3. Full middle-band crossings from a weighted deficit

Let C(m(.,x);J) count complete ordered disjoint passages between
levels 1/4 and 3/4, in either direction, with the convention of MCD.
For eta=1/16 put

\[
 A_\eta^t(m)=\int_B\operatorname{TV}^{\eta}(m(\cdot,x);J)dx,
 \qquad K(m)=\int_B C(m(\cdot,x);J)dx.
\]

The MCD proof applies to the finite measures WCD2 because it uses
only their short-interval lower bound, nonnegativity, and zero mass
on deterministic time endpoints. For clarity the decisive steps
can be written without invoking any new process.

Partition J into N equal cells of length h. In every cell lacking
one of the two middle-band levels, assign a tag with deficit at
least 1/4 throughout the cell. Let D_(j,i) be the resulting Borel
spatial sets. The cells are disjoint in time, and their assigned
tags are disjoint within each cell. Hence WCD4 gives

\[
 e^a(m)\ge c h^{3+2\sigma}\sum_{j,i}|D_{j,i}|.                \tag{WCD5}
\]

The total measure of good cells, each containing both levels, is
therefore at least

\[
           N|B|-C e^a(m)N^{3+2\sigma}.                      \tag{WCD6}
\]

Every good cell supplies one ordered complete crossing. Choosing N
a sufficiently small fixed multiple of
(e^a(m))^(-1/(2+2sigma)) yields

\[
 \boxed{\quad
 K(m)\ge c(e^a(m))^{-1/(2+2\sigma)}-C,
 \qquad
 A_{1/16}^t(m)\ge c(e^a(m))^{-1/(2+2\sigma)}-C.
 \quad}                                                       \tag{WCD7}
\]

The second statement follows because each full crossing contributes
at least 1/2-1/16=7/16 to truncated variation when the crossing
pairs are concatenated. Infinite values are allowed. If e^a=0,
WCD6 holds for every N and forces K=infinity. Measurability is
exactly the continuous-section crossing-count argument in MCD3.

## WCD4. Original MRP law: no velocity moment-tail loss

Take OLU's original sharp law P and the SAME clipped common field
b_alpha. First use the fixed compact velocity average

\[
              m_\alpha(t,x)=\frac12\int_{-1}^1b_\alpha(t,x,y)dy.
                                                                  \tag{WCD8}
\]

Use OLU's actual finite receiving channel

\[
 J(w)=j_0(1+|w|)^{-q},\qquad q_J=\int J(w)dw<\infty,
\]

with j_0 chosen below the relevant lower stable bound. For all source
velocities v and all |y|<=1,

\[
 J(y-v)\ge j_0 2^{-q}(1+|v|)^{-q}=c a(v).                    \tag{WCD9}
\]

Binary linearity of absolute error gives

\[
 \int J(w)|b_\alpha(t,x,v+w)-i|dw
              \ge c a(v)|m_\alpha(t,x)-i|.                   \tag{WCD10}
\]

This estimate holds for EVERY source velocity. No source velocity
cutoff R, and consequently no R^(-beta) tail, is needed.

Let N_t record that finite channel on the unchanged original law.
OLU1.2 and WCD10 imply for each integer n>=1

\[
 E_P\int_0^T1_{N_{t-}<n}a(V_t)
                      |m_\alpha(t,X_t)-I|dt\le C(n+1)\alpha.
\]

Since a<=1 and the error is bounded by one, the unrecorded part
costs at most T P(N_T>=n). Therefore

\[
 E_P\int_0^T a(V_t)|m_\alpha(t,X_t)-I|dt
       \le C(n+1)\alpha+T P(N_T\ge n).                       \tag{WCD11}
\]

The record cap changes no physical future. Its inherited Chernoff
bound is P(N_T>=n)<=(e q_J T/n)^n for n>q_J T.

Define the slowly growing factor

\[
 \mathcal L(\alpha)=1+
       \frac{\log(2/\alpha)}{\log(e+\log(2/\alpha))}.
                                                                  \tag{WCD12}
\]

One may choose n<=C mathcal L(alpha) with count tail at most
C alpha squared. To check this directly, set L=log(2/alpha) and
n=ceil(K L/log(e+L)). For large L,
log(n/(e q_J T))>=one half log(e+L); choose K large enough that
n log(n/(e q_J T))>=2L. Increasing constants handles the remaining
bounded parameter range. Thus

\[
 \boxed{\quad
 E_P\int_0^T a(V_t)|m_\alpha(t,X_t)-I|dt
                         \le C\alpha\mathcal L(\alpha).
 \quad}                                                       \tag{WCD13}
\]

Combining with WCD7 gives on EVERY fixed interior J x B

\[
 \boxed{\quad
 K(m_\alpha),\ A_{1/16}^t(m_\alpha)
       \ge c[\alpha\mathcal L(\alpha)]^{-1/(2+2\sigma)}-C.
 \quad}                                                       \tag{WCD14}
\]

The convenient larger choice n of order log(2/alpha) would replace
mathcal L by log(2/alpha), with the same power. Unlike the earlier
unweighted optimization, the exponent contains no beta/(1+sigma+beta)
factor. The uniform positive beta moment remains in the constants
needed to obtain the compact tagged events in WCD2.

## WCD5. TSC's OWN law: the recording logarithm disappears

Now use UCT's already existing controlled law Q for the SAME field
and the same initial tagged law. Its fixed stable interval is
[lambda/2,Lambda+lambda/2]. Its own moment, clipped fidelity,
absolute raw-curvature and overshoot estimates are the hypotheses
of UCT1--2. They imply the uncapped same-population receiving bound

\[
 E_Q\int_0^T\int J(w)
      |b_\alpha(t,X_t,V_t+w)-I|dw\,dt\le C\alpha.             \tag{WCD15}
\]

Here j_0 can be chosen once below lambda/2, so the same finite
kernel may be used in both P and Q. Formula WCD15 is UCT9. Its
proof pairs the even receiving marks and pays the absolute RAW
curvature and both source and full receiving overshoots on Q.
It does not use a count cap or a likelihood transfer from P.

Apply the deterministic comparison WCD10 on Q itself. It gives

\[
 \boxed{\quad
 E_Q\int_0^T a(V_t)|m_\alpha(t,X_t)-I|dt\le C\alpha.
 \quad}                                                       \tag{WCD16}
\]

OJD and WCD2 apply to Q's actual row and its own moment/tag data.
Consequently

\[
 \boxed{\quad
 K(m_\alpha),\ A_{1/16}^t(m_\alpha)
                         \ge c\alpha^{-1/(2+2\sigma)}-C.
 \quad}                                                       \tag{WCD17}
\]

This is a deterministic complexity statement about the same common
field, proved using Q's verified actual law. It does NOT assert
WCD16 on the original P population. The original-P statement
remains WCD13 with its explicit recording factor.

## WCD6. Fixed smooth velocity weights and unclipped averages

The argument also holds for

\[
 m_{\alpha,\psi}(t,x)=\int\psi(y)b_\alpha(t,x,y)dy,
\]

where psi is any fixed nonnegative smooth compactly supported weight
with integral one. On its support the receiver lower bound in WCD9
has a different fixed constant. Since psi is bounded, the same
comparison WCD10 follows. All constants may depend on this fixed
weight, but the exponents in WCD14 and WCD17 are unchanged.

AHB/STE's deterministic two-anchor range bound makes the corresponding
UNCLIPPED average differ from m_(alpha,psi) by O(alpha) uniformly
on each fixed rectangle. CTD7--8 therefore transfer the truncated
variation debt to that average at threshold 1/32 for small alpha.
For a literal full-crossing statement after this perturbation,
use the slightly smaller middle band [5/16,11/16]: each original
[1/4,3/4] crossing remains a crossing of that band once the uniform
error is at most 1/16. No equality of the two crossing counts is
asserted.

## Provenance and remaining obligation

- OJD, `root_one_jump_spatial_domination.md`, frozen
  `1ae2662f9af83a633d39a78b2e6177c4411e6ba3`, supplies the unchanged
  one-jump event and its upper speed bound.
- MCD, `counter_all_cells_fixed_amplitude_debt.md`, frozen
  `46da6108e81f64363a25ed307fab56c3e7a34a2a`, supplies the all-cell
  counting principle; its proof was repeated for WCD's finite measures.
- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  frozen `dff516979027fa63cb85d0d789f7e5fd17514f06`, supplies the
  capped original receiver estimate and actual count tail.
- UCT, `defect_controlled_curvature_uncapped_spatial_trace.md`, frozen
  `1efa64a567829cba3b575c59c958dcdd58a5fbd6`, reread in full, supplies
  WCD15 on its own TSC law. Its independent receipt is
  `comm_audit_controlled_curvature_uncapped_trace.md`, frozen
  `5aac12d8f0653f6feec0379fed949bd8a97a6fae`.
- CTD, `counter_fixed_threshold_variation_debt.md`, frozen
  `9c07d197c99b88d5134e30452b00a9d706be98d2`, supplies the fixed
  threshold perturbation inequality.

The improvement is the decision to retain the fixed original velocity
weight in both fidelity and occupation, with its entire crossing-speed
cost paid. No density, same-time color overlap, or new compensator
has been inferred. An upper bound on these complete fixed-amplitude
crossings for the SAME faithful averages is still missing. RVB's
small-amplitude raw-BV calibration neither supplies nor obstructs that
upper bound. The unrestricted target remains open.
