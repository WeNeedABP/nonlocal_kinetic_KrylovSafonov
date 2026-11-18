# HSX30 — Arbitrarily complex selected rows with tiny instantaneous field work

**18 November 2026. Status: proved smooth snapshot construction and
intrinsic feature-budget lower bound; independent audit requested.**

For one fixed ellipticity tuple, smooth classical fields can have
arbitrarily small height, normalized height oscillation, material time
jet, and absolute native curvature, while their PRESCRIBED selected
rows carry arbitrarily many independent radial sign columns. Even an
alternative angular-plus-Hilbert factorization with a logarithmic-square
remainder must have a budget growing with the number of columns.

This is not an evolved anchor law or a full-future solution. It does
not refute the target. It shows why a structural feature/remainder
bound for the actual research law cannot be inferred from these
instantaneous quantities alone.

Sources: RPC30 \`ab637eabefe1e31384567f4442c5cd510f66e616\`;
ZHS30 v2 \`65b4c8e2fafbd87da2c5dbfef52965b9b54653b1\`;
GMI30 v2 \`0f11a07d970d98d2a180a05cfb3aa812528df3e1\`;
HBP30 v2 \`57031d3a3b7f1aea83aec39792d3c71b42963e1f\`.
The lacunary Hessian construction was proposed independently by /root
and /root/forecast_energy. The mixed-budget estimate below is proved
directly by centering the column space.

## 1. Fixed constants and a finite smooth field

Work in one velocity dimension, with fixed \(0<\sigma<2\) and
\(0<\lambda<\Lambda\), for example \(\lambda=1,\Lambda=4\).
Set
\[
 m_0=(\lambda+\Lambda)/2,\qquad \Delta=\Lambda-\lambda,
 \qquad \psi(s)=\tanh s,\qquad r_0(w)=\min(w^2,1).
\]
All constants below may depend on this fixed tuple, but not on the
number \(N\) of radial columns.

Fix \(K\ge100\), and choose an integer \(L\) sufficiently large that
\[
 K/L\le1/2,\qquad K/L^2\le1/1000,\qquad
 K/L^{2-\sigma}\le1/2,
 \tag{1}
\]
and sufficiently large for the elementary sign-cell construction in
Section 2. Choose a fixed \(C_*>0\) large enough that
\(\tanh(C_*/4)\ge1-1/32\). For an integer base frequency \(n_*\)
and \(1\le j\le N\), put
\[
 n_j=n_*L^{j-1},\qquad c_j=C_*K^{j-1},
\]
\[
 H_N(v)=\alpha^2\sum_{j=1}^N
                   \frac{c_j}{n_j^2}[1+\cos(n_jv)].
 \tag{2}
\]
Every \(H_N\) is smooth, nonnegative, and periodic. Uniformly in \(N\),
\[
 \|H_N\|_\infty\le C\alpha^2C_*n_*^{-2},\qquad
 \|\partial_vH_N\|_\infty\le C\alpha^2C_*n_*^{-1},
\]
\[
 \|A_{H_N}\|_\infty
 :=\sup_v\int|\delta_w^2H_N(v)|\,|w|^{-1-\sigma}dw
 \le C_\sigma\alpha^2 C_*n_*^{\sigma-2}.
 \tag{3}
\]
The last estimate follows termwise from stable scaling and the
geometric ratio \(K/L^{2-\sigma}\le1/2\). Thus the absolute curvature
can be made arbitrarily small, uniformly in \(N\), by increasing
\(n_*\), decreasing alpha, or both.

## 2. Positive-measure cells carrying all sign patterns

There is a fixed small phase tolerance \(h>0\) such that, for every
sign vector \(\varepsilon\in\{-1,1\}^N\), an open interval
\(E_\varepsilon\subset(0,2\pi/n_*)\) satisfies
\[
 \varepsilon_j\cos(n_jv)\ge9/10
       \quad(v\in E_\varepsilon,\ 1\le j\le N).
 \tag{4}
\]
Here is a direct construction. At the first frequency choose a small
arc around phase zero or pi according to the first sign. At the next
frequency, its target-phase centers have spacing \(2\pi/n_{j+1}\).
If \(L\) is larger than a fixed multiple of \(1/h\), one such center
and a smaller closed target arc fit strictly inside the previous
arc. Continue finitely many times. The final arc has positive length;
a smaller open interval gives (4). Distinct sign patterns have
disjoint target arcs at their first differing frequency.

Take \(n_*\) large enough that this entire velocity interval lies
inside the original velocity comparison ball. No uniform lower
bound on the individual cell measures is claimed or needed.

## 3. Every selected radial column is dominated by its own mode

Let
\[
 I_j=[1/n_j,2/n_j],\qquad n_*>4.
\]
These positive-width mark bands are disjoint. For \(w\in I_j\),
the selector argument equals
\[
 S_N(v,w):=\frac{\delta_w^2H_N(v)}{\alpha^2w^2}
 =-2\sum_{\ell=1}^N\frac{c_\ell}{n_\ell^2w^2}
                        \cos(n_\ell v)[1-\cos(n_\ell w)].
 \tag{5}
\]

For the own mode, with \(z=n_jw\in[1,2]\),
\[
 2(1-\cos z)/z^2\ge4/\pi^2.
\]
On the sign cell (4), its magnitude is therefore at least
\((9/10)(4/\pi^2)c_j\), with sign \(-\varepsilon_j\).

Every lower-frequency term has magnitude at most \(c_\ell\), so
their total is at most \(c_j/(K-1)\). Every higher-frequency term
has magnitude at most \(4c_\ell(n_j/n_\ell)^2\), whose sum is at most
\[
 4c_j\frac{K/L^2}{1-K/L^2}.
\]
By (1), these errors leave
\[
 \operatorname{sign}S_N=-\varepsilon_j,\qquad
 |S_N|\ge c_j/4
       \quad(v\in E_\varepsilon,\ w\in I_j).
 \tag{6}
\]
Consequently the prescribed selected row
\[
 q_N(v,w)=m_0-\frac{\Lambda}{2}\tanh S_N(v,w)
\]
obeys
\[
 \left|q_N(v,w)-
          \left(m_0+\frac{\Lambda}{2}\varepsilon_j\right)\right|
 \le\frac1{32}\frac{\Lambda}{2}
       \quad(v\in E_\varepsilon,\ w\in I_j).
 \tag{7}
\]
Its fixed ellipticity interval is
\([\lambda/2,\Lambda+\lambda/2]\), exactly the usual selected-row
interval.

The ORIGINAL comparison row
\[
 k_N^*(v,w)=m_0+\frac{\Delta}{2}\tanh S_N(v,w)
 \tag{8}
\]
lies in \([\lambda,\Lambda]\) and carries the same table with sign
reversed and amplitude \(\Delta/2>0\). Thus the original admissible
comparison kernels also have unbounded feature complexity in this
family.

All marks outside the displayed bands are still present. The bands
are used only to extract a lower bound for any proposed feature
representation.

## 4. Exact common-field and original-equation snapshot

The construction may be embedded into the same two-color spatial
plateaus as ZHS. Let \(\chi(x/\ell)\in[0,1]\) be smooth and periodic,
with open flats at zero and one, and put
\[
 S_0=\sum_{j=1}^N c_j/n_j^2,
\]
\[
 W(x,v)=G\alpha+H_N(v)
                +\chi(x/\ell)[1-2G\alpha-2\alpha^2S_0].
 \tag{9}
\]
For sufficiently small alpha,
\(G\alpha\le W\le1-G\alpha\). Its velocity second difference is
exactly \(\delta_w^2H_N\), independent of the spatial stripe.

Choose \(G\) large in terms of the fixed spatial Lipschitz bound.
By (3), the ordinary first-derivative bound is uniform in \(N\);
the same interpolation as ZHS gives
\[
 |W(z)-W(z')|\le d_{\rm kin}(z,z')^\alpha
\]
for alpha small, with \(G\) independent of \(N\).
This is an upper modulus, not prescribed exact-anchor contact.

Use the original comparison row (8), and prescribe the genuine
material time jet
\[
 TW=-L_{k_N^*}W .
 \tag{10}
\]
It is realized by the bounded smooth free-flight extension used in
ZHS. Equation (10) is the original classical equation at that one
time. On each true plateau, every velocity receiver stays on the
same plateau.

For own heights \(Y_0=W\), \(Y_1=1-W\), the exact selected rows are
\(m_0\mp(\Lambda/2)\tanh S_N\), and their nonnegative clocks are
\[
 K_0=\frac{2\Lambda-\lambda}{4}
       \int\delta_w^2W\,\tanh S_N\,\nu(dw),\qquad
 K_1=\frac{\lambda}{4}
       \int\delta_w^2W\,\tanh S_N\,\nu(dw).
 \tag{11}
\]
The same common folded selector agrees on every used sender and
receiver. The original material derivative, absolute curvature,
and clocks all satisfy
\[
 |TW|+A_W+K_0+K_1
       \le C\alpha^2 C_*n_*^{\sigma-2},
 \tag{12}
\]
uniformly in \(N\). Dividing the clocks by any fixed exponential
scale \(c\alpha\) still gives a quantity tending to zero with alpha.
The nonzero background height \(G\alpha\) is retained exactly.

Every integral in (10)–(12) is over the full stable mark line and
is finite by (3). No receiver value or tail is truncated.

## 5. Intrinsic angular-plus-Hilbert-plus-remainder lower bound

The following finite-table argument is independent of the particular
Fourier representation.

Suppose a kernel has positive-measure phase cells realizing every
sign vector, and on \(N\) mark bands of logarithmic width \(\log2\)
it obeys
\[
 |q(z,w)-(m+a\varepsilon_j)|\le a/32
                    \quad(z\in E_\varepsilon,\ w\in I_j),
 \quad a>0 .
 \tag{13}
\]
Assume an almost-everywhere PHASE-KERNEL representation
\[
 q(z,w)=d(w)+A(z)+\langle b(w),a_{\rm feat}(z)\rangle+r(z,w),
 \tag{14}
\]
where \(d\) is deterministic, \(A\) is an arbitrary radius-independent
angular feature (in dimension one it is a scalar phase function),
\[
 \|b(w)\|\le B,\qquad\|a_{\rm feat}(z)\|\le R,
\]
and at almost every phase
\[
 \int_{\cup_j I_j}|r(z,w)|^2\,\frac{dw}{w}\le\mathcal E.
 \tag{15}
\]
The baseline is assumed integrable on the finite bands, as in the
coefficient classes under consideration. No bound on \(A\) is
needed for the lower bound.

Average (14) over each band using \(dw/(w\log2)\).
Choose one phase point from every sign cell outside the common
full-measure set. This is legitimate by Fubini and the positive
cell measures. The averaged profile vectors \(B_j\) have norm at
most \(B\); the averaged remainder vector \(r_\varepsilon\) obeys
\[
 \|r_\varepsilon\|_{\ell^2}^2\le\mathcal E/\log2 .
\]

Let \(P\) be orthogonal projection in \(\mathbb R^N\) onto the
orthogonal complement of the constant vector. Average over uniform
independent signs. The deterministic baseline has zero correlation
with \(P\varepsilon\), and the arbitrary angular term is annihilated
pointwise. The table gives
\[
 \mathbb E\langle P\varepsilon,Q_\varepsilon\rangle
 \ge a(N-1)-\frac a{32}\sqrt{N(N-1)}
 \ge\frac34a(N-1)\qquad(N\ge2).
 \tag{16}
\]
For the Hilbert term, Cauchy–Schwarz gives
\[
 \begin{split}
 \left|\mathbb E
  \left\langle\sum_j(P\varepsilon)_jB_j,
                         a_{\rm feat}(z_\varepsilon)\right\rangle\right|
 &\le R\left(\sum_j\|B_j-\bar B\|^2\right)^{1/2}\\
 &\le BR\sqrt N .
 \end{split}
\]
The remainder costs at most
\(\sqrt{N-1}\sqrt{\mathcal E/\log2}\).
Combining these with (16) proves the structural lower bound
\[
 \boxed{\qquad
 a^2(N-1)\le C[(BR)^2+\mathcal E].
 \qquad}                                                     \tag{17}
\]
It holds for every alternative Hilbert space, factorization,
deterministic baseline, and angular feature. In particular it is
not merely a lower bound for the displayed cosine expansion.

For (7), take \(a=\Lambda/2\); for the original row (8), reverse
the signs and take \(a=\Delta/2\). HFC budgets satisfy the same
bound through their Hilbert embedding. A deterministic GHR envelope
also cannot evade (17), since its small-mark weighted square norm
dominates its logarithmic-square remainder budget on these bands.

The assertion is a phase-kernel statement. It is not inferred from
a factorization asserted only along an actual law that might avoid
some of the phase cells.

## 6. Exact conclusion and remaining actual-time information

For arbitrarily large finite \(N\), this family has:

- one bounded smooth common field and one original comparison kernel;
- the prescribed smooth selectors with true nonnegative clocks;
- all full stable receiving integrals finite;
- uniformly tiny instantaneous material and absolute-curvature work;
- a sharp upper modulus with uniform background parameter;
- intrinsic angular/Hilbert/remainder budget at least a fixed
  multiple of \(N\).

Therefore those instantaneous field and work quantities do not
provide a structural coefficient-feature budget. An actual-time
proof must use information not contained in this snapshot.

The construction does not impose the required exact initial anchors,
does not produce the prescribed evolved research populations, and
does not solve the original equation with its sharp modulus through
the whole future interval. Physical-time transport and future
amplification remain possible ways to exclude it. No failure of
the target Hölder estimate is claimed.
