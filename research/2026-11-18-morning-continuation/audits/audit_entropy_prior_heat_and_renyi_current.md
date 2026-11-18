# Independent review of the prior transform and signed Rényi current

Reviewed on 18 November 2026. The frozen candidate is NPR29 v1, Git blob
**9889d57a85e475c02d8b62979a72dc1c8681baa8**. Review outcome
**NO_GAP_FOUND** for (1)–(8) on the stated conservative two-color laws
at positive observation widths. The unrestricted classical Hölder
problem remains open. [Frozen note](../notes/native_prior_heat_and_renyi_current.md)

## Prior differentiation and transform

I fixed the normalized conditional densities \(x=p_0\), \(y=p_1\) and
wrote \(b=e^a y\). Scaling the second initial measure scales all its
marked measures by the same factor. In particular the conditional
mark coefficients used at every \(a\) are precisely the original ones.
For \(H=(x+b)\log(x+b)-x\log x-b\log b\), direct differentiation gives
\[
 H_a=b\log(1+x/b),\qquad H_{aa}=H_a-\frac{xb}{x+b}.
\]
Both terms on the right are bounded by \(x\). This justifies two prior
derivatives under the spatial integral. BRC's constant depends on the
fixed kernel estimates and multiplier bounds, so it applies to each
rescaled initial measure. The physical inequality therefore gives the
drifted prior diffusion in (2).

The transform can be checked independently of the physical equation.
Homogeneity and \(v=e^a y/x\) factor out \(x^{1-\theta}y^\theta\).
The Brier coefficient which remains is
\[
 b_\theta=\int_0^\infty\frac{v^{-\theta}}{1+v}\,dv .
\]
For the Shannon coefficient \(c_\theta\) in the note, integration by
parts twice in the log variable gives
\(b_\theta=(\theta-\theta^2)c_\theta\). At the negative endpoint both
weighted \(H\) and \(H_a\) are
\(O(e^{(1-\theta)a}(1+|a|))\) for a fixed positive pair. At the
positive endpoint they are \(O(e^{-\theta a}(1+a))\).
Both transforms are positive and finite for \(0<\theta<1\).
Tonelli gives their spatial integrals even for arbitrarily imbalanced
conditional densities. Applying the prior transform to a physical
weak inequality uses these masses and requires no uniform physical
localization in the unbounded prior variable.

## Orientation, integrability, and product current

For a fixed mark write \(d=D_0w\), \(\delta L(z)=L(z+d)-L(z)\), and
\(W(z)=P U(A_1^w-A_0^w)(z)\). The BRC7 integrand has coefficient
\(+1/2\). Translating just the \(W(z+d)\) term gives
\[
 \int \delta L(z)\,[W(z+d)-W(z)]\,dz
    =\int W(z)\,[\delta L(z-d)-\delta L(z)]\,dz
    =-\int W(z)\,\Delta_w^2L(z)\,dz .
\]
This rearrangement involves bounded log increments at each fixed mark
and never requires the individual unshifted log odds to be bounded.
It uses the increment-even row at its own sender and the actual
conditional marked measures. The additive prior shift cancels.
At small sizes \(\eta=h^{-1/\sigma}|w|\), the relative first and
second derivatives of \(p_i\) give
\(|D_{D_0e}^2\log p_i|\le C h^{-2/\sigma}\) for unit \(e\).
At larger sizes the two-sided polynomial translation bound gives
\(|\Delta_w^2 L|\le C\log(e+\eta)\). The corresponding radial
integrals are \(\int_0^1 r^{1-\sigma}\,dr\) and
\(\int_1^\infty \log(e+r)r^{-1-\sigma}\,dr\). Their total cost in
physical units is \(C/h\). Thus finite symmetric annuli can be removed.

At each \(a\), the shared Shannon flux and the positive oblique currents
dominate the auxiliary derivative. Retaining the paired covariance
leaves the preceding signed expression. Under the positive prior
integral its absolute value is bounded locally in \((t,h)\) by
\(C b_\theta F_\theta/h\). The weak-derivative terms pair against
derivatives of a compactly supported test with mass
\(c_\theta F_\theta\), where \(F_\theta\le1\). Fubini then gives
the sign and the coefficient \(-\theta(1-\theta)/2\) in (5), and
absolute domination gives (6). The constants outside
\(\theta(1-\theta)\) are uniform in the transform parameter.

For the product, the conditional densities factor and their geometric
mean is \(g_\theta^{\otimes k}\). A true mark of coordinate \(j\)
has the one-coordinate coefficient difference and the second difference
of \(L(y_j)\). Its integral equals \(F_\theta^{k-1}\) times the
one-coordinate residual. Division by the product affinity gives
exactly \(k\) times the one-block normalized residual after summation.
The priors appear once in this experiment with one common bit.

## Endpoints and limiting parameters

Set \(a_\theta=C\theta(1-\theta)\) using (6). The distributional
derivative \((\partial_t-\partial_h)(h^{-a_\theta}F_\theta)\) is
nonnegative. In coordinates \((t,t+h)\), each almost-everywhere line
therefore has a monotone representative. The conditional marginals
are weakly continuous because the paths are stochastically continuous
at deterministic times. For positive \(h\), kinetic dilation makes
\(K_h\) continuous in \(L^1\) as \(h\) varies. Approximation of a
fixed kernel by a compactly supported continuous function converts
tight weak convergence of the source measures to \(L^1\) convergence
after convolution. For probability densities one has
\[
 |F_\theta(p,q)-F_\theta(p',q')|
 \le \|p-p'\|_1^{1-\theta}+\|q-q'\|_1^\theta .
\]
The monotonicity thus extends to every indicated interior
characteristic and gives the lower bound in (7) with \(h_0/H\).

For the entropy limit put \(X=\log(p_0/p_1)\) under \(p_0\). Then
\(F_\theta=\mathbb E_0 e^{-\theta X}\). On \(X\ge0\),
\((1-e^{-\theta X})/\theta\) increases to \(X\) as
\(\theta\downarrow0\). On \(X<0\), its absolute value is bounded
for \(0<\theta\le1/2\) by \(C e^{-X}\), which is integrable.
As \(F_\theta\to1\), this also gives
\(-\log F_\theta/\theta\to D(p_0\Vert p_1)\) in the extended sense.
At each declared positive width the bounded kernel and its polynomial
lower bound, applied to positive compact mass of each color, give
logarithmic growth of the individual log densities at infinity.
The actual positive phase moment gives finite relative entropies.
Interchanging colors supplies the reverse orientation. The constant in
(8) is the same structural loss bound after the factor \(1-\theta\)
tends to one.

In KPF's decoder application the fine width is \(h=e^{-\sigma z}\),
with \(z\ge z_0\) and \(\alpha z\le c_f\), on its original physical
strip. The classical index/box errors are removed at fixed \(\alpha\)
and fixed positive floors before decreasing \(\alpha\). Splitting
the output into the two classifier regions gives the stated
\(e^\theta+e^{1-\theta}\) from the two conditional errors. The
remaining estimate is an upper bound uniform down to the fine widths
for the time integral of the signed normalized curvature on that
decreasing-width path, together with the trace or admissible averaging
and a positive coarse affinity. The structural logarithmic clock
alone permits the KPF fine behavior.

## Inputs checked

I read BRC28 v1 and its matching audit, SKR28 v2 and its matching
audit, FRA3.1–3.4 and the fixed-floor justification in FRA6, plus
KPF28's original-bit product, decoder range and audit. At the primary
kernel use point, Hou–Zhang Theorem 1.1 (1.13)–(1.14) gives matching
lower density and fixed-order upper derivative profiles for the
autonomous constant-amplitude factor. Reflection in \(x\) and
convolution with FRA's first probability factor preserve the estimates.
[Primary theorem](https://arxiv.org/html/2410.18614v2)

| Input | Source blob | Matching audit blob |
| --- | --- | --- |
| BRC28 v1 | ea7e5c9007b96aa5216c747a94e20e286222abe1 | 91800df81c7a70cc0e01a22c98bc671728cacfcf |
| SKR28 v2 | d6d1362764f835a282ded962c6af64925e17fe31 | 56258fd69c709bc7d1b853f78785479807c8a7a4 |
| KPF28 v1 | ce168742b3c4957b4f800b1abd6619c019708412 | 0795c9b3383021289d75097845959613c78fe5ef |
| FRA3 and FRA6 | 2f510031b18ab0f23d485fe1b806a6c45185c454 | Use points checked directly above |
