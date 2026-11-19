# The observed coefficient energy has a same-source weighted bound

Date: 18 November 2026 UTC. Author: `/root`.
Identifier: **SCE31**, version 1.
Status: new auxiliary estimate; independent audit requested. The
unrestricted target and NCC19 remain unresolved.

NCC31 has removed the arbitrary observation-shape term and paid the
native exponential-label cross. Its remaining square-completion error
is an observed coefficient energy. The estimate below returns that
energy to the **same actual physical source**, with precisely the
nonnegative Brier test used by the native curvature reserve. It makes
one possible absorption criterion explicit. At CPB's existing selector
width the criterion is not uniform at the fine face.

## 1. Fixed observation and coefficient conventions

Use NCC31's weighted actual live color measures
`nu_i(dz)=h(t,z) mu_i,t(dz)` at a fixed physical time. Let

\[
 P_i(y)=\int G_r(y-\Xi_rz)\,d\nu_i(z),\qquad
 P=P_0+P_1,\quad u=P_1/P,
\]
\[
 \beta_0=u^2,\quad\beta_1=(1-u)^2,\qquad
 B_i(z)=\int G_r(y-\Xi_rz)\beta_i(y)\,dy.
 \tag{SCE1}
\]

The kernel is a positive smooth normalized density. Along its physical
output direction `D_r w=(r w,w)`, assume TKH29's logarithmic derivative
bound

\[
 |D_rw\cdot\nabla\log G_r|\le L\eta,
 \qquad\eta=r^{-1/\sigma}|w|.
 \tag{SCE2}
\]

Only `eta<=1` is used in that estimate. All larger marks will be kept
and treated by an exact weighted Cauchy inequality.

Fix a physical mark `w`. Let `q(z,w)` be the same common bounded actual
row as in NCC. Its observed coefficients, after the deterministic
observer subtraction, are `A_i^w>=ell>0`. Put

\[
 \mathsf A^w=(1-u)A_0^w+uA_1^w,\qquad
 W^w=P u(1-u)(A_1^w-A_0^w).
 \tag{SCE3}
\]

A prime denotes output translation by `D_r w`, not a new physical
source measure. The energy to be estimated is

\[
 \mathcal V_r=\iint
 { |(W^w)'-W^w|^2\over
       \mathsf A^wP+(\mathsf A^w)'P'}\,dy\,\nu(dw).
 \tag{SCE4}
\]

## 2. A centering lemma retaining the original Brier source test

Choose any bounded scalar `a(w)`, common to both colors and independent
of the source and output. It can depend measurably on the fixed physical
time. Define

\[
 b_w(z)=q(z,w)-a(w),\quad
 Q_i(y)=\int G_r(y-\Xi_rz)b_w(z)\,d\nu_i(z),
\]
\[
 R_i(y)=\int G_r(y-\Xi_rz)|b_w(z)|\,d\nu_i(z),\quad
 S_i(y)=\int G_r(y-\Xi_rz)|b_w(z)|^2\,d\nu_i(z).
 \tag{SCE5}
\]

The common deterministic observer subtraction and `a(w)` cancel from
the difference in SCE3. Thus exactly

\[
 W^w=(1-u)Q_1-uQ_0.
 \tag{SCE6}
\]

Weighted Cauchy and conditional Jensen give

\[
 {|W^w|^2\over P}
 \le u^2{R_0^2\over P_0}+(1-u)^2{R_1^2\over P_1}
 \le\beta_0 S_0+\beta_1 S_1.
 \tag{SCE7}
\]

For arbitrary marks,

\[
 {|W'-W|^2\over P+P'}\le {|W|^2\over P}+{|W'|^2\over P'}.
 \tag{SCE8}
\]

After output integration the two right sides are equal. Together with
the floor `ell`, this controls all `eta>1` without a tail ratio for
the observation or any physical source--receiver exchange.

For `eta<=1`, write a dot for differentiation along
`y_theta=y+theta D_r w`, `0<=theta<=1`. The logarithmic bound gives

\[
 |\dot Q_i|\le L\eta R_i,\qquad
 |\dot u|\le2L\eta u(1-u).
\]

Differentiate SCE6. Since `u(1-u)<=u` and also
`u(1-u)<=1-u`,

\[
 |\dot W|\le3L\eta[u R_0+(1-u)R_1],\qquad
 {|\dot W|^2\over P}
 \le9L^2\eta^2(\beta_0S_0+\beta_1S_1).
 \tag{SCE9}
\]

All `P(y_theta)` are comparable to the endpoint densities by factors
at most `exp(L)`. Apply Cauchy in `theta`, divide by `P+P'`, and then
translate the output integration separately for each `theta`.
Combining this with the large-mark estimate proves

\[
 \boxed{\quad
 \mathcal V_r\le {C_L\over\ell}
 \sum_{i=0}^1\int h(t,z)B_i(z)
       \int\min(1,r^{-2/\sigma}|w|^2)
             |q(t,z,w)-a(t,w)|^2\nu(dw)\,d\mu_{i,t}(z).
 \quad} \tag{SCE10}
\]

The same `B_i` occurs on the right as in the native label drift.
Neither a new incoming prior nor an independently averaged mark label
has been inserted. Finite mark annuli and Tonelli give the full-mark
statement whenever the right side is finite; otherwise it is a valid
extended nonnegative bound. The small-mark argument is applied to the
smoothed coefficient numerator, so no physical derivative of `q` is
required.

For comparison, SCE10 can be combined with PBS29's different bound
`V_r<=C R^2 E/(ell r)`. The former is more source-sensitive; neither
is asserted to be uniformly stronger in all experiments.

## 3. What the existing smooth folded selector supplies

For the actual CPB selector, use the common center
`a=m=(Lambda+lambda)/2`, and write

\[
 q-m=-{\Lambda\over2}\chi\left({\delta_w^2H\over
                      \epsilon(t)r_0(w)}\right),\qquad
 \chi(s)={s\over\sqrt{1+s^2}},\quad r_0=\min(1,|w|^2).
 \tag{SCE11}
\]

The elementary inequality `s^2/(1+s^2)<=|s|/2` gives

\[
 |q-m|^2\le {\Lambda^2\over8\epsilon(t)r_0(w)}
                  |\delta_w^2H|.
 \tag{SCE12}
\]

For `0<r<=1`,

\[
 {\min(1,r^{-2/\sigma}|w|^2)\over r_0(w)}
 \le r^{-2/\sigma}.
\]

The exact folded identity is `delta^2 H=s(W) delta^2W-R_w`,
`R_w>=0`, hence `|delta^2H|<=|delta^2W|+R_w`. Therefore

\[
 \mathcal V_r\le {C_L\Lambda^2\over
                         \ell\epsilon(t)r^{2/\sigma}}
 \sum_i\int h B_i\left[A_W+\int R_w\nu(dw)\right]d\mu_{i,t}.
 \tag{SCE13}
\]

The favorable native drift in NCC includes the density

\[
 s_{\rm curv}(t)={k\lambda\over4}
 \sum_i\int h B_i\left[A_W+\int R_w\nu(dw)\right]d\mu_{i,t}.
 \tag{SCE14}
\]

Consequently SCE13 is a genuine same-test comparison with this
part of `dS_h`, with factor

\[
 {C_L\Lambda^2\over
      \ell\lambda k\epsilon(t)r^{2/\sigma}}.
 \tag{SCE15}
\]

This factor **does not close the existing construction**:
`k=theta/alpha` and `epsilon(t)=alpha^2/(1+t)^2` give a loss of order
`1/(theta alpha r^(2/sigma))`. In particular the full native curvature
budget by itself cannot be substituted for SCE13 with a uniform
constant. NSC31's small-amplitude selector calibration is consistent
with exactly this loss.

## 4. A precise sufficient source criterion and a remaining tradeoff

For any common row and center define the physical, observation-scale
quantity

\[
 \mathfrak e_r(t,z)=\int\min(1,r^{-2/\sigma}|w|^2)
                  |q(t,z,w)-a(t,w)|^2\nu(dw).
 \tag{SCE16}
\]

If a new argument shows that the integral on the right of SCE10 is
absorbed by the actual native reserve, up to `o_alpha(1)+epsilon(theta)`,
then NCC19 follows (with its remaining nonnegative posterior production
available). This is a condition on the original native law and its
full physical marks, rather than on a refitted observed coefficient.
It is not supplied by increment evenness and two-sided bounds alone.

An age-adapted selector width proportional to
`epsilon min(1,r^(-2/sigma)|w|^2)` would remove the explicit
`r^(-2/sigma)` from SCE15. But the selector's own algebraic slack then
integrates against the stable marks to `C epsilon/r`. Multiplication
by the exponential slope produces `C k epsilon/r`, an actual adverse
age clock. Changing the row requires a new actual-law construction and
the corresponding complete source and receiver ledger; it cannot be
declared free. This observation records the exact tradeoff and is not
used as an established extension of CPB.

Finally, SCE10 bounds a square-completion loss. The exact signed term
in PBS can cancel even when this bound is positive, as NSC31 explains.
The source criterion is sufficient and may be stronger than the
comparison actually needed for a complete proof.

## Sources

- NCC31 v1: `native_tempered_brier_cross_entropy_current.md`,
  `fe1416b5a55596e687969b27c7a6159c5e568210`, fully read.
- PBS29 v1: `research/2026-11-18-morning-continuation/notes/native_positive_brier_square_and_prior_heat.md`,
  `208b71a3c871059dfeadddb36c26dec525af736c`, fully read.
- TKH29 v2: same morning folder, `native_tempered_kinetic_horizon.md`,
  `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`, fully read.
- CPB v2: `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`, fully read.
- CFR31 v1: `root_common_fold_bounded_exponential_current.md`,
  `f90baeb3bc9fbc4d07eb387a0014198c73a03b51`, for the exact native reserve.
