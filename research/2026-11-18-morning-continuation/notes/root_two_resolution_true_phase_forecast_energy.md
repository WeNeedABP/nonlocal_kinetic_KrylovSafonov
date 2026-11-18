# Two terminal resolutions and an exceptional set of forecast slopes

**TSF29 v1, 18 November 2026.** Let \((X,V)\) be any existing original kinetic law as in PKE29. For every fixed positive buffered duration and a structural \(0<\kappa<\min(1,\sigma)\), the actual joint terminal law obeys, uniformly in any two unit directions \(e,f\), every scalar center \(x_0,v_0\), and \(0<a,b\le1\),
\[
 \Pr(|e\cdot X_T-x_0|\le a,\ |f\cdot V_T-v_0|\le b)
 \le C a^\kappa
    \min\!\left\{1,\left(\frac{b}{a^{1/(1+\sigma)}}\right)^\kappa\right\}.
                                                                    \tag{1}
\]
In particular its two-dimensional Euclidean ball exponent is at least
\[
               \chi=\kappa\bigl(1+\sigma/(1+\sigma)\bigr)>\kappa .
\]
The constants are uniform under all the permitted predictable rows and initial laws. Relative to the scalar projection estimate with this same \(\kappa\), the additional exponent in (1) comes from a last true velocity leg. Its spatial tail costs are multiplied by the full fine velocity concentration factor. This is not an independence assumption on the terminal position and velocity.

## A joint concentration and excursion estimate on the final leg

Put \(h>0\), \(u=T-h\), \(s=h^{1/\sigma}\), \(p=1+1/\sigma\). The scalar spatial forecast \(F=e\cdot(X_u+hV_u)\) is known at \(u\) and has fluctuation
\[
 e\cdot X_T-F=\int_u^T (T-l)\,e\cdot dV_l
\]
for forward flight. For reverse flight change signs. From WRC29 (2) and scaling, for every interval starting at a given history and ending after time \(l_0>0\),
\[
 \Pr(|f\cdot V_{\rm end}-v_0|\le b\mid{\cal F}_{\rm start})
          \le C\min(1,(b/l_0^{1/\sigma})^\kappa).
\]
One may decrease the original scalar exponent to ensure \(\kappa<\min(1,\sigma)\). Take \(b\le s\), \(m=(b/s)^\kappa\). There is a uniform bound, for every \(D>0\),
\[
 \Pr(|e\cdot X_T-F|>D,\ |f\cdot V_T-v_0|\le b
                   \mid{\cal F}_u)
          \le C m\min\{1,(h^p/D)^\sigma\}.                           \tag{2}
\]
For the nontrivial tail split the interval into \(I_j=[T-2^{-j}h,T-2^{-j-1}h]\), \(j\ge0\). Write \(A_j=\int_{I_j}(T-l)e\cdot dV_l\). Conditional at the left endpoint of \(I_j\), the true symmetric maximal estimate and deterministic integration by parts give
\[
   \Pr(|A_j|>c 2^{-\epsilon j}D\mid{\cal F}_{I_j^-})
       \le C(h^p/D)^\sigma 2^{-j(1+\sigma-\epsilon\sigma)} .
\]
Choose \(0<\epsilon\) with \(1+\sigma-\epsilon\sigma>\kappa/\sigma\), and \(c>0\) with \(\sum c2^{-\epsilon j}\le1\). If the entire integral exceeds \(D\), some block exceeds its threshold, using the endpoint limit of the stochastic integral. At the *right* end of that block the genuine remaining conditional velocity concentration is at most \(C m 2^{(j+1)\kappa/\sigma}\). Multiplying in this chronological order, taking conditional expectations at \(u\), then summing proves the tail in (2). The velocity estimate alone gives the other bound. The two mark axes may be dependent.

For small \(a\) set \(h=a^{1/p}\), so \(h^p=a\) and the preceding warm duration remains at least half the fixed minimal terminal time. The full previous law of \(F\) obeys \(\Pr(|F-x_0|\le r)\le C r^\kappa\) uniformly at all \(r>0\), by WRC29 for the oblique scalar \(e\cdot X_u+he\cdot V_u\), allowing the trivial bound at large radii. On \(|F-x_0|\le2a\), the fine velocity cost is at most \(Cm\). On the annulus \(2^j a<|F-x_0|\le2^{j+1}a\), \(j\ge1\), the position event demands a spatial fluctuation at least \(2^{j-1}a\), so (2) bounds its conditional joint probability by \(C m2^{-j\sigma}\). The sum over annuli is \(Cma^\kappa\), since \(\kappa<\sigma\). For \(b>s\) use the scalar position concentration alone. For \(a\) above the fixed small threshold, use the marginal terminal velocity estimate with a changed constant. This proves (1), also for a random initial phase.

## What a continuum of low-dimensional forecast codes would require

For one fixed unit direction \(e\) and each physical \(t\) in the buffered interval, let \(\mu_t\) denote the true probability law on the plane of \((e\cdot X_t,e\cdot V_t)\). Formula (1) with \(e=f\) implies uniformly finite Euclidean Riesz energy \(I_q(\mu_t)=\iint|z-z'|^{-q}d\mu_t(z)d\mu_t(z')\) for \(0<q<\chi\). This follows by dyadic balls inside radius one and total mass outside.

Let \(\vartheta\) be an independent finite time-parameter measure on a bounded interval, with \(\vartheta([H-r,H+r])\le M r^\alpha\), \(0<\alpha\le1\). At the same fixed physical \(t\) set \(\pi^t_H(x,v)=x+(H-t)v\). For \(q<\min(\chi,\alpha)\),
\[
       \int I_q((\pi^t_H)_\#\mu_t)\,\vartheta(dH)\le C_q,
       \qquad
       \int\!\int I_q((\pi^t_H)_\#\mu_t)\,dt\,\vartheta(dH)<\infty.  \tag{3}
\]
Indeed for \((x,v)\ne0\), if \(|v|\) is sufficiently small compared with \(|(x,v)|\), then \(|x+(H-t)v|\ge c|(x,v)|\) for the whole bounded parameter and time range. Otherwise the relative sublevel \(\{|x+(H-t)v|<r|(x,v)|\}\) lies in an interval of length \(C r\), and the parameter Frostman condition bounds it by \(C r^\alpha\). Dyadic summation proves \(\int |x+(H-t)v|^{-q}d\vartheta(H)\le C_q|(x,v)|^{-q}\). Apply it to true phase differences, use Tonelli and the joint energy. All starting measures may be unbounded in space.

As a consequence, fix \(D_0<\min(\chi,1)\). Suppose a Borel set \(E\) of horizon parameters has the following property. For each \(H\in E\), on a positive-Lebesgue-measure subset of the ordinary physical strip, some set of Hausdorff dimension at most \(D_0\) has positive probability for the actual \(e\cdot(X_t+(H-t)V_t)\). The carriers may vary with both \(t\) and \(H\). Then \(\dim_{\rm H}E\le D_0\). If it were larger, choose \(D_0<q<\alpha<\min(\chi,\dim_{\rm H}E)\) and a compact positive \(\alpha\)-Frostman probability supported on \(E\), by Frostman's lemma. Finite \(q\)-energy precludes positive mass on a set of Hausdorff dimension \(<q\): restrict to the positive-mass part where its \(q\)-potential is bounded, and apply the ball bound and the Hausdorff covering definition. For each such \(H\) the measurable energy \(I_q((\pi^t_H)_\#\mu_t)\) must therefore be infinite on a positive-measure set of \(t\), contradicting (3). A bounded parameter range suffices by countable union. In particular a dense residual exceptional set of Hausdorff dimension zero can be compatible with this restriction, even when the recovered data concern the entire phase. The horizon parameter in (3) varies independently of the physical observation time; the bound does not move \(\vartheta\) onto the diagonal \(H=t\).

References: WRC29 v1 955a7ed343a99226d30e4b59a594b14b0d19e28b and review 02b1f43b0d77afe69de363ab926a21b437c9b7c9; PKE29 v1 f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525. The parameter transversality estimate is proved above.
