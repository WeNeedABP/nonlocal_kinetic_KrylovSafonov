# Audit of continuous-clock traces and complete power-transform records

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.

CANDIDATE_VERSION: `notes/continuous_clock_trace_and_power_record_purity.md`, Git blob `77a8d530ce20dd10f491b2cd4bc068321d07ee20`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker reconstructed the original CPR proof and its exact NPG input at `c0038d1bb7167b002456d57a2fe4cf26dc415958`, using OPS at `7490f296ef82a89051d6499fedfb818e1a974ef1` and NRH at `7ba22c6e64b07a5dc6cb1b6db5f0f2ba3de0e714`. This reviewer authored OPS and supplied the refinements in CPR Sections 1.1 and 3.1; the CPR author independently reconstructed those refinements. The contribution is disclosed. This is additional written scrutiny, not formal verification or a wholly uninvolved review.

SCOPE_CHECKED_AND_NOT_CHECKED: the inverse-clock trace, exponential-clock error bound, class-D power density, exact alive/death mass and prefix identity, density moments, and the endpoint purity refinement are checked. The native common-family and positive-height constructions are inherited. No normalized survival law, global transformed Hunt realization, common-time overlap, or target regularity conclusion is checked.

VERDICT: NO_GAP_FOUND in the written auxiliary scope.

## 1. Inverse clock times supply the actual full-phase trace

For a continuous adapted increasing \(A\), the generalized inverse
\(S_u=\inf\{t:A_t>u\}\wedge T\) is a bounded stopping time in the usual
right-continuous filtration. For each deterministic \(u\), OPS therefore
identifies the single deterministic trace \(b^{\rm fine}(S_u,Z_{S_u})\)
with \(B_{S_u}\) almost surely.

The integrand is jointly measurable in path and clock level. Tonelli
on \(0\le u\le n\), followed by a countable union in \(n\), gives
equality at almost every clock level on almost every path. The
Stieltjes pushforward identity for a continuous clock then gives CPR1.
Plateau levels have zero Lebesgue measure in the clock variable;
a singular continuous clock does not invalidate the identity.
No common exceptional set for all stopping times was presumed.

This argument applies to NPG's actual continuous adapted loss clock.
It identifies a full-state posterior on that clock. It does not
identify an ordinary spatial-only posterior on a crossing graph.

For the first weighted estimate,
\(\int|I-b^{\rm fine}|^2dA\le W_*A_T\) is pointwise after the trace
identification. Hölder and the exponential clock give CPR2 with no
independence assumption. The stronger CPR2a follows by Jensen under
the probability \(W_*dP/\delta\), \(\delta=EW_*>0\); at \(\delta=0\)
the nonnegative error is zero almost surely. This correctly yields
the native \(D\log(e/D)\) rate for small \(D\).

## 2. The power density loses only its displayed compensator mass

NRH's actual generator bound is two-sided, so after increasing \(b\)
it does supply \(|a|\le bG\), as required separately in CPR3.
The displayed \(L^{(p)}\) is therefore continuous increasing, and
its additional drift contribution is at most \(2pbT\). Combining
this with NPG6 gives the stated exponential constant \(C_L\).

Since \(X=e^{-bt}G/G_0\) is a nonnegative supermartingale with
\(X_0=1\), stopping on first passage above \(y\) gives
\(P(\sup X>y)\le\min(1,1/y)\). Integrating that tail gives
\(E(\sup X)^r\le(1-r)^{-1}\) for \(0<r<1\). In particular
\(D^{(p)}=X^p\) has an integrable path maximum and is of class D.

The exact NPG power formula gives
\(dD^{(p)}=dN-D^{(p)}_-dL^{(p)}\), including both continuous
concavity and actual jump-ratio terms. At localizations the
martingale has mean zero. Uniform integrability of the stopped
\(D^{(p)}\) values passes their expectation, and monotone
convergence passes the nonnegative compensator. This proves
CPR7 exactly. It also shows that the resulting martingale is a
true uniformly integrable martingale on the finite horizon.
Thus no unexplained strict-local-martingale loss remains.

## 3. The record probability and its prefix are the claimed ones

CPR8 is a positive measure on original paths and an added death-time
mark, with total mass one by CPR7. If \(B\in\mathcal F_s\), the
conditional identity
\[
E\!\left[D_T^{(p)}
 +\int_{(s,T]}D_t^{(p)}dL_t^{(p)}\mid\mathcal F_s\right]
 =D_s^{(p)}
\]
gives CPR9. The clock is continuous, so no endpoint death atom
requires a separate convention.

The death time in this record construction is not asserted to be
an original stopping time. Its estimator is justified instead by
the continuous-clock trace already proved in CPR1. At the alive
terminal record it is justified by OPS at the deterministic endpoint.
Keeping the death time and true phase therefore makes the proposed
estimator a function of the stated observation. It is not a function
of the hidden tag or of the whole original history.

The higher-moment bound for \(J_T\) follows from
\(J_T\le(\sup X)^p(1+L)\), Hölder with \(pqk<1\), and the exponential
moment of \(L\). Its restriction \(q<1/p\) is essential and correctly
retained.

## 4. Endpoint logarithmic refinement

For any \(0\le W\le1\) with mean \(d\), layer cake and Doob's tail give
\[
E[Y^pW]
\le\int_0^\infty p y^{p-1}\min(d,1/y)\,dy
=\frac{d^{1-p}}{1-p},\quad Y=\sup X.
\]
Splitting at \(y=d^{-1}\) verifies the constant and handles arbitrary
dependence between \(Y\) and \(W\).

Apply this to \(W_*\mathbf1_{\{L>u\}}\), whose mean is at most
\(\min(\delta,C_Le^{-u})\), and integrate in \(u\). The split at
\(u=\log(C_L/\delta)\) gives exactly CPR12b:
\[
\frac{\delta^{1-p}}{1-p}
 \left[1+\log(C_L/\delta)+\frac1{1-p}\right].
\]
Here \(C_L\ge1\), and the zero-error convention is correct.
This proves the endpoint exponent \(1-p\) with one logarithmic factor.
It does not assert an endpoint \(L^{1/p}\) moment for \(J_T\).

The optimal posterior of the complete record can only improve this
admissible estimator. The same prior is used on the alive and death
pieces throughout.

MOST_FRAGILE_STEP_RECONSTRUCTED: an exact conservative record requires
both class-D passage for the power density and compensation of its
continuous killing clock. A merely nonnegative local supermartingale
would not by itself justify the total mass identity. The strict
power \(p<1\) supplies the missing uniform integrability.

ISSUES: no material gap found. The result preserves native full-phase
purity on the complete stopped record, including its death population.
It does not restore evenness, original stable bounds, or common
physical-time spatial occupation for the transformed process.
