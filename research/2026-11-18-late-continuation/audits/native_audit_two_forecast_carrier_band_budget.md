# Independent audit of the two-forecast carrier and band budget

Date: 2026-11-18 UTC. Auditor: /root/native_current.
Identifier: TFL31-A1.
Audited source: communication_two_forecast_carrier_and_band_budget.md,
TFL31 version 1, exact Git blob
f4dd801229fd12c6e00e8c2b0729173a2896617a.

**Verdict: NO_GAP_FOUND in the new conditional carrier implication,
the stated disjoint-envelope architecture restriction, or the
pointwise receiving-line obstruction.** No actual law carrying both
codes, no universal impossibility theorem for joint constructions,
and no target counterexample is established.

## 1. Exact coordinate elimination

For the two distinct foci,

    F_j=t+(a_j-x)/v=(a_j-A)/v,  A=x-tv.

Consequently F_2-F_1=(a_2-a_1)/v, so the displayed inverse for v
and A is correct on every compact velocity band bounded away from
zero. At a fixed physical sender the two coordinates are constrained
by a one-parameter line under velocity increments; they are not
independent receiving variables.

Multiplying F_1 by a_2-x and subtracting (a_1-x)F_2 gives
(a_2-a_1)t. This proves TFL5 with its signs.

If the same nonzero ordinary occupation submeasure satisfies both
carrier restrictions, its spacetime projection is carried by the
image of E_1 times E_2 times a bounded x interval under this
formula. The map is Lipschitz on bounded pieces. The standard
countable upper-box characterization of packing dimension gives

    dim_P(E_1 x E_2 x interval)
       <=dim_P E_1+dim_P E_2+1.

A countable compact exhaustion covers an unbounded physical strip.
The stated strict dimension inequality makes every image Lebesgue
null in the two-dimensional (t,x) plane. Borel measurability of
E_j is enough: the image is analytic and has a Borel null envelope.

The same-law, same-ordinary-clock hypotheses are indispensable and
are explicitly retained. Combining two different engineered laws
would not prove the premise.

## 2. Logarithmic mark accounting

I checked the original LVC29 source at exact blob
c95a619e834cacec42042ac15f4505fac8e18587, including its negative
curvature annuli, other-scale costs, and its separate digit count.

For one code, the enclosing interval has logarithmic length

    log[(C_* r v^2/|a_j-x|)
             /(c_* f_j r v^2/|a_j-x|)]
       =c_j log A+log(C_*/c_*).

At one fixed sender away from both foci, its geometrical multiplier
and phase offset shift all intervals by a fixed logarithmic amount.
There is one interval per period log A. Counting their total
length in N periods and discarding the bounded end pieces proves
TFL9 if the ENTIRE envelopes of both families are disjoint.
No probabilistic independence is used or needed.

This is precisely the stipulated sufficient architecture for
respecting the coefficient upper bound. The calculation does not
apply to overlapping envelopes whose actual perturbations might
be combined through a new joint rule.

The certified digit-dimension conclusion should be read for the
explicit inherited separate alphabet bound, for example the safe
scalar choice ceil(6 f_j A+4). This number is at least f_j A,
so its zero-bad-digit exponent is at least 1-c_j. Allowing a
positive bad-digit fraction only enlarges that certificate.
Together with c_1+c_2<=1 this proves that these certificates cannot
verify a dimension sum below one.

The bare statement L_j>=floor(f_j A), by itself, would not justify
the exact inequality at the boundary because of rounding. TFL
supplies the larger explicit LVC counting choice before drawing
its conclusion, which resolves that issue. It is a limitation of
the stated upper-bound proof, not a lower bound on the actual
carrier dimension. Extra joint restrictions could still improve
the dimension, and the note correctly leaves them open.

The finite irregular-band statement is also correctly limited to
literal logarithmic length accounting. No unproved conclusion
about a general adaptive nested schedule is imported.

## 3. Receiving-line resonance

At the midpoint of the two foci, F_1+F_2=2t. If 2t/r is a half
integer modulo one, the triangle inequality for distance to the
integer lattice gives

    dist(F_1/r,Z)+dist(F_2/r,Z)>=1/2

for every nonzero receiving velocity. Thus at least one distance
is at least one quarter. For a sufficiently narrow fixed
mollification of dist(.,Z)^p, the sum of the two test values has
a strictly positive lower bound c_p independent of that width.

At fixed (t,x), writing s=(a_2-a_1)/(2rv) makes the summed test
periodic in s. For any genuine interval 0<m<M<infinity and
sufficiently small r, its image contains a full period. There
is therefore a velocity in that interval attaining the global
minimum over all nonzero receiving velocities. The isolated
receiver v=0 may be assigned a value above the same minimum.
It has zero stable mark measure and causes no small-mark
regularity issue at the chosen strictly positive sender.

The test is bounded globally and smooth near that sender.
Its original full stable generator is finite there; every
paired second difference is nonnegative because the sender
is a global velocity minimum. Hence L_q Psi>=0 for every
positive row. The transport derivative is exactly zero,
since both forecasts satisfy T F_j=0. Summing the two proposed
uniform drift inequalities would instead give a strictly
negative value when 2delta<kappa c_p. This proves the asserted
pointwise incompatibility.

The conclusion is appropriately local in the source geometry.
The midpoint may have zero ordinary occupation, and a joint
construction could try to remove resonant strips or use another
Lyapunov function. The note does not infer a global occupation
obstruction from this one-source minimum argument.

## 4. Scope of the audit and remaining construction problem

The three new claims in Sections 2--4 reconstruct without a gap.
The source catalogue in Section 5 is used to delimit older
results, not as a hidden proof of a new joint law; this audit
does not reprove every older multifocal theorem.

A successful adverse construction would still need one actual
bounded even row, a full ordinary-time common carrier, and a
receiving-compatible joint attraction mechanism. The disjoint
separate-code count and the independent scalar source estimates
do not provide these. Conversely the audited calculation does
not rule out every such construction. The original native
mathematical target remains unresolved.

