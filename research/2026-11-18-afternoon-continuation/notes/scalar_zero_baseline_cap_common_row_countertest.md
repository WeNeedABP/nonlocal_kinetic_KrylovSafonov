# A finite-prior obstruction to a small-power clock for the zero-baseline cap

**CPC30 v1, 18 November 2026.**
Countertest proposed by /root; full-phase calculation and independent verification by /root/repository_identity.

**Status: proved auxiliary obstruction.** The zero-baseline, linear-through-origin cap of the degree-one binary geometric entropy does not inherit a frozen Gaussian clock whose adverse coefficient is proportional to p uniformly in the cap parameter and the colored priors. The countertest uses finite atomic priors, one common smooth increment-even uniformly elliptic physical row, and every original stable mark. It is not a counterexample to the repository's Hölder target.

The untruncated geometric entropy theorem DFG28 is not challenged. Its exact source is blob `6c45f5ef67f64b5b5614a29d4c998a536cff4dde`. The positive-kernel theorem PKC28, blob `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`, also remains intact: the capped functional here has Euler degree one, not the sublinear Euler bound with coefficient p.

## 1. The proposed zero-baseline cap

Fix 0<p<=1/2 and 0<epsilon<1/2. Put

\[
 h_p(u)=[u(1-u)]^p,\qquad h=h_p(\epsilon),\qquad m=h/\epsilon.
\]

Define the symmetric concave cap

\[
 \widehat h_{p,\epsilon}(u)=
 \begin{cases}
 m\,u,&0\le u\le\epsilon,\\
 h_p(u),&\epsilon\le u\le1-\epsilon,\\
 m(1-u),&1-\epsilon\le u\le1.
 \end{cases}
 \tag{1}
\]

The function is continuous and concave, and vanishes at both pure colors. Its downward derivative jump at epsilon is

\[
 \Delta=m-h_p'(\epsilon)
 ={h\over\epsilon}
 \left[1-{p(1-2\epsilon)\over1-\epsilon}\right]>0.
 \tag{2}
\]

For positive observed densities P_0,P_1, write

\[
 P=P_0+P_1,\qquad u=P_1/P,\qquad
 F(P_0,P_1)=P\widehat h_{p,\epsilon}(u),\qquad E=\int F.
 \tag{3}
\]

At a point away from the two junctions its population first variations are

\[
 F_0=\widehat h-u\widehat h',\qquad
 F_1=\widehat h+(1-u)\widehat h'.
 \tag{4}
\]

They are nonnegative, bounded by m, and satisfy
(1-u)F_0+uF_1=\widehat h(u). Below the lower junction,

\[
 F_0=0,\qquad F_1=m.
 \tag{5}
\]

Immediately above the lower junction their limiting values are

\[
 A_0=h-\epsilon h_p'(\epsilon),\qquad
 A_1=h+(1-\epsilon)h_p'(\epsilon).
 \tag{6}
\]

In particular,

\[
 A_0=\epsilon\Delta,\qquad
 \epsilon(A_1-m)=-(1-\epsilon)A_0.
 \tag{7}
\]

This jump in the first variations is the obstruction.

## 2. A finite prior and one common smooth row

Let the physical velocity dimension be d>=1, let L:R^d->R^n be the full-rank mark map in the chosen kinetic chart, and fix an actual positive Gaussian covariance Gamma. Set

\[
 A=L^T\Gamma^{-1}L.
\]

Choose a unit eigenvector e of A with eigenvalue kappa^2>0. At the time of the current test, the three physical states have phase coordinates

\[
 z_0=0,\qquad z_\pm=\pm(a/\kappa)Le,\qquad a>0.
\]

Use the finite colored priors

\[
 \mu_0=(1-\epsilon)\delta_{z_0},\qquad
 \mu_1={\epsilon\over2}(\delta_{z_+}+\delta_{z_-}).
 \tag{8}
\]

These states can have the same physical position. In free coordinates at physical time s, L=L_s=(-sI,I)^T and z_\pm correspond to X=0, V=+/- (a/kappa)e. In a future-free chart the same statement holds with L=(rI,I)^T.

Assume lambda<Lambda. A single original row achieving the desired rates is

\[
 q_a(v,w)=c_a(v)
 =\lambda+(\Lambda-\lambda)
       \sin^2\!\left({\pi\kappa\,e\cdot v\over2a}\right).
 \tag{9}
\]

It is smooth, belongs to [lambda,Lambda], and is even in w because it is independent of w. At the three sending states,

\[
 c_a(0)=\lambda,\qquad
 c_a(\pm(a/\kappa)e)=\Lambda.
 \tag{10}
\]

Thus the two colors do not have different equations or different prescribed rows. They sample one common state-dependent row at different actual sender velocities. No bound on the velocity derivatives of that row is an assumption of the proposed theorem.

Let G=G_Gamma. The observed densities are

\[
 P_0=(1-\epsilon)G,\qquad
 P_1=\epsilon G_a,\qquad
 G_a(y)={G(y-z_+)+G(y-z_-)\over2}.
 \tag{11}
\]

The normalized projected output

\[
 t={e^TL^T\Gamma^{-1}y\over\kappa}
\]

is a standard normal random variable under G(y)dy. Exactly,

\[
 {G_a(y)\over G(y)}
       =e^{-a^2/2}\cosh(at)=:R_a(t).
 \tag{12}
\]

Since
u_a=\epsilon R_a/(1-\epsilon+\epsilon R_a),
the lower cap junction is crossed exactly when R_a>1. Thus

\[
 u_a>\epsilon
 \quad\Longleftrightarrow\quad
 |t|>b_a,\qquad
 b_a={\operatorname{arcosh}(e^{a^2/2})\over a}\longrightarrow1.
 \tag{13}
\]

For every fixed t with |t|<1, the first variations tend to (0,m). For every fixed t with |t|>1, they tend to (A_0,A_1). The upper cap junction escapes to infinity as a tends to zero and causes no additional limiting term.

The level sets in (13) have Lebesgue measure zero. Hence the ordinary first derivative of the observed functional at every a>0 is given by (4), even though the entropy itself has junctions.

## 3. The exact complete physical current

Use the original full stable operator on Gaussian outputs,

\[
 {\cal L}_L G(y)
 ={1\over2}\int_{\mathbb R^d}
   [G(y+Lw)+G(y-Lw)-2G(y)]
                 {dw\over|w|^{d+\sigma}},
 \qquad 0<\sigma<2.
 \tag{14}
\]

There is no deleted small-mark or tail region. Its L1 norm is finite: Gaussian translation Taylor estimates give an L1 majorant
C min(|Lw|^2,1), which is integrable against the stable measure. Also
L_L G_a tends to L_L G in L1 by translation continuity.

At the initial instant of the actual original law with prior (8),

\[
 \dot P_0=(1-\epsilon)\lambda{\cal L}_LG,\qquad
 \dot P_1=\epsilon\Lambda{\cal L}_LG_a.
 \tag{15}
\]

This is the literal forward current of the common row (9). Bounded first variations and the L1 property justify the full original-mark pairing. Its entropy current is

\[
 J_a=\int[(1-\epsilon)\lambda F_{0,a}{\cal L}_LG
              +\epsilon\Lambda F_{1,a}{\cal L}_LG_a]\,dy.
 \tag{16}
\]

Using the bounded first variations, their almost-everywhere limits from (13), and L1 translation continuity gives

\[
 \begin{split}
 \lim_{a\downarrow0}J_a
 ={}&\int_{|t|<1}\epsilon\Lambda m\,{\cal L}_LG\,dy\\
 &+\int_{|t|>1}
       [(1-\epsilon)\lambda A_0+\epsilon\Lambda A_1]
                    {\cal L}_LG\,dy .
 \end{split}
 \tag{17}
\]

The constant all-space term integrates to zero. Applying (7) leaves the exact formula

\[
 \boxed{\quad
 \lim_{a\downarrow0}J_a
 =-(\Lambda-\lambda)(1-\epsilon)A_0
             \int_{|t|>1}{\cal L}_LG(y)\,dy.
 \quad}
 \tag{18}
\]

The observed risk converges to h:

\[
 E_a\longrightarrow h_p(\epsilon).
 \tag{19}
\]

For example, (19) follows from the bounded population first variations and the L1 convergence G_a->G.

## 4. The tail integral is strictly positive for every stable order

Let g be the standard one-dimensional Gaussian and let

\[
 {\cal L}_\sigma g(t)
 ={1\over2}\int_{\mathbb R}
       [g(t+z)+g(t-z)-2g(t)]{dz\over|z|^{1+\sigma}}.
\]

Define

\[
 T_\sigma=\int_{|t|>1}{\cal L}_\sigma g(t)\,dt.
 \tag{20}
\]

Write B(z)=int_{-1}^1 g(t+z)dt. Strict Gaussian unimodality gives
B(z)<B(0) for every z!=0: for z>0,

\[
 B'(z)=g(1+z)-g(1-z)<0.
\]

By mass conservation and the paired full-mark formula,

\[
 T_\sigma=\int_{\mathbb R}
           [B(0)-B(z)]{dz\over|z|^{1+\sigma}}>0.
 \tag{21}
\]

The integral is finite because its numerator is O(z^2) near zero and bounded at infinity. This proves strict positivity for every 0<sigma<2, not only the Cauchy case.

The projection t of an original mark Lw changes by kappa e dot w. Integrating the other d-1 mark coordinates therefore yields

\[
 \int_{|t|>1}{\cal L}_LG(y)\,dy
       =c_{d,\sigma}\kappa^\sigma T_\sigma,
 \tag{22}
\]

where

\[
 c_{d,\sigma}
  =\int_{\mathbb R^{d-1}}
             (1+|z|^2)^{-(d+\sigma)/2}\,dz>0
\]

and c_{1,sigma}=1. This reduction is just Fubini plus a scalar change of variables. The transverse Gaussian integrates to one.

Combining (2), (18), (19), and (22) gives

\[
 \boxed{\quad
 \lim_{a\downarrow0}{J_a\over E_a}
 =-(\Lambda-\lambda)
       [(1-\epsilon)-p(1-2\epsilon)]
                  c_{d,\sigma}\kappa^\sigma T_\sigma .
 \quad}
 \tag{23}
\]

For every 0<p<=1/2 and 0<epsilon<1/2,

\[
 (1-\epsilon)-p(1-2\epsilon)\ge{1\over2}.
 \tag{24}
\]

The adverse coefficient therefore remains strictly positive as p tends to zero. The same conclusion persists when epsilon also tends to zero.

## 5. The actual Gaussian copy term tends to zero

Let dot-Gamma be any fixed symmetric covariance derivative at the test time, including the actual negative derivative in DFG. Write

\[
 QG={1\over2}\dot\Gamma:D^2G,\qquad
 QG_a={QG(\cdot-z_+)+QG(\cdot-z_-)\over2}.
\]

These functions are in L1, QG_a->QG in L1, and int QG=0. The covariance contribution at the same actual first variations is

\[
 C_a=\int[(1-\epsilon)F_{0,a}QG
                   +\epsilon F_{1,a}QG_a]\,dy.
 \tag{25}
\]

On |t|<1 the limiting coefficient of QG is epsilon m=h. On |t|>1 it is
(1-epsilon)A_0+epsilon A_1=h by Euler's identity. Hence the same dominated limit proves

\[
 \boxed{\quad \lim_{a\downarrow0} C_a=h\int QG=0.\quad}
 \tag{26}
\]

This argument is valid for the nonsmooth capped entropy and does not silently differentiate a foreign optimizer or discard its curvature atom. For fixed p,epsilon,Gamma,dot-Gamma, its kink contribution can alternatively be computed by one-dimensional coarea and is O(a^2); the limit (26) suffices here.

Thus (23) is also the limit of the FULL physical-plus-Gaussian current divided by E_a.

## 6. Contradiction to a uniform small-p clock

Suppose, at this fixed observation geometry, that for all finite colored priors, all allowed common rows, and all cap parameters one had

\[
 J_a+C_a\ge -C p\,\kappa^\sigma E_a
 \tag{27}
\]

with a finite C independent of p and epsilon. Fix any epsilon in (0,1/2), pass a down to zero, and use (23)--(26). It follows that

\[
 Cp\ge {1\over2}(\Lambda-\lambda)c_{d,\sigma}T_\sigma.
 \tag{28}
\]

This fails for sufficiently small positive p.

In the actual DFG kinetic covariance,

\[
 \kappa^\sigma
 =[(a_0+2)/\theta]^{\sigma/2}/r.
\]

The factor on both sides of (27) is exactly the same inverse-age leverage factor as in DFG. The missing factor p cannot be repaired by changing the fixed Gaussian amplitude in that proposed estimate.

Every member of the countertest has a finite prior and a single smooth allowed row. One takes the small atom-separation limit only to compute the adverse coefficient; for each sufficiently small p, a finite positive separation already violates the proposed uniform estimate. No singular limiting row is needed as a member of the theorem's class.

## 7. Interpretation and limits

The original geometric entropy has first variations whose finite Gaussian reserve argument carries a factor p. The linear-through-origin cap inserts a derivative jump of size

\[
 {h_p(\epsilon)\over\epsilon}
       -h_p'(\epsilon),
\]

whose normalized size remains order one as p tends to zero. A common state-dependent row can send the nearly coincident minority and majority populations at different rates. The two sides of the cap junction then select different first variations, producing the nonvanishing negative current (23).

This is a rigorous obstruction to this particular zero-baseline capped-entropy clock mechanism. It does not disprove the untruncated DFG theorem, a regularization with its honest nonzero pure-color baseline, another entropy construction, or the mathematical target of the repository.

The present example assumes strict contrast lambda<Lambda. A separate constant-row, oscillatory-prior calibration is being investigated by /root/forecast_energy; it is not used in this proof.
