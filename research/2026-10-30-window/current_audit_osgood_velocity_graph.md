# Independent audit of the concave Osgood velocity-graph exclusion

Date: 2026-10-30. Auditor: /root/sharp_current.
Candidate: scalar_critical_graph_osgood_extension.md (OGE),
6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1.
Frozen input independently read in full:
root_logarithmic_critical_velocity_graph.md (LCG),
ef0ab7fe44e1480d99df5cca0a0c91fdf15813b6.
Verdict: NO_GAP_FOUND in the stated auxiliary theorem.

The audit reconstructs the probability and scale arguments; it does not
infer that the arbitrary PSH graph has an admissible modulus. OGE remains
an actual-law graph exclusion and does not close the full target.

## AOG1. Original-law rare events

The stable maximal bound follows by splitting at a fixed multiple of
the requested amplitude: large-jump probability is C h r^(-sigma),
and the small compensated martingale has conditional quadratic
variation C h r^(2-sigma). Increment evenness eliminates all finite
annular compensation drifts. No full first moment is used.

The desired count in the chosen time/mark window is at least c0 q,
where q=h R^(-sigma). The factorial estimate for the full large-jump
count gives C q^2 eta^(-2sigma), which is the correct cost of requiring
that the desired jump be the unique large jump. The small-martingale
error is C q eta^(2-sigma)/delta^2. Fixing delta, then eta, and only
then the admissible q_0 makes both subtractions valid. A crude first
moment subtraction would not suffice; the proof does not use it.

The two candidate endpoint residuals differ by at least 15R/8 under
omega(hR)<=R/8. Selecting the larger absolute residual therefore gives
15R/16. The one-jump timing/mark errors and small martingale contribute
at most the stated 3delta hR free-flight error; the remaining good
future adds at most delta h'R. Since 4delta<1 and omega is increasing,
the resulting terminal point lies strictly off the graph.

## AOG2. Conditional future error, rather than an unconditional sum

The success event E_n is measurable at F_(t-h_(n+1)). On E_n, graph
membership implies a later velocity oscillation B_n. Hence, with
G the terminal graph event,

    1_(E_n) E[1_G | F_(t-h_(n+1))]
      <=1_(E_n) P(B_n | F_(t-h_(n+1))) <=1/2.

The last bound is uniform after q_0 is reduced, because
h_(n+1)R_n^(-sigma)<=q_n/4. No independence between E_n and the
future is asserted or needed.

The events E_n occur infinitely often by iterating their lower
conditional probabilities through adjacent annuli and using
sum q_n=infinity. Meanwhile the bounded conditional-expectation
martingale converges to 1_G: there is no deterministic-time velocity
jump, X is continuous, and G is measurable with respect to F_(t-).
On G its values eventually exceed 3/4, contradicting the infinitely
many successes. This validates deletion of LCG's earlier summability
requirement on the future errors.

## AOG3. Concavity and the natural scale

For concave omega with omega(0)=0, omega(r)/r is nonincreasing in r.
If its zero-endpoint limit is finite, the separate geometric-scale
Lipschitz argument gives constant small q_n and is correct.

If the ratio tends to infinity, h(ell)=ell/[C_*omega(ell)] is strictly
increasing. Equality of its values at two positive endpoints would
force omega(r)/r constant on that interval. Concavity then forces
linearity back to the origin, contradicting the infinite ratio. At
every differentiability point of omega in this case,
omega(ell)-ell omega'(ell)>0, by the same supporting-line argument.
Thus h is locally absolutely continuous with positive derivative
almost everywhere, and the stated monotone change of variables on
positive compact intervals is legitimate.

R(h)=C_*omega(ell(h)) is nondecreasing. Replacing it by
max(R(h),(h/q_0)^(1/sigma)) decreases q and improves
omega(hR)/R, because omega(z)/z is nonincreasing. The direction of
this inequality has been checked explicitly.

## AOG4. The integral argument and its boundary term

Suppose the clipped integral int q(h)dh/h were finite. If q_nat(h_j)
stayed above epsilon along a sequence approaching zero, monotonicity
of R would give q_nat>=epsilon/2 on [h_j/2,h_j]. A disjoint subsequence
of those intervals contradicts finiteness. Thus q_nat(h)->0, clipping
is eventually inactive, and F(ell)=ell/omega(ell)^(1+sigma)->0.

With p=1+sigma, the exact differentiation identity is

    (1-ell omega'/omega)omega^(-p)
      =(p-1)omega^(-p)/p + [ell omega^(-p)]'/p.

The change of variables supplies the left side as C_*^p q_nat dh/h.
The boundary contribution tends to F(ell_0)/p, not to an unspecified
infinity, because the preceding contradiction step already proved
F(ell)->0. This forces the Osgood integral finite and contradicts
the hypothesis. The positive factor p-1 is available for every
sigma>0.

For h in [h_(n+1),h_n], nondecreasing R_bar gives
q(h)<=4q_(n+1). Integrating this bound transfers divergence of the
logarithmic integral to divergence of the geometric trial series.
Neither this step nor the earlier argument assumes q_nat monotone.

## AOG5. Local scope and limits of the result

The cutoff extension uses only a finite multiple of omega+r. A
nonzero concave omega dominates a positive multiple of r on its
admitted compact interval, so this extension preserves the divergent
integral condition. The graph is treated separately at each fixed
terminal time; no measurable selection of auxiliary scales in time
is required. Borel graph occupation then follows by Tonelli.

The iterated-log examples have positive first derivative and negative
second derivative on a sufficiently small interval, as their leading
power is r^(1/p) with exponent strictly between zero and one. The
successive logarithmic integral tests match the stated thresholds.

NHC's free normal-current countermodel excludes every positive Holder
restriction, but that fact alone does not exclude every non-power
concave Osgood modulus. It should not be cited for that stronger
statement without a further argument. OGE itself correctly retains
the missing admissible-cover premise for the arbitrary PSH graph.
