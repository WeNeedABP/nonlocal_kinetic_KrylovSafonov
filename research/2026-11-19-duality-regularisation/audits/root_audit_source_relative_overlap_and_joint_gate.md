# Independent audit: positive actual-activity overlap and the joint entropy gate

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate read in full: `../notes/duality_source_relative_overlap_and_joint_colour_criterion.md`,
revised blob `509c2275b94f4739f12c04d90243fa63213e85c7`. Its original
`41885f125ad21bfa9293d693ca9d3cd44e2a6a29` is preserved separately. I also
read the complete source-paid finite-activity argument and the displayed
one-sided selector/source estimates at this use point.

**Verdict: NO_GAP_FOUND in R2--R19, with the candidate's stated pure-jump,
actual-activity, canonical-history and continuation hypotheses.** The
note gives an exact positive comparison and conditional native gates;
it does not prove the required native receiver-loss bound.

## 1. First-added-mark coupling and its filtration

The candidate uses an existing Q path and an independent exponential
threshold, and reveals only survival until the threshold is crossed.
Conditional on that progressively revealed history, the added-mark
hazard is exactly `(u-q_t(w))nu(dw)dt`. The original Q jumps keep their
q compensator up to that time. The combined compensator is therefore
u, and after the added mark the explicitly independent constant-u
continuation has the same characteristics. The zero continuous
martingale and zero additional drift assumptions are needed here and
are now explicit. Evenness makes the finite added measure's symmetric
compensator drift zero. The constant kinetic martingale problem has
the explicit additive stable solution, so the spliced path law is P.

The threshold must not be revealed initially; the current revision
correctly says so. Localizing at `A=n` and then using
`E_Q A_T<infinity` makes the construction legitimate under the actual
integrability hypothesis, without a deterministic proposal envelope.

On no added mark the entire paths coincide, with Q-conditional
probability `exp(-A_T)`. Hence `C=exp(-A_T)Q` is below both path laws.
The coupling inequality gives exactly the candidate's total-variation
normalization and bound `TV(P,Q)<=E_Q(1-exp(-A_T))<=E_Q A_T`.
Conditioning on the time and literal receiver of the first added mark
gives the positive endpoint identity R4. Its total mass is the
integrated derivative of `1-exp(-A_t)`, as stated.

A useful trace consequence is `Q<<P`: if P gives a path event zero
mass, its integral against the strictly positive density `exp(-A_T)`
under Q is zero, and A_T is finite Q-almost surely. This justifies the
reference-potential terminal trace used in the later relative-source
notes. It is not an assertion of an unproved reverse density bound.

## 2. The overlap loss has the exact receiver weight

Write `f_i=dC_(i,T)/dP_(i,T)` and `rho_i=d gamma/dP_(i,T)`.
Since `0<=rho_i<=1`, the measure `min(f_0,f_1)gamma` lies below
both C endpoint measures and hence both actual endpoint laws.
The elementary inequality

    min(f_0,f_1)>=1-(1-f_0)-(1-f_1)

gives R5 after integration against gamma. R4 tested with rho_i gives
R6 with `psi_i` at the postmark receiver. If the two own-good sets
are disjoint, any common endpoint measure is charged to at least one
actual failure. This proves R7, including its exact coefficient one.

For `psi=S^u_(T-t)rho`, the finite perturbation calculation is

    D_q psi=-int (u-q)(psi'-psi)nu,
    drift(exp(-A)psi)=-exp(-A)int (u-q)psi'nu.

It independently verifies R8. The ordinary jump product rule for
`psi F` gives the extra term
`int q(psi'/psi-1)(F'-F)nu` in the normalized source. This is R9;
it has no predetermined sign. No source estimate is silently moved
to the conditioned law.

## 3. Joint entropy and failure: variational algebra

For `K=D(Q||P)`, the variational inequality with the bounded test
`-tau 1_B` gives

    K+tau Q(B)>=-log(1-P(B)(1-exp(-tau))).

Solving this monotone inequality yields R12. Binary exponential
tilting attains the corresponding scalar minimum, so the joint
formulation is exact rather than a consequence of separate bounds.
The two-reference condition R13 then follows from the same disjoint
good-set argument applied to the specified common reference measure.

The stopped-source estimate has two genuinely different nonnegative
summands, the terminal height and the accumulated reserve. Allocating
both entropy and failure to those same summands gives

    K+tau Q(B)
      <=max(tau/H,c_K+tau c_F) B_source.

This verifies R15 without spending the reserve twice. The candidate
correctly requires reference continuation after the honest stop to
identify stopped and full-path entropy. It also explicitly retains
the additional premise that absence of the declared pre-stop failures
implies the final own-good event; this is not true for an arbitrary
continuation and has not been assumed for free.

For c_F=0, put r=B_source/H in (0,1). Before `tau=c_K H` the
numerator of R16 is constant and its denominator increases. After
that crossover the quotient is `(1-exp(-r tau))/(1-exp(-tau))`,
which increases from r to one. Thus the claimed optimizer and the
continuous c_K=0 limit are correct. The other displayed crossover
is a legal choice, without an unsupported optimality claim.

## 4. Entropy carrier and the source normalization

On `[ell,u]`, the scalar Poisson entropy obeys

    q log(q/u)-q+u <= (u-q)^2/(2ell).

For `u-q=Delta D_+/sqrt(D_+^2+e^2F^2)`, the elementary bound
`t^2/(1+t^2)<=t/2` gives R18 with the coefficient
`Delta^2/(4ell c_R eF)`. Under the displayed finite source budget
and positive floor, this action is integrable. In the canonical
pure-jump setting the localized likelihood formula passes to the
entropy identity: the logarithmic compensated integral has finite
quadratic expectation because q/u stays in a compact positive
interval and its square is bounded by a constant times the same
finite perturbation action. This supplies the stated entropy carrier.

The actual logarithmic source keeps `R/F` and the nonnegative jump
remainder. Dropping only that remainder gives R19. A height threshold
for this carrier is `log(H_F/m)`, exactly as recorded. A flip-rate
bound paid by R cannot simply be relabeled as one paid by R/F;
the candidate explicitly leaves that obligation in place.

## 5. Diagnostic and scope

The finite-state example has positive activity in one retained colour
and no height or colour failure. It correctly refutes only the
source-only inference `E A<=C P(failure)`; it is not a kinetic stable
counterexample or a counterexample to the full native two-anchor
problem. The two possible continuations identified by the note are
therefore accurate: prove a relative estimate for the literal receiver
loss, or make the genuine joint variational gate strict. Neither has
been supplied by upper occupation bounds alone.
