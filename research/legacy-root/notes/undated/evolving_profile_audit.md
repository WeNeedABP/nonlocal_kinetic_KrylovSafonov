# Audit of the quantitative evolving-profile obstruction

## Procedure Section 9 record

**CANDIDATE_VERSION:** Complete `evolving_profile_probe.md`, frozen Git blob `b17369df0bf529857f873a6aa6822b0b2318f08a`. The complete load-bearing dependency `temporal_profile_probe.md` was read at blob `b3f822bbc2b38a37beda157ed6cca444e0ae7c24`. Both hashes were verified locally. The research procedure remains unchanged at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separately instantiated LLM reviewer `/root/small_contrast_independent_audit`, during the authorized 2026-10-24 continuation. This is a written mathematical reconstruction, not formal verification or expert certification. The reviewer recovered summary-first, read the current exact target/checkpoint, then read the entire candidate and TP1–TP4 dependency. The summary contains previous verdicts, so this was not a pristine blinded packet. The reviewer did not author or edit either proof. During review the author confirmed the precise penalty choice implicit in EP2b; the reviewer also communicated that the EP3 transport terms are controlled by their favorable signs, rather than an absolute smallness bound. No proof revision was requested or used. There were no numerical experiments; tool use for this audit consisted of source retrieval, version checking, communication and writing this review.

**SCOPE_CHECKED_AND_NOT_CHECKED:** EP1, EP2, EP2b and EP3 at the frozen version, for every `d>=1`, `0<sigma=2s<2`, and every fixed positive ellipticity interval. EP1 is a cutoff-uniform polynomial lower bound for reaching an open phase-space ball by a finite-rate process with drift `-B` and an increment-even Borel jump coefficient. EP2 is a quantitative Liouville estimate with an additional prescribed local Lipschitz bound. EP2b is its localized constant-offset form with an additional fixed oscillation lower bound. EP3 excludes slowly evolving normalized focusing profiles satisfying all of its common modulus, oscillation, rescaled-domain and shape-derivative assumptions. The explicit classical domains and all-receiving-velocity hypotheses are retained.

This audit does not establish the target Holder estimate, an admissible counterexample, a uniform modulus for arbitrary target solutions, support estimates for arbitrary measurable target sets, or a theorem for profiles whose normalized complexity or onset scale is uncontrolled. No infinite-rate rough process is constructed or presumed.

**VERDICT: NO_GAP_FOUND** in those exact auxiliary scopes.

**ISSUES:** No material gap found. Two compressed steps were reconstructed explicitly below: use a penalty `E=2D_R+C epsilon_R+epsilon_R` in EP2b, and exploit the signs of `B Phi` at the two contacts in EP3. In particular, the latter argument does not require `|epsilon_R B Phi|` to be uniformly bounded by a fixed multiple of epsilon_R at every possible distant contact. The displayed one-sided bounds follow from `B Phi>=0`. The frozen conclusions require no correction on this account.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** Conditional on the entire independent large-proposal configuration, the actual accepted small jumps remain a martingale with a uniform conditional second-moment estimate. The two-jump mark condition is a joint event in that configuration, so no anticipative choice of a controlled mark is being inserted into the actual dynamics. This supplies the polynomial support lower bound even when that event has very small probability. The local defect argument then fixes its large excursion box before removing the microscopic cutoff. Finally, the maximum/minimum inequalities cancel the unrestricted offset `beta=c'/A` and recover the sign of `A'/A`, beyond the unsigned lower bound supplied by EP2b.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The TP barrier and conditional small-driver arguments were read and reconstructed, not accepted from their earlier audit status. Their only probabilistic inputs are finite Poisson construction, finite-annulus compensation, the square-integrable martingale maximal inequality, and a finite-jump stopped formula. The unbounded penalty has a finite large-jump p-moment with `p<sigma`. All derivative-dependent truncation errors are removed after fixing the individual profile and stopping geometry. The remaining computations are elementary linear control, extremal-operator monotonicity, dominated convergence and a scalar differential inequality. No uninspected external theorem is load-bearing.

## 1. The barrier dependency

For `a=(1+sigma)/sigma`, `b=1/sigma`, write `Y=X+V`. Since `a-b=1`, the vector field `B=(aX+V,bV)` satisfies `BY=aY` and `BV=bV`. Thus, for `Phi=(1+|Y|^2+|V|^2)^(p/2)` with `0<p<min(1,sigma)`,

\[
 B\Phi=p(1+|Y|^2+|V|^2)^{p/2-1}
              (a|Y|^2+b|V|^2)
 \ge bp\Phi-bp\ge0.
\]

The last nonnegativity also follows directly from the first expression. The underlying function has a bounded Hessian and a global p-Holder bound. A centered velocity difference is therefore bounded in absolute value by `C min(|w|^2,|w|^p)`. Its stable integral is finite at both ends. Consequently every truncated even elliptic operator applied to Phi is bounded uniformly, and `M+ Phi<=C_Phi`. This justifies all uses of the unbounded test in EP2/EP3 and its uniformity in the jump cutoff.

## 2. Two-jump geometry and probability

The linear flow generated by `-B` sends a velocity impulse w with remaining time u to `(g(u)w,h(u)w)`, where `g=e^(-au)-e^(-bu)` and `h=e^(-bu)`. For times in the two separated windows, the difference of their remaining times lies between `T/5` and `3T/5`. Since `T<=1`, the mean-value theorem for the exponential and boundedness of h give `cT<=|D|<=CT`. The full `2d`-dimensional Jacobian is `D^d`, and the inverse control map has norm at most `C/T`.

For initial and target points in the prescribed compact sets, the affine preimage of a terminal ball of radius eta/4 consequently has volume at least `c eta^(2d) T^(-d)` and lies in `|w1|+|w2|<=C/T`. At fixed w1, the terminal velocity condition alone confines w2 to a ball of radius `C eta`, uniformly in the two times; the reverse statement is identical. Removing either `|wi|<=r` therefore costs volume at most `C r^d eta^d`. With `r=c1 eta`, the ratio of this loss to the original volume is at most `C c1^d T^d`, so one fixed sufficiently small c1 retains a fixed fraction. This is uniform for all `T<=1`; it does not require either central steering mark to be nonzero.

The independent proposal process with `|w|>r` has finite total rate `C Lambda r^(-sigma)`. Requiring exactly two such proposals, one in each time window, their marks in the retained joint set, and both uniforms below lambda/2 has probability at least

\[
 c\exp(-C\Lambda T r^{-\sigma})
 T^2\eta^{2d}T^{-d}T^{2d+2\sigma}
 =c\exp(-C\Lambda T r^{-\sigma})
        \eta^{2d}T^{d+2\sigma+2}.
\]

The two Levy densities are bounded below by `c T^(2d+2sigma)` on the retained set because both marks have size at most `C/T`. The time windows are ordered, so the usual Poisson configuration formula introduces only a fixed constant. The condition on the joint pair of marks defines a measurable subset of the proposal configuration. Both accepted jumps are forced by their uniforms, independently of the evolving state.

The cutoff zeta is below r. Conditional on every large proposal, the remaining independent proposals lie in the finite annulus `zeta<|w|<=r`. Given the fixed large configuration, the state is still adapted to the small-driver filtration, and its pre-jump state is predictable. For every state and time, evenness makes the accepted annular drift zero. Hence the accepted small-jump sum is a conditional martingale with

\[
 \mathbb E[\sup_{t\le T}|M_t|^2\mid\text{large configuration}]
 \le C\Lambda T\int_{|w|\le r}|w|^2\nu(dw)
 \le C\Lambda T r^{2-\sigma}.
\]

This bound is uniform in the conditioned configuration, even though the large event is a joint condition on two marks. Knowing future large proposals turns them into fixed deterministic data; it does not reveal future small proposals. State-dependent small-jump acceptance is retained throughout.

On the prescribed large event, the actual-minus-skeleton difference solves a linear equation driven only by M. Integration by parts in the matrix-exponential representation bounds its full path supremum by `C sup|M|` for `T<=1`. With `T=c0 eta^sigma`, `r=c1 eta`, its conditional squared error is at most `C Lambda c0 c1^(2-sigma) eta^2`. Choosing c0 small makes the conditional probability of an error larger than eta/2 at most one half. One multiplies this conditional success probability by the large-event probability; subtracting an unconditional small-noise failure probability would not suffice.

The terminal position then lies in the eta ball, and the complete path is bounded by `C/T`, including the velocity excursions of order `1/T`. Since `T r^(-sigma)` is a fixed constant, the power is exactly

\[
 m=2d+\sigma(d+2\sigma+2).
\]

This proves the claimed cutoff-independent polynomial bound with the stated compact-set dependencies.

## 3. Global quantitative defect estimate

For e>0 the proper penalty makes `W=U-e Phi` attain a global maximum. At the contact point, `BU=e B Phi` and `M+ U<=e M+ Phi`. The assumed upper defect inequality therefore gives `B Phi-M+ Phi<=1`, which confines the contact point to one fixed compact set, independently of U and e.

Let `omega=osc_K U`. If `e sup_K Phi>omega/4`, the desired estimate follows from `omega<=C_K e`, boundedness and `L>=1`. Otherwise set `eta=c_K omega/L`. Choosing c_K once makes the ball about a minimizing point lie in `K^+` and ensures `L eta<=omega/4`. The penalized maximum dominates the maximum on K with loss at most `e sup_K Phi`, so its gap above W throughout that target ball is at least omega/2.

Choose the exact maximizing even coefficient for U and delete jumps smaller than zeta. On the fixed stopping ball, local Hessian control gives `A_zeta U>=-e-C_R zeta^(2-sigma)`, whereas the preceding barrier estimate gives `A_zeta Phi<=C_Phi`. Thus

\[
 \mathbb E[W(z_e)-W(Z_{T\wedge\tau_R})]
 \le CeT+C_R\zeta^{2-\sigma}T.
\]

The nonnegative left-hand random variable is defined even at an overshoot. For each fixed cutoff, there are finitely many proposals, and the p-moment of each large jump is finite. Together with bounded pre-exit states this supplies the integrability needed for the finite-jump formula and its stopped version. No cutoff-uniform overshoot moment is necessary for this step.

EP1 applies with initial points in the fixed contact compact and target points in K. Choose the stopping radius larger than its path bound `C/T`; then its success event is not stopped. That event contributes at least `c omega eta^m` to the expectation. Now fix U, eta and this possibly large stopping ball, and only then send zeta to zero. All derivative-dependent error constants disappear. Since `T=c0 eta^sigma`,

\[
 e\ge c\omega\eta^{m-\sigma}
   =c\omega^{1+M}L^{-M},
 \quad M=m-\sigma=d(2+\sigma)+\sigma(2\sigma+1).
\]

Solving gives exactly `osc_K U<=C_K L^(1-kappa)e^kappa`, `kappa=1/(1+M)`. For e=0, the same U satisfies every positive defect bound, so taking e down to zero is legitimate. The Lipschitz constant is an input, not something deduced from this argument.

## 4. Local constant-offset lemma

Cutting F off in X and V between R and 2R produces a globally bounded classical G while preserving F on the radius-R base box. At bases of radius at most R/2, modified receiving velocities are at least distance R/2 away, so the collision error is `C R^(-sigma)`. The cutoff operators and transport are continuous. Thus almost-everywhere original inequalities become everywhere inequalities for G with `D_R=D+C R^(-sigma)`, regardless of exterior velocity representatives.

Let `epsilon_R=C0 R^(-p)`. The norm defining Phi is comparable to the Euclidean phase norm. With C0 sufficiently large, boundedness of G forces the maximum of `G-epsilon_R Phi` and minimum of `G+epsilon_R Phi` into the radius-R/2 box. Evaluating the opposite extremal inequalities there gives `|c0|<=D_R+C epsilon_R`: the terms `B Phi>=0` have favorable signs. Hence in that box

\[
 BG\le M^+G+E_0,
 \qquad E_0=2D_R+C\varepsilon_R.
\]

The precise penalty for the next maximum argument can be taken as `E=E0+epsilon_R`, with constants enlarged if needed. First, `E>=epsilon_R` confines its global contact to the box where the inequality is valid. Second, `E0/E<=1` in the contact inequality confines it to the same structural compact as in the global argument. This order avoids using a local inequality before its contact is known to lie in its domain.

If E is already a fixed multiple of nu, the required defect lower bound follows directly, since `nu<=2` and `L>=1`, after absorbing the chosen small `R^(-p)` error. Otherwise the penalized gap stays at least a fixed fraction of nu on a ball of radius `eta=c nu/L`. The EP1 excursion bound is then of order `eta^(-sigma)`. Choose R sufficiently large to contain these complete paths and the fixed initial compact. Independently enlarge R so that `C R^(-p)` is much smaller than `nu eta^M`. Both choices depend only on the parameters permitted in EP2b.

The stopped calculation of the preceding section now gives `2D+C R^(-p)>=c nu eta^M`. Absorbing the error yields a positive `D_*` comparable to a fixed multiple of `nu^(1+M)L^(-M)`. The enlarged spatial/velocity radius R_* may be very large, but is fixed from the prescribed controls before any individual Hessian truncation error is removed. This accounts explicitly for the large compact velocity excursions; they are not assumed uniformly bounded as eta tends to zero.

## 5. Rescaling, amplitude sign and bounded physical source

With `tau=t_*-t`, `q=-log tau`, `X=tau^(-a)x`, `V=tau^(-b)v`, direct differentiation gives

\[
 (\partial_t+v\cdot\nabla_x)f
 =\frac{A}{\tau}
  \left(BF+\partial_qF+\frac{A'}A F+\frac{c'}A\right).
\]

The collision term scales by the same factor `A/tau`, because `b sigma=1`; the normalized kernel retains its ellipticity and increment-evenness. The all-receiving-velocity representation is required here. The physical source contributes a normalized error at most `J=H e^(-q)/A`.

Set `alpha=A'/A`, `beta=c'/A`. Since `|F|<=1` and the shape derivative is bounded by eta_*, the local constant-offset lemma applied with offset beta gives

\[
 |\alpha|+\eta_*+J\ge D_*.
\]

This unsigned lower bound alone would not imply decay. To obtain the sign, use the maximum of `G-epsilon_R Phi` and minimum of `G+epsilon_R Phi` at each fixed q. Their F values, denoted F_max and F_min, differ by at least `nu-2 epsilon_R sup_K Phi`, hence by at least nu/2 after R is chosen. The contact inequalities give

\[
 M^+G-BG\le\varepsilon_R(M^+\Phi-B\Phi)
                  \le C\varepsilon_R
\]

at the maximum, and

\[
 M^-G-BG\ge\varepsilon_R(B\Phi-M^+\Phi)
                  \ge-C\varepsilon_R
\]

at the minimum. These are one-sided bounds using `B Phi>=0`; no absolute bound on B Phi at distant contacts is required. The cutoff tails add `C R^(-sigma)`, absorbable in `C R^(-p)` because p<sigma. The physical sandwich and shape/source bounds therefore imply

\[
 \alpha(F_{\max}-F_{\min})
 \le C(\eta_*+J+R^{-p}).
\]

The unrestricted beta cancels. When alpha is positive, division by the gap bounds alpha; when it is nonpositive, the claimed bound for alpha_+ is automatic. This verifies EP3.5.

Choose R so large and eta_* so small that the J-independent positive-part bound is much smaller than D_*. For J below a fixed structural threshold, the unsigned lower bound then forces alpha to be negative and bounded away from zero. For larger J, its positive-part bound is at most a structural multiple of J. Enlarging that multiple combines the alternatives into `alpha<=-c_*+C_*J`, and multiplying by A proves EP3.2. Taking `0<c_*<1` and integrating the scalar inequality gives

\[
 A(q)\le
 \left(A(q_0)+\frac{C_*}{1-c_*}H e^{-q_0}\right)
 e^{-c_*(q-q_0)},
\]

which has the asserted form after changing C_*.

For essential source norms, clipping and the fixed compact velocity cutoff precede every pointwise contact comparison. The cutoff profile transport and extremal expressions are continuous in q and the base variables; the normalized error J is continuous because A is positive and C1. The almost-everywhere rescaled inequalities therefore extend to the contact points. The shape derivative is controlled only on the fixed rescaled base box, which is sufficient because all contacts and stopped paths used above lie there. No unproved null-set avoidance assertion is needed.

The source is a physical bounded source, so its factor is `e^(-q)`, not a constant defect in logarithmic time. The amplitude estimate is uniform only when the prescribed nu, L, shape-derivative threshold, larger box and onset q0 are common. Profiles with increasing normalized complexity, persistent order-one shape evolution, or a delayed family-dependent onset remain unaddressed. Accordingly the auxiliary obstruction leaves the full target unresolved.
