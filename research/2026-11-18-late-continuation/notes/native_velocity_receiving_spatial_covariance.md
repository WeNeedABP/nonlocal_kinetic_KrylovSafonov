# A paid reduction of the native covariance to a spatial receiving field

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NVD31**, version 1.
Status: proved covariance replacement on the same actual law.
The remaining spatial covariance has no established sign.

NPR31 already retains its positive deformed Brier square and native source.
This note does not spend either of them. It removes latent velocity from
the field inside the signed coefficient covariance, at a vanishing total
cost. The receiver used for this replacement is the common observed
velocity y_v at the same physical (t,x). It is a real full velocity
receiver, not a new physical descendant.

## 1. Actual quantities and native budget

Use NPR31 v2, blob 6701e4b48e0e6bda299adf99c30bd9d35faebad4, on its
original common true-box-live law. Let f=clip_[0,1] W, h=(1+kF)^(-m),
and write Pi_y for the actual posterior of (I,Z) given
Y=Xi_r Z+the independent TKH noise, with prior h mu. Thus

\[
 P(y)=\sum_i\int G_r(y-\Xi_rz)h(z)d\mu_i(z),\qquad
 u(y)=\mathbb E_{\Pi_y}I.
\]

For the actual common row q(t,z,w), define

\[
 {\cal W}_I^w=P\,\operatorname{Cov}_{\Pi_y}(I,q_w),\qquad
 {\cal X}_I=\iint\delta_w{\cal W}_I^w\,\delta_wu\,dy\,\nu(dw).
 \tag{NVD1}
\]

Increment evenness and output translation also give exactly

\[
 {\cal X}_I=-2\iint
       P(y)\operatorname{Cov}_{\Pi_y}(I,q_w)
                     [u(y+D_rw)-u(y)]\,dy\,\nu(dw).  \tag{NVD2}
\]

The original native estimates, with h<=1, include

\[
 \sum_i\int h|I-f|d\mu_i\le C\alpha+o_j(1),
\]
\[
 \int_0^H a_f(t)dt\le C\alpha+o_j(1),\qquad
 a_f(t)=\sum_i\int d\mu_i(z)\int
          q(t,z,w)|f(t,x,v+w)-f(t,x,v)|^2\nu(dw).
 \tag{NVD3}
\]

No budget is being transferred to a changed law.

## 2. The TKH velocity-noise density is dominated by the actual mark tail

Let g_r be the velocity marginal density of TKH's independent noise.
Self-similarity gives g_r(w)=r^(-d/sigma)g_1(w/r^(1/sigma)).
The fixed-scale marginal is bounded and has an exponential upper tail.
For completeness, TKH's full relative derivative bound passes to the
positive marginal. Integrating its exponential moment on a unit ball
and using that logarithmic derivative bound gives a pointwise exponential
upper tail. In particular sup_z |z|^(d+sigma)g_1(z)<infinity. Therefore

\[
                 g_r(w)\le C r |w|^{-d-\sigma}
                 \quad(w\ne0).                     \tag{NVD4}
\]

For every actual source (t,x,v), use the full receiver y_v=v+w. Since
the error below is independent of y_x, integration in y_x is exactly
the marginal g_r. The lower row bound q>=q_0 then gives

\[
\begin{split}
 &\sum_i\int h(z)d\mu_i(z)\int G_r(y-\Xi_rz)
       |f(t,x,v)-f(t,x,y_v)|^2dy\\
 &\hspace{35mm}\le {Cr\over q_0}a_f(t).
\end{split}                                        \tag{NVD5}
\]

This includes all receiving velocities, including outside the current
physical box. The field there is its genuine inherited global classical
field. No source--receiver symmetry of q is used.

## 3. First replace the original bit by the actual field

Define X_f by NVD2 with Cov(f,q_w) in place of Cov(I,q_w), retaining
the same u and same actual posterior. The exact covariance identity and
TKH's relative second-derivative estimate give

\[
 |{\cal X}_I-{\cal X}_f|
 \le {C\over r}\sum_i\int h|I-f|d\mu_i
 \le {C\alpha+o_j(1)\over r}.                        \tag{NVD6}
\]

One direct verification pairs w with -w in NVD2 before estimating.
Both q_w and its observed numerator are even in w, while

\[
 |\delta_w^2u|\le C\min(1,|w|^2r^{-2/\sigma}).
\]

The two covariance pieces are then bounded by the same source
L1 error in NVD3. No derivative of f or q is needed.

## 4. Keep a shrinking small-mark part separate

Let 0<delta<=1 and eta=|w|r^(-1/sigma). At eta<=delta the original
coefficient numerator and posterior satisfy the relative-derivative
bounds

\[
 |\delta_w{\cal W}_I^w|\le C\eta P u(1-u),\qquad
 |\delta_wu|\le C\eta ,
\]

up to the uniform endpoint comparison for eta<=1. Hence the original
paired current on this region obeys

\[
 \left|{\cal X}_I^{\,\eta<\delta}\right|
                       \le {C\delta^{2-\sigma}\over r}.
 \tag{NVD7}
\]

This is the sole place where small marks are estimated separately. They
are paid by NVD7, rather than discarded. Directly differentiating
f(t,x,y_v) at these marks would require an unavailable uniform classical
derivative; this note makes no such move.

## 5. On the remaining marks only spatial label variation remains

For each output define the receiving field

\[
                 f^x_y(Z)=f(t,X,y_v).
\]

It depends on the latent spatial coordinate and the common observed
velocity, but not on the latent velocity. Define the directed current

\[
 {\cal X}^{x,\delta}
 =-2\iint_{\eta\ge\delta}
 P(y)\operatorname{Cov}_{\Pi_y}(f(t,X,y_v),q(t,Z,w))
                           \delta_wu(y)\,dy\,\nu(dw).
 \tag{NVD8}
\]

This uses the original q at the original physical sender. It does not
replace q(t,x,v,w) by q(t,x,y_v,w).

For any bounded q, conditional covariance changes by at most
2q_1 times the conditional absolute field error. Cauchy under the actual
observation law and NVD5 give, at each mark,

\[
 \int P\left|
 \operatorname{Cov}(f(t,X,V)-f(t,X,y_v),q_w)\right|dy
                         \le C\sqrt{r a_f(t)} .
\]

Since |delta_wu|<=1 and
int_(eta>=delta)nu(dw)=C delta^(-sigma)/r, it follows that

\[
 |{\cal X}_f^{\,\eta\ge\delta}-{\cal X}^{x,\delta}|
                   \le C\delta^{-\sigma}
                                     \sqrt{a_f(t)/r}. \tag{NVD9}
\]

All velocities outside the small annulus are retained in this estimate.

## 6. A vanishing error on the actual polynomial floor

Let L_f=1+log(H/r_f). Integrate NVD6--9 and use NVD3 and Cauchy in time.
At every fixed horizon in the declared compact positive interval,

\[
 \left|\int_0^{T-r_f}
       ({\cal X}_I-{\cal X}^{x,\delta})dt\right|
 \le C\left[
 \alpha L_f+\delta^{2-\sigma}L_f
       +\delta^{-\sigma}\sqrt{\alpha L_f}\right]+o_j(1).
 \tag{NVD10}
\]

The classical limit is taken first at fixed alpha, r_f and delta.
For NPR's r_f=alpha^(sigma K), choose

\[
 \delta_\alpha=[\log(1/\alpha)]^{-p},
 \qquad p>{1\over2-\sigma}.
\]

Every term in NVD10 tends to zero. The same conclusion holds after
integration over a fixed finite horizon interval. Thus NPR27 is
equivalently testable with X_I replaced by X^(x,delta_alpha), keeping
the identical positive D_q,m and native S terms.

The tower property makes the unresolved spatial nature explicit:

\[
 \operatorname{Cov}_{\Pi_y}(f(t,X,y_v),q_w)
 =\operatorname{Cov}_{X\mid Y=y}
 \left(f(t,X,y_v),\mathbb E[q_w\mid X,Y=y]\right).
 \tag{NVD11}
\]

The coefficient conditional mean remains bounded, but no spatial
regularity or favorable sign has been established.

## 7. The exact outstanding step

NVD5 is a paid velocity receiving estimate. It does not pay
T f(t,x,y_v) along a deterministic future characteristic, because the
native material budget is on the actual physical occupation law,
not on these receiving points at subsequent times. Nor does NVD11
create a common spatial density for the two colors.

The next action is therefore an actual-law transport/occupation
estimate for the spatial covariance in NVD8, or a signed comparison
with NPR's still-unspent deformed square and curvature. Replacing that
step by an arbitrary-prior spatial inequality, a frozen postmark path,
or a generic terminal-density assertion would exceed this lemma.

Sources: CPB v2 9c264371414cff9e6206dfe9c9abb6c36147c00d;
TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e;
PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c;
NPT31 63dad1856cec0e5bc8ef8281d73c9754c26355cf;
NPR31 v2 6701e4b48e0e6bda299adf99c30bd9d35faebad4.

