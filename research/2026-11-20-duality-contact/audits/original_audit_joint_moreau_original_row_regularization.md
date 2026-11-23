# Independent audit of JMR35 v2 — Joint Moreau regularization on the original law

20 November 2026. Auditor: `/root/original_law`.

Exact candidate read in full and checked after its scope clarification:
`notes/envelope_transported_joint_moreau_original_row_regularization.md`,
Git blob `631e8d6e33868325e2956ddf919b298034d8af0b`.
Its preceding version `839359a645a2b91e15632686d1322d1b58934927` is
preserved by the author under `provenance/original_versions/`.

Exact main inputs reconstructed independently:
ASL35 `7136458b370f85662e77fcf0d62fdeb4aedbc09a` and
GAC35 `f6bed0013f753cdfe13d079e06053c5cbff3d3c6`.
The separate GAC audit is
`audits/original_audit_generic_features_actual_law_calculus.md`,
blob `f5acf1b92f63e115e57468a986488ce7348a7c71`.

**Verdict: NO_GAP_FOUND in JMR35's stated auxiliary theorem.**
Native all-atom localization and the original source certificates remain
the displayed inputs. The unperturbed actual-law result retains its
explicit calculus premise; the generic-feature corollary uses GAC's
parameter-independent original law and finite-stage ordering. No target
regularity theorem or collapse of internal contact variance is certified.

## 1. The same label extension is necessary and sufficient here

Using one exterior label for all target parameters makes the constrained
cost H in J4 a single convex function. The proposed midpoint extension
stays in `[0,1]`, preserves the pure witnesses in the original region,
and preserves the endpoint sign of `eta(ell-i)`. Its change outside the
source buffers has the same bounded full-tail size as the earlier
endpoint extension.

The uniform endpoint multiplier bounds, if supplied by HNU's original
contact argument, extend to the entire target interval by monotonicity
of the derivative of the convex target value. This is legitimate at
the endpoints as well as in the interior. Recentring the effective
obstacle at endpoint 0 or 1 according to the sign of eta makes its
label contribution nonnegative. Together with the strict recession
margin, the uniform support level then confines EVERY positive atom,
including atoms with arbitrarily small weight.

The argument is conditional on the stated HNU witnesses and recession
margin. Bounded weighted mean distance alone would not supply this
all-atom compactness; JMR does not substitute that weaker fact.

## 2. Joint Moreau geometry and material transport

The optimization is genuinely a Moreau envelope of the convex cost in
both phase mean and label mean. Its two optimal moments are unique.
Monotonicity of the subdifferential gives the weighted firm
nonexpansiveness inequality and hence the Hessian bounds J11. All mixed
phase-target derivatives are included. The first phase slope is bounded
by the recession domain of q, independently of kappa, so the mean phase
displacement is `O(r)`.

Nonnegativity in J13 follows from Jensen's inequality for q and the
nonnegative F and label penalty. The point-atom competitor and the
bounded gradient of q give the exact upper bound `F+Cr` at the
self-target. Completing the quadratic gives `0<=q-q^r<=Cr`.

The transported matrix satisfies `A_t=A_0 exp(-tB)`. Simultaneously
transporting the center, the mean, and all atoms leaves both q and the
phase proximal penalty unchanged. Therefore `D q^r=0`, and the
fixed-competitor material derivative is exactly J15. No hidden
proximal transport commutator occurs.

## 3. One original atom gives the full paired source identity

Moving atom l by `(0,w)` and the center by `(0,theta_l w)` leaves
the difference between its mean and the center unchanged. Expanding
the mean-label square gives exactly `eta d_l+kappa d_l^2/2`.
The remaining literal candidate-minus-optimum quantity is nonnegative.
This proves J16 without replacing any original receiving value.

The stable scaling weight is `theta_l^sigma`; the original source
weight stays `theta_l`. The bounds in J17 follow from the fixed number
of atoms and are valid for tiny weights. The coefficient of the atom
birth before adaptive composition is exactly
`1-M_eta epsilon-kappa epsilon/2`. The additive energy error contributes
at most `kappa e/2` because `sum theta_l^2<=1`.

The paired q expression must remain combined, as J19 requires. On
small marks its Hessian bound gives the integrable quadratic majorant.
On intermediate marks its global slope gives the displayed
`theta_l |w|` bound. On marks beyond `1/theta_l`, the two linear
recession terms cancel within EACH original row before integration.
The residual logarithmic terms have the stated finite stable tails.
Replacing q by q^r costs a bounded contribution using
`min(C theta_l^2 |w|^2,Cr)` and fixed N. Thus J20 is uniform in r,
kappa, and the weights on the declared compact contact range.

## 4. The original row mismatch and true overshoot are paid

At frozen target, joint `C1,1` regularity and the global phase slope
give J21. Splitting its stable integral at `|u|=r` yields exactly
`1`, `1+log(1/r)`, and `r^(1-sigma)` in the three order regimes.
There is no omitted divergence when sigma is at least one.

For large marks, J13 bounds the fixed-target receiving K by the true
receiving F plus the center label square increment and `Cr`. Before
the original height stop every nonterminal receiver has F at most M;
the last jump uses the complete value `F_tau`. Positive original
compensation and the lower stable row bound therefore prove J25--J26.
The original F inequality prices this overshoot and all original center
birth. No occupation density or incoming-tail estimate is being used.

## 5. Adaptive source algebra and both reselection estimates

The target derivative is kappa-Lipschitz. Its receiver expansion gives
J27. Mixing the one-atom candidate and the new optimizer improves BOTH
strictly convex mean penalties, so the full gap bounds

    (kappa/2)|S_label|^2 + |A_t S_phase|^2/(2r).

This is valid even though the two candidate phase means differ.
It is the extra positive resource supplied by phase Moreau
regularization.

The Young inequality J29 is the ASL composition estimate with the SAME
fixed-target gap. Averaging by the genuine original-atom mark weights
and comparing the actual center row to the pulled row gives exactly
the factor `rho=Lambda/lambda_*`. Choosing `delta=1/(2rho)` spends only
half the gap. The atom birth coefficient is

    1-M_eta epsilon-(1+rho)kappa epsilon/2,

so J31 leaves at least one half. The center term combines into the
ORIGINAL `(D+L)ell`; no unpriced difference of two rows acting on ell
survives. The remaining frozen-target phase mismatch is precisely J26.

The original-law ledger J33 follows from this source inequality only
after the displayed calculus premise is supplied. GAC supplies it for
the independent generic-feature family on the given original law,
with the feature's real source and anchor errors retained. It does
not reselect a martingale solution.

For the label jump estimate, the frozen-target reselection is paid by
the label part of J28, the literal atom increment by its original
energy, and the target change by the original CENTER energy. This
proves J35--J36 for all original jumps through the true exit.

For the phase estimate, joint proximal monotonicity at a fixed receiver
and target increment e gives

    |A_t Delta y|^2/r
       <=kappa[e Delta b-(Delta b)^2]<=kappa e^2/4.

Combining this with the phase part of J28 proves J37. The factor r
is genuine, and `r J_sigma(r)` tends to zero for EVERY sigma below two.
The estimate is consequently compatible with a diagonal giving
vanishing mean-phase jump reselection despite the divergent source
price when sigma is at least one.

## 6. Scope of the strengthened conclusion

The v2 clarification correctly restricts the uniform multiplier estimate
`|b_self-ell|<=M_eta/kappa` to live buffered centers. A true large-jump
exit may be outside that region. J36 and J37 still include that exit,
because their proofs use the global proximal inequalities and full
gap/energy work rather than an exit multiplier bound.

The phase MEAN is close to the true center, and its jump reselection is
paid. This does not make the individual genuine atoms close to the
center. Nor does joint regularity in independent phase and target
variables give uniform phase regularity after composing the target
with the original label. Those remaining restrictions are stated
accurately. A further original current, receiver-fidelity, or internal
variance mechanism is still required for the target theorem.
