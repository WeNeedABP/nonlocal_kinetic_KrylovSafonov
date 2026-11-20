# Independent scoped audit of LSP35

20 November 2026. Auditor: /root/duality_alternative.

**Audited bytes:** `notes/envelope_native_source_paid_label_penalty_and_reselection.md`,
blob `8b6facc10880fe5961a009ff10333741f638b430`.
I read the complete note and reconstructed its new variational, source,
and reselection arguments. Its OAC35 actual-law and combined-tail
argument is used in the precise scope already independently audited
by root at `5da8634e405989a84461d3b1fb84ed486cf649b3`.
I also independently audited OLS35 at
`6c4a6dbdbb614a67455cf7ad5e7d2891e1fb794f`.

**Result: NO_GAP_FOUND in the stated auxiliary theorem with its explicit
global joint field/label source hypotheses.** This audit does not supply
the separately required native globalization, a common law for the two
target labels, or original-field fidelity at an artificial center.

## 1. Variational geometry

The objective is convex under mixing of probability measures: its
linear part is affine and its mean-label penalty is a convex quadratic.
Consequently the infimum with prescribed mean phase is convex in phase.
Jensen for \(q\), nonnegative \(F\), and the point-mass competitor give
all inequalities in (L5), including the actual penalty lower bound.

For the dual maximization, the quadratic penalty is uniformly Lipschitz
as a function of the mean label on \([0,1]\), with constant at most
\(\kappa\). Replacing mass at an excessively expensive phase point by a
fixed reference point can therefore improve the objective. The coercive
quantity \(g(a)-p\cdot a\), at an interior dual normal, gives the claimed
compact active support at each fixed stage and \(\kappa\). The effective
dual domain remains the open ellipsoid because the penalty is bounded.
The subgradient/attainment argument is therefore valid.

Strict convexity of the penalty proves uniqueness of the optimal mean
label, even when the atom measure is nonunique. First variation gives
the effective obstacle \(q+F+\eta\ell\), with
\(\eta=\kappa(b-i)\). Preserving the \(2d+1\) moments \((a,\ell(a))\)
preserves its cost on the common contact plane, so \(2d+2\) atoms
suffice. The sign \(\eta(\ell-i)\ge0\) follows separately for each
endpoint target \(i=0,1\).

At a positive atom the normal is the gradient of the same smooth
effective obstacle. Since \(\eta\) is unique, this proves phase
differentiability of the value. Compactness and uniqueness of the mean
label give continuity of \(b\). Common vertical translation of the
atoms supplies the stated upper second-difference bound, including
the quadratic penalty remainder; phase convexity supplies its lower
bound. These are fixed-stage bounds, as stated.

## 2. Exact source and all-mark signs

The free-flight competitor has the correct center mean. Differentiating
a fixed optimal measure and using the two-sided value comparison gives
(L9); there is no derivative of a selected optimizer.

For one moved atom, the squared penalty changes by
\[
 \eta\,\theta_l\Delta_w\ell
       +\frac{\kappa}{2}\theta_l^2|\Delta_w\ell|^2.
\]
This gives (L10) with the literal new-center optimality gap and the
displayed sign. The stable change of variables \(u=\theta_lw\) gives
the same row weights \(\theta_l^\sigma\) as OAC, not
\(\theta_l\) or \(\theta_l^2\).

The original field source contributes \(-\sum_l\theta_lB_l\).
The original label material-plus-jump source costs at most
\(\kappa a+\kappa\epsilon\sum_l\theta_lB_l\).
The additional quadratic jump term costs at most
\(\kappa\epsilon\sum_l\theta_l^2B_l/2\).
Thus the retained coefficient is exactly
\(1-3\kappa\epsilon/2\), and it is at least \(1/2\) under (L2).
No source is evaluated at the barycentric center.

The full transported-\(q\) remainder is unchanged from OAC because
its Jensen gap is still bounded by \(K\). The regularizer neither
requires nor permits separate divergent full \(Lq\) terms. Its own
nonnegative jump energy is bounded by the COMPLETE original
\(\Gamma_k\ell\); a receiving tail has not been discarded.

## 3. Actual-law and reselection assertions

The finite-annulus error for \(F+\eta\ell\) is legitimate with
\(\eta\) frozen at the sending optimizer and \(|\eta|\le\kappa\).
Its constant may depend on \(\kappa\), and the note takes that
annulus limit first. Nonnegative gaps permit the same fixed-threshold
and monotone passage as OAC. The cost-minimizing array selection and
the resulting continuous compatible row retain their stated scope.

For two measures with the SAME receiving phase mean, mixing them
gives the exact strong-convexity deficit in (L16). Letting the mixture
weight tend to zero proves
\[
 G_l\ge\frac{\kappa}{2}|b_{\rm candidate}-b_{\rm new}|^2.
\]
This genuinely pays the OLS reselection term. It is not a claim that
the reselection is an original pointwise label increment.

The marked compensation inequalities use the same selected source
array, original row, and full gap budget. The literal candidate
increments cost \(O(\epsilon)\), while reselection costs
\(O(1/\kappa)\). Their sum therefore gives (L20), including the
actual jump that exits the declared center region.

For the maximal retention estimate, one may use explicitly
\[
 e^{-Ct}K_{t\wedge\tau}
       +A_0\int_t^T e^{-Cs}\,ds
\]
with the stopped-time convention and the appropriate fixed allowance
\(A_0\). It is a nonnegative supermartingale after the usual stopped
integrating-factor formulation. Its initial value is at most
\(B_0+A_0T\). This recovers the scale of \(C_*\) and (L22).
No small continuous variation of \(b\) is inferred from the jump
quadratic work.

## 4. Scope of a subsequent native limit

The source absorption \(\kappa\epsilon\ll1\) and zero initial penalty
are substantive gains over an arbitrary affine feature. They justify
the stated \(\epsilon=O(\alpha)\), \(\kappa\alpha\to0\) order once the
global source construction is supplied.

However, active compactness in this theorem is at fixed \(\kappa\)
and fixed stage. A \(\kappa\)-uniform first-moment tightness statement
for its atom measures is not claimed. Linear-growth penalties allow
a small atom weight at a large phase location to carry a nontrivial
barycentric displacement. Any later passage asserting preservation
of the mean-phase constraint must separately check that issue.

Likewise the two targets define different variational values and
possibly different center rows. The mean labels can remain near
different targets even at the same artificial center because their
genuine-atom representations may differ. The note explicitly
retains this distinction. No target communication conclusion follows
from the checked estimates alone.
