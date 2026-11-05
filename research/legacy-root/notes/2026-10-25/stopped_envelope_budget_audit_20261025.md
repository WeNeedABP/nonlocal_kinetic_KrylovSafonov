# Whole written review of stopped envelope deficit budgets

CANDIDATE_VERSION: `stopped_envelope_budget_20261025.md`, Git blob `df807fc3550f1fe471bfbae48bd6997704fdee10`, SEB1--SEB6 in full.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker `/root/backward_coupling` read and reconstructed the complete candidate. The worker inherited project context, had just reviewed the CR cone-path argument, and independently proposed the same near-extremum negative-deficit mechanism to the author before reading this file. The author supplied the frozen written version and the workers discussed the continuous approximation of its state cost. This is separate written scrutiny with shared-mechanism provenance, not a fresh blind review, formal verification, or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: The d=1 near-high and near-low envelope inequalities, actual negative receiving-velocity deficit, one stopped deterministic calibrated path at every prefix, its integrated deficit budget, and the simultaneous center-switching estimate. The full target, common positive-duration overlap, weighted fan domination and uniform fiber flatness are not established here.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Essential norms and negative collision term

For a classical base with |v|<5/8 and receiving v' in J=(-3/4,3/4), |v'-v|<11/8. The global essential upper bound supplies f(2v-v')<=1 for almost every base/receiver; Fubini justifies this assertion despite the possibly exterior mirror point. Hence the negative second difference dominates (2f(v)-1-f(v'))_+. Multiplication by lambda/2 and the lower bound on |v'-v|^(-1-sigma) gives exactly b_(sigma,lambda) in SEB1.1.

The positive part is independently bounded above by the local truncated positive extremal expression and, for |w|>=m, by Lambda(1-f(v)) times the tail integral. Positive and negative parts were not counted twice. The last receiving integral and the local positive extremal expression are continuous on compact classical comparison sets, so the almost-everywhere equation and essential bounds produce the pointwise coefficient-free inequality SEB2.3. This step requires neither base continuity of K nor a pointwise representative bound for h.

Near-height G_c>1-eta forces penalty <eta and |v_*-c|<r/2. A joint upper contact yields the quadratic upper second-difference estimate for |w|<r/2. On the remaining small annulus, f(v_*)>1-eta and f<=1 give the bound 2eta. Their stable integrals have size C Lambda eta r^(-sigma). The negative receiving term dominates D_eta^+. The resulting first-order viscosity inequality has the signs and source in SEB2.2. The lower construction is obtained by applying the same argument to 1-f, with its source changing sign but retaining the bound H.

## Most fragile step reconstructed: a lower semicontinuous path cost

Let W=max(G_c,1-eta). At a point where G_c=1-eta, every smooth upper test for W has zero full t,x gradient: W is at least that constant nearby and equals it at the contact. Thus the boundary inequality holds with D_tilde=0 and B>=0. On the high set the proved inequality applies, and on the strict low set W is locally constant. The nonnegative function D_tilde=D_eta^+ 1_(G_c>1-eta) is lower semicontinuous, including at the high-set boundary because its value there is zero.

For a continuous cost D, apply CR's one-step cone comparison with constant source B-min_cone D. A fine-grid predecessor maximizing W produces polygonal paths and prefix inequalities. The gap between each minimum cost and the cost along that small segment tends uniformly to zero by uniform continuity; the accumulated error is bounded by T times this vanishing modulus. Equi-Lipschitz compactness then yields a single path with the running-cost inequality at every prefix.

For precision, perform the infimal Lipschitz approximations of D_tilde on a slightly larger compact cone neighborhood contained in U, and restrict them to the chosen cone. They are continuous nonnegative D_j<=D_tilde and increase to it on the cone. This ensures they are defined wherever each viscosity comparison is applied; it is the implementation of the candidate's stated cone-neighborhood construction. For the path obtained with D_j, retain any fixed D_k, k<=j, in its inequality. After uniform convergence of a subsequence of paths, continuity of D_k passes its integral to the limit. Monotone convergence in k gives D_tilde along that same path. Rational-prefix passage, followed by continuity of W and the indefinite integral, handles all prefixes simultaneously.

Before the first exit from {G_c>1-eta}, W=G_c and D_tilde=D_eta^+. At the single exit time the differing definition of D_tilde does not change the integral. This proves SEB3.3 without requiring that the entire cone lie inside the high region, and without assuming a common path separately chosen for each endpoint time.

Since G_c<=1 and its initial value is at least 1-delta, the budget is <=delta+Bq. At an actual threshold exit continuity gives G_c=1-eta, so the same inequality implies B tau>=eta-delta (indeed with the nonnegative deficit integral added on the right). The B=0 conclusion and the stated time-scale interpretation follow.

## Receiving sets, center switching and nonclosure

SEB4.2 follows by integrating the pointwise lower bound b kappa m_0 over the times this one path lies in E. It is a deterministic path estimate and has not been substituted for a stochastic occupation estimate. The identity (1-z-2eta)_++(z-2eta)_+>=1-4eta is valid on [0,1], giving the displayed uniform sum of upper and lower deficits.

For each center, the interval I_c has length r/2 and lies in J. Its average deficit is at most 2eta+2D_eta^+/(b r), so some receiving velocity has that bound; continuity removes any concern about choosing an average-level point. Its quadratic penalty is at most eta/4. This gives SEB5.1 with the stated 9eta/4. The estimate requires enlargement of the height parameter before restarting a near-high path; the candidate says so and does not silently keep the old threshold.

The narrow bump in SEB6 correctly has fixed fiber oscillation but O(rho) outgoing loss at a separated high-contact velocity. Its full source near the dip is not uniformly bounded, as explicitly stated. The remaining two limitations are also mathematically essential: a single crossing point has zero duration, and approximate straightness is not an actual free-flow replacement. None of the checked budgets proves shared positive-duration overlap for the high and low families.

SOURCE_AND_HYPOTHESIS_CHECKS: The only load-bearing prior result is the fully reconstructed CR4 cone-path lemma at frozen `628bba883f666f40e5646874a589cdd99139be3c`; the enlarged-cone domain and terminal-time comparison are retained. The rest uses classical second differences, continuity, elementary lower semicontinuous approximation, compactness and monotone convergence. No external research theorem is invoked.

ISSUES: No material gap remains in the frozen candidate. The approximation-neighborhood precision above was discussed with and accepted by the author. The unproved positive-duration overlap or weighted-branching step remains a genuine full-target obligation.
