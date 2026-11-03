# Independent audit: linear reference Kato equals bounded action

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND.** The complete target is
`communication_linear_kato_equals_bounded_action.md`,
`1065865cfd114e23a1a984cd6caf46db8de1d2f4` (LKB).

For each calendar time and each realization of the deterministic
additive-reference noise, the phase map is affine with determinant
one. Its inverse is free streaming plus a random translation
whose velocity and integrated-position components tend to zero
in probability uniformly over a compact range of calendar times.
The stable upper row supplies this tightness without a first
velocity moment. The noise law may depend on calendar time but
not on incoming phase, so the determinant argument remains exact.

After also shifting time, the spacetime operator preserves
Lebesgue measure. Its adjoint converges strongly in `L1` on a
compact smooth test: free streaming and time translation are
continuous there, and the random translation error is uniformly
small on the small-translation event and bounded by twice the
test norm on its complement. For an interior domain the test
has a fixed time margin, so no uncontrolled boundary term enters.

For a merely measurable nonnegative action density, first use
`b_N=min(b,N)`. The uniform-in-start linear potential bound,
integrated against a nonnegative compact test, bounds the
averaged adjoint pairing by `B int phi`. Its difference from
`int b_N phi` is at most

    (N/u) int_0^u ||P_r^*phi-phi||_1 dr -> 0.

Hence `b_N<=B` almost everywhere for every `N`, and monotone
passage gives `b<=B` with the SAME constant. There was no
unpaid local-integrability assumption on `b`. Replacing the
linear bound by `B u^theta`, `theta>1`, makes the limiting
right side zero and forces `b=0` almost everywhere.

Conversely, positive-time additive phase laws are absolutely
continuous. A spacetime null set therefore has zero occupation
from every permitted start, by time/phase Fubini; its value at
the single initial time does not matter. Thus `b<=B` almost
everywhere gives the stated linear potential bound with the
same constant and the existing representative convention.

Accordingly EHT's linear reference-Kato wording is an equivalent
formulation of the uniform essential action-density class. It
must not be advertised as a strictly broader endpoint class.
The positive sublinear power-Kato classes and their endpoint
counterfamilies remain genuinely broader. Uniformity over every
starting phase and time is indispensable; no such conclusion
is drawn from a bound under one already chosen actual law.
