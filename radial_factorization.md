# Holder continuity for summably separated radial coefficients

**Post-audit ledger, 2026-10-23.** `radial_factorization_audit.md` (blob `63e4d778887ad6a6c91806b376fbbd8b32feae52`) records an independent written **NO_GAP_FOUND** review of RF1–RF5 at frozen whole-file blob `12f24ca31b5dd78906847859929439b9b3039508`. Its scope includes the countable summable representation, signed factors, essential norms, Borel/increment-null repairs, actual cutoff processes and the complete Holder conclusion in the explicit classical domain. Constants additionally depend on the representation norm. This is an established partial theorem at the level of written independent-agent review, not formal verification or a resolution of the unrestricted target. The pre-audit wording below is retained as history; this ledger is the only edit after the audited version.

**Status: CANDIDATE PARTIAL THEOREM, self-checked; independent audit requested.** This permits nonhomogeneous radial dependence but adds a quantitative separated-representation assumption. Its representation norm is not controlled by the hypotheses of the exact target. The unrestricted target remains unresolved.

Write `sigma=2s`. Dependencies read: `angular_entropy.md` at blob `afbb41377b07fb255b50a9f6ea2f25b41e82cfcc`, its AE4–AE5 audit in `angular_audit.md`; `scalar_entropy.md`; and `conditional_holder_bridge.md` at `2cd23572809bca17986841017590f6810fba2d10`, together with its independent audit. The construction below uses CB7a's finite-proposal process, not a radial inverse map or a rough limiting process.

## RF1 — The additional assumption and partial conclusion

At each equation base `z=(t,x,v)` suppose the normalized coefficient admits

\[
 k(z,r\theta)=\sum_{j=1}^{\infty}b_j(r,\theta)a_j(z,\theta),
 \qquad r>0,\quad\theta\in\mathbb S^{d-1},
 \tag{RF1.1}
\]

where all factors are real measurable, the `b_j` are independent of the base z, and

\[
 A_j=\sup|a_j|<\infty,\qquad B_j=\sup|b_j|<\infty,
 \qquad \mathfrak L=\sum_j A_jB_j<\infty.
 \tag{RF1.2}
\]

Zero terms may be removed. These bounds ensure uniform absolute convergence of the series. It is enough for the representation and bounds to hold almost everywhere in the integration variables and base, with the original pointwise kernel still satisfying the target bounds. Measurable factors are given bounded Borel representatives. The precise correction of exceptional base and increment sections is specified in RF3; its result has the representation for almost every increment at every base, which suffices for RF2. No individual factor need be even or positive; the **total** coefficient must satisfy

\[
 \lambda\leq k(z,w)\leq\Lambda,
 \qquad k(z,w)=k(z,-w).
 \tag{RF1.3}
\]

Finite sums are included. Examples include `k(z,r theta)=b(r,theta)a(z,theta)` with an arbitrary fixed measurable radial profile, and arbitrary finite linear combinations of such profiles satisfying (RF1.3). The angularly homogeneous subclass corresponds to one term with `b_1=1`.

**Partial theorem.** In the explicit classical domain of `angular_holder.md`—interior continuity, local C1 in t,x and C2 in v with continuous derivatives on compact sets, bounded measurable exterior velocity values—the target interior Holder estimate holds with constants depending on

\[
 d,s,\lambda,\Lambda,\mathfrak L.
\]

Both right-hand-side norms are essential norms. This statement is conditional only on the correctness of the written proof and its previously audited dependencies; no new occupation or process-existence premise is imposed on this subclass. Its independent review is pending.

## RF2 — A uniform entropy estimate for every existing forward law

First assume (RF1.1)–(RF1.3) hold globally. Let `mu_t` be any existing narrowly continuous weak forward probability solution, with arbitrary initial probability. Define the isotropic triangular smoothing `S_h`, the probability density `p_h=S_h mu_t`, and the positive generators `M_h,B_h` exactly as in SE4–SE6, with `c=lambda/2`. For each fixed physical time and each j,theta set

\[
 u_{j,h,\theta}=\frac{S_h(a_j(\cdot,\theta)\mu_t)}{p_h}.
\]

The posterior of the residual coefficient is

\[
 q_{h,r,\theta}
 =\frac{S_h[(k(\cdot,r\theta)-c)\mu_t]}{p_h}
 =\sum_jb_j(r,\theta)u_{j,h,\theta}-c,
 \quad \lambda/2\leq q_{h,r,\theta}\leq\Lambda-c.
 \tag{RF2.1}
\]

Uniform absolute convergence justifies the equality. In particular, although the separate terms can have either sign, the coefficient to which the entropy pair inequality is applied is positive. The isotropic baseline and transport commutator give

\[
 \mathcal T p_h
 =\frac12\int_{\mathbb S^{d-1}}\int_0^\infty
       \delta_{(0,r\theta)}(q_{h,r,\theta}p_h)
          \frac{dr}{r^{1+\sigma}}d\theta+M_hp_h.
 \tag{RF2.2}
\]

Here the coefficient inside each second difference is a function of its base point, and the identity is a forward/adjoint identity. For every fixed h, the right side belongs to L1 uniformly on bounded physical-time intervals: small increments are controlled by the L1 second derivatives of the smoothing kernel, and large increments by its L1 norm. The bound uses either the total residual coefficient bound or the convergent sum `sum A_jB_j`. The weak commutator, compact cutoffs, and characteristic chain rule are therefore the same justified ones as in SE1 and AE5; no velocity moment is introduced.

With `m=lambda/2`, the pair inequality SE10 now yields

\[
 \partial_t\mathscr H(p_h)+\frac m2 E_{A_0}(p_h)+E_{M_h}(p_h)
 \leq\frac1{4m}\mathcal N_h,
 \tag{RF2.3}
\]

where `H(p)=int (1+p)log(1+p)` and

\[
 \mathcal N_h=\int_{\mathbb S^{d-1}}\int_0^\infty\int
 \min(p_h(z),p_h(z+(0,r\theta)))
 |q_{h,r,\theta}(z+(0,r\theta))-q_{h,r,\theta}(z)|^2
 \,dz\,\frac{dr}{r^{1+\sigma}}d\theta.
 \tag{RF2.4}
\]

The crucial bound is

\[
 \int_0^1\mathcal N_h\,dh\leq C(d,\sigma,\lambda)\mathfrak L^2.
 \tag{RF2.5}
\]

To prove it, fix physical time and theta. Shift each label by `A_j`, so `0<=a_j+A_j<=2A_j`. Its posterior differs from `u_j` by the same constant, which does not change any increments. The independently audited AE4 therefore gives

\[
 \int_0^1\int_0^\infty\int
 \min(p_h(z),p_h(z+(0,r\theta)))
 |u_{j,h,\theta}(z+(0,r\theta))-u_{j,h,\theta}(z)|^2
 \,dz\,\frac{dr}{r^{1+\sigma}}dh
 \leq C A_j^2,
 \tag{RF2.6}
\]

uniformly in theta and in the prior `mu_t`. Regard the left side as the square of an L2 norm with the displayed nonnegative weight. That weight is common to all labels. Multiplication by `b_j(r,theta)` has norm at most `B_j`, so Minkowski gives, for every finite partial sum,

\[
 \left\|\sum_{j=1}^n b_j\,\delta u_j\right\|_{L^2}
 \leq C^{1/2}\sum_{j=1}^nB_jA_j.
\]

The series is Cauchy in this L2 space. Its pointwise limit equals the residual posterior increment in (RF2.1), since its absolute pointwise sum is at most `2 sum A_jB_j`. Thus the same bound holds for the complete series. Integrating over the finite-measure sphere proves (RF2.5). No radial regularity and no lower bound on an individual profile is used.

Finally `-partial_h H(p_h)=E_(B_h)(p_h)<=E_(M_h)(p_h)`. Integrating (RF2.3) on the physical-time/auxiliary-time rectangle as in SE15 gives

\[
 \int_0^T\mathscr H(p_\varepsilon(t))\,dt
 \leq\int_\varepsilon^1\mathscr H(p_h(0))\,dh
       +\int_0^T\mathscr H(p_1(t))\,dt
       +C\mathfrak L^2 T.
\]

The initial and terminal smoothing terms are bounded by the same integrable logarithm of h as in SE1, independent of the initial law. Lower semicontinuity and the approximate-identity limit imply a spacetime density rho with

\[
 \int_0^T\int(1+\rho)\log(1+\rho)
 \leq C(d,\sigma,\lambda,\Lambda)(1+\mathfrak L^2)(1+T).
 \tag{RF2.7}
\]

This is an a-priori assertion for an existing weak probability law. The next section supplies every law actually used in the Holder proof.

## RF3 — Actual processes with uniform occupation bounds

For a local target kernel, first fix the representative issue. Choose Borel representatives of every factor and clip them to their stated bounds A_j and B_j; countably many such changes preserve the joint-almost-everywhere representation. By Fubini there is a Borel subset E of its original base region, of full base measure there, such that the represented sum equals the original kernel for almost every increment at every base in E. The series therefore satisfies the ellipticity bounds and evenness for almost every increment at each such base. Outside E use the constant lambda. At bases in E, set the series equal to lambda on the union of its bound-violation and evenness-violation increment sets and their negatives. This is a measurable increment-null set at each base, and the resulting representative is pointwise even and admissible. Thus the generator is unchanged at every base in E, and the original equation is unchanged almost everywhere. The represented extension, as an equality for almost every increment at every base, is

\[
 k^{\rm ext}(z,r\theta)
 =\lambda(1-1_E(z))+
   \sum_jb_j(r,\theta)[1_E(z)a_j(z,\theta)].
\]

Its representation norm is at most `mathfrak L+lambda`, and its total bounds and evenness are preserved. The same Fubini argument remains valid when integrating base points against an arbitrary probability law, because the exceptional increment section has measure zero at **every** base. Consequently the posterior series and forward identity in RF2 are valid even for initially singular laws. The subsequent comparisons use the original a.e. equation; entropy removes occupation of its exceptional base set.

For each `delta>0` define the **original-coefficient** truncation

\[
 k_\delta(z,w)=\lambda 1_{|w|<\delta}
           +k^{\rm ext}(z,w)1_{|w|\geq\delta}.
 \tag{RF3.1}
\]

The representation norm is at most `mathfrak L+2lambda`: multiply all extended profiles by `1_(r>=delta)` and add the constant base label with profile `lambda 1_(r<delta)`. This bound is uniform in delta. No minimizing-kernel selection is made.

CB7a constructs this process explicitly from an additive truncated symmetric stable small-jump process of intensity lambda, interlaced with independent finite-rate proposals of intensity `Lambda 1_(|w|>=delta)nu(dw)` and current-state acceptance probability `k_delta/Lambda`. There are finitely many proposals on each bounded interval; base measurability is sufficient. The construction supplies strong Markov restart, the exact even jump compensator, no continuous covariance, zero symmetric compensated drift, nonexplosion, and the stopped jump formula for the classical compact-velocity tests used below. Its law is narrowly continuous and satisfies the forward equation. Thus RF2 applies directly, with constants independent of delta, the starting state and the starting time.

Backward physical time and drift `-V` are covered by reflecting x. Kinetic scalings replace `b_j(r,theta)` by `b_j(Rr,theta)` and compose the base labels with the kinetic transformation. Their supremum norms do not change. Extension and truncation therefore have the same uniform bounds in every normalized comparison box.

Let `C_T` denote the right-side bound in RF2.7 for a fixed horizon bound. For a Borel joint spacetime set F, every such process satisfies

\[
 \mathbb E\int_0^T1_F(t,Z_t)\,dt
 \leq M|F|+\frac{C_T}{\log(1+M)},\qquad M\geq1.
 \tag{RF3.2}
\]

In particular joint Lebesgue-null sets have zero occupation, including from arbitrary deterministic starts. For a process stopped in a fixed velocity ball U, a projected set B has occupation bounded by the right side of (RF3.2) with `F=B times U`. Optimizing M gives a uniform PO modulus. Its constants depend only on the parameters in RF1 and the fixed comparison geometry, never on delta.

## RF4 — Comparison for the original classical supersolution

Perform the essential-norm clipping described in CB7b: globally clip f to `[-||f||_infinity,||f||_infinity]`. Interior continuity leaves every interior value and derivative unchanged; Fubini shows that the equation is preserved almost everywhere. Normalize to an interior classical u bounded pointwise by one on the full velocity strip, with essential source norm H. For either sign,

\[
 g=1\mathbin{\pm}u+H(t+1)\geq0,
 \qquad Tg-L_kg\geq0\quad\hbox{a.e.}
\]

Choose the same nonnegative velocity cutoff chi as in CB7b, equal to one near the closed B_(3/4) and supported in B_(9/10), and put `G=chi g`. At every compact comparison base used in CB2–CB5, `G=g`, `TG=Tg`, and `L_kG<=L_kg`, since g is nonnegative globally in velocity. Hence

\[
 TG-L_kG\geq0\quad\hbox{a.e. on the comparison region}.
\]

For this fixed function and compact region, centered differences give the following **absolute** bound at every good base from RF3, hence almost everywhere on the comparison region. No comparison with the original coefficient on the discarded exceptional base set is asserted or needed:

\[
 |(L_{k_\delta}-L_k)G|
 \leq C(d,\sigma)\Lambda\|D_v^2G\|_{L^\infty(K')}
            \delta^{2-\sigma}
 =:\varepsilon_\delta\longrightarrow0.
 \tag{RF4.1}
\]

There is no assertion of a sign for this error. The individual Hessian norm is permitted because delta is sent to zero for this fixed test before any uniform estimate is drawn. Set `G_delta=G+epsilon_delta(t+1)`. It is bounded and nonnegative at all velocities and satisfies

\[
 TG_\delta-L_{k_\delta}G_\delta\geq0\quad\hbox{a.e.}
 \tag{RF4.2}
\]

The exceptional set has zero time occupation for the actual delta process by RF3.2. Consequently the stopped jump formula gives the supersolution comparison for G_delta from **every** starting point. This does not require continuity of the measurable operator or a pointwise version of the source. Classical derivatives, compact velocity support and the added velocity-constant term justify the jump formula as in CB7a; spatial/time cutoffs can be inserted outside the fixed stopping region.

The comparison error has therefore been removed by the explicit epsilon_delta time correction, and the null-set interface by actual entropy-controlled occupation. No rough limiting process, inverse radial map, or extremal coefficient selection is needed.

## RF5 — Growth, covering, oscillation and the conclusion

First apply CB2–CB4 to the corrected tests G_delta, for each fixed original nonnegative supersolution and fixed comparison configuration. The process characteristics come from RF3; PO is uniform there; supersolution comparison is RF4.2. Open-box accessibility uses only the original stable bounds, so it too is uniform in delta. The early/late boxes, high-value receiving sets, stacks and support-chain slices lie where chi=1. A nearly full high set of g is a high set of G_delta as well. CB3 therefore gives its stack lower bound for G_delta with constants independent of delta; sending delta to zero gives that exact deterministic lower bound for g. The open-box comparisons in CB4 pass to g in the same way. Each expansion chain is finite at each fixed radius. Thus both inputs to CB5 are obtained for the original g before performing its covering recurrence: the entire stack inclusion and the polynomial upper bound on the radii of high cylinders.

Apply the deterministic CB5 recurrence to these exact original-function statements. If one sign of u occupies half of the early cylinder, then `g>=1` on that half, and CB5 gives

\[
 g\geq c_*
 \quad\hbox{on the fixed late cylinder},
\]

with cstar depending only on `d,sigma,lambda,Lambda,mathfrak L`. Choosing `H<=cstar/2` yields the one-scale contraction

\[
 \operatorname{osc}_{Q_\rho}u\leq2-c_*/2.
\]

The class with the specified representation bound is invariant under all kinetic scalings. The audited NB2 tail-clipping induction can therefore apply this one-scale conclusion at each step. At each fixed step, take its own compact classical test and send its own delta to zero before advancing the induction. No uniform Hessian bound over the iteration and no common approximation sequence is required. NB2 gives the exact interior Euclidean Holder estimate in RF1, with an exponent in (0,1), for the stated classical domain.

## Why this does not resolve the target

The additional projective representation bound `mathfrak L` is load-bearing in RF2.5. Arbitrary bounded measurable dependence on both base and radius need not have a finite such norm, and the target provides no uniform bound on it. Finitely many independently varying radial shells have a representation whose norm can grow with shell count; the previously audited forward-concentration examples are therefore consistent with RF2.7. This candidate establishes no uniform conclusion as `mathfrak L` tends to infinity, and is not a solution or refutation of the unrestricted target.
