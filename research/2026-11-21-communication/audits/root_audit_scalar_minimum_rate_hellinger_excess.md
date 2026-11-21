# Root audit of the actual-rate reserve in SMH36

Date: 2026-11-21 UTC. Reviewer: `/root`.

Exact reviewed source: `../notes/current_scalar_minimum_rate_hellinger_excess.md`, Git blob `f4dd134705fffd3a8ce2d75289a15a527539f608`.

**Verdict: NO_GAP_FOUND in the stated scalar-minimum and full-receiver scope.** The result identifies a positive reserve in the existing current. It does not construct a changed law or bound a current after division by rare overlap.

## General constrained minimizer

For `F(Y)=B' g(Y)+cY`, `c=-g'(H)B>0`, coercivity and strict convexity give one minimizer on the nonnegative half-line. Writing `l=sqrt(g)`, the identity

    g(Y)-g(Y*)-g'(Y*)(Y-Y*)
       =(l(Y)-l(Y*))^2
         +2l(Y*)[l(Y)-l(Y*)-l'(Y*)(Y-Y*)]

has a nonnegative last term by convexity of l. The remaining affine term in the exact excess is zero at an interior minimizer and nonnegative at the boundary minimizer zero. This proves S2 with the genuine height boundary retained. Normalization by `g(H)B` gives S4 exactly. Averaging a true receiving-height law preserves it; `E sqrt(rho)<=sqrt(E rho)` gives the last inequality in S5 with the correct direction.

## Double-exponential weight and the optimizer

With `T(log Q)=int_Q^infinity e^(-q)/q dq`, the formula `1/kappa(Q)=E[1/(Q+E)]` is exact for an exponential E. Differentiation gives `kappa'=kappa^2 E[(Q+E)^(-2)]`. Cauchy--Schwarz yields its lower bound one, while `kappa<=Q+1` yields the displayed upper bound. Also `g g''/(g')^2=Q/kappa>1/2`, so the square-root convexity required above holds globally.

The interior first-order equation is `exp(A-Q')=exp(-Q)`, hence `Q'=Q+A`; the constrained optimizer clips that value at e. Substituting the clipped value into the actual g-weighted rate produces the factor `a*=exp(Q+A-Q*)`. Dropping that factor on the boundary would be incorrect. The source keeps it.

For `|A|<=Q/2`, the derivative of the log optimizing rate is at most C/Q on its interior branch. On the clipped branch it is one, but that branch can occur in this range only for Q<=2e. The branches meet continuously, so integration and a bounded exponential mean-value estimate prove S11. The triangle inequality for square-root rates then gives S12 for every actual Y, without any restriction on receiving height.

## Tangent-rate entropy and current placement

Direct differentiation in Q' verifies S13. If Q'>=Q*, replacing 1/q by 1/Q' and using `a*<=1` yields S14. If Q'<Q*, the optimizer is interior; reversing the integral and using 1/q>=1/Q* gives the same result. Thus both orientations and the height boundary are covered.

The tangent rate is `a* exp(-(Q'-Q*))`. Its reverse relative-entropy expression is `a* Phi(exp(-(Q'-Q*)))`, and its squared Hellinger difference is no greater than that expression. The factor involving `max(Q*,Q')/kappa(Q)` is necessary; the source does not claim a uniform tangent-rate bound when receiving Q' is arbitrarily larger than sending Q.

The exact complete one-mark remainder splits into the full-row scalar conjugate plus this nonnegative excess. It is legitimate to extract the reserve on selected marks after applying an even-row estimate to the full original row. If a joint native receiving constraint also spends the same reserve, fractions must be allocated. The source explicitly requires this.

For an outputwise test, the true post-height is fixed conditional on the physical source and mark, while the scalar optimizer may depend on the artificial output. Integrating S4 retains this distinction. Minimizing after output integration is a different valid inequality; neither operation authorizes a swap inside a normalized posterior. No positivity, increment evenness, or optional budget for a row multiplied by either rate follows from these identities alone.

The remaining question is quantitative: whether the same-Y reserve, joint native receiving constraint and actual time faces can pay the complete adverse copy current on its original normalized carrier. SMH supplies a precise positive term for that question and does not assert the missing comparison.
