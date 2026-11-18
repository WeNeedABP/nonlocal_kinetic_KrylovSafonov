# Independent review of first high-cost stops on the compact forecast channel

**Frozen item.** DGF29 v1, Git blob `7929cdb233d9389f64ea34c7c0ef4e1f5275ca47`, in `notes/root_first_high_cost_stops_on_compact_forecast_channel.md`. I checked SFB29 `f59f3ef98ad76cebb2c74072f73eb5d89923dd6e`, FEF29 `b195755a5ba85d219d70d19528dd701c0a9de40b`, JOC29 `b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab` and MCF `6089f1d8d659daccad4dc4132495015b6910bfac`. The matching reviews for the first three are `5afc45c52b82f6224708dd8e1c3244813a7073b2`, `0ada7e2cd2bcbcec4799860f8b03701ee02347d3`, and `f60c5353d4ec9301756c09f1c511db17d6be5274`.

**Verdict.** Equations (1)–(5) follow on the specified original laws and eligible finite prefix. Uniform constants require the declared bounded starts, or fixed positive initial mass for each color on a common compact as detailed below. The first-entry bound is a necessary condition on the original cost process. It leaves the unrestricted classical estimate open.

## Stopped telescope and compact gates

Freeze \(t,u(t),y\). Write \(Q_n=H_*\cap\bigcap_{j<n}H_j\) and \(B_n=\mathbf 1_{Q_n}\mathbf 1_{\tau>s_n}\), which is \(\mathcal F_{s_n}\)-measurable. FEF's scalar forecast has \(dZ_l=(t+u-l)dV_l\); the radii satisfy \(R_{n+1}/R_n\in[2^{-1-1/\sigma},2^{-1/\sigma}]\). Its compact test and conditional excursion trim give the two inequalities in (3), with \(R_0^{-\beta}\) uniformly bounded above and below on the elapsed-time strip. Multiplication by \(B_n\) uses the same unconditional future row. Subtracting new removals gives
\[
 E[B_{n+1}D_{n+1}]
 \ \ge\ E[B_nD_n]-E[\mathbf1_{\{s_n<\tau\le s_{n+1}\}}D_{n+1}].
\]
The initial debit is \(E[\mathbf1_{\{\tau\le s_0\}}D_0]\). Thus every physical removal has exactly one assigned leg, including time-zero removal. Dropping the earlier success indicators only enlarges each nonnegative debit.

At the last step \(B_ND_N\) is already known. The conditional probability \(P(H_f\mid\mathcal F_{s_N})\ge3/4\) is used *before* deleting the new removals. Therefore
\[
 E[B_ND_N\mathbf1_{H_f}\mathbf1_{\{\tau>t\}}]
 \ \ge\ \tfrac34 E[B_ND_N]
       -E[\mathbf1_{\{s_N<\tau\le t\}}D_N].
\]
This uses \(D_N\) in the debit, including if a true receiving jump crosses the stop. On the surviving positive-test event \(|Z_t-y|<r\) by the terminal flight bound. The first radius below a fixed multiple of \(r\) satisfies \(R_N\asymp r\), uniformly for small \(r\), so the left side is bounded above by \(C r^{-\beta}\mu_t(B_r(y))\). All the successful events fit in a single compact velocity box, since the earlier physical excursions have a convergent geometric sum, and \(X'=V\) gives a fixed position box. An enlarged running-supremum gate with left limits is predictable and contains them. At ordinary times \(V_t=V_{t-}\) \(dt\,dP\)-almost everywhere, also a.s. at each fixed deterministic time here. The alive indicator \(\mathbf1_{\{t<\tau\}}\) and predictable \(\mathbf1_{\{t\le\tau\}}\) differ only on one graph of zero ordinary-time measure. These agreements do not identify a postjump receiver with a prejump state.

For each physical history \(\int_{\mathbb R^d}D_j(y)dy=\|\phi\|_1R_j^{-\gamma}\), even though the history at \(s_j\) may already have passed the stop. The original full conservative continuation is available there. On the preliminary interval \(R_{s_0}\asymp R_s\), on an ordinary interval \(R_{n+1}\asymp R_s\), and all these radii are at least \(R_N\). On the last interval \(R_s\le R_N\). Every debit is consequently at most \(C\min(r^{-\gamma},R_s^{-\gamma})\) after integration in \(y\). The expected pointwise minimum is bounded below using the positive preparatory floor minus the sum of the two colors' debits. Tonelli and \(R_s\asymp (t-s)^{1/\sigma}(u(t)+t-s)\) give (1)–(2) including the cutoff version. The selected \(N\) is a measurable integer function of \(t,u(t),r\). For each fixed stopping measure, the diagonal \(t=s\) is null for \(dt\,\nu(ds)\), whether or not \(\nu\) has atoms. Multiplication by \(r^{\beta-d}=r^\gamma\) is the top-hat normalization. No mass outside the compact gate is subtracted.

## Original JOC martingale

On one specified horizon, \(A\) is continuous, increasing and bounded on the finite log prefix, \(N_t=E[A_{t_f}\mid\mathcal F_t]\) is a nonnegative càdlàg uniformly integrable martingale, and \(U=N-A\). Before \(\tau=\inf\{s:N_s>K_0\}\), every past \(N\) value is at most \(K_0\); thus \(U_{t-}\le K_0\) at the ordinary alive senders. The same bound on the left limit applies at \(\tau>t_0\) if needed for a predictable pre-crossing gate. Atoms at the initial time are already part of the first debit. Use JOC's compact enlarged for postmarks \(|w|\le1\), its original Markov continuation, and gates valid inside its native boxes. On \(I\), \(K_0<\inf L/4\) and \(\inf u>0\). Thus the alive compact sender law is dominated by the same cheap sender law in JOC, before the spatial ball is taken. JOC's simultaneous dyadic sum shows \(r_j^{-\sigma}\int_I B_c(t,r_j)\,dt\to0\). Since \(\gamma<\sigma\), a positive limiting bracket on the right in (1) is impossible. Substitution \(u(t)+t-s=T-s\) proves (4) for this horizon's own \(\nu_i\).

On \(I=[T-2h,T-h]\), \(T-s\ge h\) wherever the integrand contributes and \(\int_{I\cap(s,\infty)}(t-s)^{-\gamma/\sigma}dt\le h^{1-\gamma/\sigma}/(1-\gamma/\sigma)\). This gives the stated power \(h^{\gamma+\gamma/\sigma}\) in the first entry probability. On \(\tau<\infty\), right continuity gives \(N_\tau\ge K_0\) even when the infimum of the open-crossing set is a first approach to the level. Optional sampling against \(\{\tau\le T-h\}\in\mathcal F_\tau\) gives \(K_0P(\tau\le T-h)\le E[A_{t_f};\tau\le T-h]\), implying the second part of (5).

For a single initial family one may replace bounded support by a positive-mass compact portion of each initial measure. Simply insert its \(\mathcal F_{t_0}\)-measurable indicator in the preparatory expectation; the positive floor is multiplied by its probability and all subsequent debits are still bounded by the original unconditional stopping law. This does not alter the original \(N\). Uniformity through a family of native limits needs that compact mass, elapsed-time strip and ground bound uniformly. The proof distinguishes a different first-entry martingale for each horizon and retains JOC's original finite-prefix limiting order.
