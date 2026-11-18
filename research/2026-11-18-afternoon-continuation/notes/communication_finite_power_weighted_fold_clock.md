# Finite raw-tail weights preserve the original folded curvature budget

**WFC30 v1, 18 November 2026.** On the same classical folded CPB/RHI law and the same true stop, the finite-power raw-overshoot weights used by FKG30 can multiply the complete native folded curvature clock without losing its `O(alpha)` bound. A second nonnegative concavity remainder is also paid. The argument uses an increasing concave test of the actual folded height and finite high moments; it does not assume any exponential raw-tail moment.

This is a native weighted-budget theorem. It does not pay the current minimizing decision's entire receiving gradient or the remaining auxiliary dilation.

Exact supporting sources read: CPB v2, `9c264371414cff9e6206dfe9c9abb6c36147c00d`; RHI28, `7b8cb6108da54d0dbe763823c233e2c02f381f58`; AHB, `1f03dfed40ed048469ae409ca9921d6bc36be82c`; FGH30, `e61dc208dbad20ff12859e70775cae676b2cba4b`; FKG30, `c8b280815e3e4b819260dc09a2addd6345481ed4`. FGH's high-moment source was independently reconstructed in COM-FGH30-A1, blob `9195f98a42d3814e7257944aebb5d30a1a111f78`.

## 1. One actual folded clock and its true stopped height

Fix the physical strip `[0,H]`, the original structural tuple, and a sharpness parameter `alpha>0`. Work at the classical approximation index `j` before taking any sharpness limit.

Let

\[
 H_j(t,z)=\min\{W_j(t,z),1-W_j(t,z)\},\qquad
 O_j=(-H_j)_+=\operatorname{dist}(W_j,[0,1]).
\]

Use the **same** original folded row and law as CPB/RHI, with original bounds `lambda/2<=q_j<=Lambda+lambda/2`. Stop at the true box exit `tau_j`, or at any earlier genuine stop `S_j<=tau_j`, such as the one first-own-gray stop of RHI. All statements below concern the actual stopped value, including a jump overshoot at the final stop.

The folded jump/Tanaka formula has the exact form

\[
 H_j(t\wedge S_j,Z_{t\wedge S_j})
 =H_j(0,Z_0)+N_{j,t}-K_{j,t}
       +\int_0^{t\wedge S_j}e_j(s)\,ds,
 \tag{1}
\]

where `N_j` is a true localized martingale followed by the usual fixed-`j` integrability passage, `K_j` is continuous predictable increasing, and

\[
 0\le e_j(s)\le h_j+C_H\alpha^2,\qquad h_j\to0.
\]

The stronger RHI folded algebra allows the clock to retain both coercive terms:

\[
 dK_{j,t}\ge\frac{\lambda}{4}
  1_{\{t\le S_j\}}
  \left[A_{W_j}(t,Z_{t-})
       +\int R_j(t,Z_{t-},w)\,\nu(dw)\right]dt,
 \tag{2}
\]

with

\[
 A_{W_j}=\int|\delta_w^2W_j|\,d\nu,\qquad
 R_j=s(W_j)\delta_w^2W_j-\delta_w^2H_j\ge0.
\]

Taking only the `A_W` term also suffices for the principal consequence. Every velocity mark and true receiving value remains in this clock.

Let

\[
 O_{j,*}=\sup_{t\le H}
  \operatorname{dist}(W_j(t\wedge\tau_j,Z_{t\wedge\tau_j}),[0,1]).
\]

This larger maximal overshoot dominates the one stopped at `S_j`. The inherited native initial law has

\[
 E|W_j(0,Z_0)-I|\le C\alpha+o_j(1).
 \tag{3}
\]

## 2. The finite-power parameter range

Let `N>=0` be an integer and `delta>0`. They are fixed while `j->infinity`. Assume

\[
 (N+2)\alpha\le\beta/2,\qquad
 N\alpha/\delta\le\kappa_0,
 \tag{4}
\]

where `0<beta<min(1,sigma)` is a fixed structural moment exponent and `kappa_0>0` is a sufficiently small structural constant.

For `o>=0` set

\[
 \Theta_N(o)=(1+2o/\delta)^N.
 \tag{5}
\]

The high-moment estimate from AHB and the true-box passage is

\[
 \limsup_{j\to\infty}E O_{j,*}^{\,k}
 \le(C_\beta\alpha k)^k
 \quad\text{whenever }k\alpha\le\beta/2.
 \tag{6}
\]

It implies, with constants independent of `N,delta,alpha` satisfying (4),

\[
 \begin{split}
 \limsup_j E\Theta_N(O_{j,*})&\le C,\\
 \limsup_j E[O_{j,*}\Theta_N(O_{j,*})]&\le C\alpha,\\
 \limsup_j E[O_{j,*}^2\Theta_N(O_{j,*})]&\le C\alpha^2.
 \end{split}
 \tag{7}
\]

For completeness, expand the integer power. For `k>=1`,

\[
 {N\choose k}\le(eN/k)^k.
\]

Combining with the `k`-th moment in (6) bounds the `k`-th expectation in the first expansion by `(C Nalpha/delta)^k`. For the second and third expansions, use the `(k+1)`-st and `(k+2)`-nd moments. Their terms are bounded by, respectively,

\[
 C\alpha(k+1)(C'N\alpha/\delta)^k,\qquad
 C\alpha^2(k+2)^2(C''N\alpha/\delta)^k.
\]

Decreasing `kappa_0` makes the three finite sums uniformly bounded by their convergent geometric-series extensions. The `k=0` terms are controlled directly by (6). For `N=0`, these are just the corresponding native overshoot moments.

This proof uses only finitely many polynomial moments at each fixed sharpness parameter. In particular it does not insert an estimate for `E exp(cO_*/alpha)`, which is not provided by the actual raw envelope.

## 3. A concave test that generates the weight

Define the increasing concave function

\[
 f_N(h)=
 \begin{cases}
 h,&h\ge0,\\[1mm]
 \displaystyle-\int_0^{-h}(1+2u/\delta)^N\,du,&h<0.
 \end{cases}
 \tag{8}
\]

It is `C^1` and

\[
 f_N'(h)=\Theta_N((-h)_+)\ge1.
\]

Its derivative is nonincreasing in `h`. For every real `h`,

\[
 f_N(h)\le h,\qquad
 f_N(h)\ge-(-h)_+\Theta_N((-h)_+).
 \tag{9}
\]

These two elementary inequalities are the entire endpoint payment.

Apply the concave jump/Tanaka formula to the **actual** scalar semimartingale (1). There is a second nonnegative predictable concavity compensator `C_{N,j}` such that

\[
 \begin{split}
 f_N(H_{j,t})
 ={}&f_N(H_{j,0})+\widetilde N_{j,t}
 -\int_0^t \Theta_N(O_{j,s-})\,dK_{j,s}\\
 &+\int_0^{t\wedge S_j}
       \Theta_N(O_{j,s-})e_j(s)\,ds
 -C_{N,j,t}.
 \end{split}
 \tag{10}
\]

Here `H_{j,t}` abbreviates the actual stopped folded height. The original velocity has no continuous martingale part; the same is true of this scalar label. A further nonnegative continuous concavity term, if present in a localization convention, would only improve (10).

At a fixed classical `j` all field values are bounded, and the locally bounded derivatives of `f_N` suffice. One can first localize the clock, use finite mark annuli and smooth concave approximations, then remove them while retaining nonnegative compensators. No derivative norm uniform in `j` is used.

The two concavity levels are not double-counted: `K_j` is the inherited folded native clock for `H_j`, while `C_{N,j}` is the additional concavity loss of the new scalar function `f_N` applied to that semimartingale.

## 4. The weighted native clock and the extra remainder are both paid

Take expectations in (10). By (3) and (9),

\[
 E f_N(H_{j,0})
 \le E H_{j,0}
 \le E|W_j(0,Z_0)-I|
 \le C\alpha+o_j(1).
\]

At the terminal stop, (9) and (7) give

\[
 -E f_N(H_{j,H})
 \le E[O_{j,*}\Theta_N(O_{j,*})]
 \le C\alpha+o_j(1).
\]

The source term is bounded by

\[
 H(h_j+C_H\alpha^2)
                  E\Theta_N(O_{j,*}).
\]

Consequently,

\[
 \boxed{\quad
 \limsup_{j\to\infty}
 \left\{
 E\int_0^H\Theta_N(O_{j,t-})\,dK_{j,t}
       +E C_{N,j,H}
 \right\}\le C_H\alpha.
 \quad}
 \tag{11}
\]

The constant is independent of `N,delta,alpha` in the declared small-ratio range. In a prelimit version, the right side additionally retains the true source, approximation, and true-box errors before they vanish at fixed `alpha,N,delta`.

The nonnegative quantity `C_{N,j}` can be kept for later use. In the pure-jump classical formulation its density is the actual full-mark concavity remainder

\[
 \int \left[
  f_N(H_j)+f_N'(H_j)(H_j'-H_j)-f_N(H_j')
 \right]q_j(t,z,w)\,\nu(dw),
 \tag{12}
\]

on the live original occupation, with the true receiving value `H_j'`. It is not an output-refitted receiving field.

From (2),

\[
 \boxed{\quad
 \limsup_j E\int_0^{H\wedge S_j}
 \Theta_N(O_j)
  \left[A_{W_j}+\int R_j\,d\nu\right]dt
 \le C_H\alpha.
 \quad}
 \tag{13}
\]

The fixed structural factors `4/lambda` are included in the constant. This is the requested finite-power weighted folded-curvature estimate.

## 5. True box overshoots and order of limits

The true stopped value at a box exit is not replaced by a boundary trace. CPB gives

\[
 \|W_j\|_\infty\le M_j\le C_H(1+R_j)^\alpha,\qquad
 P(\tau_j\le H)\le C_H R_j^{-\beta}.
\]

The terminal negative part in (9) has growth at most

\[
 C_{N,\delta}(1+|H|^{N+1}).
\]

Its true-box contribution is therefore bounded by

\[
 C_{\alpha,N,\delta}
        R_j^{(N+1)\alpha-\beta}\longrightarrow0.
 \tag{14}
\]

The maximal moments in (7) can be obtained with the analogous powers up to `N+2`. Condition (4) ensures that every needed exponent is strictly below `beta`.

Constants in (14) may depend on the fixed `alpha,N,delta`. That is legal because the approximation index tends to infinity first. Only afterward is `alpha` sent to zero along a schedule such as `N=2(q-1)`, `q=ceil(c log log(1/alpha))`, `delta=Dalpha log log(1/alpha)`, with a sufficiently small fixed `c/D`.

At a simultaneous own-gray and true-box stop, (10) contains one actual terminal value. There is no second receiving charge.

## 6. Weighted absolute original transport is a consequence

CPB's pointwise comparison at every interior classical point gives

\[
 |T W_j|\le h_j+\frac{\Lambda}{2}A_{W_j},\qquad
 |L_{q_j}W_j|
       \le\frac{\Lambda+\lambda/2}{2}A_{W_j}.
\]

Multiply by the actual `Theta_N(O_j)` and integrate on the same live occupation. Equations (7) and (13) show

\[
 \boxed{\quad
 \limsup_j E\int_0^{H\wedge S_j}
 \Theta_N(O_j)
      [|TW_j|+|L_{q_j}W_j|]\,dt
 \le C_H\alpha.
 \quad}
 \tag{15}
\]

This is an absolute material/receiving-generator payment at original sender states. It does not permit evaluation of `TW_j` at independently copied receivers.

## 7. Relation to the KKT gradient weights and remaining limitation

For the FKG schedule, choose `N=2(q-1)`. Its `Theta_i` is exactly (5). Thus the finite-moment uniform weight used in FKG's backprojected gradient estimates can also multiply the original native curvature and absolute material clocks in (13)--(15).

This does not, by itself, prove a bound for

\[
 \int A_{W_j}(t,z)\,
        u_i(t,y,z)G(t,y,z)\,d\mu_i\,dy\,dt.
\]

The KKT bound with the test `f=A_W` would demand a weighted second moment of `A_W`; (13) supplies only its weighted first moment. One must keep that distinction. Similarly, a static raw-to-clipped risk comparison cannot be differentiated in physical time without its actual mixed terms.

The new reserve in (12), or a further actual-law interpolation, may be useful in an eventual absorption argument. No such absorption or sign for the moderate-noise auxiliary dilation is established here.
