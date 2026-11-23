# Audit — PCM35 plateau covariance and dynamic multiplier localization

20 November 2026. Auditor: `/root/envelope`.
Candidate read in full:
`../notes/original_plateau_covariance_and_dynamic_multiplier_localization.md`,
exact blob `d3cee0810869715bb79909b7dcfa985fc45a591b`.

**Verdict: NO_GAP_FOUND in its declared finite-family, same-carrier,
covariance-and-height scope.** The reflection statement remains conditional
on an actual controlled law and the declared source-calculus passage.
Neither a covariance lower bound for arbitrary features nor target
communication is proved by this audit.

## 1. Variational multiplier identity

I reconstructed the source equality P2 and all bounds in P3 directly
from P1. In particular
`|p|^2<=2 lambda_max(Q)V_*/r`; no source gradient or coefficient
regularity is needed for this bound.

For `G={ell=i}`, the vector `1_G(Psi-b_G)` has zero total mean.
Its integral against the constant source level and the label term
is zero because ell is exactly constant on G. Its integral against
`eta.Psi` is exactly the UNNORMALIZED covariance `C_G eta`.
This gives P6 with the stated sign. The q+F correlation is controlled
by `2P E(q+F)`; the p.a correlation uses the actual second-moment
bound. Dividing by the lower eigenvalue gamma gives both displayed
bounds P7, with their stated constants. No pointwise height bound
was used to obtain this physical multiplier estimate.

The reweighting interpretation is also valid: for sufficiently small
t the bounded density `1+1_G t.(Psi-b_G)` is nonnegative, integrates
to one and preserves the exact endpoint label mean. It introduces
no receiving source or changed row.

## 2. Native plateau covariance loss

On the transition set, the original relation
`F=S r_0(1-r_0)`, `S>=s_*/alpha`, gives P8.
For i=0 the opposite endpoint mass is at most `E ell`; for i=1
it is at most `E(1-ell)`. The remaining transition mass is bounded
by the original mean F and P8. This proves P9, and confirms why it
must be restricted to literal legal original sources rather than an
exterior cutoff with a synthetic label.

The law-of-total-covariance decomposition is

    Cov_mu(Psi)=C_G+C_(G^c)
       +mu(G)mu(G^c)(b_G-b_(G^c)) tensor (b_G-b_(G^c)).

Every summand is positive semidefinite. The last two terms are each
at most `4P^2 mu(G^c) I`, proving P10. The candidate correctly
keeps its lower covariance premise on the same actual probability.
A phase covariance or a different contact carrier cannot be inserted
without an additional approximation/trace argument.

## 3. All-contact localization and the endpoint multiplier

The endpoint witness selected according to the sign of eta_ell
makes `eta_ell(ell-j)>=0` pointwise. Comparing the genuine obstacle
minimum against that witness, and using its phase mean exactly equal
to z, gives P12. Moving the bounded physical feature term to the
right gives P13 with the extra factor 2P, as written.

Quadratic coercivity then bounds every positive-weight support point
and its F height uniformly in kappa. The preceding finite-kappa legal
source premise is essential: it permits using the native source and
plateau formulas before the improved radius is proved. The candidate
does not use its conclusion retroactively.

Once alpha is small enough for P8 and the resulting height bound,
all active labels are binary. If eta_ell>0, then b_ell>h>=0, so the
optimizer has positive label-one mass; P13 at such a point bounds
eta_ell. The eta_ell<0 case uses b_ell<h<=1 and a label-zero point.
This proves P15. The argument works for an arbitrary probability
up to its genuine support null set and for every positive atom of a
finite representation. Closed support equality supplies the usual
topological extension only where the stated continuity is available.

The dependence on `P/gamma` is real. No uniform conclusion for
an increasing separating family follows.

## 4. Reflected target and the actual jump convention

At target zero, `partial_h K=-kappa b_ell<=0`; an inward regulator
increment is nonnegative. At target one, `partial_h K=kappa(1-b_ell)
>=0`; an inward increment is nonpositive. Continuous reflection
therefore contributes favorable work.

At a jump, projection of the unreflected target onto [0,1] reduces
the squared distance to EVERY candidate label mean in [0,1]. Taking
the infimum proves P17. Its difference is a nonnegative extra debit
in the upper source ledger. The candidate explicitly keeps the jump
regulator together with the compensated jump remainder, which is
necessary: retaining one and dropping the other would change the
generator.

The strong candidate-gap mechanism is consistent with this refinement.
The translated candidate's projected-target objective is no larger
than its unreflected-target objective, and strong convexity still
bounds reselection relative to the actual projected-target optimizer.
Thus a claimed upper height/birth inequality does not require
identifying the reflected jump with the old unreflected equation.

Finally, on the event `sup|X-i|<1/4`, one-sided reflection at the
entrance endpoint yields a regulator of total variation at most
`sup|X-i|`; its reflected path remains within distance 1/2 of that
endpoint, so the other boundary cannot be hit. DMT's drift and
martingale estimates therefore make the regulator total variation
vanish in probability. The candidate correctly does not claim
uniform integrability on the exceptional event.

## 5. Exact unresolved premises

PCM supplies a genuine multiplier/localization improvement once the
finite-family covariance lower bound and height stop hold. It does
not establish that covariance premise on the prelimit law, prove
that a covariance stop has small loss, or retain the same constants
for infinitely many features. A full physical current still requires
its own complete-moment identification. No original-law density,
common spatial occupation or target Holder estimate follows from
the audited lemma alone.
