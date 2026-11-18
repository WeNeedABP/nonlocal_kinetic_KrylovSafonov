# Independent audit of FOR29 v1

18 November 2026. Exact source blob 5fd74571aa2c7606d6ac028bfcae5f589a7cf183, receiver_frozen_observed_row_native_entropy.md. Outcome: the genuine marked relative-entropy inequality checks. The following strong-compactness argument supplies a step for monotonicity between arbitrary time endpoints in the stated smooth compact realization.

## Actual posterior flux

Work in a fixed free output chart, use the same time-independent output convolution in both places, and use pre-jump native data for the predictable rate. For an output sender \(Y\) put \(r=y/x\), \(s=r(Y+l_s w)/r(Y)\), and let \(d\pi_Y=vG(Y-Z)dP/y(Y)\). The spatially integrated comparison variation is \(x\,E_{\pi_Y}q\log s\), including its actual incoming output. The soft variation has incoming contribution \(x E_{\pi_Y}(q e^b/s)\), outgoing \( -x E_{\pi_Y}q\), and the native Itô compensation \(-xE_{\pi_Y}(qb)\), where \(b=B\Delta u\) is evaluated at the real recipient. Their sum is
\[
 xE_{\pi_Y}\{q[e^b/s-1-\log(e^b/s)]\}\ge0 .
\]
The increasing part contributes \(\int B(x/y)vG\,dY\,dK\ge0\). Sender symmetry cancels linear spatial compensation. Separate physical blocks use their own true posterior marks. With unit comparator mass, \(D(x\Vert y/|y|)=\log|y|-L\) follows by expanding the logarithm. In particular \(x(0)=y(0)/|y(0)|\) gives \(D(x(t)\Vert y(t)/|y(t)|)\le\log(|y(t)|/|y(0)|)\). This statement is per color, and it requires no common starting comparator.

## Compact cutoff limits for two times

On the compact torus fix \(B\), a positive smooth \(G\), bounded directions \(|l_s w|\le C|w|\), and smooth positive initial comparator density. The posterior row \(a(s,\cdot,w)\) has uniform bounded first and second spatial derivatives at this fixed observation, by (1) and the positive floor. For any symmetric finite mark truncation the exact adjoint is
\[
 L_\delta^*h=\tfrac12\int_{\mathrm{annulus}}\Delta_l^2(ah)d\nu,\qquad
 \Delta_l^2f=f(\cdot+l)+f(\cdot-l)-2f.
\]
The sub/supersolutions in the source follow from the second difference of \(a\). They give a fixed positive lower bound and an upper bound for all cutoff solutions \(x_\delta\). Weak endpoint convergence and lower semicontinuity of the positive entropy alone imply a comparison from a strongly prescribed starting endpoint. For two varying endpoints this argument alone has the semicontinuity direction reversed at the left endpoint. The available smooth coefficient gives the following direct repair.

Write \(D_lf=f(\cdot+l)-f\). The identity \(2f\Delta_l^2 f=\Delta_l^2(f^2)-|D_lf|^2-|D_{-l}f|^2\), ellipticity and the second difference of \(a\) imply
\[
 \langle f,L_\delta^* f\rangle\le
 -c\!\int\|D_lf\|_2^2d\nu+C\|f\|_2^2
\]
with cutoff-independent constants. For \(g=\partial_i x_\delta\) the differentiated equation adds \(\frac12\int\Delta_l^2[(\partial_i a)x_\delta]d\nu\). Its pairing with \(g\) is \(-\frac12\int\langle D_lg,D_l[(\partial_i a)x_\delta]\rangle d\nu\). The second factor is at most \(C\min(|w|,1)\|x_\delta\|_{H^1}\) in \(L^2\). Young's inequality absorbs the term involving \(D_lg\) in the dissipative integral. Since \(\int\min(|w|^2,1)d\nu<\infty\), Gronwall gives uniform \(L^\infty_tH^1\) bounds. Finite-cutoff differentiation is justified directly by the bounded smooth spatial coefficients, or by spatial difference quotients. Each smooth test mode has uniformly Lipschitz time integrals because \(\|L_\delta\phi\|_\infty\le C\|\phi\|_{C^2}\). Compactness of finitely many Fourier modes plus the \(H^1\) tail produces a subsequence converging in \(C_tL^2\). In the adjoint weak equation the paired operator on a smooth test function is spatially continuous for almost every time and bounded uniformly in the annulus. Its omitted small and large tails vanish uniformly. The limit is therefore conservative and solves the stated full directed equation.

The true \(y\) equation can stay untruncated throughout. At small marks its unpaired remainder after compensating contains a second spatial difference \(O(|w|^2)\), an exponential Taylor term \(O_B(|\Delta u|^2)\), and a cross term \(O_B(|w|\,|\Delta u|)\). Their integrated inner tails tend to zero, using the finite original stopped bracket, bounded true rates and Cauchy–Schwarz. Outer tails vanish by finite stable mass. The factor \(x_\delta/y\) is uniformly bounded here. The endpoint map \(x\mapsto \int x\log(y(t)/x)\) is Lipschitz in \(L^1\) on these fixed positive lower and upper bounds. Thus the two-time inequality passes at both endpoints, with the full genuine increasing measure. All constants may depend on the individual torus, convolution and \(B\).

The short-time maximal inequality concerns distance from a coupled starting point, which does not guarantee a common density for two different posterior predictors. The finite-log formula on a noncompact output still needs its stated localization and endpoint assumptions. This audit proves no unrestricted target estimate.
