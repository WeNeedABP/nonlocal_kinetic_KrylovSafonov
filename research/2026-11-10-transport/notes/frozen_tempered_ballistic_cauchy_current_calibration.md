# A frozen Cauchy calibration for the tempered ballistic current

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **TCC**.
Status: exact limiting frozen-prior diagnostic; audit requested.

This tests the new TBC current, not the authoritative Hölder theorem.
One fixed smooth common original row and a family of smooth phase
priors produce positive current of order \(R/\tau\). The family is
not an actual fixed-horizon native first-source cohort. Thus the result
excludes a generic frozen-prior integrable clock for TBC, while leaving
its genuinely native signed estimate open.

## 1. Fixed structural data and actual conditional-prior convention

Take \(d=\sigma=1\) and use the normalized Cauchy reference
\[
 \nu(dw)=\frac{dw}{\pi |w|^2},
\]
whose symmetric generator has Fourier symbol \(-|\xi|\).
This is only a normalization of the fixed ellipticity constants.
Set
\[
 h(v)=\ell(v)=(1+v^2)^{-1},\qquad A_0=\tfrac14.
\]
Choose one smooth function \(q(v)\in[1,3]\), equal to \(q_0=1\) on
a neighborhood of \(-1\), and to \(q_1=3\) on a neighborhood of \(+1\).
It is independent of the mark, so the original row \(q(v)\nu(dw)\)
is increment-even and is common to both labels. The Doob row is
\[
 Q(v,w)=q(v)h(v+w)/h(v).
 \tag{TCC1}
\]
The global comparison constant in DOP2 is \(1/2\), so
\(A_0\ell(w)\) is strictly below the globally dominated tempered floor.

Let \(g_0,g_1\) be fixed smooth probability densities supported in the
respective two constant-row neighborhoods. Fix
\[
 \alpha_0=\tfrac78,\qquad \alpha_1=\tfrac{15}8.
\]
For each \(0<\tau\le1\), choose \(I\) with probabilities \(1/2,1/2\).
Conditional on \(I=i\), choose \(V\) with density \(g_i\), and choose,
independently, a Cauchy variable \(Z_i\) of scale \(\alpha_i\). Put
\[
 X=\tau^2 Z_i-\tau V.
 \tag{TCC2}
\]
Thus the colored phase prior is the smooth density
\[
 M_{\tau,i}(dx,dv)
   =\frac12\tau^{-2}g_i(v)
       p_{\alpha_i}((x+\tau v)/\tau^2)\,dx\,dv,
 \quad p_a(y)=\frac{a}{\pi(y^2+a^2)}.
 \tag{TCC3}
\]
It has total mass one. Its dependence on \(\tau\) is part of this
frozen calibration and is not claimed to satisfy a cohort equation.

Use the independent tempered ballistic noise \(W_\tau\) of TBC with
the present normalized reference. Observe
\[
 O=X+\tau V+W_\tau=\tau^2Z_I+W_\tau.
 \tag{TCC4}
\]
All coefficients in the TBC current are conditioned on this same
joint law; \(q(V)=q_i\) holds on each color support. No coefficient
is inserted by conditioning directly on a hidden tag outside the
common phase row.

## 2. Limiting observed Cauchy scales

From TBC2, or directly by dominated convergence of its characteristic
exponent,
\[
 W_\tau/\tau^2
       \ \Longrightarrow\ {\rm Cauchy}(A_0/2)
       ={\rm Cauchy}(1/8).
 \tag{TCC5}
\]
For example, after the rescaling its Lévy exponent is
\[
 \frac{A_0}{\pi}\int_0^1 t\,dt\int
       \frac{1-\cos(\xi z)}{|z|^2[1+(\tau z/t)^2]}\,dz.
\]
The integrand is dominated by the Cauchy integrable
\(\min(|\xi z|^2,1)|z|^{-2}\), with \(t\in[0,1]\).
The limiting exponent is \((A_0/2)|\xi|\).

Consequently the colored densities in the rescaled output
\(y=O/\tau^2\) converge to
\[
 P_0^*(y)=\tfrac12p_1(y),\qquad
 P_1^*(y)=\tfrac12p_2(y).
 \tag{TCC6}
\]
Convolution with the fixed Cauchy densities \(p_{\alpha_i}\)
upgrades this to local convergence of the densities and their first
two derivatives, by Fourier inversion dominated by
\((1+|\xi|^2)e^{-\alpha_i|\xi|}\).
The relative first and second derivative bounds are uniform as well:
derivatives may be placed on \(p_{\alpha_i}\), which has fixed bounded
relative scores. Tightness of the rescaled output follows from
(TCC5).

## 3. Exact Cauchy Brier risk and its generator derivative

For two equal-mass Cauchy colored densities with scales \(a,b>0\),
\[
 \begin{split}
 R(a,b)
 &=\frac12\int_{\mathbb R}
             \frac{p_a(y)p_b(y)}{p_a(y)+p_b(y)}\,dy\\
 &=\frac{ab}{2\pi(a+b)}
                \int_{\mathbb R}\frac{dy}{y^2+ab}
 =\frac{\sqrt{ab}}{2(a+b)}.
 \end{split}
 \tag{TCC7}
\]
Here \(a\) will denote the scale of color 1 and \(b\) that of color 0.
In particular
\[
 R_*:=R(2,1)=\frac{\sqrt2}{6},\quad
 \partial_aR(2,1)=-\frac{R_*}{12},\quad
 \partial_bR(2,1)=\frac{R_*}{6}.
 \tag{TCC8}
\]

The constant Cauchy generator with coefficient \(q_i\) differentiates
the scale of the \(i\)-th colored density at rate \(q_i\). The frozen
copy-minus-physical current therefore differentiates the two scales
at rates \(A_0-q_1\) and \(A_0-q_0\). Its value at (TCC6) is
\[
 \begin{split}
 \mathcal T_*
 &=(A_0-q_1)\partial_aR(2,1)
       +(A_0-q_0)\partial_bR(2,1)\\
 &=(-11/4)(-R_*/12)+(-3/4)(R_*/6)
   =\frac5{48}R_*>0.
 \end{split}
 \tag{TCC9}
\]
This derivative is the complete Brier current, including its negative
square. It is not the coefficient-covariance part in isolation.

## 4. Passage from the tempered common-phase current

Let \(\mathcal T_\tau\) be the full frozen TBC21 current of
\(M_\tau\) with the shift \(\tau w\). Rescale \(w=\tau r\).
The Cauchy measure contributes the factor \(\tau^{-1}\), while
the output shift becomes \(r\) in the rescaled coordinate \(y\).
On bounded \(r\)-sets,
\[
 Q(V,\tau r)\to q_i,\qquad \ell(\tau r)\to1
\]
uniformly on the compact velocity support of each color. Together
with (TCC6), this identifies the limiting paired current as
the constant-row current in (TCC9).

Here is a domination check retaining all receiving marks. On
\(|w|\le1\), \(Q(V,w)\) is uniformly bounded because \(V\) stays in
the two fixed compact supports. The even part of the paired linear
integrand is bounded by
\(C\min(r^2,1)\), using the uniform relative first/second output scores
following (TCC6). Its negative-square term obeys the same bound.
The odd coefficient is \(O(|w|)=O(\tau|r|)\); multiplied by the odd
posterior increment, it is again bounded by
\(C\min(r^2,1)\) on \(|r|\le1/\tau\).
This majorant is integrable against \(dr/(\pi r^2)\).
For bounded \(r\), local convergence in \(y\) and output tightness
justify the output integral; the estimates are uniform in its
probability mass.

On the remaining physical marks \(|w|>1\), the complete absolute
current is uniformly bounded, because the latent velocity is compact
and the tilted large-mark rate is finite. After multiplication by
\(\tau\), this part tends to zero. Hence
\[
 \boxed{\quad
 r(P_\tau)\longrightarrow R_*,
 \qquad
 \tau\mathcal T_\tau\longrightarrow
         \frac5{48}R_*=\frac{5\sqrt2}{288}>0.
 \quad}
 \tag{TCC10}
\]

## 5. What the calibration excludes

If one proposed an upper bound
\(\mathcal T_\tau\le A(\tau)r(P_\tau)\) for EVERY frozen prior
of the above common smooth row, with a single nonnegative clock
\(A\) integrable near zero, (TCC10) would force
\(A(\tau)\ge c/\tau\) for all sufficiently small \(\tau\), a contradiction.
The same calibration excludes replacing the risk by a bounded multiple
of \(r\log(M/r)\): here the risk tends to the fixed nonzero \(R_*\).

This does not disprove a time-integrated estimate on the native DCA or
Doob cohort. The priors in (TCC3) were selected separately at every
\(\tau\); no common physical evolution, original classical sharp-field
budget, or vanishing fixed-horizon native error is supplied.
It does not produce a classical counterexample to the target.
Its useful conclusion is narrower: the paid odd/tail corrections
in TBC do not remove the genuine leading even covariance mechanism.

Sources:
- DOP, natural_doob_odd_and_tail_scalar_current_payment.md,
  blob 998d6c31f1610640cf7a01d08b6c8466d52ad052.
- TBC, tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  blob f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
The limiting Cauchy calculation and domination argument above are
self-contained. No claim about the historical novelty of scalar
different-diffusivity information production is made.

