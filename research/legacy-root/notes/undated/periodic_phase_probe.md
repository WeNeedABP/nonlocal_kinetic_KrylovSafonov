# A quantitative obstruction to rapidly rotating unit-amplitude profiles

Version PPH1, 2026-10-24. **New self-checked theorem; independent review pending.** This is a concrete periodic-profile probe in spatial dimension one. The phase may depend nonseparably and arbitrarily smoothly on both X and V. No phase derivative bound is imposed. The argument does not cover a general amplitude-modulated periodic profile.

Put `sigma=2s`, `a=(1+sigma)/sigma`, `b=1/sigma`, and
\[
 B=(aX+V)\partial_X+bV\partial_V.
\]
Use the full increment-even velocity extremals with fixed bounds lambda,Lambda.

## PPH1 — Statement

There is `c>0`, depending only on `sigma,lambda,Lambda`, such that the following holds. Let `omega>0` and let phi be a real globally classical phase (`C^1` in X and `C^2` in V, with locally continuous derivatives). If
\[
 U(q,X,V)=\cos(\omega q+\phi(X,V))
\]
satisfies
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e
 \quad\hbox{globally},\qquad e\ge0,
 \tag{PPH1.1}
\]
then
\[
 e\ge c\begin{cases}\omega^2,&0<\omega\le1,\\
                       \omega,&\omega\ge1.
          \end{cases}
 \tag{PPH1.2}
\]
In particular a fixed-period harmonic profile of this form cannot have vanishing defect and order-one amplitude, even if the phase derivatives diverge arbitrarily quickly. For an additional constant amplitude A>0 the same proof gives `e>=c A min(omega^2,omega)`.

An essential almost-everywhere version of (PPH1.1) has the same conclusion. Its two extremal expressions and its classical transport are continuous: split the increment integral using local Hessian control, dominated convergence on finite annuli, and the bounded-profile tail. Hence the inequalities extend pointwise before the phase choices below.

## PPH2 — The maximum phase forces uniform small velocity energy

Set `F=exp(i phi)`, so `|F|=1`. At any fixed base z=(X,V), choose q so that `omega q+phi(z)=0 mod 2pi`. The value of U at z is one and every first derivative in `(q,X,V)` vanishes there. Its velocity collision integral is negative:
\[
 L_kU(z)=-\int_{\mathbb R}
 [1-\cos(\phi(X,V+w)-\phi(X,V))]k(w)|w|^{-1-\sigma}dw.
\]
The integrand in square brackets is nonnegative and integrable. The upper extremal in (PPH1.1) therefore yields
\[
 E_0(z):=\int [1-\cos(\phi(X,V+w)-\phi(X,V))]
                  |w|^{-1-\sigma}dw\le e/\lambda.
 \tag{PPH2.1}
\]
Consequently every admissible even kernel satisfies
\[
 \Gamma_k(F)(z):=\int|F(X,V+w)-F(X,V)|^2
                         k(w)|w|^{-1-\sigma}dw\le C e.
 \tag{PPH2.2}
\]
This is a pointwise bound at **every** base, obtained by selecting a different allowed phase q at that base. It does not assume a fixed kernel realizes all phase values.

It also gives a uniform velocity modulus with a small coefficient:
\[
 |F(X,V)-F(X,V')|^2\le C e |V-V'|^\sigma.
 \tag{PPH2.3}
\]
For V!=V', let h=|V-V'| and average over the interval of length h centered at their midpoint. Its points lie within distance h of both endpoints. Equation (PPH2.1) bounds each unweighted squared-difference integral over that interval by `C e h^(1+sigma)`. The triangle inequality squared, followed by division by h, proves (PPH2.3). At equal velocities it is immediate.

## PPH3 — A legitimate autonomous almost-rotation

At each base choose instead the quadrature phase `omega q+phi(z)=pi/2`. Then U(z)=0 and
\[
 U_q+BU=-(\omega+B\phi).
\]
If
\[
 I_k(z)=\operatorname{P.V.}\int
 \sin(\phi(X,V+w)-\phi(X,V))k(w)|w|^{-1-\sigma}dw,
\]
its collision term at that phase is `-I_k(z)`. The principal value is evaluated through the even centered difference, which is absolutely integrable. The extremal sandwich says that `omega+B phi` is within distance e of the interval of all possible I_k values.

Select an autonomous measurable even kernel k(z,w) in `[lambda,Lambda]` realizing the projection onto that interval. This is the scalar ER1 interpolation: use the two kernels that choose lambda or Lambda according to the sign of the centered sine difference, and interpolate their two endpoint integrals. The interpolation coefficient is measurable in z; if the interval collapses use either endpoint. Thus
\[
 |I_k-(\omega+B\phi)|\le e.
\]
Writing `A=-B+L_k`, direct complex algebra gives
\[
 AF=i\omega F+R,\qquad
 R=F[-E_k+i(I_k-\omega-B\phi)],
 \qquad |R|\le C e,
 \tag{PPH3.1}
\]
where `E_k<=Lambda E_0<=Lambda e/lambda`. The real part of the complex generator is retained; it is not silently discarded.

Only a fixed compact comparison domain will be used. Extend k by lambda outside that domain and replace it by lambda for `|w|<=zeta`. For this individual F, choose zeta sufficiently small that the change in `L F` at all comparison bases is at most e, using its local velocity Hessian and the factor `zeta^(2-sigma)`. The resulting actual process exists as one additive lambda-stable OU process plus a finite residual proposal process. It satisfies (PPH3.1) with a changed structural constant before exit. Equation (PPH2.2) remains valid everywhere for the modified kernel because it holds for **every** admissible kernel.

For any bounded stopping time tau<=T before exit, the compensated complex jump martingale for
\[
 e^{-i\omega t}F(Z_t)
\]
has expected quadratic variation at most `C e T`, by (PPH2.2). Its drift is the rotated residual from (PPH3.1), of magnitude at most C e. Optional stopping (or localization followed by the bounded-value jump isometry) therefore gives
\[
 \mathbb E|e^{-i\omega\tau}F(Z_\tau)-F(Z_0)|^2
 \le C(eT+e^2T^2).
 \tag{PPH3.2}
\]
This assertion uses an actual finite-perturbation process. Its cutoff can depend on the phase and the comparison domain; every constant in (PPH3.2) is independent of that cutoff.

## PPH4 — A controlled return contradicts rapid deterministic rotation

Start at `(X_0,V_0)=(0,0)`. For every `0<T<=1` there are structural constants `p_0>0` and R such that an event E of probability at least p_0 has all of these properties:

* the path remains in `|X|<R T^(1+1/sigma)`, `|V|<R T^(1/sigma)` through time T;
* `X_(3T/8)<0` and `X_(3T/4)>0`, both with fixed positive margins after the intrinsic rescaling;
* hence it returns to X=0 at a stopping time `tau_return in [3T/8,3T/4]`.

For completeness the support construction is uniform in T. Rescale time by T, velocity by `T^(1/sigma)` and position by `T^(1+1/sigma)`. The rescaled drift is
\[
 d\widehat X=-(aT\widehat X+\widehat V)dt,
 \qquad d\widehat V=-bT\widehat Vdt+d\widehat J,
\]
and the kernel retains the same ellipticity bounds. Prescribe a positive velocity mark at a time near 1/8 and a sufficiently larger negative mark near 1/2. The deterministic jump-response coefficient in position is
\[
 g_T(u)={e^{-aTu}-e^{-bTu}\over T},
\]
with its continuous T=0 extension `-u`. On `0<=T<=1` this coefficient is uniformly negative for u in each fixed positive time window. Fixed mark sizes can therefore force the stated left and right margins for every T. Small fixed windows about the marks and times preserve them, and all skeleton paths remain in one fixed rescaled rectangle.

Require these two large independent upper proposals, with their acceptance marks in the guaranteed lambda component, and no other proposal above a small fixed rescaled threshold. This event has a positive structural probability. Conditional on its entire proposal schedule, the accepted smaller compensated jumps remain a martingale with maximal second moment at most `C Lambda r^(2-sigma)`. Choose r small so that, with conditional probability at least one half, their linear OU convolution stays within the prescribed margins. This proves the assertion exactly as in SCG3. It is uniform in sufficiently small zeta; the cutoff in PPH3 can always be decreased to meet that requirement. No conditioning on a future accepted-small-noise event is used.

Let tau be the first hit of X=0 after time `3T/8`, stopped also at T and at the boundary of the comparison rectangle. This is a stopping time because X is continuous; on E the hit is attained before `3T/4` and before exit. Thus on E,
\[
 X_\tau=0,
 \qquad |V_\tau|\le R T^{1/\sigma},
 \qquad |F(Z_\tau)-F(0,0)|^2\le C e T,
 \tag{PPH4.1}
\]
where the last inequality is (PPH2.3).

If omega>=1, choose T=1/omega. On E the angle omega tau belongs to `[3/8,3/4]`, so
\[
 |e^{-i\omega\tau}-1|\ge c_1>0.
\]
Since `|F(0,0)|=1`, the triangle inequality, (PPH4.1) and (PPH3.2) imply
\[
 p_0 c_1^2
 \le C(eT+e^2T^2).
\]
It follows that eT is bounded below by a structural positive constant. Thus `e>=c omega`.

If `0<omega<=1`, choose T=1. The same return window instead gives
`|e^(-i omega tau)-1|>=c_1 omega`. Hence
\[
 p_0 c_1^2\omega^2\le C(e+e^2).
\]
For e<=1 this gives `e>=c omega^2`; for e>1 the conclusion follows after decreasing c. This completes (PPH1.2).

The case e=0 may be handled by performing the construction with any positive error epsilon in place of e, since an exact sandwich also satisfies that weaker sandwich. Letting epsilon decrease contradicts the positive lower bound for fixed omega. Thus no cutoff choice at zero error is being assumed to make a nonzero Hessian error vanish exactly.

## Exact scope and a local unit-amplitude extension

The same proof permits a complex amplitude F with `|F|<=1` globally, provided `U=Re(e^(i omega q)F)` and `|F|=1` throughout the fixed intrinsic comparison rectangle used in PPH4, together with a neighborhood of its closure. On that rectangle choose local smooth phases; no global phase lift is needed there. At a unit-modulus base, `2(1-Re(F(v+w)conj(F(v))))=|F(v+w)-F(v)|^2+1-|F(v+w)|^2`, so the nonnegative energy bound still controls the squared difference even at receiving velocities where the amplitude is smaller. The quadrature construction and the return argument use only those comparison bases. This includes a smooth compactly supported amplitude with a unit plateau around the controlled region.

A general harmonic profile can have a highly variable amplitude at every scale and need not contain such a plateau. Then the maximum-phase transport contains derivatives of that amplitude, and (PPH2.1) is unavailable pointwise. Nor does this theorem treat a superposition of many time harmonics with unrelated phases. These are genuine remaining possibilities; no counterexample is supplied and the full target remains unresolved.
