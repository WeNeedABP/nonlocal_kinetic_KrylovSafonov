# An actual product-source countertest for adjacent-degree transport estimates

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **SRF**, version 1.
Status: proved auxiliary countertest; independent audit requested.
It is not a counterexample to the target equation or to the native common-profile hypotheses.

## 1. The estimate being tested and the exact scope

Use the SAME polynomial observation geometry as SPC-G:
\[
 O=X+\tau Y+\epsilon Z,\qquad D=V-Y,\qquad
 p_N=\Pi_N I,\quad R_N=I-p_N.
\]
Here \(Y\) has the fixed smooth density
\[
 \rho(y)=c_\rho e^{-\sqrt{1+y^2}}
\]
in dimension one, \(Z\) is standard Gaussian, and \(\Pi_N\) is the conditional
orthogonal projection given \(O\) onto polynomials in \(D\) of degree at most \(N\).
The finite measure below is a probability, so there is no normalization ambiguity.

Write the adjacent degree gains as
\[
 \delta_0=E|p_1-p_0|^2,\qquad
 \delta_1=E|p_2-p_1|^2.
\]
The actual transport functional at degree one is
\[
 {\cal T}_1=2E[R_1 D\,\partial_O p_1]
           =2E[R_1 D h_1],\qquad
 h_1=\Pi_1(R_1 S^\rho),\quad
 S^\rho=\tau^{-1}(\log\rho)'(Y).                         \tag{SRF1}
\]
The equality follows from the audited score identity; the subtracted term
\(\tau^{-1}D\,\partial_Dp_1\) is a degree-one polynomial.

There is NO finite constant \(C\), depending only on the fixed receiver laws and
a fixed compact spatial support, such that every actual product-source
bounded-label experiment of this form satisfies
\[
 {\cal T}_1\le {C\over\tau}(\delta_0+\delta_1).           \tag{SRF2}
\]
The same is therefore true with absolute value on the left. Consequently a
general estimate
\[
 |{\cal T}_N|\le {CN\over\tau}
 \big(E|p_N-p_{N-1}|^2+E|p_{N+1}-p_N|^2\big)
\]
cannot be justified from the actual hidden-parent mixture structure alone.

The calibration uses the literal product receiver from SPC-G, not an unrelated
orthogonal-polynomial law. Fix the original even receiver \(r_0\) and SPC ground
\(g(v)=e^{-\langle v\rangle^\beta}\), \(0<\beta<1\), and take
\[
 V\sim\eta_g(v)\,dv={r_0(v)g(v)\over\int r_0g}\,dv.
                                                               \tag{SRF3}
\]
Only symmetry, a strictly positive variance, and the finite fourth moment of this
fixed density are used. These hold for the actual Student \(r_0\) of the project.
The spatial colored measures constructed below are compactly supported positive
measures, and \(V\) is independent of \((X,I)\), exactly as at a genuine product
birth. They can be kept constant on a birth-time strip if that coordinate is
needed.

What is NOT asserted is that these colored measures come from a sequence
satisfying the native common near-bit field and sharp spatial fidelity
simultaneously. An estimate using additional native fidelity, physical receiving
work, or a controlled remainder is not refuted by SRF2.

## 2. A fixed compact spatial source and binary labels

Fix a nonzero real Gevrey bump
\[
 0\le\chi\le1,\qquad \operatorname{supp}\chi\subset[-1/2,1/2],
 \qquad |\widehat\chi(\xi)|\le C e^{-c\sqrt{|\xi|}}.      \tag{SRF4}
\]
For example the usual positive flat bump \(e^{-1/(1-4x^2)}\), zero outside
\((-1/2,1/2)\), has the derivative bound \(C^{j+1}(j!)^2\);
integration by parts with \(j\) of order \(\sqrt{|\xi|}\) proves SRF4.
Multiply by a fixed constant to ensure the displayed range.

Let \(X\) be uniform on \([-2,2]\), and conditionally on \(X=x\) let \(I\in\{0,1\}\)
be Bernoulli with
\[
 E[I\mid X=x]=\tfrac12+f_k(x),\qquad
 f_k(x)=a\chi(x)\cos(kx),\qquad 0<a<1/4.                \tag{SRF5}
\]
All auxiliary variables \(V,Y,Z\) are independent of \((X,I)\).
The color measures have densities
\[
 m_{k,1}(dx)=\tfrac14 1_{[-2,2]}(x)
                 [\tfrac12+f_k(x)]dx,\qquad
 m_{k,0}(dx)=\tfrac14 1_{[-2,2]}(x)
                 [\tfrac12-f_k(x)]dx.
\]
Thus both colors have positive mass, their sum and compact support are FIXED,
and their product velocity receiver is exactly SRF3.
The only changing item is the bounded spatial labeling.

We first prove the calculation with \(\epsilon=0\). Section 7 restores a
strictly positive Gaussian error by continuity at each fixed parameter.
For a parameter \(t\to\infty\), set
\[
 \tau=t^{-2},\qquad k=t^3,\qquad k\tau=t.               \tag{SRF6}
\]
This is a calibration sequence of actual experiments, not a replacement
of a physical generator or of its tails.

Put
\[
 v_2=E V^2>0,\quad y_2=E Y^2,\quad
 M_2=v_2+y_2,\quad
 K=E(V-Y)^4-M_2^2>0,\quad
 B_\chi=\tfrac14\int_{\mathbb R}\chi(x)^2dx>0.          \tag{SRF7}
\]
Every quantity in SRF7 is fixed as \(t\) varies.

## 3. Fourier decay of the fixed artificial receiver

Let \(\phi(t)=E e^{-itY}\). It is real and even.
The elementary Gaussian subordination identity gives, before normalization,
\[
 \int_{\mathbb R}e^{-\sqrt{1+y^2}}e^{-ity}dy
   ={1\over2}\int_0^\infty u^{-2}
            e^{-u-(1+t^2)/(4u)}du.                   \tag{SRF8}
\]
Indeed
\[
 e^{-\sqrt A}={1\over2\sqrt\pi}
   \int_0^\infty u^{-3/2}e^{-Au-1/(4u)}du
\]
follows from the Gaussian integral; integrating the Fourier Gaussian in \(y\)
then gives SRF8.

Write \(r=\sqrt{1+t^2}\) and set \(u=rs/2\). The right side of SRF8 becomes
\[
 r^{-1}\int_0^\infty s^{-2}
          \exp[-r(s+s^{-1})/2]\,ds.
\]
The phase has its unique nondegenerate minimum at \(s=1\). Splitting off a
small neighborhood of 1, Taylor's theorem and dominated convergence after
\(s=1+\zeta/\sqrt r\) show
\[
 \phi(t)\asymp e^{-t}(1+t)^{-3/2},\qquad
 {\phi'(t)\over\phi(t)}\longrightarrow-1,\qquad
 {\phi''(t)\over\phi(t)}\longrightarrow1
 \quad(t\to+\infty).                                  \tag{SRF9}
\]
For clarity, the derivative ratios do not require differentiating an unchecked
asymptotic remainder. Differentiation in the positive integral SRF8 gives
\[
 {\phi'\over\phi}=-{t\over r}E_r(s^{-1}),\qquad
 {\phi''\over\phi}={t^2\over r^2}E_r(s^{-2})
                         -{1\over r}E_r(s^{-1}),
\]
where \(E_r\) uses density proportional to
\(s^{-2}e^{-r(s+s^{-1})/2}\).
This measure concentrates at 1, with every fixed positive or negative moment
uniformly integrable. The exponential growth of the phase at both endpoints
proves this last statement directly. The same argument gives, for every fixed
integer \(j\),
\[
 |\phi^{(j)}(u)|\le C_j e^{-|u|}(1+|u|)^{-3/2}.         \tag{SRF10}
\]
On compact \(u\) the constant is enlarged.

## 4. Localization to a fixed compact source preserves the Fourier calculation

For \(j=0,1,2\), define
\[
 H_j(o)=\int\chi(o-\tau y)e^{-ity}y^j\rho(y)\,dy.
\]
At the scales SRF6, for every fixed output derivative order \(r_0\),
\[
 {H_j\over\phi(t)}\longrightarrow(-i)^j\chi
             \quad\hbox{in }C^{r_0}(\mathbb R).        \tag{SRF11}
\]
Here is a direct proof that also controls the small signal exponentially
accurately. Fourier inversion writes the left side as
\[
 {1\over2\pi}\int e^{i\xi o}\widehat\chi(\xi)
          {i^j\phi^{(j)}(t+\tau\xi)\over\phi(t)}\,d\xi.
\]
On \(|\xi|\le k/2\), SRF9--10 bound the ratio by \(C_j e^{\tau|\xi|}\).
Moreover
\[
 \tau|\xi|/\sqrt{|\xi|}
 \le \tau\sqrt{k/2}=O(t^{-1/2}).
\]
Thus SRF4 leaves an integrable bound \(C e^{-c\sqrt{|\xi|}/2}\), also after
multiplication by any fixed power of \(\xi\). For fixed \(\xi\) the ratio tends
to \((-i)^j\). On \(|\xi|>k/2\), use boundedness of \(\phi^{(j)}\), the lower
bound for \(\phi(t)\), and
\(\sqrt k=t^{3/2}\gg t\). This part tends to zero even with any fixed power
of \(\xi\). Dominated convergence proves SRF11.

Let \(q_\tau(o)\) be the density of \(O=X+\tau Y\).
On \(|o|\le1\), the truncation of \(Y\) caused by \(X\in[-2,2]\) begins at
\(|Y|\ge1/\tau\). Therefore, uniformly there,
\[
 q_\tau(o)=\tfrac14+O(e^{-c/\tau}),                     \tag{SRF12}
\]
and the conditional moments of \(D=V-Y\) through order four, together with
their first output derivatives, differ from those of the unconditioned \(V-Y\)
by at most \(C\tau^{-C}e^{-c/\tau}\).
In particular, conditional mean, variance, and centered third moment converge
to \(0,M_2,0\); the norm squared of the monic quadratic orthogonal to
\(1,D\) converges to \(K\).
These errors are negligible relative to every fixed power of \(\phi(t)\),
because \(1/\tau=t^2\).

The colored raw moments are exact untruncated convolutions:
\[
 q_\tau(o)E[f_k(X)D^j\mid O=o]
 =\tfrac a4\operatorname{Re}\!\left[
 e^{iko}\int\chi(o-\tau y)e^{-ity}E(V-y)^j\rho(y)dy\right].
                                                               \tag{SRF13}
\]
The support of \(\chi\) makes the parent indicator automatic.
SRF11, symmetry of \(V\), and SRF12 thus give the following expansions
uniformly on \(|o|\le1\), including the derivative needed below.

Write the exact affine predictor as
\[
 p_1(o,d)=\tfrac12+u(o)+b(o)[d-\mu(o)],\quad
 \mu=E[D\mid O],\quad A=\operatorname{Var}(D\mid O).
\]
Then
\[
 \begin{split}
 u(o)&=a\chi(o)\phi(t)\cos(ko)+o(\phi(t)),\\
 b(o)&=-{a\over M_2}\chi(o)\phi(t)\sin(ko)+o(\phi(t)),\\
 b'(o)&=-{ak\over M_2}\chi(o)\phi(t)\cos(ko)+o(k\phi(t)),\\
 E[R_1D^2\mid O=o]
   &=-a(1+y_2)\chi(o)\phi(t)\cos(ko)+o(\phi(t)).
 \end{split}                                           \tag{SRF14}
\]
The errors are uniform. They need not be differentiated without control:
the \(C^1\) part of SRF11 and the explicit factor \(e^{iko}\) give the
third line directly.

## 5. Global tail control and exact affine transport

Conditionally on \(O\), \(V\) remains independent of \((X,Y,I)\), with its
fixed symmetric law. For \(\epsilon=0\), \(Y=(O-X)/\tau\), so
\[
 \operatorname{Var}(D\mid O)\ge v_2,\qquad
 E[|D-E(D\mid O)|^4\mid O]\le C(1+\tau^{-4})             \tag{SRF15}
\]
uniformly in \(O\). The bound uses the fixed range of \(X\), not a tail
assumption on the conditional parent spatial density.

The centered Bernoulli noise \(I-\tfrac12-f_k(X)\) is orthogonal to every
function of \((X,V,Y)\). Thus all nonconstant predictor coefficients,
their derivatives, and the transport can be computed with \(f_k(X)\)
in place of \(I-\tfrac12\).
Let \(R_f=f_k-\Pi_1 f_k\).
The score identity, valid also at \(\epsilon=0\) by the positive smooth
\(V,Y\) densities, gives
\[
 b'(O)={E[R_f S^\rho(D-\mu)\mid O]\over A}.
\]
Since \(|S^\rho|\le\tau^{-1}\) and conditional projection is a contraction,
\[
 |b'|\le \tau^{-1}\sqrt{E[f_k^2\mid O]/A},\qquad
 |E[R_1D^2\mid O]|
 \le\sqrt{E[f_k^2\mid O]\ E[(D-\mu)^4\mid O]}.          \tag{SRF16}
\]

Orthogonality to \(1,D\) also gives the exact formula
\[
 {\cal T}_1
   =2\int q_\tau(o)b'(o)E[R_1D^2\mid O=o]\,do.         \tag{SRF17}
\]
Indeed in \(D\,\partial_op_1\), all terms except \(b'D(D-\mu)\)
are multiples of \(D\), and their residual averages vanish.

Combining SRF15--17,
\[
 \int_{|o|>1}q_\tau(o)
  |2b'(o)E[R_1D^2\mid O=o]|\,do
 \le C\tau^{-3}E[f_k(X)^2\,1_{\{|O|>1\}}]
 \le C\tau^{-3}e^{-c/\tau}.                            \tag{SRF18}
\]
For the last inequality, \(f_k\) is supported in \([-1/2,1/2]\), so the
event requires \(|Y|>1/(2\tau)\).
Similarly, contraction of conditional projection gives
\[
 \int_{|o|>1}q_\tau(o)
 \big(E[|p_1-p_0|^2\mid O=o]+E[|p_2-p_1|^2\mid O=o]\big)do
 \le C e^{-c/\tau}.                                    \tag{SRF19}
\]
These are GLOBAL controls; no unfavorable output part of the transport
has been discarded.

## 6. The diverging ratio

Use SRF14 on \(|o|\le1\), the global tail bounds SRF18--19, and
\[
 \int\chi(o)^2\cos^2(ko)\,do\longrightarrow
                 \tfrac12\int\chi^2,\qquad
 \int\chi(o)^2\sin^2(ko)\,do\longrightarrow
                 \tfrac12\int\chi^2 .
\]
The degree-two increment is the projection of \(R_1\) onto the conditional
monic quadratic orthogonal to \(1,D\). Its coefficient numerator is
\(E[R_1D^2\mid O]\), and its squared norm tends to \(K\).
Consequently,
\[
 \begin{split}
 {\cal T}_1
   &\sim {a^2B_\chi(1+y_2)\over M_2}\,
                          k\,\phi(t)^2>0,\\
 \delta_0
   &\sim {a^2B_\chi\over2M_2}\,\phi(t)^2,\\
 \delta_1
   &\sim {a^2B_\chi(1+y_2)^2\over2K}\,\phi(t)^2 .
 \end{split}                                           \tag{SRF20}
\]
In particular
\[
 {\tau{\cal T}_1\over\delta_0+\delta_1}
 \sim
 {2(1+y_2)/M_2\over M_2^{-1}+(1+y_2)^2/K}\ t
 \longrightarrow+\infty.                              \tag{SRF21}
\]
All receiver laws, label bounds, and the compact spatial support stayed fixed.
This proves the claimed failure of SRF2.

For comparison, the spatially flat formal calculation has the exact formulas
\[
 {\cal T}_1=-{a^2k\over M_2}\phi'(t)[\phi''(t)+y_2\phi(t)],
\quad
 \delta_0={a^2\phi'(t)^2\over2M_2},
\quad
 \delta_1={a^2[\phi''(t)+y_2\phi(t)]^2\over2K}.
\]
Sections 2--6 justify its leading behavior using a finite source in a FIXED
compact set; an infinite spatial prior or torus substitution is unnecessary.

## 7. Restore the strictly positive Gaussian observation

For every fixed pair \((\tau,k)\), add \(\epsilon Z\) and let
\(\epsilon\downarrow0\). The unnormalized conditional moments and their output
derivatives are Gaussian convolutions of their \(\epsilon=0\) counterparts.
On compact output sets they converge together with the strictly positive
conditional Gram matrices. Hence both degree gains and the transport converge
locally.

The global passage is also legitimate. Conditional on \((O,X)\), the density of
\(Z\) is proportional to
\[
 e^{-z^2/2}\rho((O-X-\epsilon z)/\tau).
\]
The bounded logarithmic derivative of \(\rho\), for \(0<\epsilon\le\tau\),
compares this with Gaussian weights \(e^{-z^2/2\pm|z|}\), after normalization.
Thus every fixed centered conditional moment of \(Z\) is uniformly bounded.
Since \(X\in[-2,2]\), this implies the analogue of SRF15, with constants
uniform for \(0<\epsilon\le\tau\).
The score identity and SRF16--17 remain exact. At large output radius \(R\),
the resulting transport tail is bounded by
\[
 C_\tau E[f_k(X)^2\,1_{\{|X+\tau Y+\epsilon Z|>R\}}],
\]
which tends to zero uniformly in \(0<\epsilon\le\tau\).
The projection gains have the same tail control without \(C_\tau\).
This proves global convergence at each fixed \((\tau,k)\).

Choose a positive \(\epsilon_t\) AFTER each fixed finite \((\tau,k)\), small enough
that the three quantities in SRF20 differ from their \(\epsilon=0\) values by
less than \(t^{-1}\) times the respective positive leading quantities.
It may also be required that \(\epsilon_t\le\tau\).
Then SRF21 still holds for STRICTLY POSITIVE Gaussian error, exactly within
SPC-G's regularized observation class.

## 8. Consequence for the research program

The transport in this example is positive but absolutely very small:
\({\cal T}_1\) is of order \(k e^{-2t}t^{-3}\).
The failure is its ratio to adjacent polynomial gains, not a claim of a large
unpaid total current in the native investigation.
A remainder depending on native fidelity or on the retained receiving work
could still dominate it. A genuinely signed summation over degrees could also
use information absent from the proposed absolute adjacent-gain estimate.

The source is the exact product mixture allowed in the algebraic interface,
with the actual SPC-G receiver and a binary label. It is not a generic chosen
orthogonal-polynomial distribution. It does not assert realization by a native
common classical solution, and it does not refute the original Hölder target.
The unresolved obligation remains a valid transport payment exploiting more
than the actual-mixture structure and adjacent degree gains alone.

Exact sources:
- SPC v1: 1e1b06e24fc87de902e1325ee228a517ba72051d.
- SPC-G v1: e489322fab3867442e0928e481de3d1d6f650e41.
- Independent SPC-G audit:
  2a0fef3c532d21c6a61c37103b1269a33454da73.
- RGT v1: ce5264a2e26769d4514cd6e10f24a6d9eeaa38ff.
- PGRS v1: 3c8c348a7e3b15516f1748669c431284c87ee92b.

Provenance: /root proposed testing a score-weighted degree-gain estimate on
the actual hidden-parent mixture. This note supplies the fixed compact
product-source countertest and retains its precise limited scope.
