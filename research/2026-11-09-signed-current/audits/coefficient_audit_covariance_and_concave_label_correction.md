# Audit of covariance transport and the concave label correction

Date: 2026-11-09 UTC. Reviewer: /root/coefficient_potential.

Reviewed source:
`notes/covariance_transport_and_linear_label_jensen_gap.md` (CTJ),
Git blob `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`.

Verdict: **NO_GAP_FOUND in the stated conditional covariance equation,
Jensen estimate, quantitative concavity, and corrected-functional
scope.** This is a written reconstruction, not formal verification.

## Covariance equation

I checked the Gaussian commutator directly from
\(y_vg_\Theta=-2(\Theta\nabla g_\Theta)_v\). In scalar phase
the added physical operator is exactly
\(-2\Theta_{xv}\partial_{xx}-2\Theta_{vv}\partial_{xv}\).
This is \(-F(\Theta):D^2\), so moving its directional covariance
derivative to the left gives the sign in CTJ3.

For off-diagonal velocity indices, the direction
\(\operatorname{sym}(e_\alpha\otimes e_\beta)\) differentiates by
\(\partial_{v_\alpha v_\beta}\); summing both ordered indices gives
the same factor two as Frobenius divergence in orthonormal symmetric
coordinates. The trace of the induced linear map on
\(\operatorname{Sym}_{2d}\) is \((2d+1)\operatorname{tr}B=0\).
Thus CTJ4 is an actual divergence identity, including any derivatives
of \(L/E\), rather than an unproved nondivergence characteristic law.

The source correctly states that a Gaussian observation does not
automatically give the bounded tensor ratio premise. It also keeps
the fixed-Student mixed flux separate from the Gaussian covariance
drift. These caveats are needed for CDF's conditional domain analysis.

## Jensen gap and quadratic correction

The normalized input variables in CTJ8 have mean one, and
\(\mathbb E r\le1\). Weighted arithmetic-geometric mean with
the constant dummy input of weight \(1-p\) gives CTJ9. The remaining
square factor has expectation at most \(4p\); applying
Cauchy--Schwarz in both the input and color variables proves CTJ7
with the stated factor \(2M\sqrt p\). The unweighted integrated
version follows by another Cauchy--Schwarz. The weighted version
retains \(K^*w-w\), as it must.

I independently differentiated \(Q=R(C_0-\sum a_i|A_i|^2)\)
along a straight line in \((P,N)\). The relations
\(A_i'=T_i\), \(A_i''=-2s_iT_i\), and
\(R''=-RF\) give CTJ13 exactly. Also
\(\sum a_i(m-s_i)^2=\sum a_is_i^2-(2-p)m^2\le F/(1-p)\).
The displayed Young inequality then leaves
\(-Q''\ge R(M^2F+\sum a_i|T_i|^2)\), including its coefficient
and sign. The bounded-label cone is convex, so this Hessian estimate
does prove joint concavity on every segment in that cone.

The linear-potential second variation CTJ15 was reconstructed from
the same relations. Its coefficient-gradient cross term remains;
concavity of the quadratic correction does not remove it by itself.
The fixed probability-reference fine estimate follows from SLP's
Hölder inequality and the upper bound \(Q\le C_0R\).

## Sign and remaining gate

The illustrative correction in Section 4 is algebraically valid:
if its hypothesized current inequality holds with the SAME
\(K C_0\) coefficient, then
\(E-KQ/(1+KC_0)=(E+KV)/(1+KC_0)\) is positive. The source
does not claim that its preceding Jensen or Hessian inequalities
prove that current inequality. In particular, a density debit left
when extracting coefficient energy must not be absorbed into an
unwritten favorable term. MET records one exact extraction and its
remaining constant gate.

## Provenance

The reviewer authored SLP and CDF and received the main correction
formula before this audit. Those dependencies and communications are
disclosed. The Gaussian signs, covariance conventions, Jensen
inequality, full joint Hessian, and Section 4's conditional algebra
were reconstructed from the frozen CTJ source. No unrestricted
kernel theorem or full kinetic closure is certified here.
