# Exact characteristic mark records have a square-integrable density and diffuse conditional times

**CRS29 v1, 18 November 2026.** In \(d=1\), at every contrast, time-erasing a bounded-density actual velocity landing channel in the characteristic coordinates \((b,v')=(X_t-(t-t_0)v',v')\) yields a uniformly square-integrable density. In fact the flat landing channel has a local Besov bound of order \(\kappa/2\), where \(\kappa>0\) is the genuine positive-time scalar position concentration power. Arbitrary dominated landing selections inherit a weak \(L^{4/(2-\kappa)}\) bound. Their conditional distributions of **actual physical receipt times**, given the two precise characteristic coordinates, have finite averaged Riesz energy of every order below \(\kappa\). In particular every positive-mass conditional time set has dimension at least \(\kappa\). These upper estimates complement CFM29's first-tag lower floor and QFS29's positive local time-window lower bounds.

## The actual measures and a uniform phase density

Use a fixed bounded positive strip \(I\), the actual one-dimensional rows of WRC29 `955a7ed343a99226d30e4b59a594b14b0d19e28b`, and a bounded reference time \(t_0\). Uniformly on \(I\) the unchanged law has
\[
  \sup_y P(|X_t-y|\le r)\le Cr^\kappa,\qquad 0<r\le1,\ 0<\kappa<1.
\]
Let \(\mu_t\) be any measurable nonnegative sender submeasure dominated by \(C\,\operatorname{Law}(X_t)\); it may include arbitrary original time-history restrictions. Include a smooth compactly supported nonnegative receiving profile \(\chi(v')\). Consider the positive measure
\[
 {\cal R}(dt,db,dv')=
       dt\,\chi(v')\,dv'\,\big(x\mapsto x-(t-t_0)v'\big)_\#\mu_t(db).
                                                                    \tag{1}
\]
This is a genuine flat finite first-tag channel on a bounded receiving interval and a compact sender gate when \(\mu_t\) is the corresponding original no-prior-tag sender marginal times the fixed landing rate of ACR29 `0814c0635459d5a4c966c81b67a8e61aff1ade2e`; use \(\chi\) supported in that interval. Another genuine channel with density bounded above in the physical postvelocity on a bounded interval is dominated by (1) with \(\chi=1\) there and a bounded sender measure. The selected unnormalized original receipts may include additional conditional or future path events by domination. Arbitrary normalization costs its mass; unbounded small-mark rates are not assumed bounded.

Write the Fourier transform of a scalar measure as \(\widehat\mu(\xi)=\int e^{-i\xi x}\,d\mu(x)\). For every \(R\ge1\),
\[
 \int_{R\le|\xi|\le2R} |\widehat\mu_t(\xi)|^2\,d\xi\le C R^{1-\kappa}. \tag{2}
\]
Indeed upper-bound the shell by a constant times the Gaussian Fourier integral with multiplier \(e^{-\xi^2/R^2}\). This integral is \(\sqrt\pi R\iint e^{-R^2(x-y)^2/4}d\mu_t(x)d\mu_t(y)\). The inner integral is \(O(R^{-\kappa})\) by summing Euclidean annuli and using the actual ball upper bound. Complex bounded sender weights obey the absolute-measure version as well.

For the projection of (1) in \((b,v')\), the Fourier transform in \(b\) at fixed \(v'\) is
\[
       \chi(v')\int_I e^{i\xi(t-t_0)v'}\widehat\mu_t(\xi)\,dt.
\]
For \(\xi\ne0\), Plancherel in \(v'\) before the harmless bounded cutoff gives a squared norm at most \(2\pi\|\chi\|_\infty^2|\xi|^{-1}\int_I|\widehat\mu_t(\xi)|^2dt\). Thus its shell integral in (2) is at most \(C R^{-\kappa}\), and bounded spatial frequencies cost finitely by bounded mass and the compact \(v'\) support. This proves existence of a joint \(L^2(db\,dv')\) density \(F\). The full two-variable Fourier transform is
\[
 \widehat F(\xi,\eta)
      =\int_I\widehat\mu_t(\xi)\widehat\chi(\eta-(t-t_0)\xi)\,dt .
\]
When \(|\eta|>2(1+\sup_I|t-t_0|)|\xi|\), smoothness of \(\chi\) gives arbitrary polynomial decay in \(|(\xi,\eta)|\). Else the two-dimensional shell \(|(\xi,\eta)|\asymp R\) has \(|\xi|\asymp R\), and the preceding estimate, now with Plancherel in \(\eta\), gives
\[
      \int_{R\le|(\xi,\eta)|\le 2R}|\widehat F(\xi,\eta)|^2d\xi d\eta
                          \le C R^{-\kappa}.                        \tag{3}
\]
Consequently \(F\) has uniform \(H^s\) norm for \(0\le s<\kappa/2\), as well as the endpoint dyadic \(B^{\kappa/2}_{2,\infty}\) bound.

For completeness the latter bound gives \(F\in L^{p,\infty}\), \(p=4/(2-\kappa)>2\). Frequencies below \(R\) have \(L^\infty\) norm at most \(C R^{1-\kappa/2}\): use Cauchy–Schwarz on each two-dimensional dyadic shell in Fourier inversion, then sum the increasing geometric series. The remaining \(L^2\) norm is \(O(R^{-\kappa/2})\). For large height \(L\) choose \(R\) comparable to a small fixed multiple of \(L^{1/(1-\kappa/2)}\) so the low part is bounded by \(L/2\), then apply Chebyshev to the rest. Low heights use finite mass or \(L^2\). Domination transfers this weak \(L^p\) estimate and the \(L^2\) bound to any positive subchannel, even one depending arbitrarily on the actual postvelocity or future. Its own Sobolev regularity does not follow from domination.

## Physical time slices and the small-lag diagonal

For \(p_0=(b,v')\) let \(K_{p_0}(dt)=F(p_0)\operatorname{Law}_{\cal R}(dt\mid b,v')\) denote the unnormalized time kernel against Lebesgue \(dp_0\), zero off the projected density. For every \(0<\beta<\kappa\),
\[
 \int db\,dv'\iint |t-s|^{-\beta}\,dK_{b,v'}(t)dK_{b,v'}(s)\le C_\beta .
                                                                    \tag{4}
\]
To see this, mollify (1) solely in \(b\) by a smooth nonnegative unit-mass mollifier supported at radius \(\epsilon\). This gives kernels \(K^\epsilon_{b,v'}(dt)\) with \(dt\) densities. After integrating their energy over \(b\), the spatial overlap is the autocorrelation \(\psi_\epsilon\) of the mollifier at \((x-y)-(t-s)v'\), bounded by \(C/\epsilon\) and supported where its argument is \(O(\epsilon)\). Since \(v'\) lies in a fixed compact, integration in \(v'\) gives for \(h=|t-s|>0\) an upper bound
\[
  {C\over \max(h,\epsilon)}
       1_{\{|x-y|\le C\max(h,\epsilon)\}}.
\]
This uses the substitution in \(v'\) when \(h\ge\epsilon\) and the compact-domain supremum estimate otherwise. Integrating \(x,y\) against the two physical sender submeasures bounds the result by \(C\max(h,\epsilon)^{\kappa-1}\) for small lags. The diagonal region \(h<\epsilon\) in the energy costs \(C\epsilon^{\kappa-\beta}\), and \(\int_\epsilon^1h^{\kappa-\beta-1}dh\) is uniformly finite. Larger lags on the fixed strip use only finite mass.

For a countable dense set of continuous bounded time tests including one, the mollified slice integrals converge at Lebesgue-a.e. \((b,v')\) by one-dimensional differentiation in \(b\) and Fubini: the projection with each such temporal weight has a density by the preceding bound. Thus \(K^\epsilon_{b,v'}\) converges weakly on the compact time closure, for almost every \(p_0\), to the genuine disintegrated \(K_{b,v'}\). Fatou and lower semicontinuity of the nonnegative energy give (4). The same kernel calculation with \(\beta=0\) and both times in an interval \(L\subset I\) of length \(h\le1\) yields
\[
                       \int K_{b,v'}(L)^2\,db\,dv'\le C h^{1+\kappa};
                                                                    \tag{5}
\]
one may use closed intervals with harmless endpoints, since the joint time marginal has a bounded density. Any positive original subchannel has a time kernel dominated by \(K_{b,v'}\) for Lebesgue-a.e. precise phase and therefore satisfies (4)–(5) as well.

For a.e. such phase with positive selected density the normalized true receipt time has finite \(\beta\)-energy for every rational \(\beta<\kappa\). Each of its positive-mass Borel subsets has Hausdorff dimension at least \(\kappa\). For the elementary implication, restrict its nonzero mass further to a set where the potential \(\int |t-s|^{-\beta}dK(s)\) is uniformly bounded, possible by finite energy, giving the usual \(Cr^\beta\) ball bound about points in that set. In particular the conditional time law has no atoms. This excludes a conditional single-time graph even though observation of \((b,v')\) retains exact characteristic intercept and true postvelocity. These dimensional and square upper bounds allow singular continuous conditional times, so they do not give joint Lebesgue domination or transfer CFM29's native sender bound to an unweighted time integral.
