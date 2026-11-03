# Normalized spatial profiles can have a positive instantaneous entropy deficit

Date: 2026-11-03. Author: `/root/defect`.
Status: complete static calibration and quantitative scope separation;
independent audit requested. Abbreviation: NSE.

This is a two-color, spatial-terminal, sharp-modulus refinement of LER's
one-color cosine diagnostic. It shows that original receiving energy
alone cannot pay the signed entropy deficit pointwise, even with the
normalized spatial modulus and almost exact opposite anchor values.
It is NOT a normalized evolving failure family. Its missing actual
small-source premise is proved to fail by a fixed amount, not silently
omitted.

## NSE1. One fixed tuple and a family with the sharp spatial modulus

Fix d=1, `0<sigma<2`, and `0<lambda<Lambda`. Write D=Lambda-lambda.
Let alpha tend to zero and set

\[
 a={\alpha\over1+\sigma},\quad
 r(x)=\operatorname{dist}(x,2\mathbb Z)\in[0,1],\quad
 f_\alpha^0(x)=r(x)^a.                              \tag{NSE1}
\]

The function r is 1-Lipschitz and `|s^a-t^a|<=|s-t|^a` for a<=1.
Thus f_alpha^0 is periodic, belongs to [0,1], has global spatial
C^a seminorm at most one, and takes exactly 0 and 1 at x=0 and x=1.

For a smooth version, convolve periodically with a nonnegative even
smooth probability kernel of width epsilon_alpha, choosing

\[
                 \epsilon_\alpha^a=\alpha^2.
\]

Call the result f_alpha. Then

\[
\begin{split}
 &0\le f_\alpha\le1,\qquad [f_\alpha]_{C^a}\le1,\qquad
 \|f_\alpha-f_\alpha^0\|_\infty\le\alpha^2,\\
 &f_\alpha(0)\le\alpha^2,\qquad
 1-f_\alpha(1)\le\alpha^2,\qquad
 f_\alpha'(0)=f_\alpha'(1)=0.
\end{split}                                             \tag{NSE2}
\]

The last equality follows from reflection symmetry at both extrema.
For the phase field `c_alpha(t,x,v)=f_alpha(x)`, these are the exact
same-time kinetic alpha modulus and almost exact unit-separated anchor data.
Moreover

\[
 \Gamma_k c_\alpha=0,\qquad L_k c_\alpha=0
                  \quad\hbox{at every phase and for every row}.   \tag{NSE3}
\]

Its transport source `v f_alpha'(x)` vanishes on both entire anchor
velocity fibers. This last assertion is only a pointwise source-jet
statement, not a small integrated source on a kinetic path.

## NSE2. A genuine additive backward continuation of that same terminal test

Use terminal F=f_alpha and the constant upper additive row a=Lambda.
At remaining time h>0 its spatial continuation is

\[
 u_\alpha(x,v)=P_{\tau_h}f_\alpha(x+hv),\qquad
 \tau_h={\Lambda h^{1+\sigma}\over1+\sigma},               \tag{NSE4}
\]

where P_tau has generator
`L_0 g=(1/2) integral delta_j^2 g |j|^(-1-sigma)dj`.
If `c_sigma=integral(1-cos j)|j|^(-1-sigma)dj`, its multiplier on
the period-two n-th Fourier mode is
`exp[-c_sigma tau |n pi|^sigma]`.

Take the same compact velocity prior on both colors:

\[
 I=i:\quad X=i,\qquad V\sim\operatorname{Unif}[1/h,3/h],
               \qquad i=0,1.                              \tag{NSE5}
\]

The mixture is balanced. Its actual-source wrong color is at most
alpha squared by NSE2, and its receiving energy is exactly zero by
NSE3. Its focal coordinate Y=X+hV is Haar modulo two on EACH branch.
The compact prior and h will be fixed independently of alpha.

Put delta=alpha and define the two correct probabilities

\[
 q_{0,\alpha}(y)=\alpha+1-P_{\tau_h}f_\alpha(y),\qquad
 q_{1,\alpha}(y)=\alpha+P_{\tau_h}f_\alpha(y).
                                                        \tag{NSE6}
\]

For either label and each spatial mark j=h w, let m,e,h_ent be HSE's
paired relative curvature, heat and entropy curvature. Haar invariance
gives EXACTLY

\[
 E h_{\rm ent}=0,\qquad E m=-E e\le0.              \tag{NSE7}
\]

For example, the first equality is the zero mean of the centered
difference of -log q. The second follows from h_ent=m+e. Thus the
instantaneous LER sign rule selects the constant UPPER reference for
every mark and for both labels, exactly as used in NSE4.
No selector sign is imposed contrary to its defining response.

## NSE3. The small-alpha low-color limit is a nonconstant smooth probability ratio

Let `ell(x)=-log r(x)`, an integrable period-two function. Since

\[
 0\le {1-r(x)^a\over\alpha}
       \le {\ell(x)\over1+\sigma},
\]

dominated convergence and NSE2 show, after the positive-time convolution,

\[
 {q_{0,\alpha}\over\alpha}\longrightarrow
 Q_h:=1+{1\over1+\sigma}P_{\tau_h}\ell
                  \quad\hbox{in }C^2(\mathbb R/2\mathbb Z),       \tag{NSE8}
\]

and `q_(1,alpha)->1` in C^2. The mollification error divided by alpha is
O(alpha); the fixed positive-time convolution bounds all required
derivatives. In particular Q_h>=1.

Its mean is `Qbar=1+1/(1+sigma)`, since the Haar mean of ell is one.
Its first cosine coefficient is nonzero. More explicitly,

\[
 \widehat\ell(n)=\int_0^1(-\log x)\cos(n\pi x)dx
          ={\operatorname{Si}(n\pi)\over n\pi}>0
                    \quad(n\ge1),                         \tag{NSE9}
\]

where `Si(z)=integral_0^z sin(t)/t dt`. Integration by parts proves
the equality. Positivity at positive integer multiples of pi follows
by grouping successive half-wave integrals, whose magnitudes decrease.

As h tends to infinity,

\[
 Q_h=\overline Q+\beta_h\cos(\pi y)+o_{C^2}(\beta_h),\qquad
 \beta_h={2\operatorname{Si}(\pi)\over\pi(1+\sigma)}
           e^{-c_\sigma\tau_h\pi^\sigma}>0.                \tag{NSE10}
\]

The higher-mode estimate follows directly from the Fourier multipliers;
their C^2 sum is `O(exp[-c_sigma tau_h (2pi)^sigma])=o(beta_h)`.

## NSE4. A common memoryless row creates a positive FULL-mark signed deficit

At the low anchor fiber choose the original row at each mark to be
lambda on positive entropy curvature and Lambda on negative entropy
curvature. At the high anchor fiber use Lambda. This is ONE common
Borel source row, not a label-dependent prescription: for example let
chi(x) be a smooth cutoff with chi(0)=1, chi(1)=0, 0<=chi<=1, and set

\[
 k_\alpha(x,v,w)=\Lambda-D\chi(x)
             1_{\{h_{0,\alpha}(x+hv,hw)>0\}},              \tag{NSE11}
\]

where h_(0,alpha) is the centered curvature of -log q_(0,alpha).
It is even in w and satisfies the fixed original bounds everywhere.
No state or mark regularity is required by the problem.

For the low branch, NSE7 and the exact HSE signed expression imply

\[
\begin{split}
 R_{0,\alpha}
 &=\int[\Lambda E m_0-E(k_\alpha h_0)]\nu(dw)\\
 &=h^\sigma\left[
       D\int E(h_{0,\alpha})_+\,\nu(dj)
          -\Lambda\int E e_{0,\alpha}\,\nu(dj)\right].
\end{split}                                             \tag{NSE12}
\]

For any positive periodic q, Haar invariance also gives the exact
paired heat formula

\[
 E e(j)={1\over2}E\,{[q(Y+j)-q(Y)]^2\over q(Y+j)q(Y)}.
                                                        \tag{NSE13}
\]

Indeed the paired average of the two ratios equals half the average
of `q(Y+j)/q(Y)+q(Y)/q(Y+j)`. The mean centered log curvature is zero.

For Q_h from NSE10, uniformly in marks,

\[
 \int E e_{Q_h}(j)\nu(dj)\le C\beta_h^2,
\]

whereas

\[
 \int E(h_{Q_h})_+\nu(dj)\ge c\beta_h
                         \quad\hbox{for all sufficiently large }h.
                                                        \tag{NSE14}
\]

For the second bound, the leading centered entropy curvature is

\[
 {\beta_h\over\overline Q}(1-\cos\pi j)\cos\pi Y.
\]

The Haar mean of the positive part of cos(pi Y) is 1/pi, and
`integral(1-cos pi j)nu(dj)>0`. The C^2 remainder is
`o(beta_h) min(|j|^2,1)`, which is integrable because sigma<2.
The first bound follows from NSE13 and
`|Q_h(Y+j)-Q_h(Y)|<=C beta_h min(|j|,1)`.

Fix h sufficiently large, depending only on the fixed tuple, so that

\[
 D c\beta_h-\Lambda C\beta_h^2>0.                 \tag{NSE15}
\]

This is possible for EVERY fixed strict contrast lambda<Lambda.
Now keep this h fixed as alpha tends to zero. NSE8 and uniform C^2
envelopes permit dominated convergence in the full mark integrals;
the small-mark bounds use `min(|j|^2,1)`, not a first-increment
positive part. The high branch has k=a=Lambda, hence signed excess
equal to minus its heat, which tends to zero as q_(1,alpha)->1.
Consequently the balanced mixture satisfies

\[
 \liminf_{\alpha\downarrow0}R_\alpha\ge c_*>0.     \tag{NSE16}
\]

All constants are fixed before alpha varies. Thus full original
receiving energy zero, normalized global spatial modulus, almost exact
opposite anchors, compact common velocity prior, a spatial terminal F,
and the correct instantaneous entropy-selector sign do NOT imply a
pointwise o(1) bound on the actual-row signed response.

This is stronger static information than a one-color tiny cosine.
It still does not impose the actual forward evolution of the two
populations through a fixed time interval.

## NSE5. The missing actual small-source premise fails quantitatively

Start ANY actual kinetic law from the low branch in NSE5, with the
same full stable upper bound and transport X'=V. The conditional
stable maximal estimate gives

\[
 P\left(\sup_{s\le t_0}|V_s-V_0|>{1\over2h}\right)
                     \le C\Lambda t_0 h^\sigma.
\]

Choose once `t_0>0`, independent of alpha, so small that this upper
bound is at most 1/4 and `7t_0/(2h)<1/2`. On the complementary event,

\[
       {t_0\over2h}\le X_{t_0}\le {7t_0\over2h}<1/2.
\]

NSE1--2 therefore give

\[
 E f_\alpha(X_{t_0})
   \ge {3\over4}\left[\left({t_0\over2h}\right)^a
                                  -\alpha^2\right]
                   \longrightarrow {3\over4}.             \tag{NSE17}
\]

The initial low-color error is at most alpha squared. Hence no such
actual law can retain the MRP O(alpha) color fidelity on this fixed
interval. Since f_alpha is smooth and independent of v, its actual
path has no jump energy and is continuous finite variation:

\[
 f_\alpha(X_t)-f_\alpha(X_0)
                      =\int_0^t V_s f_\alpha'(X_s)ds.
\]

Its expected total source variation is at least the mean change in
NSE17, and is therefore bounded below by a fixed positive constant for
small alpha (or is infinite). This is the precise failed normalized
premise. Pointwise zero source jets at the two initial fibers do not
control that pathwise source.

NSE consequently does not refute a full-horizon estimate that uses
the actual MRP source budget and chronology. It explains why a closing
HSE argument must use them: neither the sharp modulus nor the complete
instantaneous receiving-energy geometry can supply the missing payment
on their own. The unrestricted target remains unresolved.

Sources: exact HSE identity `defect_entropy_heat_aware_signed_envelope.md`,
frozen `78fd64604e45ec71d1892d54df85e05e0c450f39`; FST spatial terminal
interface and BOR additive continuation. The Fourier limit, fixed-row
static construction, full-mark positivity, and quantified source failure
are derived here.
