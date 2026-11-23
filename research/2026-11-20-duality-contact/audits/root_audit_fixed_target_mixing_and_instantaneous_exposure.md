# Independent audit of FLM35 and ISE35

20 November 2026. Reviewer: `/root`.

Exact sources reviewed completely:

* `notes/original_fixed_target_logarithmic_height_mixing_diagnostic.md`,
  `b51af45e9852a278198da386e6b73ecc7540491a`;
* `notes/original_three_well_instantaneous_source_and_kinetic_exposure.md`,
  `29f8aaa53fe9fd25192e58ce1e3ee3a2a0e7b9a4`.

**Verdict: NO_GAP_FOUND in the finite variational diagnostic and the
explicit instantaneous/positive-time calibration.** Neither is a
uniformly source-bounded native family or a target counterexample.
This is a written mathematical review, not formal verification.

## Fixed-target calculation

Subtracting kappa/8 from the target-one-half penalty gives exactly
`-kappa b(1-b)/2`. The point-atom competitor supplies the useful upper
bound at EVERY actual receiver, but the universal lower bound remains
`-kappa/8`. In a phase Moreau variant the additional q-q^r constant
depends on the phase curvature and the declared compact; it must not
be treated as uniform when the curvature a is itself increased.

The three-atom mean-zero constraint forces equal outer weights. Direct
differentiation of the quadratic cost gives
`beta_*=(1/2-(H+a delta^2/2)/kappa)_+`. Minimizing
`c log(1/delta)+a delta^2/2` gives delta=sqrt(c/a) when a>=c.
Thus kappa=a^theta with sigma/2<theta<1 gives vanishing phase variance
but beta tending to one half, while weighted own height grows like
log a. This disproves precisely the proposed inference from that
parameter window and the logarithmic gap alone to label fidelity.
It does not disprove an estimate using the missing dynamical source.

The three-point native modulus calculation is consistent in its stated
classical-first/alpha-small order. The harmonic union differs from the
smaller outer height by the factor W, which tends to one in that order.

## Instantaneous and transported calculation

The smooth profile in I1 is legitimate. Since
`min(1,s)<=s^beta` for 0<beta<=1, the amplitude in I2 gives I3
with unit constant at time zero. Direct differentiation gives DW=0
for the FULL transported profile, while at time zero it is independent
of velocity. Hence every original velocity increment, the raw source,
and the harmonic birth vanish there for EVERY admissible row.

For positive t the change of variables u=-tw/delta in the entire
stable integral gives exactly the factor `(t/delta)^sigma`, both
for the source and for the squared-increment birth. The normalization
is A_alpha/alpha for h0 and A_alpha^2/alpha for B_F. At y=0 all
receiver increments have the same nonnegative sign, so the lower
ellipticity floor gives the positive lower source even for a rough
row. Integrating t^sigma gives I11, and evaluating at T gives I13.

The calibration therefore demonstrates that the geometric obstruction
can be invisible to ALL instantaneous velocity source tests, but
cannot persist with a fixed normalized source on a positive time strip.
The note correctly distinguishes its deterministic source-line
calculation from an estimate sampled by an actual kinetic occupation.

## Remaining use

The unresolved estimate is a comparable exposure on the evolving
genuine contact/source carrier. The fixed-target algebra, zero initial
birth, or deterministic line integral does not supply it. Any proposed
closure must retain this carrier and the source-time interval.

