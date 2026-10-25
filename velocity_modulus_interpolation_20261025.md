# A velocity-modulus reduction for the full kinetic class

Date: 2026-10-25. Author: `/root/backward_coupling`.

**Status: written auxiliary proof, self-checked; separate review pending.**
This establishes an interpolation implication for the full coefficient class. The required uniform velocity Holder bound is not proved here. Consequently this is not a resolution of the target.

## VM25.1 — Statement

Write sigma=2s and fix

\[
 0<\beta<\min\{1,\sigma\},\qquad \alpha=\frac\beta{1+\sigma}.
\]

Use a time-translated copy of the target strip, with times in [-1,0]. Let f be bounded and locally C1 in t,x and C2 in v, with the same bounded measurable exterior values and essential source bound as the target's reviewed classical domain. Let Tf=L_k f+h inside (-1,0) times B1 times B1. Put M=||f||_infinity and H=||h||_infinity, both essential. Define

\[
 \mathcal V_\beta=
 \sup_{\substack{-3/4<t<0,\ |x|<3/4\\
                  v,v'\in B_{3/4},\ v\ne v'}}
 \frac{|f(t,x,v)-f(t,x,v')|}{|v-v'|^\beta}.
 \tag{VM25.1}
\]

If this quantity is finite, then

\[
 \|f\|_{C^\alpha((-1/2,0)\times B_{1/2}\times B_{1/2})}
 \le C_{d,\sigma,\lambda,\Lambda,\beta}
             (M+H+\mathcal V_\beta).
 \tag{VM25.2}
\]

In particular a structural estimate for the velocity seminorm alone, on a slightly larger interior region, would imply the requested joint estimate. The velocity premise is an actual sup over x and t, not an averaged or law-weighted energy bound.

## VM25.2 — A localized characteristic increment

For b in [-1/4,0), and 1/2<=r<R<=3/4, write

\[
 Q_r^b=(-r,b]\times B_r\times B_r,
\]

and let X_r be the spatial C^alpha seminorm on Q_r^b (same t,v at both points), and V_r the velocity C^beta seminorm there. All these quantities are finite for fixed b<0 by the assumed local classical regularity. They are monotone in r. The final constants will not depend on b.

Put ell=R-r. Consider a starting phase point (x,v) whose distances to the spatial and velocity boundaries of B_R are at least ell/2, and t in (-r,b]. Require

\[
 0<h\le c\ell,
\]

with a fixed sufficiently small structural c. Also require the deterministic reference point (x-hv,v) to lie in B_R times B_R. The preceding margin and h restriction ensure this.

Repair null representatives and clip exterior values exactly as in SK3/CB7. Take one fixed nonnegative smooth velocity cutoff chi supported inside B1 and equal to one on B_(7/8). Put G=chi f. At all comparison bases in B_(3/4),

\[
 |TG-L_{k_\delta}G|\le H_0+e_\delta\quad\hbox{a.e.},
 \qquad H_0\le H+CM,\quad e_\delta\longrightarrow0,
 \tag{VM25.3}
\]

where k_delta replaces k below delta by lambda. For each fixed comparison compact the error is at most C Lambda ||D_v^2G|| delta^(2-sigma). The actual backward process exists by the additive stable baseline and finite residual proposals. Its joint occupation avoids the exceptional null set, by SK2's last-proposed-jump argument. Thus the stopped test formula is valid from every start. Outer smooth x,t cutoffs, equal to one on the comparison geometry, justify the global formula without changing its pre-stop generator.

Let zeta=h cap tau, where tau is this marginal's own exit from B_R times B_R. The characteristic comparison gives

\[
 |f(t,x,v)-\mathbb E G(t-\zeta,Z_\zeta)|
 \le (H_0+e_\delta)h.
\]

The standard even-kernel stable maximal estimate yields

\[
 \mathbb P(\tau\le h)\le C\Lambda h\ell^{-\sigma}.
 \tag{VM25.4}
\]

Indeed, before velocity exit |V|<=R, so |X_s-x|<=Rs; for h<=c ell a spatial exit cannot occur first. A velocity exit requires noise displacement at least ell/2. Split jumps at a fixed multiple of ell: its large-jump probability is at most C Lambda h ell^(-sigma), and the remaining centered martingale has quadratic moment at most C Lambda h ell^(2-sigma). The maximal inequality gives the same bound. Evenness removes the truncation drift. Overshoots are allowed and charged to the exit event.

On {tau>h}, compare f(t-h,X_h,V_h) with f(t-h,x-hv,v), using X_R and V_R. The usual stable maximal moments, for p<sigma, give

\[
 \mathbb E|V_h-v|^\beta\le C h^{\beta/\sigma},
\qquad
 \mathbb E|X_h-x+hv|^\alpha
 \le C h^{\alpha+\alpha/\sigma}
 =C h^{\beta/\sigma}.
\]

These are estimates for a globally admissibly extended law; restricting to the survival event only decreases the nonnegative expectations. On exit use 2M. Let delta decrease to zero for this fixed test, pair and duration. We obtain

\[
 \boxed{
 |f(t,x,v)-f(t-h,x-hv,v)|
 \le C(V_R+X_R)h^{\beta/\sigma}
      +C(M+H)(1+\ell^{-\sigma})h.}
 \tag{VM25.5}
\]

There is no limiting-process assertion, no uniform derivative bound, and no coefficient differentiation. Only the test error tends to zero.

## VM25.3 — Transport rectangle and absorption

Take x,x+a in B_r, v in B_r, t in (-r,b], and 0<|a|<=1. For a small parameter epsilon>0 set

\[
 h=\varepsilon |a|^{\sigma/(1+\sigma)},
 \qquad w=a/h.
\]

When |w|<=ell/4 and h<=c ell, both characteristic comparisons below meet VM25.2's margin conditions, with ell replaced by a harmless fixed multiple. The exact algebraic rectangle is

\[
\begin{aligned}
 f(t,x+a,v)-f(t,x,v)
={}&[f(t,x+a,v)-f(t,x+a,v+w)]\\
 &+[f(t,x+a,v+w)-f(t-h,x-hv,v+w)]\\
 &+[f(t-h,x-hv,v+w)-f(t-h,x-hv,v)]\\
 &+[f(t-h,x-hv,v)-f(t,x,v)].
\end{aligned}
\]

The identity x+a-h(v+w)=x-hv is exact. The two velocity changes cost 2 V_R |w|^beta; the other two changes use VM25.5. Divide by |a|^alpha:

\[
 \frac{|f(t,x+a,v)-f(t,x,v)|}{|a|^\alpha}
 \le C\varepsilon^{\beta/\sigma} X_R
      +C(\varepsilon^{-\beta}+\varepsilon^{\beta/\sigma})V_R
      +C\varepsilon(M+H)(1+\ell^{-\sigma}).
 \tag{VM25.6}
\]

The last term uses |a|^((sigma-beta)/(1+sigma))<=1. This is why beta<sigma is retained.

Choose a threshold a_ell,epsilon>0 so that the two restrictions on h,w hold whenever |a|<=a_ell,epsilon. One explicit choice is

\[
 a_{\ell,\varepsilon}
 =\min\left\{1,
       (\varepsilon\ell/4)^{1+\sigma},
       (c\ell/\varepsilon)^{(1+\sigma)/\sigma}\right\}.
\]

For larger spatial separations use 2M |a|^(-alpha)<=2M a_ell,epsilon^(-alpha). Since beta<min(1,sigma), and 0<ell<=1, this coarse term is bounded by C_epsilon M ell^(-(2+sigma)); this deliberately nonsharp exponent also bounds the other powers of ell in VM25.6. Given any theta>0, choose epsilon small enough that C epsilon^(beta/sigma)<=theta. We have proved

\[
 X_r\le\theta X_R+C_\theta V_R
          +C_\theta (R-r)^{-(2+\sigma)}(M+H).
 \tag{VM25.7}
\]

All constants are uniform in b and in the actual coefficient.

Let r_n=3/4-2^(-n-2), n>=0, so r_0=1/2 and r_n increases to 3/4. Apply VM25.7 successively with r=r_n and R=r_(n+1), choosing theta<2^(-(3+sigma)). Because V_(r_n)<=V_(3/4) and X_(r_n)<=X_(3/4)<infinity for this fixed b, the remainder theta^n X_(r_n) tends to zero. The geometric series of theta^n (r_(n+1)-r_n)^(-(2+sigma)) converges. Therefore

\[
 X_{1/2}\le C(V_{3/4}+M+H).
 \tag{VM25.8}
\]

Let b increase to zero. The bound remains uniform, with V_(3/4)<=mathcal V_beta, so the spatial seminorm estimate holds on the whole stated open time region.

## VM25.4 — Time and joint Euclidean modulus

The same argument with inner spatial/velocity radius 5/8 and outer radius 3/4 gives a bound for X_(5/8), using time intervals bounded away from -3/4. Apply VM25.5 with a fixed positive margin to t,s in (-1/2,0), h=t-s>0 sufficiently small, x,v in B_(1/2). Combine it with the spatial comparison between x-hv and x at time s. Since |v|<=1/2,

\[
 |f(t,x,v)-f(s,x,v)|
 \le C(M+H+\mathcal V_\beta)
       (h^{\beta/\sigma}+h^\alpha+h)
 \le C(M+H+\mathcal V_\beta)h^\alpha.
\]

Large time increments use the boundedness M. The velocity bound with exponent beta implies the same local exponent alpha because beta>alpha. A three-coordinate triangle inequality now gives VM25.2. The argument is dimension-independent.

## Exact remaining obligation

The implication is unconditional once the velocity seminorm premise VM25.1 is supplied. It does not bound that seminorm by M+H. Full-class first affine-phase capture in `backward_coupling_20261025.md` controls the velocity discrepancy at its stopping time but leaves a spatial error of the natural kinetic size. Substituting VM25.8 into that capture estimate does not presently give a contraction; no product of uncontrolled constants is being treated as less than one.

Proof dependencies inspected: SK2--SK3 in `same_kernel_coupling_bridge.md` (8534bd3914824215dbe715243d7f41e839c21089), CB7's essential-norm cutoff comparison, and elementary stable maximal estimates. The relevant actual-process and test-function interfaces are reconstructed in VM25.2. This note uses no external theorem and establishes no arbitrary-set occupation bound.
