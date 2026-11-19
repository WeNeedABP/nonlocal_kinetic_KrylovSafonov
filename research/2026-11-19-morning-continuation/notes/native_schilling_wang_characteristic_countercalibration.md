# SWC32: a periodic stable-row calibration of two characteristic-function claims

Status: external-source countercalibration, with a complete elementary calculation. Independent audit requested. This note concerns the stated claims in the primary arXiv **v1** checked below. It is not a counterexample to the repository's classical kinetic Hölder target, and it does not assert that every conclusion of the external paper fails.

## 1. Exact primary source and scope

René L. Schilling and Jian Wang, *Some Theorems on Feller Processes: Transience, Local Times and Ultracontractivity*, [arXiv:1108.3246v1](https://arxiv.org/pdf/1108.3246v1), submitted 16 August 2011, 34 printed pages. Checked directly on 19 November 2026. The [arXiv record](https://arxiv.org/abs/1108.3246) then listed only v1. No conclusion about a separately corrected publication is inferred.

The source's assumptions (1.3), printed p.2, are bounded symbol growth and conservativeness:

\[
 \|p(\cdot,\xi)\|_\infty\le c(1+|\xi|^2),\qquad p(\cdot,0)=0.
 \tag{SWC1}
\]

Theorem 1.2, printed p.3, asserts for a Feller generator whose domain contains \(C_c^\infty\), under (SWC1),

\[
 \left|\mathbb E^x e^{i\xi(X_t-x)}\right|
 \le \exp\left[-\frac t{16}\inf_z\Re p(z,2\xi)\right]
 \quad(t>0, x,\xi\in\mathbb R).
 \tag{SWC2}
\]

Theorem 2.1 **(iii)**, printed p.5, additionally assumes the martingale problem is well posed and asserts that a real symbol gives a real characteristic function at every positive time. Part (ii) is the opposite implication and is not refuted here.

## 2. A smooth conservative rich Feller process satisfying these premises

Fix \(0<\sigma<2\). Let \(L_\sigma\) be the one-dimensional symmetric stable generator normalized by

\[
 L_\sigma e^{i\xi v}=-|\xi|^\sigma e^{i\xi v}.
\]

Set

\[
 a(v)=2+\sin v,\qquad A\phi(v)=a(v)L_\sigma\phi(v).
 \tag{SWC3}
\]

This is a conservative rich Feller process with a well-posed martingale problem. One construction starts with symmetric stable motion \(Y_s\), forms the continuous strictly increasing clock

\[
 C_s=\int_0^s\frac{dr}{a(Y_r)},\qquad
 \tau_t=\inf\{s:C_s>t\},\qquad V_t=Y_{\tau_t}.
 \tag{SWC4}
\]

Since \(1\le a\le3\), the clock is defined for all time, with \(t\le\tau_t\le3t\). The usual time-change calculation for the stopped martingale identity gives generator \(aL_\sigma\). Conversely, changing the clock of a solution to the \(aL_\sigma\) problem by \(\int_0^t a(V_r)\,dr\) yields the unique stable martingale problem, proving uniqueness in law. The Feller property can also be obtained from the equivalent Lévy SDE

\[
 dV_t=a(V_{t-})^{1/\sigma}\,dZ_t,
 \tag{SWC5}
\]

where \(Z\) is normalized symmetric stable motion: its coefficient is smooth, globally Lipschitz, bounded, and bounded away from zero. Truncated small-jump constructions give the standard Lipschitz coupling estimate; the finitely many large jumps on each bounded time interval are then interlaced. The change of cutoff in the compensated generator vanishes by the symmetry of the stable measure, including at \(\sigma=1\). This gives exactly (SWC3), with no drift correction. Itô's formula and strong continuity show \(C_c^\infty\subset D(A)\).

The symbol and velocity kernel are

\[
 p(v,\xi)=a(v)|\xi|^\sigma,\qquad
 K(v,w)=c_\sigma a(v)|w|^{-1-\sigma},
 \tag{SWC6}
\]

with \(c_\sigma>0\) the chosen stable normalization. Thus (SWC1) holds, the symbol is real, and the row is smooth, increment-even, and uniformly comparable to the stable row with one fixed contrast \(3\). This is already a scalar-factor velocity subclass of the repository's kernel class. No rough state dependence is used.

The same calculations below hold at \(\sigma=2\) with \(L_2=\partial_{vv}\), constructed by \(dV_t=\sqrt{2a(V_t)}\,dB_t\).

## 3. Direct small-time failure of the real-characteristic implication

Write \(e_n(v)=e^{inv}\). Multiplication by \(a\) gives

\[
 Ae_1=-2e_1+\frac i2e_2-\frac i2,
 \qquad
 A^2e_1=a\left(2e_1-i2^{\sigma-1}e_2\right).
 \tag{SWC7}
\]

At \(v=0\), therefore,

\[
 Ae_1(0)=-2,\qquad A^2e_1(0)=4-i2^\sigma.
 \tag{SWC8}
\]

Every further application of \(A\) to a trigonometric polynomial is again a bounded trigonometric polynomial. Applying Dynkin's formula three times is legitimate for these bounded smooth functions (or first stopping and then removing the stop), and its remainder is bounded by \(t^3\|A^3e_1\|_\infty/6\). Consequently

\[
 \mathbb E^0 e^{iV_t}
 =1-2t+\left(2-i2^{\sigma-1}\right)t^2+O_\sigma(t^3).
 \tag{SWC9}
\]

Its imaginary part is strictly negative for all sufficiently small positive \(t\). This contradicts the conclusion of the stated Theorem 2.1(iii) while satisfying its hypotheses. For the diffusion endpoint, (SWC9) reads \(1-2t+(2-2i)t^2+O(t^3)\).

## 4. Direct failure of the uniform exponential estimate

Because \(a\) is \(2\pi\)-periodic, the process wraps to a Feller process on the compact circle. It has an invariant probability measure: take a weakly convergent subsequence of time-averaged laws, and use

\[
 \left|\frac1T\int_0^T P_{t+s}f\,dt-\frac1T\int_0^T P_tf\,dt\right|
 \le\frac{2s\|f\|_\infty}{T}
\]

to verify invariance of the limit. This uses only compactness and the Feller property.

Let \(\pi\) be any such invariant probability measure. Since \(Ae_n=-|n|^\sigma a e_n\), invariance and the bounded-function Dynkin identity give

\[
 \int e^{inv}a(v)\,\pi(dv)=0\qquad(n\ne0).
 \tag{SWC10}
\]

Uniqueness of Fourier coefficients of finite measures implies that \(a\pi\) is a constant multiple of circle Lebesgue measure. Normalization gives the invariant density

\[
 \rho(v)=\frac{\sqrt3}{2\pi(2+\sin v)},\qquad 0\le v<2\pi.
 \tag{SWC11}
\]

The elementary integrals

\[
 \int_0^{2\pi}\frac{dv}{2+\sin v}=\frac{2\pi}{\sqrt3},\qquad
 \int_0^{2\pi}\frac{\cos v}{2+\sin v}\,dv=0,
\]

and \(\sin v/(2+\sin v)=1-2/(2+\sin v)\) yield

\[
 \int_0^{2\pi} e^{iv}\rho(v)\,dv=i(\sqrt3-2).
 \tag{SWC12}
\]

Start the genuine Euclidean process with \(V_0\) distributed according to (SWC11) on \([0,2\pi)\). Only its wrapped law needs to be stationary. Since \(e^{iv}\) is periodic,

\[
 \left|\mathbb E e^{iV_t}\right|=2-\sqrt3
 \quad\text{for every }t\ge0.
 \tag{SWC13}
\]

If (SWC2) held for this process, its pointwise estimate at \(\xi=1\), multiplied by \(|e^{ix}|=1\) and averaged over \(\rho\), would instead imply

\[
 2-\sqrt3
 \le\int_0^{2\pi}\left|\mathbb E^x e^{iV_t}\right|\rho(x)\,dx
 \le \exp\left[-\frac{2^\sigma t}{16}\right].
 \tag{SWC14}
\]

This is impossible whenever

\[
 t>16\,2^{-\sigma}\log(2+\sqrt3).
 \tag{SWC15}
\]

No convergence to equilibrium, spectral gap, transition-density theorem, or long-time characteristic asymptotic was used. The contradiction holds for every fixed \(0<\sigma<2\), as well as for the diffusion endpoint.

## 5. Earliest specific defect in the checked reflection argument

The proof of Theorem 2.1(iii), beginning on printed p.7, introduces \(\widetilde X_t=2X_0-X_t\) and immediately treats the collection of reflected laws, indexed by their starting point, as one strong Markov/Feller transition family. For a process with state-dependent coefficient, the retained starting anchor prevents that inference.

For example, for the diffusion (SWC3) with \(\sigma=2\), reflection about a fixed initial \(x\) gives the current-state generator

\[
 \widetilde A^{(x)}\phi(y)=a(2x-y)\phi''(y).
 \tag{SWC16}
\]

It depends on the original \(x\). Restarting the proposed family at its current position \(y\) replaces that anchor by \(y\) and gives a different law. Thus the argument does not establish Chapman–Kolmogorov for the proposed family. For fixed deterministic \(x\), the reflected process can of course be Markov with the \(x\)-dependent generator (SWC16); this does not repair the inconsistent family.

There is an explicit second-order test. Let

\[
 \widetilde P_t\phi(x)=\mathbb E^x\phi(2x-X_t).
\]

Its derivative at zero is \(a(x)\phi''(x)\), but its second derivative at zero is

\[
 aa''\phi''-2aa'\phi'''+a^2\phi''''.
 \tag{SWC17}
\]

For the semigroup with generator \(A=a\partial_{vv}\), the corresponding second derivative is

\[
 A^2\phi=aa''\phi''+2aa'\phi'''+a^2\phi''''.
 \tag{SWC18}
\]

Choose a compactly supported smooth \(\phi\) with \(\phi'''(0)\ne0\). Since \(a(0)a'(0)=2\), these are different. Checking preservation of \(C_0\) and an initial generator derivative, as the source subsequently does, cannot supply the missing semigroup property.

## 6. Repository consequence and retained scope

The stated v1 Theorem 1.2 and real-symbol converse cannot be imported into the research as a uniform characteristic-function or density shortcut. This calibration does not disprove density existence, stable heat-kernel estimates with their proper hypotheses, any bounded-factor Hölder theorem, or the exact classical target. The process in (SWC3) is particularly regular and is intended only to test the external characteristic-function statements.

A search of currently materialized Markdown/text files and maintained navigation for the paper identifier, author pair, and reflection terminology found no earlier hit. The full remote archive was not text-searched; no first-discovery claim is made.

The primary source's pages and exact hypotheses, the explicit construction, both contradictions, and the limited repository consequence should be independently audited before this is entered as a checked source exclusion.
