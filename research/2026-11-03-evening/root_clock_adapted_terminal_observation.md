# A wider terminal observation pays receiving work on finite-mass clocks

Date: 2026-11-04. Author: `/root`.
Status: complete auxiliary estimate; independent reconstruction requested.
Abbreviation: CTO.

The minimal kinetic observation width is not mandatory for terminal-strip excision. A wider observation, still tending to zero, makes the receiving response uniformly small. This pays absolute entropy work and positive heat on any clock with a suitable first-moment bound, even when that clock has no time density or uniform-integrability estimate. It does not pay clock-weighted endpoint fidelity or an earlier buffered entropy excess.

## CTO1. Exact pointwise input

Use RHT at its independently audited version
`comm_heavy_tail_receiving_heat.md`, Git blob
`2a620c39ecd91345ead0f13eb348d7ab7b28df97`.
Its audit is `defect_audit_heavy_tail_receiving_heat.md`,
`bb9d24e1bc456dd569cba7cf7973e45d6e129f7e`.

Write `sigma=2s`, `q=1+sigma`. Fix a deterministic terminal time tau, a strip length `0<h<=1`, and an observation width ell. Let `b` be any terminal binary posterior, let `F=p_(beta,ell)*b`, with `0<beta<=sigma`, and let `u^a` be its backward continuation under one deterministic additive reference row. As in RHT,

    u^a(t,x,v)=(p_(beta,ell)*B_t)(x+(tau-t)v),
    0<=B_t<=1.

Assume both tagged observation masses are positive when delta=0 is used. This makes the correct and wrong convolutions strictly positive. For either bit i, any actual or specified even row k with the fixed upper stable bound, and `0<=delta<=1/2`, put

    D_(i,delta)(t,z)
      = |(phi_i^delta)'(u^a)(L_k-L_a)u^a|
                         + H_(i,delta)^k(t,z).

Here H is the full nonnegative logarithmic Bregman receiving heat. RHT15 gives, pointwise at every source where the row is specified,

    0 <= D_(i,delta)(t,z)
       <= C ((tau-t)/ell)^sigma Psi(|u^a(t,z)-i|)
       <= C (h/ell)^sigma,                    tau-h<=t<=tau,   (CTO1)

because `Psi(w)=w log(e/w)<=1` on `[0,1]`. Every receiving tail is already included in this estimate. Its constant is independent of the posterior, the label, the particular reference, and delta. This is the reason one can use a first moment here without a posterior-risk weight.

## CTO2. Arbitrary finite positive clock measure

Let `dA_h` be any finite positive random measure supported on `[tau-h,tau]`, on the same probability space. Write

    a_h=E A_h([tau-h,tau]) < infinity.

Then (CTO1) immediately gives

    E integral D_(I,delta)(t,Z_t) dA_h(t)
                         <= C (h/ell)^sigma a_h.               (CTO2)

This assertion is a pointwise integration inequality. It does not identify the random measure with a physical jump compensator, change the physical law, or assert a Dynkin identity on the clock. Consequently it does not require the clock to have a density, to be continuous, or even to be adapted. If an application uses pre-jump source states, use those source states on both sides; (CTO1) holds at them as well. Post-jump evaluation is a different observable but obeys the same pointwise estimate. No equality between the two observables is asserted.

The probability and clock are not normalized anew. If an application divides a selected cohort's clock by its mass, that division is part of `a_h` and must be paid in (CTO2).

## CTO3. A first-moment sufficient condition with vanishing width

Suppose

    h^sigma a_h -> 0 as h -> 0.                               (CTO3)

Define `x_h=h^q+h^sigma a_h` and, for any fixed `0<theta<1`, choose

    ell_h^sigma = x_h^theta.                                  (CTO4)

For sufficiently small h, `x_h<1`, so ell_h tends to zero and

    h^q/ell_h^sigma <= x_h^(1-theta) ->0,
    h^sigma a_h/ell_h^sigma <= x_h^(1-theta) ->0.               (CTO5)

The first inequality pays HOC's conditional-future comparison factor, which is `exp(C h^q/ell_h^sigma)`. The second pays both absolute work and positive heat on the clock:

    sup_(0<=delta<=1/2)
      E integral D_(I,delta) dA_h
                                  <= C x_h^(1-theta) ->0.      (CTO6)

Thus no uniform integrability of A_h is needed for this *receiving-response* conclusion. A deterministic upper bound for a_h can be substituted in (CTO4), so the width need not be fitted to an unobserved clock distribution.

Two useful fixed choices are explicit:

- If `a_h<=C_A`, take `ell_h=h^b`, with any fixed `0<b<1`. Then the receiving bound is `C C_A h^(sigma(1-b))` and the HOC exponent is `C h^(1+sigma(1-b))`.
- If `a_h<=C_A h^(-a)` for some `0<=a<sigma`, take `0<b<1-a/sigma` and `ell_h=h^b`. The receiving bound is `C C_A h^(sigma(1-b)-a)`, still tending to zero.

For example, bounded first clock moments and `ell_h=sqrt(h)` give the power `h^(sigma/2)`. The choice is wider than the minimal kinetic width `h^(q/sigma)`. It remains an approximate identity in the spatial variable.

Condition (CTO3) is only sufficient. Failure of that condition does not prove that an actual weighted receiving integral is large: the pointwise supremum in (CTO1) may be far from sharp.

## CTO4. Compatibility with posterior fidelity and the exact limit order

Now take the terminal posterior from the SAME actual original law, as in HOC/RHT. If its risk at width ell_h is r_h, then the first bound in (CTO5) ensures structural HOC comparison throughout the strip. Hence the unweighted stopping-birth error is at most `C r_h`, and the unweighted endpoint logarithmic entropy is at most

    C r_h log(e/r_h).                                         (CTO7)

GRB/UCT and HOC's Gaussian-to-heavy-tail comparison supply an INTEGRATED risk bound over the admissible deterministic terminal-time interval. To obtain r_h tending to zero from that input, first choose ell_h using a deterministic clock-mass bound UNIFORM over that terminal-time interval, and then select tau at that fixed width. The original-law or TSC-law scope and the admitted alpha logarithmic range remain unchanged. An arbitrary preassigned tau is not thereby known to have small risk. If the clock bound is available only at an already fixed tau, r_h tending to zero at that same tau is a separate premise of (CTO7). One must not fit the width to one tau and then reselect tau without retaining its clock bound.

At a fixed h, the risk need not tend to zero merely by sending alpha to zero. One first specifies the desired error and width/strip, and then takes alpha small enough. No population transfer is hidden in this choice.

In particular, a wider observation preserves the terminal confidence needed by the ordinary entropy argument. It only changes the relation between resolution and final physical strip length. For the power choices above, `log(1/ell_h)=b log(1/h)`, so the inherited logarithmic risk rate remains of the same order, with a changed structural constant when b is fixed.

## CTO5. The remaining clock and communication obligations

WPT and RHT6 bound a DIFFERENT quantity: the wrong-label probability or entropy weighted by a stopping-birth clock. In general `E[A_h L_h]` need not vanish when `E A_h` is bounded and `E L_h` tends to zero. CTO does not overturn that obstruction. It pays the receiving response by its additional small factor `(h/ell_h)^sigma`; a bare endpoint loss has no such factor.

Likewise, this note does not show that a proposed geometric clock has a finite first moment, that a normalized source cohort satisfies (CTO3), that an anticipatory measure is a valid physical compensator, or that a clock has positive communication mass. Those facts must be established in its own construction. When a first-moment bound is already available, the *extra weighted-clock integrability premise for final-strip receiving heat* can be avoided by the wider observation above.

The earlier FBC signed excess, the rough-profile source trace, and the unrestricted exact Holder problem remain unresolved. The present result is a paid improvement of the final-strip interface, not a proof of the full target.
