# Independent audit of the forced monokinetic rank calibration

Date: 2026-11-02. Auditor: /root.
Source: lower_activity_forced_monokinetic_rank_calibration.md,
Git blob 804224d5c5c09f9428dbd864f43f13afaac18645.
Verdict: NO GAP FOUND in the stated synthetic scope.

1. For the bounded-jump row and sigma<1, J(z,v) is absolutely integrable
   across z=v. It is positive when z<v and negative when z>v, exactly
   the generator of the upper-tail indicator at source z. Thus
   F_t=-integral J(u(r),v)dr has the stated sign.
2. The jump of the nonnegative C across m=F is minus that integral,
   hence F_t. The delta in partial_m C cancels the delta -F_t in
   partial_t chi. Differentiating in v with Gamma=-partial_v chi gives
   partial_t Gamma-partial_m partial_v M=L^*Gamma.
3. Below v=u(m), C=integral_(u(m))^infinity A(y-v)p_t(y)dy is increasing
   in v. Above it, C=integral_-infinity^(u(m)) A(v-y)p_t(y)dy is
   decreasing. Both have support at distance at most1 from u(m), and
   their peaks are bounded by ||p_t||infinity integral_0^1 A. The
   possible middle jump is finite. The claimed BV velocity density,
   finite signed current and zero base projection follow.
4. Integrating the kinetic equation against v has sign
   u_t+partial_m Pi=0. Fubini yields the displayed B-tail formula.
   B is bounded and the quantile endpoints diverge, so the boundary
   pressure vanishes by dominated convergence.
5. This is not an actual continuous-rank representation. Smooth u
   composed with continuous R is continuous. Ordinary-time equality
   with a cadlag velocity would extend to interior times; the genuine
   jump process cannot have that property. The formal Q has Q_m>=1
   and its classical chain rule supplies an independent incompatibility.

The example retains a genuine velocity lower source but not actual
kinetic path/quantile compatibility. It does not refute the target or
the full PRC construction. In particular it cannot be combined with a
separate free-flow crossing example to claim one law has all properties.

