# Review of spatial overlap at a prescribed age after the first mark

18 November 2026. Independent written review by `/root/audit_geometry`.

```text
CANDIDATE_VERSION: BAF29 v1, 009e9936ee4711169fb19df144db79ab796e5d3e
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate reconstruction on the frozen FJR and BAF record laws
```

**SCOPE_CHECKED_AND_NOT_CHECKED.** The common blurred component has mass at least \(c\ell^{\gamma/p}\) for the literal first-tag populations observed at a common prescribed age, where \(\gamma=\sigma-\varepsilon\) and \(p=1+1/\sigma\). I checked the same-age coupling, compact grounds, the single-decoder loss and the comparison with ordinary occupation. Transferring the improved exponent to ordinary time or to the [classical target](../../../docs/research/TARGET.md) remains open. [Frozen candidate](../notes/geometry_true_mark_age_and_ballistic_spatial_overlap.md)

## Matching original records

FJR29 (3) is a lower product factor of each **original, unnormalized, predictably gated** first-record law on \([a,b]\). The factor has measure \(je^{-\kappa t}\,dt\,\widehat\mu_{i,t}(dx)1_U(v')\,dv'\). Only the formula for \(\widehat\mu_{i,t}\) uses the survival measure. First-tag histories and all subsequent evolution in BAF may be drawn from the original law.

At fixed \(t\), there are at least \(c h^{-d}\) disjoint interior cells of diameter at most \(Lh/4\) and side comparable to \(h\). Each has mass at least \(c h^{d+\gamma}\) under both spatial measures. In a cell weight the product of its normalized spatial restrictions by the smaller mass. For every resulting pair \(x_0,x_1\), translation of \(B_{L/2}(v_*)\) by \((x_0-x_1)/h\) stays in \(U=B_L(v_*)\). Integrating Lebesgue measure on the initial ball with this translation gives each receiving velocity marginal bounded by \(1_U(v')\,dv'\), even conditionally on the other spatial position. Integrating the cells and common \(t\) gives a subcoupling of mass \(c h^\gamma\). Both original record marginals dominate the selected ones. Equality of \(x_i+h v'_i\) holds exactly.

## MOST_FRAGILE_STEP_RECONSTRUCTED

For clarity when retaining compact histories, let \(R_i=(\tau_i,X_{\tau_i},V_{\tau_i})\), let \(G_i\) be FJR's predictable prehistory gate at that time including \(\tau_i\in[a,b]\), and write \(P_i^G\) for the original law restricted to \(G_i\). The constructed record marginal \(\pi_i\) is dominated by \((R_i)_*P_i^G\) by FJR (3). Disintegrate this **gated original** finite measure over \(R_i\), keeping the forward physical path, or just the needed Borel future observables. This choice preserves the requested prehistory compact even when the physical row remembers the past. For \(B_i=\{\sup_{u\le h}|V_{\tau_i+u}-V_{\tau_i}|\le Ch^{1/\sigma}\}\), the conditional maximal estimate at the stopping time implies

\[
 E_i[1_{G_i}1_{B_i}\mid R_i]\ \ge\tfrac78 E_i[1_{G_i}\mid R_i].
\]

Hence the conditional future kernel of \(P_i^G\) assigns at least \(7/8\) to \(B_i\) for \(\pi_i\)-almost every record. Extend the paired records by the product of their two respective conditional future kernels. Each extended marginal is dominated by its original joint law. At least \(3/4\) of the selected mass satisfies both maximal bounds. There \(|X_{\tau_i+h}-X_{\tau_i}-hV_{\tau_i}|\le C h^p\) for each color by integrating velocity. Their terminal positions differ by at most \(2C h^p\) and their physical times agree. Their velocities and positions throughout the successful future segment stay in a fixed compact. Taking the minimum ground value on the terminal velocity compact preserves the subcoupling up to a fixed factor.

**ISSUES.** The prehistory clause requires this gated disintegration, or equivalently lifting the gated histories before sampling the futures. Disintegration of the unrestricted original law given only the record triple also proves the endpoint estimates, but past histories in that particular lift can leave the compact. FJR supplies the stronger gated domination used above, so this distinction needs no additional premise for the stated existence result. The construction requires neither a Markov property nor a coadapted coupling.

## Blurred observations, sampled ages and ordinary time

Given a retained terminal pair and scale \(\ell=C_1h^p\), the ball of radius \(\ell/4\) about its spatial midpoint lies in both \(\ell/2\) noise cores for sufficiently large fixed \(C_1\). Then \(k_0\ell^{-d}\) times Lebesgue measure on this ball is dominated by both true translated noise densities. Integrating that explicit measure yields a common blurred submeasure of mass at least \(c h^\gamma=c'\ell^{\gamma/p}\) with the time coordinate retained. On it any single time-position decoder has total squared loss at least one half of the mass. The same-decoder inequality \(E_{\ell,h}\le2E_{0,h}+2D_{\ell,h}\) gives the claimed increment debit.

For \(h\le u\le2h\) use the same grid, shift by \((x_0-x_1)/u\), and use one maximal threshold \(C h^{1/\sigma}\) chosen for duration \(2h\). Enlarging \(C_1\) once covers the resulting error \(4C h^p\) for every age in the interval. All pieces are measurable in the age, either directly from the common grid and path or by disintegration with an independent uniform age included. Averaging the common components therefore gives the same lower order for the two uniformly sampled age cohorts.

For every nonnegative test on physical time and position, Tonelli gives (4) by dropping the indicator of the path-dependent interval in the ordinary \(dt\) integral. The same calculation holds with the actual endpoint ground and after applying the same positive spatial convolution. Ordinary occupation dominates \(h\) times the sampled-age measure for each color. This yields common mass \(c h^{1+\gamma}=c'\ell^{(1+\gamma)/p}\). Since \((1+\gamma)/p-\gamma=(\sigma-\gamma)/(1+\sigma)>0\), this transfer gives a weaker ordinary exponent than SFB29. A fixed age has no analogous direct domination in this argument.

Finally, \((h w_*)^\gamma h w_*^{-\sigma}\) is largest on \([h^{1/\sigma},1]\) at the lower endpoint and then equals \(h^{p\gamma}\). This measures the stated two-channel accounting. It places no upper bound on arbitrary couplings of the physical populations.

**SOURCE_AND_HYPOTHESIS_CHECKS.** I read the exact FJR29 v1 source (`33a3f27abac465cec076a5cf6e2ec80270629f65`) and its matching review (`0afd3871d7119aae44df252cb969b8124d6a9652`), including its survival-to-original compensation identity. SFB29 (`f59f3ef98ad76cebb2c74072f73eb5d89923dd6e`) and its review (`5afc45c52b82f6224708dd8e1c3244813a7073b2`) supply the uniform cell bound and full-row maximal inequality at positive ages. The observation buffer must contain \(b+2h\). This is a written mathematical audit.
