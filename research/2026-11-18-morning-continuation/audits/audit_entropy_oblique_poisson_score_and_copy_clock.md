# Independent review of the full-mark score and coarse copy clock

Reviewed on 18 November 2026. The frozen candidate is OPS29 v1, Git
blob **53242a36cc8cf336b341b725b19e46f8c4b34c29**. Review outcome
**NO_GAP_FOUND** for the single-block score and (3)–(5) for conditionally
independent copies of the stated original conservative law. The upper
bound on the coarse debit grows sublinearly in the copy count when the
common-bit entropy has a fixed positive lower bound. The unrestricted
classical Hölder problem remains open. [Frozen note](../notes/native_oblique_poisson_score_and_copy_clock.md)

## Physical row and the signed score

I subtracted the two generators in FRA3.2 and FRA3.4. The second
oblique direction has coefficient zero in the difference. The first
has coefficient \(\lambda(1-b_1)/4\). The vertical term has marked
density \(K_h*((q(\cdot,w)-\lambda/2)\mu_i)\). All three statements
use the original conditional source. In the single-generator extension
of (2) an arbitrary nonnegative bounded sender multiplier means
\(m(z,w)\) on this **latent** sender, with
\(m(z,-w)=m(z,w)\). Its observed marked density is \(K_h*(m\mu_i)\).
This placement inside the convolution is essential for the short-mark
calculation.

Set \(u=h^{-1/\sigma}w\). Then
\(S_h^{-1}D_b(h)w=D_b(1)u\) and \(\nu(dw)=h^{-1}\nu(du)\).
The transformed original source is a probability and its multiplier
retains the same bound \(M\). At \(h=1\) the generator has density
\[
 G_b(y)=\frac12\int\!\!\int m(z,w)
   [K(y-z+D_bw)+K(y-z-D_bw)-2K(y-z)]\,\mu_i(dz)\nu(dw).
\]
For \(|w|\le1\), relative derivatives of orders one and two and
translation on a bounded segment bound this bracket by
\(C|w|^2 K(y-z)\) in absolute value. The mixed-direction bounds are
uniform because \(D_b=(1-b)D_0+bD_1\), with \(D_1w=(-w,w)\) at unit
scale. The outgoing contribution from \(|w|>1\) is at most
\(M\nu(|w|>1)p_i\) in absolute value. The two incoming contributions
are positive and their sum including the factor \(1/2\) is bounded by
\(M M_b(y)\) with the complete outer integral in the note. Fubini
is justified in \(L^1\) by these core and outer estimates, and each
translated second difference integrates to zero. Hence the score is
centered, bounded below, and its positive tail requires only
\(M_b(y)/p_i(y)\). There is no bound on the regularity of \(m\) in its
physical arguments in this calculation.

## Poisson coupling and its moment constants

At unit scale write the observation as
\(Y=Z+B+\sum_{j=1}^N D_{s_j}w_j\). Here \(Z\) has the conditional
physical source law, \(B\) contains the first noise family and the
small jumps of the second family, and the sum is the independent
large-jump part of the fixed second family. Its mean count is
\(\mu=a_2\nu(|w|>1)>0\), and conditional on \(N=n\) the marks are
independent with probability measure
\(\mu^{-1}a_2{\bf1}_{|w|>1}\,ds\,\nu(dw)\).
Fix \(b\in[0,1]\) and put \(g_b(s,w)=|w|{\bf1}_{|s-b|\le1/|w|}\).
For every nonnegative bounded \(\varphi\), size bias of this count gives
\[
 \mathbb E\!\left[\varphi(Y)\sum_j g_b(s_j,w_j)\right]
  =a_2\int_{|w|>1}\!\int_0^1 g_b(s,w)
                 \int\varphi(y)p_i(y-D_s w)\,dy\,ds\,\nu(dw).
\]
Indeed, after isolating a mark in the \(n\)-point sum, the other
\(n-1\) marks have exactly the unweighted Poisson mixture because
\(n\Pr(N=n)=\mu\Pr(N=n-1)\). The physical mark row never enters this
independence argument.

On the support interval of \(g_b\) the horizontal separation between
\(D_b w\) and \(D_s w\) is at most one. The logarithmic derivative
in a horizontal unit direction is bounded by subtracting the
\(D_1\) derivative from the vertical \(D_0\) derivative of the same
smoothed density. The interval has length between \(1/|w|\) and
\(2/|w|\), including at \(b=0,1\). Consequently
\[
 M_b(y)\le C a_2^{-1}p_i(y)\mathbb E[J_b\mid Y=y],
 \qquad J_b=\sum_j g_b(s_j,w_j).
\]
This is a bound on the incoming density for the whole outer mark
range. The time restriction occurs only in the auxiliary Poisson
representation on the right.

With \(\beta=1+\sigma\), the one-mark intensity above
\(R\ge1\) is at most \(2a_2 c_{d,\sigma}|\mathbb S^{d-1}|
R^{-\beta}/\beta\) for the normalization
\(\nu(dw)=c_{d,\sigma}|w|^{-d-\sigma}dw\). Dividing by \(\mu\)
gives the conditional one-mark tail. For \(n\ge1\), the union bound at
\(R/n\) gives \(\Pr(J_b>R\mid N=n)\le C n^{\beta+1}R^{-\beta}\).
When \(n>R\) the same estimate follows from probability at most one.
The constant after summing uses \(\mathbb E N^{\beta+1}<\infty\).
The tail at \(R\ge2\) of the conditional expectation is bounded by
\[
 \frac{2}{R}\mathbb E[J_b{\bf1}_{J_b>R/2}]
 \le C\frac{\beta}{\beta-1}R^{-\beta}.
\]
This step retains the endpoint weak exponent. It follows from
splitting \(J_b\) at \(R/2\) before conditional Markov inequality.
The bounded core and outgoing terms, the two actual generator
components, and the dilation now give (2), including its centering.
The constants use \(d,\sigma,\lambda,\Lambda\) and the normalization
of \(\nu\), or \(M\) in the stated multiplier extension. The inverse
intensity involves only the fixed family \(a_2=\lambda/4\). No
inverse first-leg coefficient or copy count enters.

## Entropy variation on the actual product

Write \(P_i=\pi_i\prod_jp_i(y_j)\). At a fixed positive floor,
applying the full transported derivative \(T^{(k)}-\partial_h\)
gives \(h^{-1}P_i\sum_jr_i(y_j)\). This follows from the product rule
on the conditional densities. The product law has one common bit,
one prior factor and separate \(d\)-dimensional mark axes. The two
positive parent generators were subtracted at the density level in
(1), so the remaining score retains every nonzero term.

For an explicit fixed-floor chain-rule check, shear each block to
\((x_j-tv_j,v_j)\) and use \(t+h\) as a transverse coordinate.
The transported derivative is an ordinary derivative along \(t\) with
unit phase Jacobian. The color densities have locally integrable
derivatives on these lines by the flowed equation and (2). One
bounded-gradient approximation to the homogeneous Shannon functional
uses \(H_\varepsilon(P)=H((1-\varepsilon)P_0+\varepsilon P_1,
\varepsilon P_0+(1-\varepsilon)P_1)\), \(0<\varepsilon<1/2\).
Its \(i\)-th derivative is a weighted sum of two negative log
posteriors bounded by \(-\log u_i+\log 2\), since each mixed
coordinate contains its stated multiple of \(P_i\). This is only a
regularization of the test functional. The underlying product paths
and their marks stay fixed. Choose \(1<p<1+\sigma\). Equation (2)
gives a finite \(p\)-moment for \(r_i\), and
\(\mathbb E e^\ell=2\) gives all polynomial moments of the true
posterior loss. Thus Hölder dominates the absolute gradient-score
pairings before removing \(\varepsilon\), for every fixed \(k\) and
positive floor. Also \(H_\varepsilon(P)\le(\log2)(P_0+P_1)\).
Integration on full phase and passage to the limit give (3)
distributionally. This argument avoids a first velocity moment when
\(\sigma\le1\).

## Copies and optimization

The centered expansion of \(e^{-zr}\), \(0<z\le1\), has remainder
bounded by \(Cz^2\) on the bounded negative range, by \(Cz^2 r^2\)
for \(0\le r\le1/z\), and by \(zr\) beyond \(1/z\).
Using (2) in the truncated second moment and in the tail first
moment gives respectively \(z^{1+\sigma}\), \(z^2\log(e/z)\), or
\(z^2\) for their total cost according to the three order ranges.
Centering removes the linear term. Conditional independence given
the one original bit gives the Laplace bound \(\exp(Ck f_\sigma(z))\)
for the sum, also after averaging over its two priors.

Summing \(1/u_I\) against the colored experiment gives exactly 2.
With \(S=\mathbb E\ell\) we have \(0<S\le\log2\). The exponential
tail bound gives
\(\mathbb E[\ell^2{\bf1}_{\ell>v}]\le C(1+v)^2e^{-v}\).
Taking \(v=4+2\log(2/S)\) and using \(\ell^2\le v\ell\) below
\(v\) yields \(\mathbb E\ell^2\le C S\log(e/S)\).
For \(dQ=(\ell/S)d\mathbb P\), Jensen therefore gives
\[
 D(Q\Vert\mathbb P)\le
 \log(\mathbb E\ell^2/S^2)\le C L,\qquad L=\log(e/S).
\]
Exponential change of measure bounds
\(\mathbb E_Q[-\sum_jr_I]\) by \((CL+Ck f_\sigma(z))/z\).
The deterministic lower bound on the individual scores also gives
the cap \(Ck\). With \(L\le k\), substitution of the three displayed
choices of \(z\) in the note recovers (5). At \(\sigma=1\),
\(\log(e/z)\le C\log(e+k/L)\) for the stated choice, giving the
single square-root logarithm. At \(L>k\) each displayed
\(\Psi_\sigma\) is at least \(k\). All constants in these probability
estimates are independent of \(k\) and of the original prior imbalance.

Thus the smaller of (5)'s debit and the BRC Brier debit may be used
inside the full rectangle. If the entropy is exponentially small in
\(k\), the second estimate permits a linear coefficient. A positive
coarse lower bound uniform in \(k\) is a condition for its coarse
copy-growth conclusion. KPF provides a positive face at each fixed
\(k\), with a constant that can depend on \(k\). CCG28 v2 tests a
vertical Cauchy current at a snapshot using a distinct observer and
is consistent with (5). Sharpness of the logarithm for FRA's observer,
and payment of the two physical-time faces and the integrated debit on
the native strip, remain open.

## Inputs checked

| Input | Source blob | Matching audit blob |
| --- | --- | --- |
| BRC28 v1 | ea7e5c9007b96aa5216c747a94e20e286222abe1 | 91800df81c7a70cc0e01a22c98bc671728cacfcf |
| SKR28 v2 | d6d1362764f835a282ded962c6af64925e17fe31 | 56258fd69c709bc7d1b853f78785479807c8a7a4 |
| KPF28 v1 | ce168742b3c4957b4f800b1abd6619c019708412 | 0795c9b3383021289d75097845959613c78fe5ef |
| CCG28 v2 | 7e1c62c83e49b224a09321ee9e75b60f516fa8b4 | bdc521ce73b99c309472486912143957fb96be63 |
| FRA3 and FRA6 | 2f510031b18ab0f23d485fe1b806a6c45185c454 | Use points reconstructed above |

The kernel derivative estimates used here concern the autonomous stable
second auxiliary factor. I checked the matching lower and mixed-
derivative upper profiles in Theorem 1.1 (1.13)–(1.14). FRA's reflection
and independent first-family convolution give the relative derivatives
of the actual observer. [Primary theorem](https://arxiv.org/html/2410.18614v2)
