# Classical Hölder regularity from square-integrable changes of small mark displacements

**SQT29 v1, 18 November 2026.** In every dimension and at every fixed \(0<\sigma=2s<2\), the classical target holds for the class below. Its genuine stopped receiving law gives a uniform power lower bound on every measurable subset of a spacetime/phase box. Two different starts admit a common stopped submeasure of fixed positive mass. The square-integrable displacement condition includes the integrable Lipschitz hypothesis of LTM29 and permits additional rows for which every such integrable representation fails.

## The additional assumption

Use the interior unit backward kinetic charts, half-box stopping and compact testing margins of LTM29 (104924dc2669f4edba0bc656a53ce00314bfcb1d) and SPR29 (d3ef98d97765cac48e427a99d92536b113805b64). In every sufficiently small chart suppose its prescribed elliptic even row is the pushforward of \(\nu(d\xi)=|\xi|^{-d-\sigma}d\xi\) by a jointly measurable displacement \(J(a,z,\xi)\), where \(z=(y,v)\), \(J(a,z,-\xi)=-J(a,z,\xi)\), and \(c_0|\xi|\le |J(a,z,\xi)|\le C_0|\xi|\) on the \(7/8\) sending region. Fix \(q>\max(d,2)\). For every small \(e>0\) suppose there is a measurable symmetric set \(D_e\subset[0,1]\times\{|\xi|\le e\}\), independent of the sending phase, and deterministic nonnegative \(b_{2,e},b_{q,e}\) such that
\[
 \int_{\{|\xi|\le e,\;(a,\xi)\notin D_e\}}
       |J(a,z,\xi)-J(a,z',\xi)|^j\,\nu(d\xi)
       \le b_{j,e}(a)|z-z'|^j,\qquad j=2,q.                        \tag{1}
\]
This holds at almost every \(a\) for all \(z,z'\) in the sending region. Uniformly in the charts assume
\[
 (da\,\nu)(D_e)+\int_0^1 (b_{2,e}+b_{q,e})\,da\le\omega(e)
                              \longrightarrow0.                     \tag{2}
\]
The Hölder constants may also depend on \(q,c_0,C_0,\omega\) and the uniform interior chart margin. Arbitrary time dependence is allowed.

A sufficient condition using a joint pointwise Lipschitz envelope \(L(a,\xi)\) in the sending phase is
\[
       \sup_{\rm charts}\int_{0}^{1}\int_{|\xi|\le e}
                (1\wedge L(a,\xi)^2)\,\nu(d\xi)\,da\to0.           \tag{3}
\]
Symmetrize the envelope by taking the larger of its values at \(\pm\xi\), at a cost at most two in (3). Use \(D_e=\{L>1,\ |\xi|\le e\}\) and \(L^q\le L^2\) on the remainder. Since \(1\wedge L^2\le L\), all LTM29 charts qualify. Condition (1) itself only requires moment bounds on differences at each pair of phases.

## Actual small bank and simultaneous steering errors

Extend the sender by metric projection onto a closed convex comparison region inside the given margin. This preserves (1), oddness and the displacement bounds. Use the Poisson reference bank outside \(D_e\) on \(|\xi|\le e\) as a compensated small-jump integral and use streaming \(dY=-V\,da\). The excluded bank on \(D_e\) is finite and can be used uncompensated in the full law. Its deterministic-time integrated compensator displacement vanishes at every fixed sender by symmetry. All symmetric reference and physical truncations agree in drift by the same annulus argument. The outer remainder supplied by \(|\xi|>e\) is finite, bounded by \(1_{\{|w|\ge c_0e\}}\Lambda\nu(dw)\), and equals the entire physical row on \(|w|>C_0e\).

We use the compensated Poisson maximal estimate for \(q\ge2\),
\[
 \mathbb E\sup_t\left|\int^t g\,d\widetilde N\right|^q
 \le C_q\mathbb E\left[\left(\int|g|^2\,da\,d\nu\right)^{q/2}
                               +\int |g|^q\,da\,d\nu\right].        \tag{4}
\]
It applies to predictable vector integrands after localization. The \(j=2\) estimate of (1) also constructs the small-bank SDE by Picard iteration in \(\mathbb E\sup|\Delta V|^2\): for fixed initial data the streaming integral bounds \(\sup|\Delta Y|\le\sup|\Delta V|\) and the Doob-isometry contraction constant is \(C\int b_{2,e}\). Choose \(e\) sufficiently small. Interlace finite excluded and exterior jumps to obtain an actual global path, stopping inside the original sending region. Measurable densities for thinning the finite physical residual follow by differentiating its jointly measurable pushforward kernel. All assertions of the following paragraphs concern the subevent on which no excluded-bank points or residual exterior proposals occur before the second window ends.

Prescribe one independent postvelocity proposal in a small window about \(1/5\), uniform on \(B_\eta(u_c)\), \(u_c=-e_1/5\), and another in a disjoint small window about \(3/5\), uniform on \(B_\eta(0)\), with \(\eta\) a fixed small positive number. Extract those constant densities from the true exterior row on the corresponding compact prevelocity gates exactly as in LTM29. Requiring the specified proposal counts and the absence of the excluded and leftover exterior drivers has positive constant subdensity against \(ds_1ds_2du_1du_2\), independent of the remaining infinite bank. The excluded reference rate is at most \(\omega(e)\). The retained jumps of the small bank remain genuine.

Condition on the two proposal times, and after the first window condition on its prephase. For equal initial position and first postvelocities \(u,u'\) use the same future small bank. Write \(R^u=V^u-u\) on \([s_1,s_2]\), \(\Delta=s_2-s_1\). For \(j=2,q\) put \(B_j=\int_0^1 b_{j,e}\). Equation (4) and (1) give
\[
 \mathbb E\|R^u-R^{u'}\|_\infty^q
 \le C (B_2^{q/2}+B_q)\,
          \mathbb E\sup_{[s_1,s_2]}|Z^u-Z^{u'}|^q .
\]
Streaming bounds the last phase difference by twice the maximum velocity difference. Since \(B_2^{q/2}+B_q\) is small, absorb the remainder after writing \(V^u-V^{u'}=(u-u')+(R^u-R^{u'})\). Hence
\[
 \mathbb E\|R^u-R^{u'}\|_\infty^q\le k_e |u-u'|^q,\qquad k_e\to0.  \tag{5}
\]
The size bound on \(J\) and (4) also give for every fixed \(u\)
\[
 \mathbb E\|R^u\|_\infty^q\le C(e^{(2-\sigma)q/2}+e^{q-\sigma})
                                    =h_e\to0.                       \tag{6}
\]
The same absolute bound holds from any pre-first-window start. These conditional estimates are uniform in fixed prephase and times, since the remaining Poisson increments are independent and all envelopes are deterministic.

For clarity, (5) yields a simultaneous continuous-in-\(u\) modification taking values in paths with the uniform norm. Work on a fixed cube containing \(B_{2\eta}(u_c)\). On a dyadic grid of step \(2^{-n}\) there are \(O(2^{nd})\) parent-child and neighbor edges. By (5) the \(L^q\) norm of the maximum error increment on these edges is at most \(C k_e^{1/q}2^{-n(1-d/q)}\). Summing the convergent series gives uniform continuity after passage through the grids and
\[
 (\mathbb E\sup_{u\in B_{2\eta}(u_c)}\|R^u\|_\infty^q)^{1/q}
                   \le C(h_e^{1/q}+k_e^{1/q}).
\]
For a fixed \(u\) the modification agrees with its SDE in probability by the same estimate. Fubini gives agreement at an independent uniformly drawn postvelocity. The finite-dimensional grid construction also gives a measurable version. In particular, with conditional probability arbitrarily close to one all steering and intermediate paths have the fixed geometric velocity margin. The preflight has that margin with high probability by (6). Continuation and the streaming integral keep the position paths inside the half box. The two prescribed exterior proposals therefore coincide with true marks for almost every proposed \(u\) on the good event.

## A Sobolev volume bound for the actual position

For fixed first preposition \(y_1\) and both times let
\[
 F(u)=y_1-\Delta u-\int_{s_1}^{s_2}R^u(a)\,da
              =y_1-\Delta u+E(u).
\]
The preceding construction gives a uniformly small \(\|E\|_\infty\) with high conditional probability. Equations (5)--(6) give, by difference quotients on \(B_{2\eta}(u_c)\),
\[
       \mathbb E\|\nabla F\|_{L^q(B_{2\eta})}^q\le C.               \tag{7}
\]
One can first take the finite differences in a slightly larger cube, where their \(L^q(dP\,du)\) norms are bounded uniformly by (5) and the affine part. Weak limits in this reflexive space give the distributional derivatives. Testing by a bounded random variable times each compactly supported smooth spatial test shows \(F\in W^{1,q}\) almost surely with (7). The Sobolev continuous representative agrees with the continuous version just constructed. Markov's inequality chooses a fixed \(K\) so that \(\|\nabla F\|_q\le K\) fails with probability at most \(1/8\). Together with preflight and path margin events there is conditional good probability at least \(1/2\) after a good preflight, with all constants uniform.

The spacetime centers in LTM29 give a fixed position ball \(Y_*\) about \(2e_1/25\) lying strictly inside the affine image \(y_1-\Delta B_\eta(u_c)\) on every good realization. Choose the path error, the two time windows and the initial radius \(\rho,\rho^\sigma\) small relative to that margin. For each target \(y\in Y_*\), the continuous map \(u\mapsto(y_1+E(u)-y)/\Delta\) maps the closed first ball strictly inside itself. Brouwer gives a preimage in its interior. This does not require a pointwise Lipschitz bound for \(F\).

For a Borel set \(A\subset Y_*\) let \(G=B_\eta(u_c)\cap F^{-1}(A)\), so \(F(G)=A\). Cover \(G\) by an open \(O\Subset B_{2\eta}(u_c)\) of measure arbitrarily close to \(|G|\) (the closure of \(G\) already has the larger-ball margin). Decompose \(O\) into disjoint-interior dyadic cubes with closure in \(O\), using their half-open versions to cover all points. Morrey on any such \(Q\) gives
\[
 \operatorname{diam}F(\overline Q)
     \le C |Q|^{1/d-1/q}
                  \Big(\int_Q|\nabla F|^q\Big)^{1/q}.
\]
Sum the \(d\)-th powers and apply Hölder to the cubes. The result, including null sets by outer regularity, is
\[
      |A|\le C K^d |G|^{1-d/q},\qquad
      |G|\ge c |A|^\gamma,\qquad \gamma=q/(q-d)>1.                  \tag{8}
\]
Thus arbitrary measurable target subsets have positive-volume preimages even if the actual position map fails to be Lipschitz or injective.

Stop at the first accepted second channel in its window, or at half-box exit or fixed window end. For \(S=I_2\times Y_*\times B_\eta(0)\) and a Borel \(A\subset S\), apply (8) to its \(y\)-section at fixed \(s_2,u_2\). All good-bank estimates above are uniform after conditioning on the two times and a good first prephase. Integrating the proposal subdensity over \(s_1\) and the good bank, then using Jensen in \(s_2,u_2\), proves for each top start
\[
                       P_{\rm stop}(A)\ge c |A|^\gamma.              \tag{9}
\]
The event suppressed after a true stop is only used to define a smaller positive probability and was imposed on independent proposal drivers.

For any two starts let their stopped restrictions to \(S\) be \(P_0,P_1\). With densities relative to their sum, split \(S\) into the set where the first density is smaller and its complement. Their greatest common submeasure then has mass at least
\[
                      c\,2^{1-\gamma}|S|^\gamma                       \tag{10}
\]
by (9) on the two parts. This is an honestly shared submeasure of the actual time/position/postvelocity stopped laws. Estimate (9) alone also suffices by testing complementary phase sets of half the box volume.

## Classical conclusion and strict enlargement

As in LTM29 §4, before using Dynkin for a fixed classical field and its compact tests \(\chi(1\pm U)\), phase-mollify the supplied row to remove exceptional sending phases. Add an independent mollifier jitter to each reference mark, using \(J(a,z-\zeta,\xi)\). Integrating (1) over that probability jitter preserves each \(b_{j,e}\) exactly and leaves (2) unchanged, including the sender-independent exceptional set. The mollified physical rows are the exact averaged prescribed coefficients. For each fixed classical test the compact drift error tends to zero uniformly at every half-box phase for almost every time, by paired Taylor domination and the continuity of the transported test, as in LTM29. Thus (10) holds uniformly for the two admissible laws on which the tests are applied. The two nonnegative terminal tests sum to two on this common phase box. Taking the high and low starts and then letting the drift mollification error vanish yields
\[
             \operatorname{osc}_{C_\rho}U\le 2-2m_*+2\varepsilon,
             \qquad m_*=c\,2^{1-\gamma}|S|^\gamma>0
\]
with normalized bounded source tolerance \(\varepsilon\). The SPR29 §3 full-velocity clipping error \(C_{d,\sigma}\Lambda[\eta_0^{-b}/(\sigma-b)-1/\sigma]\) vanishes as \(b\downarrow0\). Choosing \(b<\min(1,\sigma)\) after the common scale, \(m_*\), and all chart constants gives the target Euclidean exponent \(b/(1+\sigma)>0\), including the exact original bounded-source term and interior domain. This conclusion retains (1)--(2).

For \(\sigma\ge1\) the enlargement is strict already for a nonconstant smooth positive scalar multiplier, for instance \(k(v)=2+\tfrac14\tanh v_1\). Its exact map \(J=k(v)^{1/\sigma}\xi\) has \(L\le C|\xi|\) uniformly in sufficiently small normalized charts and satisfies (3) for every \(\sigma<2\). If an LTM29 representation with finite \(\int_{|\xi|\le e}L(a,\xi)\,d\nu\) existed, choose an admissible time and two phases with \(k_1\ne k_2\). The bounded 1-Lipschitz tests \(f_\delta(w)=\min(1,(|w|-\delta)_+)\) would satisfy
\[
 |k_1-k_2|\int f_\delta(w)\nu(dw)
 \le |z_1-z_2|\int_{|\xi|\le e} L(a,\xi)\nu(d\xi)
                                      +2\nu\{|\xi|>e\}.
\]
The left side diverges as \(\delta\downarrow0\), including logarithmic divergence at \(\sigma=1\). This excludes every integrable-Lipschitz representation in those charts. The proof applies to full vector phase-dependent marks, including LTM29's persistent raw-density oscillations. For instance its radial cell example may use cell lengths \(\asymp r_n^{\theta+L_0}\), phase frequency \(2^{nL_0}\), and any \(\theta>\sigma/2\), \(L_0>1+\sigma\). Then \(L\lesssim|\xi|^\theta\) and (3) follows, while the pointwise raw multiplier separation on a fixed fraction of every fine shell persists. Other sufficient criteria may hold on individual examples.

The stochastic input (4) is Theorem 3.2 with its parameter \(\alpha=2\) in C. Marinelli and M. Röckner, *On maximal inequalities for purely discontinuous martingales in infinite dimensions*, https://arxiv.org/pdf/1308.2648. A cube version of the first-order Morrey estimate used in (8) is Theorem 5.3 and Appendix A in L. Buhovsky et al., *Coarse nodal count and topological persistence*, https://dms.umontreal.ca/~iossif/coarse_nodal.pdf. The stopped two-mark geometry and its classical bridge are from the frozen LTM29 and SPR29 sources identified above.
