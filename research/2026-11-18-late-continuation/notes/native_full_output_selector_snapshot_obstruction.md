# A negative full output current for the exact folded selector at one native snapshot

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NGC31**, version 1.
Status: complete local frozen calibration. Independent audit requested.
This is NOT a fixed-future native family and is NOT a counterexample to
the repository's original Holder theorem.

The older PRC-S v2 (a2fa538586a985a5fd984c9af00d4bddefb30d23)
produces an adverse signed covariance on a fixed output/mark patch.
The construction below makes the ENTIRE output and full stable-mark
physical Brier current negative, at one finite fixed ellipticity tuple.
The prior is a genuine product-velocity birth. The row is the exact
folded sign selector on its actual source slices. Local original-field
work, the strict folded source, and the exponential convexity source
all tend to zero there. Keeping the complete NPS31 surpluses does not
remove the negative snapshot.

Consequently any successful EMB/NPS native payment must use the actual
time history or another global hypothesis. The unused half-Phi source
and same-output Jensen gap cannot supply a universal instantaneous
coercivity assertion by themselves.

## 1. A TKH product prior with a nonconstant velocity posterior

It suffices to work in d=1 and any fixed 0<sigma<2. Fix observation
age r=1 and TKH29 v2's actual observer with amplitude a>0 small enough
for the eventual lambda=1 lower bound. Let (B,A) be its position and
velocity noise. Its jumps at intrinsic age s are (s w,w), with
positive rate

\[
             a e^{-|w|/s^{1/\sigma}}|w|^{-1-\sigma}dw\,ds.
\]

The noise has finite second moments. Write

\[
 c_s=a\int w^2e^{-|w|/s^{1/\sigma}}|w|^{-1-\sigma}dw>0.
\]

Then for Z=B-A,

\[
 \operatorname{Cov}(Z,A)=\int_0^1(s-1)c_s\,ds<0.      \tag{NGC1}
\]

Take an independent centered Gaussian velocity V with strictly positive
density rho on the whole line. The joint noise (Z,U)=(B-A,V+A)
therefore also has the strictly negative covariance in NGC1.
It has a positive smooth density k(z,u).

For a spatial separation L>0, take the equal tagged product prior

\[
 d\mu_0={1\over2}\delta_0(dx)\rho(v)dv,\qquad
 d\mu_1={1\over2}\delta_L(dx)\rho(v)dv.                \tag{NGC2}
\]

In the coordinates s=y_x-y_v, eta=y_v, its two observed densities are
k(s,eta)/2 and k(s-L,eta)/2. The actual physical output direction
D_1 w=(w,w) changes eta while keeping s fixed.

There exists an L exceeding any preassigned finite L_0 for which the
posterior u_L is NOT invariant in that direction. Here is a proof
that does not presume a Gaussian formula for the TKH density. If the
posterior were invariant for every L>=L_0, then for every such L

\[
             {k(s-L,\eta)\over k(s,\eta)}
\]

would be independent of eta. Equivalently the conditional distribution
of U given Z=s would be L-periodic in s. Differences of two admitted
positive periods yield every real period. Smooth positivity then makes
that conditional distribution constant in s. This would make Z and U
independent, contrary to NGC1. Fix one such L.

Use this fixed actual prior and kernel to define

\[
 P_i=G_1*(\Xi_1)_\#\mu_i,\quad P=P_0+P_1,\quad u=P_1/P,
 \qquad \beta_0=u^2,\quad\beta_1=(1-u)^2,
\]

\[
 B_i(v)=\int G_1(y-(x_i+v,v))\beta_i(y)dy,\qquad
                         x_0=0,\quad x_1=L.          \tag{NGC3}
\]

These are bounded smooth functions of v. Their derivatives through
every fixed order are bounded by TKH's relative derivative bounds.
The constant-row physical current has the exact PBS identity

\[
 {\cal D}:={1\over2}\sum_i\int d\mu_i(x,v)
                   \int\delta_w^2B_i(v)\nu(dw)
       =\iint P(y)[u(y+D_1w)-u(y)]^2dy\,\nu(dw)>0.
                                                               \tag{NGC4}
\]

All marks are present. Finiteness follows from the bounded second
derivatives at small w and bounded values at large w. Strict positivity
follows from the noninvariance just proved.

NGC2 is also the shape of a genuine product receiving source:
for incoming velocities in a fixed compact interval, a sufficiently
small fixed multiple of rho(v')dv' is dominated by the lower stable
jump measure. No replaced or color-revealed observation is used.

## 2. There is strictly negative curvature somewhere in the same full integral

Put

\[
 {\cal A}={1\over2}\sum_i\int d\mu_i\int
                   |\delta_w^2B_i(v)|\nu(dw),\qquad
 {\cal N}_-={1\over2}\sum_i\int d\mu_i\int
                   (-\delta_w^2B_i(v))_+\nu(dw).
\]

Thus \({\cal A}={\cal D}+2{\cal N}_-\). In fact

\[
                         {\cal N}_->0.              \tag{NGC5}
\]

Otherwise strict positivity of rho, continuity, and positivity of the
mark density would force every centered second difference of each B_i
to be nonnegative at every v,w. Each B_i would be convex, hence constant
because it is bounded. That contradicts NGC4.

Take lambda=1 and choose one finite Lambda sufficiently large that

\[
                {\lambda\over2}{\cal D}
                             -\Lambda{\cal N}_-<0.   \tag{NGC6}
\]

The contrast is fixed from now on and does not depend on the small
native parameter below.

## 3. Realize the minimizing row by one smooth two-color field

Let r_0(w)=min(w^2,1), as in the original selector, and
psi(t)=t/sqrt(1+t^2). For a fixed finite multiplier M>0 define on the
source slices

\[
 q_M(x_i,v,w)
  ={\Lambda+\lambda\over2}
       -{\Lambda\over2}
           \psi\left({M\delta_w^2B_i(v)\over r_0(w)}\right).
                                                               \tag{NGC7}
\]

This is even in w, lies between lambda/2 and Lambda+lambda/2,
and is common to the two colors as a function of the physical state.
Dominated convergence on the complete stable integral gives

\[
\begin{split}
 J_{q_M}
 &:={1\over2}\sum_i\int d\mu_i\int
                   q_M(x_i,v,w)\delta_w^2B_i(v)\nu(dw)\\
 &\longrightarrow
 {\,\Lambda+\lambda\over2}{\cal D}
                     -{\Lambda\over2}{\cal A}
 ={\lambda\over2}{\cal D}-\Lambda{\cal N}_-<0 .
\end{split}                                                       \tag{NGC8}
\]

Choose M finite so that \(J_{q_M}\le-c_*\) for some fixed \(c_*>0\).

Choose a smooth spatial cutoff theta equal to zero near x_0 and to
one near x_1, with values in [0,1]. For sufficiently small alpha put

\[
\begin{split}
 W_\alpha(t,x,v)
  ={}&[1-\theta(x-tv)]\alpha^2[C+M B_0(v)]\\
    &+\theta(x-tv)\{1-\alpha^2[C+M B_1(v)]\},
\end{split}                                                       \tag{NGC9}
\]

where C>=1 is fixed. This is one bounded smooth function with
\(0<W_\alpha<1\), and its kinetic material derivative is exactly zero.
At t=0 on the two source slices its true fold H=min(W,1-W) is
\(\alpha^2(C+M B_i(v))\) for every receiving velocity v. Hence the
exact CPB/GSM folded selector

\[
 q_\alpha(t,z,w)
 ={\Lambda+\lambda\over2}
       -{\Lambda\over2}
        \psi\left({\delta_w^2H(t,z)\over
                   \alpha^2(1+t)^{-2}r_0(w)}\right)   \tag{NGC10}
\]

agrees EXACTLY with NGC7 at t=0 on both actual source slices.

The fold may be smoothly regularized in a fixed gray band, where the
source slices never lie. This gives the usual classical row stage
while preserving NGC7 there. Its phase derivatives may depend on alpha;
no uniform derivative bound is asserted or used. At the frozen prior,
there is one actual sender row and every true velocity receiver.

## 4. Local native budgets and a true receiving barrier

On both source slices, uniformly in v,

\[
 |W_\alpha-i|\le C_M\alpha^2,\quad
 {\cal A}_{W_\alpha}\le C_M\alpha^2,\quad
 \int q_\alpha|\Delta_wW_\alpha|^2\nu(dw)
                                      \le C_M\alpha^4. \tag{NGC11}
\]

These are full stable-mark estimates. The material derivative is zero.
For any fixed original admissible even row, the actual original PDE
source there is therefore O(alpha^2), with its original sign retained.
No small global fixed-future source is claimed.

If a bounded exponential and literal far receiving decay are desired,
take a smooth nonnegative logarithmic range function

\[
 \Psi(x,v)=\log(2+x^2+v^2),
\]

and, on a fixed short time interval beginning at zero, set

\[
 F_\alpha=H+\alpha^2[D\Psi+C_0(H_0-t)].              \tag{NGC12}
\]

Here D>0 is fixed and C_0 is then chosen large. The range is nonnegative
and tends to infinity at true far phase receivers, for every fixed
alpha. The quantities \(|T\Psi|\) and
\(\int|\delta_w^2\Psi|\nu(dw)\) are uniformly bounded: the former follows
from \(|xv|/(2+x^2+v^2)\le1/2\), and the latter from bounded local
derivatives and logarithmic full tails.

On the actual source slices at t=0, all fold receivers are on the
same original branch, so the fold crossing remainder vanishes.
Choosing C_0 after the fixed constants gives there

\[
 (\partial_t+v\partial_x+L_{q_\alpha})F_\alpha
       \le-c[{\cal A}_{W_\alpha}+{\cal A}_{\alpha^2D\Psi}]
                                                               \tag{NGC13}
\]

for a fixed c>0. The global nonnegative receiver field and the local
strict source are real. NGC13 is NOT asserted along the entire future
occupation of the original two-source law.

For fixed theta_*>0 put \(h_\alpha=\exp(-\theta_*F_\alpha/\alpha)\).
At the frozen source prior,

\[
 h_\alpha\longrightarrow1\quad\hbox{in }L^1(d\mu_i),\qquad
 \sum_i\int k h_\alpha
   [ {\cal A}_{W_\alpha}+{\cal A}_{\alpha^2D\Psi}]d\mu_i
                                                        =O(\alpha),
\]

\[
 \sum_i\int h_\alpha\int q_\alpha
      \Phi_\infty(h_\alpha'/h_\alpha)\nu(dw)d\mu_i=O(\alpha^2).
                                                               \tag{NGC14}
\]

The Gaussian source moment pays Psi at the sender. Small marks use
the smooth logarithmic increments; large marks are bounded by a
fixed stable moment times powers of log(2+|w|), for sufficiently
small alpha. Thus NGC14 includes the full receiving tails.

## 5. The complete current remains negative, even with every shared surplus

The weighted observed populations converge to NGC3 with the needed
fixed-order relative current bounds. Since q on the actual source
slices is the fixed q_M, dominated convergence gives

\[
                    J_{q_\alpha,h_\alpha}
                               \longrightarrow J_{q_M}<0 .
                                                               \tag{NGC15}
\]

The genuine TKH shape contributes the nonnegative copy debit
D_copy. The complete feature source and product cross tend to zero
by NGC14 and the bounded backprojected Brier derivatives. Therefore
the exact frozen material current of EMB's mass-padded energy tends to

\[
                         J_{q_M}-D_{\rm copy}<0.     \tag{NGC16}
\]

This uses every output and every original physical mark.

Keeping NPS31's exact nonnegative remainders does not change NGC16.
At s=1 the full scalar/output remainder is exactly the debit
\(\int G D_\tau(b_i,b_i')\) previously subtracted in the shared
minimization. It restores the original physical current; it does not
create additional physical production. Quantitatively the displayed
NPS refinement with its retained D_q/2 also stays strictly negative in
the limit: its remainder is at most (2/7)D_q, while
\(X_q+D_q=J_{q_M}<0\). The untouched half-Phi and native source vanish.

The raw compact-velocity decoder of RSD is close to the correct
original bit on each source slice, with O(alpha^2) error. Thus merely
replacing the immutable bit by that spatial decoder cannot invalidate
this local calibration either.

## 6. Exact scope and the history obligation

The construction supplies an actual product prior, an actual
increment-even row, a bounded smooth global field, complete receiving
tails, a local strict native drift, and a negative whole output/mark
current. It strengthens a patch-sign test and rules out a pointwise
source-sensitive coercivity claim using only these local ingredients.

It does not supply the fixed macroscopic future native history needed
by NPR27 or EMB16. In particular, away from the source slices the
transported spatial transition in NGC9 produces real future curvature.
The source estimate NGC13 is local in time and population. Neither the
unchanged original law's complete future fidelity nor its globally
small fixed-strip source is asserted.

The actual future transport of the spatial transition is therefore
exactly the information a successful proof must use. A history estimate
for the combined signed current, its physical square, and its retained
native source remains open and is not refuted by NGC16.

Sources: TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e;
PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c;
PRC-S v2 a2fa538586a985a5fd984c9af00d4bddefb30d23;
EMB31 v1 fccaa59496b2f27bb6c799f25835a34772820041;
NPS31 v2 87b9882d9ab2856a3018073cb36517b88e208382.

