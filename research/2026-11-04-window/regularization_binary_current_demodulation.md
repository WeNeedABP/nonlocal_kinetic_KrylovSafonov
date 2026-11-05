# Binary entropy subtraction retains a common-row coefficient current

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: exact identity and auxiliary countercalibration; independent audit requested.
Abbreviation: BDM. This is not a counterexample to the saved classical Hölder target.

FHB's full latent-source information cannot simply be replaced by the information of the immutable binary tag. Subtracting the colored entropies from the uncolored entropy leaves a source coefficient covariance. A smooth common scalar row can demodulate fine spatial color structure into a coarse observed color current. The example below retains exact kinetic transport and can have a PURE spatial initial label, but it lacks the native classical near-bit field over a fixed positive horizon.

## BDM1. The exact remaining current

At one fixed observation scale, let `p_i` be the two observed colored densities, `p=p_0+p_1`, and `pi_i=p_i/p`. For a physical velocity mark `w`, let

\[
 r_i(z,w)=E[1_{\{I=i\}}k_t(w)K(z-Z_t)],\quad
 r=\sum_i r_i,\quad C_i=r_i-\pi_i r,
 \qquad\sum_i C_i=0.
                                                               \tag{BDM1}
\]

The common observation kernel and the physical jump operator commute in the velocity increment, while any transport/observation commutator must be retained separately. On a finite symmetric mark annulus, the physical jump contribution to the binary information

\[
 \mathcal I=\sum_i\int p_i\log(p_i/p)
\]

is EXACTLY

\[
 \begin{split}
 \mathcal J
 &=\iint\sum_i r_i(z,w)
             [\log\pi_i(z+(0,w))-\log\pi_i(z)]\nu(dw)dz\\
 &=-\iint r(z,w)\operatorname{KL}(\pi(z)\Vert\pi(z+(0,w)))\nu(dw)dz\\
 &\quad+\iint\sum_i C_i(z,w)
             [\log\pi_i(z+(0,w))-\log\pi_i(z)]\nu(dw)dz.
 \end{split}                                                \tag{BDM2}
\]

Adding prior constants to the information does not change this derivative. The first term is favorable. The second is a genuine frozen-observation coefficient covariance. It is present even when the original coefficient is one common deterministic function of the actual phase.

Equivalently, put `theta_i=r_i/r`. At finite cutoff the same expression is

\[
 \mathcal J=\iint r(z,w)
   [\operatorname{KL}(\theta(z,w)\Vert\pi(z))
    -\operatorname{KL}(\theta(z,w)\Vert\pi(z+(0,w)))]\nu(dw)dz.
                                                               \tag{BDM3}
\]

For infinite activity the two nonnegative KL integrals in BDM3 can EACH be infinite even when their signed difference is finite. They may not be separated without a new bound. In particular, an arbitrary frozen source posterior `theta` is not the canonical reverse source-clock posterior from SCB.

## BDM2. A genuine common scalar row with exact X'=V

Work in dimension one and fix `0<sigma<2` and `lambda<Lambda`. Normalize the real isotropic stable generator `L_0` by

\[
 L_0 e^{i\xi v}=-|\xi|^\sigma e^{i\xi v}.
\]

Choose fixed `a_0,delta>0` with `[a_0-delta,a_0+delta]` inside `[lambda,Lambda]`. For every integer `n>=4`, use the common smooth row

\[
 k_n(x,v,w)=a_n(x):=a_0+\delta\cos((n-1)x).                 \tag{BDM4}
\]

Let `X_0` be uniform on one period `[0,2pi)`, let `V_0=0`, and run the actual kinetic stable equation with generator

\[
 v\partial_x+a_n(x)L_0.
\]

This is a literal smooth positive stable-SDE law; equivalently its velocity coefficient is `a_n(X)^(1/sigma)`. Its physical paths satisfy `X'=V`. Spatial periodicity is used only to compute with the observable `X mod 2pi`; the actual state can remain on the real line.

Choose one fixed `eta in (0,1/8)` and set `epsilon_n=1/n`. Initially sample the immutable binary tag with conditional probability

\[
 P(I=1\mid X_0=x)=\tfrac12+\eta\cos(nx)-\varepsilon_n\cos x.
                                                               \tag{BDM5}
\]

Its prior is one half. Both colors use exactly the same row and actual dynamics.

## BDM3. A fixed correlated Gaussian observation

Independently observe

\[
 (X_t+G_x\bmod2\pi,\ V_t+G_v),\qquad
 \operatorname{Cov}(G_x,G_v)
       =h\begin{pmatrix}a&c\\c&1\end{pmatrix},
 \quad a>c^2,\quad c\ne0.
                                                               \tag{BDM6}
\]

The age `h>0` is fixed; it can be taken to be one. Put `q=a-c^2>0`, `s_m=exp(-qhm^2/2)`, and let `g_h(v)` be the centered Gaussian density with variance `h`. Densities in `x` below are relative to normalized Haar measure.

At physical time zero the uncolored observed density is `p_h(x,v)=g_h(v)`. Conditional on the observed velocity `v`, the Gaussian spatial noise has mean `cv` and variance `qh`. Therefore the observed tag posterior is exactly

\[
 \pi_h(x,v)=\tfrac12+
       \eta s_n\cos[n(x-cv)]-\varepsilon_n s_1\cos(x-cv).
                                                               \tag{BDM7}
\]

Let `I_h(t)` be the mutual information between the immutable tag and this observed phase. It is the integral of

\[
 p_h\Phi(\pi_h),\qquad
 \Phi(z)=z\log(2z)+(1-z)\log(2(1-z)).
\]

Since `Phi(1/2+u)=2u^2+O(u^4)`, the exact auxiliary derivative at time zero satisfies

\[
 -\partial_h I_h(0)
       =q e^{-qh}\varepsilon_n^2+o(\varepsilon_n^2).
                                                               \tag{BDM8}
\]

All high spatial Fourier modes are exponentially small in `n^2` at this fixed observation age. Differentiation in `h` only adds polynomial factors.

## BDM4. Actual physical differentiation creates a larger positive current

The true initial velocity is zero. Thus the transport contribution to the ORIGINAL initial forward derivative is zero, before observation. Dynkin's formula applied to the smooth observation kernels gives

\[
 \partial_t p_h|_{t=0}=L_0^v P_h(a_n\mu_0),\qquad
 \partial_t p_{1,h}|_{t=0}=L_0^v P_h(a_n\pi_n\mu_0).
                                                               \tag{BDM9}
\]

These are actual-law derivatives; no common-row identity is imposed after observation. The product in the second numerator contains

\[
 \delta\eta\cos((n-1)x)\cos(nx)
       ={\delta\eta\over2}\cos x
        +{\delta\eta\over2}\cos((2n-1)x).                 \tag{BDM10}
\]

The low mode in BDM10 survives the fixed observation. The original low color mode has the OPPOSITE sign in BDM5, so this newly created mode increases the observed binary information.

For an explicit computation, put `theta=x-cv`. The Fourier eigenfunction identity and integration in `x` give

\[
 \int_{\mathbb R}\int_{\mathbb T}
       \cos\theta\,L_0^v[g_h(v)\cos\theta],dx\,dv
                                      =-{|c|^\sigma\over2}.
                                                               \tag{BDM11}
\]

Indeed integrate the complex velocity expression against `exp(icv)` and move `L_0` onto that bounded smooth exponential. The generator identity gives `-|c|^sigma`, while `integral g_h=1`. This is valid at every `0<sigma<2`.

Differentiate `I_h=integral p_h Phi(p_1/p_h)` using BDM9. The main term from `Phi'=4(pi_h-1/2)+O((pi_h-1/2)^3)` and BDM10--11 is

\[
 \boxed{\quad
 \partial_t I_h(0)
  =\delta\eta |c|^\sigma e^{-qh}\varepsilon_n
      -2a_0|c|^\sigma e^{-qh}\varepsilon_n^2
      +o(\varepsilon_n^2)>0.
 \quad}                                                     \tag{BDM12}
\]

The uncolored zero spatial mode contributes no extra leading term: averaging any function of `cos(x-cv)` over `x` gives a constant independent of `v`, and `integral L_0 g_h=0`. The other uncolored modes and all omitted colored modes have exponentially small coefficients; applying `L_0` to the modulated Gaussian costs only a polynomial in their frequency. These facts justify the stated remainder.

Combining BDM8 and BDM12,

\[
 {\partial_t I_h(0)\over-\partial_h I_h(0)}
        \sim {\delta\eta |c|^\sigma\over q}\,n
                                        \longrightarrow\infty.
                                                               \tag{BDM13}
\]

Consequently no uniform inequality bounding this physical binary current by a structural multiple of its auxiliary binary information dissipation can hold in this general common-row observation class. Adding a fixed multiple of the latter to the left side does not repair the inequality. This directly identifies the missing term in a proposed subtraction of two one-color entropy estimates.

## BDM5. The initial tag can be a PURE spatial label

The probabilistic labeling in BDM5 is not essential. Here is a deterministic spatial version, which also shows why spatial readability at a SINGLE time is insufficient.

Let `epsilon_n=n^(-1/3)`. Divide the circle into cells centered at `x_j=2pi j/n`, of length `2pi/n`. In cell `j`, let `E_n` be the centered subinterval of relative length

\[
 p_j=\tfrac12-\varepsilon_n\cos x_j.
\]

Set `I=1_(E_n)(X_0)`. Its prior is exactly one half. For every fixed smooth test `f`, cell integration and the Riemann sum estimate give

\[
 \int1_{E_n}f=\int(\tfrac12-\varepsilon_n\cos x)f+O(\|f\|_{C^1}/n),
\]

and

\[
 \int\cos((n-1)x)1_{E_n}(x)f(x)dx
   =\int{\sin(\pi p(x))\over\pi}\cos x\,f(x)dx
                                +O(\|f\|_{C^1}/n),
 \quad p(x)=\tfrac12-\varepsilon_n\cos x.
                                                               \tag{BDM14}
\]

The sine term in the cell oscillation integrates to zero by the centered geometry. Moreover `sin(pi p(x))=1+O(epsilon_n^2)` in every fixed smooth norm. Applying these identities to the fixed Gaussian observation kernels and their derivatives gives

\[
 \pi_h=\tfrac12-\varepsilon_n s_1\cos(x-cv)+O(\varepsilon_n^3),
\]

and the common-row numerator has an additional low mode
`(delta/pi) s_1 g_h(v) cos(x-cv)+O(epsilon_n^2)`. The errors remain controlled after the velocity stable generator, by its weighted Gaussian derivative bounds. Repeating BDM11--12 yields

\[
 -\partial_h I_h(0)=q e^{-qh}\varepsilon_n^2+o(\varepsilon_n^2),
 \qquad
 \partial_t I_h(0)={2\delta\over\pi}|c|^\sigma
                      e^{-qh}\varepsilon_n+O(\varepsilon_n^2).
                                                               \tag{BDM15}
\]

Thus the ratio still diverges. The tag is now an exact Borel function of the original position at the initial physical time. It is not asserted to remain spatially readable on a fixed positive horizon.

## BDM6. Relation to the native research gate

The example uses a genuine smooth common full-stable row, a compact original initial phase law, and exact transport. Its failure is an algebraic/information obstruction to an unpaid binary-current estimate. It does not provide a common classical near-binary solution with small source over a fixed horizon, opposite normalized sharp anchors, or the native full-curvature ledger. In particular it is not a counterexample to the target or to a theorem that genuinely uses those additional native hypotheses.

SCB, `../2026-11-02-evening/root_source_color_relative_entropy.md`, frozen `45df5aa45263d6f6c63e2f74227f57743686f59c`, pays the discrepancy between ACTUAL event colors and their canonical reverse source-clock colors on disjoint jump categories. Its own SCB4 explicitly does not identify either with BDM1's frozen observation covariance. BHR, `../2026-11-03-window/alternative_binary_entropy_copy_heat_rigidity.md`, frozen `101e220ba6af5c6bef3ce634d722d071b86af4ac`, separately retains the nonzero copy-heat boundary for spatially readable labels. Both sources were read in full before this calculation.

The remaining native obligation is therefore concrete: derive a compensated identity that converts BDM2's covariance current into a paid native curvature/source or canonical receiving-clock term, and retain its transport and observation faces. A bounded binary entropy by itself does not perform that conversion.
