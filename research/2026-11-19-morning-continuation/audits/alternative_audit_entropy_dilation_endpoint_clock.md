# Independent audit of the entropy-dilation endpoint obstruction

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: EDO32 version 1, with its explicit endpoint-normalization
clarification, `../notes/root_entropy_dilation_endpoint_clock_obstruction.md`,
exact Git blob `217a770edfc356f8b13019f0456641bc1760038e`.

Verdict: **NO_GAP_FOUND** in the general entropy lemma, generic
bounded-weight coefficient constraint, true observer tail bound,
and the stated radial-noise certificate comparison. The complete
source was read; the final normalization paragraph was read after
its insertion. ETO and ERK were independently audited here, and
the complete earlier DTC source was reread for this comparison.

## 1. Normalized endpoint and dilation flow

The physical identity is
`B_hK_h=partial_hK_h-z_v.grad_(z_x)K_h`. In normalized coordinates,
the pushed-forward endpoint multiplier is exactly
`b_observer*c^(-sigma)*exp(-|w|)`. The common radial scale c cancels
from the shear. Thus the claimed normalized variable is

    J=-tr C-Cz.grad log p,
    C(x,v)=((1+1/sigma)x+v,v/sigma).

The final clarification correctly distinguishes this endpoint
normalization from applying the unscaled physical generator
directly to p, and distinguishes the eigenvalue `b=1/sigma` from
the observer amplitude. No change of sign or time orientation is
hidden in the formula.

Writing `a=1+1/sigma`, the matrix exponential has

    v_t=e^(t/sigma)v_0,
    x_t=e^(at)x_0+(e^(at)-e^(t/sigma))v_0.

In particular `x_t+v_t=e^(at)(x_0+v_0)` exactly in every dimension.

## 2. Entropy derivative and the contradiction

For smooth compactly supported rho_0, its dilation rho_t has
compact support at each finite t. Since p is positive and smooth,
the relative entropy is finite and differentiable there. The
differential entropy of rho_t changes by `-tr C`, and differentiation
of its log-p term along the flow yields exactly

    H'(t)=int rho_t J.

Assuming `int p exp(zeta J_+)<infinity`, the Gibbs inequality with
J bounds this derivative by `(H+log M_J)/zeta`; using J_+ only
enlarges the normalizing integral. There is no assumption that J
itself is nonnegative. Gronwall gives an upper growth rate
`exp(t/zeta)`.

The separate actual exponential norm moment of p yields the lower
entropy bound `eta int|z|rho_t-log M_p`. Choosing rho_0 supported
where `|x+v|>=c_0` makes this grow at least as `c exp(at)-C`.
Thus `1/zeta<a` is impossible. This proves EDO3 without any saddle
asymptotics, tail differentiability argument, or claim that the
dilated compact density is an actual physical population.

## 3. The generic logarithmic coefficient implication

For a proposed inequality valid for ALL bounded weights, choose
the indicator of `{J>R}`. Its left side is at least R times its
mass B. For gamma>0 the claimed bound therefore forces
`B<=C'' exp(-R/gamma)`. The tail integral formula then gives a
finite positive exponential moment of J_+ at every
`zeta<1/gamma`. If gamma<a, there is such a zeta above 1/a,
contradicting the entropy result. For gamma=0, the same indicator
test makes J essentially bounded above and gives an immediate
contradiction. The O(B) term only changes the fixed prefactor.

This checks the necessary coefficient `gamma>=a`. The scope is
generic bounded output/noise weights. The source does not assert
that all indicator weights are genuine optimized native Brier
losses, nor that the same lower coefficient is forced after adding
a correlated original receiving reserve.

## 4. The actual exponential tail lower bound

The late-age portion of the TRUE normalized Levy measure assigns
the selected annulus/cone a mass at least
`c R^(-sigma)exp(-C R)`. All marks with velocity norm greater
than one have finite total intensity. Requiring exactly one mark
in the selected set and no other large mark has probability that
intensity times one fixed positive Poisson factor.

The remaining compensated small-mark component is independent,
symmetric, and has finite second moment. For large R it has norm
at most R with probability at least one half. The selected phase
jump has norm at least 3R, so the total norm exceeds R. The
polynomial prefactor is absorbed into an enlarged exponential
constant. The upper bound follows from the already proved
exponential norm moment. This establishes EDO9 with the actual
full observer, including its infinite small-mark activity.

## 5. The Osgood comparison rejects only its declared certificate

For the ideal scalar age inequality, the logarithm of the risk
obeys the linear equation with coefficient gamma/h. Its propagated
lower floor has negative logarithm of order `h_f^(-gamma)` at a
fixed positive coarse horizon and fixed positive coarse risk.

The stated sharp-modulus fine proof retains a normalized radial
noise ball. Its uniform kinetic-diameter constraint gives at least
`R_f<=C h_f^(-1/sigma)`; retaining the actual decision gap only
decreases the allowed radius. The genuine discarded-noise
probability has negative logarithm at most `C R_f+C` by EDO9.
Since `gamma>=1+1/sigma`, its ratio to the propagated Osgood
negative-log scale tends to zero. This is the strict kinetic power
gap in EDO12, including at the smallest forced coefficient.

Enlarging a testing exponent does not remove the additive radial
noise probability in THIS diameter/cutoff certificate. The ordinary
fixed-parameter power fine faces are therefore insufficient. A
different argument that prices the actual optimized loss on far
outputs, retains a positive source reserve, or changes the coarse
horizon/family must supply its own complete parameter comparison;
it is not ruled out here.

In particular EDO9 is NOT a lower bound on the actual optimized
risk. It is a lower bound on the probability term used by the
declared fine upper estimate. No target counterexample or
obstruction to the complete native current follows. The note
retains exactly this distinction.
