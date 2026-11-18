# Transverse characteristic secants converge to a genuine native crossing trace

MST29 v1, 18 November 2026. Work in \(d=1\) with the full original positive stable rows of TMS29 `ecceb7add5dd02d058671d56b78946f2503f1360`. The two actual first-mark records have a common exact characteristic label \(p=(b,u)\). Their mixed product over that label has the following stronger transverse component.

1. The time lag \(h=t-s\) and common physical postvelocity \(u\) have a joint density bounded above and below by fixed positive constants on \((-h_0,h_0)\times J'\), ignoring the zero-measure diagonal. The component uses submeasures dominated by the two original first-tag records.
2. The corresponding measure **per unit lag**, with both physical times and the intercept retained, has an explicit weak limit as \(h\to0\). It is the true transverse crossing under the two actual no-prior-tag survival paths, weighted by the inverse relative speed and a bounded positive density of virtual common receiving velocities. This is a contact trace, not a pair of simultaneous actual tags.
3. For native BSH28 sharp populations and those of the fixed SBR28 selector, the integral of the opposing true-record field difference squared against this mixed product weighted by \(|t-s|^{-1}\) grows at least \(c\log(1/\alpha)\) after the fixed-\(\alpha\) classical limit. Each sign of the time lag already suffices. At the limiting genuine crossing the **exact full physical jump brackets of the two own hinges** have a nonvanishing expectation, although their ordinary-time original budgets tend to zero.

## Exact two-time secant and its contact limit

Use the independent surviving copies of TMS29, with robust independent events \(G_0,G_1\) of fixed positive probabilities on their common strip \(I_*\). Their velocities throughout \(I_*\) lie in disjoint compact intervals strictly above and below the bounded receiving interval \(J'\), respectively. The spatial difference crosses zero with a fixed margin at both endpoints of a smaller middle interval. Their histories and all relevant receiving phases remain in a fixed compact. Write \(\widehat P_i,\widehat E_i\) for the genuine first-tag survival change. Select submeasures \(\mathcal S_i(dt,db,du)\) given by TMS29 (2) summed over the whole strip \(I_*\), with \(u\in J'\). Each is dominated by the corresponding genuine original first-tag measure. Their disintegrations are \(K^i_p(dt)\,db\,du\). Define \(\mathcal M(dt,ds,dp)=K^0_p(dt)K^1_p(ds)\,dp\), without individually normalizing the conditional time measures. Each \(K^i_p\) has no atoms for a.e. \(p\), by CRS29 `a56c88127a535d4d32b707e2debaf25eb0fe9466` and domination. In fact the monotone restricted construction has bounded individual projected density, since each path spends at most \(C\,db\) at a given intercept over the entire strip.

ICT29 `aa194987b801d36d115c564702ab2b9d3c0e6a2e` §2 yields the mixed secant formula off the time diagonal. In its version retaining \(p\), write \(x=X_t^0,\ y=X_s^1,\ u=(x-y)/(t-s),\ b=x-(t-t_0)u\). Then one integrates against
\[
 j^2 e^{-\rho(t+s)}\frac{dt\,ds}{|t-s|}
            \widehat E_0\widehat E_1
            [1_{G_0}1_{G_1}1_{J'}(u)\,\delta_{(b,u)}(dp)] .        \tag{1}
\]
A direct justification is the same one-coordinate positive mollification as ICT29, separately for the two measures. Product time tests times bounded continuous \(p\) tests converge using strong \(L^2\) of the mollified time-weighted label densities. At \(t\ne s\), changing variables in \(u\) in the mollifier autocorrelation gives the indicated intercept and slope with Jacobian \(|t-s|^{-1}\). One can first use smooth profiles on an inner receiving interval, or approximate \(1_{J'}\) from within and pass by monotone convergence. The no-atom conclusion excludes any extra term on the diagonal. This also avoids assigning a value to a measurable profile on a null slice of prescribed velocities.

Fix successful paths, \(0<|h|<h_0\), and put \(B_h(s)=[X^0_{s+h}-X^1_s]/h\), with both times in \(I_*\). On this common interval \(s\mapsto X^0_{s+h}-X^1_s\) has derivative between fixed positive constants almost everywhere. Its range contains \(h J'\) strictly, uniformly for all such small lags by the prepared endpoint margins. Hence for each \(u\in J'\) there is a unique \(s_h(u)\) with \(B_h(s_h)=u\). Set \(t_h=s_h+h,\ b_h=X^0_{t_h}-(t_h-t_0)u\). Formula (1) and the bi-Lipschitz change on each pair of paths give a version of \(\mathcal M=dh\,\mathcal M_h\), where for bounded continuous tests \(\varphi\)
\[
 \int\varphi\,d\mathcal M_h
 =j^2\int_{J'}\widehat E_0\widehat E_1\!\left[
   1_{G_0}1_{G_1}\,
   \frac{e^{-\rho(t_h+s_h)}\varphi(t_h,s_h,b_h,u)}
                       {|V^0_{t_h}-V^1_{s_h}|}\right]du .            \tag{2}
\]
The inverse-derivative formula is used at a.e. \(u\); its value at a jump's individual inverse level has no effect. In particular the \((h,u)\) density lies in \([c,C]\), since the event probability is fixed and the two velocities have both upper and lower relative gaps. Integrating only a scale shell \(h<|t-s|<2h\) on either chosen side therefore has mass between \(c h\) and \(C h\).

On \(G_0\times G_1\) let \(S\) be the unique zero of \(X^0-X^1\) in the prepared interval. Both \(s_h(u),t_h(u)\to S\) uniformly over \(J'\). At \(S\) both velocities are continuous almost surely. In fact \(S\) agrees here with the first passage from the negative side after the specified left endpoint, announced by first passage of levels \(-1/n\); a diffuse-time jump compensator gives no physical jump there in the independent product. The same passage, capped at the terminal horizon and with a default off a crossing, is an original bounded joint stopping time. Formula (2) and bounded convergence yield
\[
 j^2\int_{J'}\widehat E_0\widehat E_1\!\left[
  1_{G_0}1_{G_1}\frac{e^{-2\rho S}}{|V^0_S-V^1_S|}
  \,\varphi(S,S,X^0_S-(S-t_0)u,u)\right]du                         \tag{3}
\]
as the common weak limit from both signs of \(h\). Relative to the independent unmodified original path laws the survival product has bounded density \(e^{2\rho H}1_{\{\tau_0>H,\tau_1>H\}}\). Thus the path weight in (3), prior to adjoining \(du\), is also uniformly dominated by those original histories; it has a fixed positive total mass. No same-time law of physical tags is obtained by treating the normalized-per-lag measure (3) as a finite-rate original stopping record.

## Paid original deficits on the lag shells

Use the same fixed native structural laws and color conventions as QFS29 `a522a2a85312dba59349b899a6bde9d53052db0c`. On the two submeasures \(\mathcal S_i\), call a record bad when its deterministic field \(W_j(t,b+(t-t_0)u,u)\) fails the original near-low or near-high threshold for its own color, with a fixed \(\eta<\delta_{\rm hinge}\). Since these selected measures are dominated by original receiving records, each total bad mass is at most \(C_{H,\eta}\alpha+o_j(1)\) by one-copy optional sampling. These are separate marginal statements.

The monotone surviving occupation and genuine WRC29 upper power give, for each \(i\), \(K^i_p(L)\le C |L|^\kappa\) on bounded intervals \(L\subset I_*\) with positive midpoint buffer, at Lebesgue-a.e. \(p\), uniformly in their position or width. Indeed any counted path whose intercept reaches \(b\) on \(L\) was within \(C|L|\) of it at the deterministic midpoint, and its conditional time occupation there has density at most a fixed constant by monotonicity. This is TMS29 (3) applied to an arbitrary interval; one full label set suffices by first taking rational intervals and then enlarging any interval by a factor at most two. Endpoint truncations of \(I_*\) cause no change.

On a signed dyadic lag shell of width \(h\), pairing any bad marginal record with its possible partners now costs at most \(C h^\kappa(C_{H,\eta}\alpha+o_j(1))\). By the lower bound in (2), for
\[
                C_\eta\alpha^{1/(1-\kappa)}\le h\le h_0/2
\]
with sufficiently large constant, the opposite near-color records retain mass \(\gtrsim h\) in that shell after the fixed-\(\alpha\) classical limit. The number of shells for a fixed \(\alpha\) is finite. If \(0<u_0<u_1<1\) and \(\eta<\min(u_0,1-u_1,\delta_{\rm hinge})\), let \(P(w)=\min(u_1-u_0,(w-u_0)_+)\). Each retained pair has \(|P(W_j(t,p))-P(W_j(s,p))|=u_1-u_0\), writing \(W_j(t,p)=W_j(t,b+(t-t_0)u,u)\). Summing the shell bounds gives
\[
 \liminf_{j\to\infty}
 \int_{C_\eta\alpha^{1/(1-\kappa)}<\pm(t-s)<h_0}
   \frac{|P(W_j(t,p))-P(W_j(s,p))|^2}{|t-s|}
                         \,d\mathcal M_j(t,s,p)
       \ \ge\ c_{u_0,u_1}\log(1/\alpha)-C .                        \tag{4}
\]
For weight \(|t-s|^{-\gamma}\) with \(\gamma>1\), its first eligible shell alone instead gives \(\gtrsim\alpha^{-(\gamma-1)/(1-\kappa)}\). The mixed measure and restricted survival paths may vary with the original native row, but the crossing, dispersion and label constants are uniform for that row family. These are true conditional-receiver products, with both receipt-time directions; a Lebesgue trace bound in \(t,p\) is not substituted.

## Exact physical bracket at the crossing

In the BSH28 setting `7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3` take the two original stopped own hinges \(a_0,a_1\in[0,\delta_{\rm hinge}]\). Their own deficits at the original joint stopping time \(S\) have expected sum \(O_H(\alpha)+o_j(1)\) under the independent original product. Formula (3)'s path weight is bounded by a fixed multiple of this product and all successful compact histories are live for sufficiently large \(j\). Consequently, except for \(O_{H,\eta}(\alpha)+o_j(1)\) of its mass, \(a_i(S,X^i_S,V^i_S)>\delta_{\rm hinge}-\eta\) for both true senders. At their identical \(S,X\), the two deterministic receiving hinges are disjoint for every \(u\). Thus for each \(u\in J'\) at least one true sender-to-\(u\) squared hinge difference is \(\ge(\delta_{\rm hinge}-\eta)^2\). Both actual physical landing kernels dominate a structural multiple of \(du\) on \(J'\), by the separated compact velocities and full ellipticity. Integrating gives a fixed positive lower bound, after the sharp limits, on the expectation of
\[
         \Gamma_{q_0}(a_0)(S,X^0_S,V^0_S)
                    +\Gamma_{q_1}(a_1)(S,X^1_S,V^1_S)
\]
under the path part of the transverse crossing trace (3). The fields' compact continuous values can be used at this genuine predictable contact; the stated original row has its structural bounds at every native sender. The same argument applies to SBR28's fixed shifted selector after rebuilding its two native populations, as in CFM29. BSH28 and SBR28 pay the integral of these same nonnegative bracket expressions over **ordinary physical time**. An upper bound for the crossing-weighted trace (3) from that ordinary-time budget would be an additional input. The estimate here identifies the exact collision quantity, the direction of its necessary large value, and the sampling measure that still has to be compared.
