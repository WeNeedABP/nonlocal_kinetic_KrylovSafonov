# CRG30 — Exact common-receiver graph reserves before height minimization

**18 November 2026, version 1.** Exact finite-flux identities. The source keeps common physical receivers, all actual posterior age weights, and the true field. It does not prove the general native/copy coercivity gate.

Sources: HVP30 v2 13ea526615e62a32e0ded1a95a449a7b86fa2fc0; HGO30 v2 97b90063d23d8542f66b8c94b110c6682c1208c2; RHC30 5542ec3c38c7dcca88b003870e9fe1609bdf55b1. The reciprocal-height specialization uses the declared OHE30 interface 22396f724ac817ea087d852d3bdc975b38d33e93.

## 1. Finite actual incoming flux

Fix one physical time. Let \(\mu_i\) be original labeled input measures, \(g(z)>0\) one common actual height weight, \(\nu_i=g\mu_i\), and \(C_i(z)>0\) the actual HVP compressed dual profiles. Every age and output weight in \(C_i\) remains unchanged.

Write \(\omega_0=1-p,\omega_1=p\). Choose a finite physical-mark block, for example \(\varepsilon<|w|<R\), and retain the original row \(q_i(z,w)\). The proof does not require the row to agree across colors. Define the nonnegative incoming flux
\[
 d\mathsf F(i,z,w)
 =\omega_i\nu_i(dz)C_i(z)q_i(z,w)
       \mathbf1_{\{\varepsilon<|w|<R\}}
                  |w|^{-d-\sigma}dw .
 \tag{1}
\]
It is finite whenever \(\int\nu_iC_i<\infty\), as in HVP. The physical receiving map is
\(\mathsf r(i,z,w)=z_w=(x,v+w)\).

Let \(\mathsf B=\mathsf r_\#\mathsf F\), and disintegrate
\(\mathsf F=\mathsf B(dy)\pi_y(d i,dz,dw)\).
This is ordinary disintegration of a finite measure on standard Borel spaces; no density of a phase law or spatial marginal is assumed.

Initially assume all logarithmic pairings below are finite. Compact localization supplies this condition. A subsequent full-mark limit requires control of the displayed signed term; positivity of the two reserves alone does not justify deleting the unlocalized complement.

## 2. Exact graph decomposition

For an incoming sender/color at \(y=z_w\), set
\[
 a=\log{C_i(y)\over C_i(z)},\qquad
 b=\log g(z),\qquad d=a-b
   =\log{C_i(y)\over g(z)C_i(z)},\qquad t=\log g(y).
\]
The true receiving current is
\[
 \mathcal J
 =\int \bigl[e^{t+d}-1-t+b\bigr]\,d\mathsf F.
\]
Let
\[
 \ell_y=\log\mathbb E_{\pi_y}e^d,\qquad
 \mathcal G_y=\ell_y-\mathbb E_{\pi_y}d\ge0 .
\]
Then, with \(\psi(s)=e^s-1-s\),
\[
\boxed{\quad
 \mathcal J
 =\int a\,d\mathsf F
   +\int\mathcal G_y\,\mathsf B(dy)
   +\int\psi(t+\ell_y)\,\mathsf B(dy).
 \quad}                                                     \tag{2}
\]
Indeed the exponential term integrates to \(e^{t+\ell_y}\), while
\(d+b=a\). Thus (2) is just an exact regrouping of the SAME true incoming terms.

The second term is the reserve lost by minimizing the receiving height independently for every sender or color. The last term measures the departure of the one actual receiving height from the jointly minimizing height. Both are nonnegative. No independently minimizing field is asserted to exist.

If the actual weight has the global upper bound \(g\le g_*\), the last reserve also obeys
\[
 \psi(t+\ell_y)
 \ge\psi\bigl(-(-\log g_*-\ell_y)_+\bigr).
 \tag{3}
\]
This is the same elementary constrained minimization as RHC, now imposed once at the common receiver.

## 3. A quantitative pairwise graph reserve

Take two independent incoming records under \(\pi_y\), with corresponding \(d,d'\). Concavity of the logarithm gives
\[
\begin{split}
 \mathcal G_y
 &=\log\mathbb E e^d-\mathbb E d\\
 &\ge\mathbb E_{d,d'}\!
       \left[\log{e^d+e^{d'}\over2}-{d+d'\over2}\right]\\
 &=\mathbb E_{d,d'}\log\cosh((d-d')/2).
\end{split}
\]
Consequently
\[
 \boxed{\quad
 \mathcal G_y
 \ge c\,\mathbb E_{\pi_y\otimes\pi_y}
             \min\{|d-d'|^2,|d-d'|\}.
 \quad}                                                     \tag{4}
\]
The constant is absolute.

For two incoming records of the SAME color,
\[
 d-d'
 =\log{g(z')C_i(z')\over g(z)C_i(z)} .
 \tag{5}
\]
The receiver profile cancels completely. Hence the common-receiver reserve controls oscillation of the actual sender quantity \(gC_i\) along pairs of physical edges arriving at the same receiver.

For records of different colors,
\[
 d_i-d_j'
 =\log{C_i(y)\over C_j(y)}
    -\log{g(z)C_i(z)\over g(z')C_j(z')}.
 \tag{6}
\]
This keeps the true receiver dual ratio. Neither pair weight in (4) is assumed to be constant in the observation age.

Physical velocity jumps preserve position. Thus this graph only connects input records sharing the same physical position marginal. Disjoint spatial stripes can avoid cross-color receiving overlap at a single time. A full kinetic argument still needs the actual physical-time transport and the original field constraints.

## 4. Separate complementary own heights at a common receiver

For OHE's own-height formulation, use separate actual weights \(g_i\). Define each color's incoming flux by (1) with \(\nu_i=g_i\mu_i\). At a common receiver choose any dominating positive measure for the two incoming flux marginals. Relative to that measure, write
\[
 B_i(y)=\int \omega_i\nu_i(dz)C_i(z)q_i(z,y-z),
\]
\[
 A_i(y)=\int \omega_i\mu_i(dz)C_i(y)q_i(z,y-z),
\]
where these expressions mean the corresponding disintegrated densities, including the chosen finite mark block. The coefficient of \(g_i(y)\) in the true incoming term is \(A_i\), and the coefficient of \(-\log g_i(y)\) is \(B_i\).

OHE's exact complementary raw heights and common barrier give
\[
 g_0(y)g_1(y)=\mathfrak k(y)>0 .
 \tag{7}
\]
For equal exponential scales,
\(\mathfrak k=\exp[-(1+2B-2E)/(c\alpha)]\).
The receiver-dependent part of the joint current is therefore
\[
 A_0e^t+A_1\mathfrak k e^{-t}
       -(B_0-B_1)t-B_1\log\mathfrak k ,
 \qquad t=\log g_0(y).
 \tag{8}
\]
For \(A_0,A_1>0\), it is strictly convex. Its unconstrained minimizer is the positive solution of
\[
 A_0r^2-(B_0-B_1)r-A_1\mathfrak k=0,
 \qquad r=e^t,
\]
namely
\[
 r_*=
 {B_0-B_1+\sqrt{(B_0-B_1)^2+4A_0A_1\mathfrak k}\over2A_0}.
 \tag{9}
\]
Any actual upper or lower height bounds further restrict this minimization and can only improve the lower bound.

A simpler explicit consequence uses \(g_i\le g_*\). Dropping the two positive incoming terms, the logarithmic part satisfies
\[
 -B_0\log g_0-B_1\log g_1
 \ge \min(B_0,B_1)(-\log\mathfrak k)
             -|B_0-B_1|\log g_* .
 \tag{10}
\]
To verify (10), allocate the smaller coefficient to
\(-\log(g_0g_1)\), then bound the remaining logarithm by \(\log g_*\).

The other terms of the current, namely
\(-B_0-B_1\) and the incoming averages of the SENDING log weights, must still be added. Equation (10) is not a lower bound for the entire current by itself. It identifies a real receiving-overlap contribution of size \(1/\alpha\) when \(-\log\mathfrak k\) has that size.

This algebra applies to the same actual receiver and preserves both own weights. It does not replace them by independently minimized receiving heights.

## 5. Scope and next obligation

Equations (2)--(10) are exact finite-flux identities and lower bounds. They remain compatible with singular original phase laws because disintegration is taken AFTER forming the actual incoming edge measure.

They do not prove a uniform lower bound for the signed term \(\int a\,d\mathsf F\), supply spatial overlap where none exists, or control an unproved full-mark limit. The full native clock and material-time equation must be retained in a future use.

The new deterministic structure is the common-receiver graph reserve and, for complementary own heights, the exact reciprocal-weight minimization. A useful next estimate must connect these quantities across actual physical time, rather than minimize each sender's or each horizon's height independently.
