# Independent audit of OSR29 v1

18 November 2026. Frozen proof **825c5b088b9cbf7f1a816b08df24c8c3407499ee**, intended path `notes/receiver_one_sided_conservative_signed_clock.md`. Verdict: **NO_GAP_FOUND** for the stated one-sided conservative comparison. The conditional-coordinate extension preserves the homogeneous clock and the actual Euler receipt; a uniform bound on that receipt has the effective conditional floor specified below.

## Original marked current and Mellin integration

On a characteristic \(h=T-s>0\), \(x\) is an original conservative dominant subdensity of constant total mass, \(y\) the original killed rare density, and \(\xi\) its true all-mark receipt at removal. For frozen \(\varepsilon>0\) put \(Y=y+\varepsilon x\) and \(t=y/Y\). At every physical mark before taking differences, the observed numerator of \(A_Y^w\) is the sum of the observed numerators of \(A_y^w y\) and \(\varepsilon A_x^w x\), including the common deterministic TKH subtraction. Thus \(A_Y^w-A_x^w=t(A_y^w-A_x^w)\) for every chronological observation, independent of the Mellin prior. A vanishing rare submeasure contributes zero. The latent path used for the added population can be an independent original dominant tuple; its full mark row and phase law agree with those of \(x\).

In PBS29's paired Brier current write \(u=e^aY/(x+e^aY)\), \(P=x+e^aY\), \(U=u(1-u)\). The actual cross term is \(W=PUt(A_y^w-A_x^w)\). For standardized shifts \(\eta=h^{-1/\sigma}|w|\le1\), the two-sided log-translation bound passes through each sublaw convolution, so \(P,U,t\) change by relative factors \(e^{O_L(\eta)}\) wherever the corresponding mass is positive. Subtract the infimum of the pre-observation mark label across senders. The numerator of each such nonnegative centered conditional coefficient and its normalizing density each obey the same log-translation comparison. Hence the coefficient difference across the shift is \(O_L(R\eta)\). This bounds \(|\delta W|\le C_L R\eta PUt\). For outer marks, weighted Cauchy–Schwarz gives
\[
 \frac{|\delta W|^2}{AP+A'P'}\le \frac{R^2}{\ell}
      [PU^2t^2+P'(U')^2(t')^2]
\]
where \(A\ge\ell\) is the mixed positive coefficient of the square. Translation under the phase integral includes both true endpoints. The complete mark integral of \(\min(1,\eta^2)\) is \(C_{d,\sigma}/h\); summing over the physical axes costs \(k\) for \(k\) copies. Completing the positive production as in PBS29 thus retains the factor \(t^2\) in the full error.

For \(0<\theta<1\), \(\int e^{-\theta a}T_a\,da=c_\theta A_*\), \(A_*=x^{1-\theta}Y^\theta\), \(c_\theta=\pi/\sin(\pi\theta)\). Twice integrating by parts in \((\partial_a-\partial_{aa})T_a=2T_aU\) gives \(\int e^{-\theta a}T_aU\,da=c_\theta\theta(1-\theta)A_*/2\). The factor \(t^2\) is independent of \(a\). The sink is solely in \(Y\), so its full Mellin Euler weight is \(\theta(x/Y)^{1-\theta}\) on the actual smoothed receipt. For the global comparison it is at most \(\theta\varepsilon^{-(1-\theta)}\); all compact positive-width and positive-\(\varepsilon\) subintervals thus admit the full-prior limit. One can first integrate the lower bound without the nonnegative retained production over a finite prior interval and use monotone convergence separately on affinity, residual, and positive receipt. OTR29's independent thresholds exclude deterministic positive-time atoms in the marginal failure measures, and the independent blocks exclude simultaneous positive failures; a singular-continuous time component is integrated with its actual weight. A separately introduced nonzero atom would require the finite secant.

## Exact interpolation and cutoff

Writing \(u_0=1-t=\varepsilon x/Y\), the signed density and the derivative term are exactly
\[
 J=A_*[1-u_0^\theta],\quad
 B=-\frac{\varepsilon}{\theta}\partial_\varepsilon J
       =A_*[u_0^\theta-u_0],\quad J+B=A_*t .
\]
Both \(J,B\) are nonnegative, hence \(A_*t^2\le J+B\). The frozen integral of the subtracted term \(\varepsilon^\theta x\) has zero derivative because \(x\) is conservative. For \(\varepsilon=\varepsilon_0(h/h_0)^M\) the moving cutoff supplies \(+M\theta B/h\). With \(\Gamma=C_L kR^2\theta(1-\theta)/(2\ell)\) in the chosen PBS normalization, the net lower bound is
\[
  d_s\!\int J\ge
 -\frac{\Gamma}{h}\int J\,ds+
 \frac{M\theta-\Gamma}{h}\int B\,ds
 -\theta\int(x/Y)^{1-\theta}\,d\xi .
\]
This yields (1) for \(M\ge\Gamma/\theta\) and the integrating factor \(h^{-\Gamma}\) has the correct sign along increasing \(s\). Replacing \(M/h\) by \(-\partial_s\log\varepsilon\) gives the stated absolutely continuous version. The coefficient one in \(A_*t^2\le J+B\) is sharp for the coefficient of \(B\) if the coefficient of \(J\) is fixed at one: \((A_*t^2-J)/B=(u_0^\theta-2u_0+u_0^2)/(u_0^\theta-u_0)\to1\) as \(u_0\downarrow0\). This does not exclude another global current estimate. At fixed coarse \(\varepsilon\), \(J/\theta\to x\log(1+y/(\varepsilon x))\) by scalar differentiation. Its stated domination by \(C_\varepsilon(x+y)\) for \(0<\theta\le1/2\) suffices for the integral.

## Fine decisions, actual masses and conditional sections

By subadditivity \(0\le J\le x^{1-\theta}y^\theta\). An unfiltered dominant block is wrong only on a failed path or an honest-good decoder error, of total mass at most \(a+e(h)\). A group mistake needs at least \(\lceil k/2\rceil\) such errors with ties treated pessimistically. On the surviving rare side at least \(k-q+1\) coordinates are good; a group mistake needs at least \(l=k-q+1-\lfloor k/2\rfloor>0\) honest errors. Union-bounding definite subsets of erroneous honest coordinates in the original independent experiment gives the two stated \(2^k\) bounds; it never treats the conditionally surviving coordinates as independent after selection. Hölder on the classifier’s two decision sets yields \(E_0^{1-\theta}+E_1^\theta\), using masses at most one in the normalized colors. At most \(\binom{k}{q}a^q\) total mass is removed in the native qth stop, including the initial loss. Only its positive-time portion appears in \(\xi\); the unfiltered dominant color has no receiving debit. The proof gives no small uniform Euler debit when the moving floor is too small.

On a conditional section put \(x=x_bx_-\), \(F=x_bz_-\), \(Y=y+\varepsilon F\), and hold the other observed coordinates, widths and times fixed. Here \(F\) is constant in total mass along the moving direction, with the actual physical row of \(x_b\) on its positive mass. The same contrast factor \(y/Y\) therefore holds. The subtracted integral is \(\varepsilon^\theta\int x_-^{1-\theta}z_-^\theta\), since \(\int x_b=1\). The preceding calculation carries through in the moving group with its own number of copies. The true source is \(\theta(x/Y)^{1-\theta}\,d\xi\). Where \(x_->0\), its sectionwise effective floor is \(\varepsilon z_-/x_-\). Thus the global estimate \(\theta\varepsilon^{-(1-\theta)}d|\xi|\) does not transfer to arbitrary \(z_-\) without a comparable lower bound. OSR29 states the extension for the contrast, interpolation and actual receipt. If zero or arbitrarily small conditional backgrounds are allowed, first replace \(z_-\) by \(z_-+\delta x_-\). The effective floor is then at least \(\varepsilon\delta\); the moving \(\varepsilon\) differentiates the entire background. Sending \(\delta\downarrow0\) increases the positive Euler integral to its actual value, possibly infinite; \(J_\delta\) increases to \(J\) and is dominated by \(x^{1-\theta}y^\theta\). A region with \(x_-=0\) contributes zero to the moving affinity. This supplies the conditional inequality in its extended-valued sense and makes explicit what extra input is needed for a finite quantitative debit.

Matching inputs checked: PBS29 **208b71a3c871059dfeadddb36c26dec525af736c**, TKH29 **de834fc8372a05a0fb96099c6ce5b2cd486bbc49**, and OTR29 v2 **5780e52b21a7af809adce18deb7db5d09d29389e**. No arbitrary-width closure or estimate for the unrestricted kinetic PDE follows from (1).
