# Finite-activity reduction of the spatial-overlap route

Status: written and self-checked auxiliary proposition, independent audit pending. Saved during the resumed block on 2026-10-24. This removes an analytic obstacle from a possible overlap proof; it establishes neither spatial overlap nor the target estimate.

Write sigma=2s. On whole phase space let k(t,x,v,w) be Borel, even in w, and between lambda and Lambda. For delta>0 set K_delta=1_(|w|>delta) k |w|^(-d-sigma). This cutoff kernel is an approximation, not a member of the full target ellipticity class.

## FA1 — Actual finite-rate processes and exact dissipation

Use independent proposals with intensity Lambda times the stable measure restricted to |w|>delta, accepting each proposal with probability k/Lambda at the current state. Between proposals solve dX=V dt. The total proposal rate is q_delta=Lambda |S^(d-1)| delta^(-sigma)/sigma. Finitely many proposals on each bounded time interval give a nonexplosive strong Markov process with the exact compensator. No first or second moment of the large marks is needed for this construction.

Propagate two strictly positive almost-everywhere initial probability densities through this same evolution. Let p_t be their equal mixture, Q_t half of the second density, b_t=Q_t/p_t, R_t=integral p_t b_t squared, and D_t=R_0-R_t. The jump operators are bounded on L1 with norm at most 2q_delta. Along the measure-preserving free transport characteristics the forward equation is an absolutely continuous L1 evolution. The no-accepted-jump term bounds p_t below by exp(-q_delta t)p_0(x-tv,v), so p_t>0 almost everywhere. The bounded partial derivatives of the perspective Q squared/p on 0<=Q<=p justify RV2's chain rule. Consequently

\[
 D_T=\int_0^T\mathcal E_\delta(t)dt,
\quad \mathcal E_\delta(t)=\int p_t(x,v)
 \int_{|w|>\delta}k(t,x,v,w)|w|^{-d-\sigma}
 |b_t(x,v+w)-b_t(x,v)|^2dw\,dx\,dv.
 \tag{FA1}
\]

This is an exact finite-rate identity, with no limiting density or infinite-activity chain rule. Strictly positive initial densities need not be mutually singular; their overlap is retained in FA3.

## FA2 — A missing-small-jump error uniform over concentrated fibers

Let P=eta(dx)pi_x(dv) be any probability measure and 0<=b<=1 a specified Borel function on all of phase space. Fix R>delta, and set

\[
 \beta_R(x)=\frac1{|B_R|}\int_{B_R}b(x,w)dw,
 \qquad C_R=\frac{2^{d+\sigma}}{\lambda|B_1|}R^\sigma.
\]

Then

\[
 \int\eta(dx)\int_{B_R}|b(x,v)-\beta_R(x)|^2\pi_x(dv)
 \le C_R\mathcal E_\delta(P,b)+(\delta/R)^d.
 \tag{FA2.1}
\]

Indeed Jensen bounds the left side by the normalized average of |b(x,v)-b(x,w)| squared over receiving w in B_R. Where |w-v|>delta, the lower kernel bound is lambda(2R)^(-d-sigma). The omitted receiving set has volume at most |B_delta|, and the squared label difference is at most one. Its normalized contribution is at most (delta/R)^d, regardless of concentration of the base law pi_x. This proves the inequality even for singular velocity fibers.

Let beta(x)=integral b pi_x, let V(P,b)=integral |b-beta| squared dP, and epsilon=P(|v|>=R). The conditional mean on the inside ball minimizes its squared error. Splitting variance into inside, outside and between-component terms, with label range [0,1], therefore gives

\[
 V(P,b)\le C_R\mathcal E_\delta(P,b)
 +(\delta/R)^d+2\varepsilon.
 \tag{FA2.2}
\]

Fibers with zero inside mass are covered by the outside error. No derivative of b or positive inside-mass bound is used.

## FA3 — The exact conditional overlap inequality

For FA1's two laws let O_t=1-||mu_t^(1,x)-mu_t^(0,x)||_TV, with total variation normalized to [0,1]. Put epsilon_t=P_t(|v|>=R) and A_0=1/2-R_0>=0. For any measurable I contained in [0,T],

\[
 (|I|+C_R)D_T\ge\frac14\int_I O_tdt
 -2\int_I\varepsilon_tdt-|I|(\delta/R)^d-|I|A_0.
 \tag{FA3}
\]

To check it, let beta_t be the projected conditional posterior. The two spatial laws have densities 2beta_t and 2(1-beta_t) relative to their projected mixture eta_t, so O_t=2 integral min(beta_t,1-beta_t)deta_t. Variance decomposition gives

\[
 A_0+D_t+V(P_t,b_t)
 =\int\beta_t(1-\beta_t)d\eta_t\ge O_t/4.
\]

Apply FA2.2, integrate over I, and use D_t<=D_T and FA1. The A_0 term must not be dropped when the initial densities overlap.

If the right side of FA3 is bounded below by a fixed positive number uniformly in delta and positive initial approximations with A_0 tending to zero, then the corresponding finite-cutoff two full phase-space laws have a strict common part by RV1's total-variation inequality. Identifying any specified limiting full-rate or point-start pair requires convergence to those laws and is not asserted here. This is a conditional implication; the required spatial overlap is not established here.

## FA4 — Classical approximation and remaining interfaces

For each fixed bounded classical global-velocity test G and compact comparison region, evenness and the centered second difference give, for sufficiently small delta,

\[
 |(L-L_\delta)G|\le C(d,\sigma)\Lambda
  \|D_v^2G\|\delta^{2-\sigma}.
\]

Thus individual classical comparison errors vanish as delta tends to zero. This does not supply a uniform spatial-overlap theorem or local stopping argument. A finite-activity law started at a point has a no-jump component and can charge base-null sets; the earlier entropy-based source-exception repair cannot simply be imported. Positive Lebesgue initial densities remove that issue for the global laws in FA1, but transferring the resulting estimates to every local starting point and treating exits remain separate tasks.

The new reduction is limited but concrete: a cutoff-uniform overlap theorem can first be tested against the fully justified FA3, with an explicit (delta/R)^d error and initial-overlap defect, before confronting a full-rate posterior chain rule.
