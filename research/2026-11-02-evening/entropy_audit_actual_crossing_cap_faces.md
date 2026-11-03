# Independent audit: actual crossing cap and physical stop faces

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `trace_actual_crossing_cap_and_stop_faces.md`, blob
`f12f07c511d091dff87b433d7fb011262642ec0a`.
Outcome: **NO_GAP_FOUND** in ACS1--5 under the explicitly inherited
WCP scope. The auditor read `rank_universal_weighted_crossing_pressure.md`
in full to verify the exact inputs used by this extension.

## WCP interface and actual chronological cap

WCP1 explicitly includes the original full-tail law for
`1<p<sigma`, `sigma>1`, with bounded initial data. Its WCP7 is a
uniform Lp bound on the full critical tube, and WCP10 is a uniform
positive-power small-gap estimate. At a fixed continuous velocity-gap
cutoff, WCP11 gives pathwise convergence to finitely many transverse
crossings; uniform integrability upgrades this to L1 convergence.
The low-gap estimate, followed by Fatou on the crossing side, removes
the cutoff in L1. On the full closed buffered interval the deterministic
endpoints cause no extra atom almost surely, because the independent
spatial marginals are nonatomic there. This verifies ACS2.1 and hence
the p-moment and polynomial retained-mass tail in ACS2.2.

The weighted meeting clock is adapted and cadlag. Its finite total
mass makes the countable crossing sum a finite atomic measure in time;
membership of a transverse meeting and its current velocity weight are
read from the pair history at that time. The no-meeting-jump conclusion
comes from the actual annular compensation argument in WCP4. The
original continuous U therefore agrees with its original martingale
at that phase and has no jump there.

The cap `min(A,K)` can retain a fraction of the last crossing atom.
Inverse-level optional sampling integrates that posttime value over
every retained level, and therefore gives ACS3.2 with the exact factor
`K/2`. It does not require the clock to be continuous. The event that a
given level has been reached by T is known at its first hitting time;
optional sampling is used on that event, followed by Tonelli. The
original L1 terminal fidelity includes the profile's overshoot, as stated.

The cap is pointwise dominated by the canonical weighted crossing
measure, and its mass deficit is exactly one half the expected
overshoot `(A_T-K)_+`. Continuous CDF pushforward preserves positivity,
mass and the marked error. No assertion about a normal chart current
is hidden in that measure pushforward.

## True physical stop balance and the two remaining interfaces

The cap-hitting time, a velocity exit, and their bounded minimum are
genuine pair stopping times. The first particle remains an original
martingale in the enlarged independent-pair filtration. Dynkin's
formula for a compact smooth kinetic test therefore has exactly the
original generator and the actual poststop state at its endpoint.
The original martingale's terminal L1 bound also pays that actual
endpoint. These statements do not condition on survival or normalize
the stopped population into a new martingale law.

ACS5.A correctly distinguishes a stopped pair from a stopped marginal.
The marginal's history-survival weight, when paired with the Hessian
of the old total potential, is multiplied by a fresh old particle.
It is not the old pair's chronological cap. Thus a bound on the latter
clock cannot be transferred to that Hessian product without an explicit
conditional-clock or fresh-partner calculation. Even resolving the
quadratic product does not remove EMD's separate linear-gap term.

ACS5.B is exact. In its local calibration,

`A_epsilon(t)=G(t/epsilon)-G(-1/epsilon)`,

and stopping at the fixed level theta0 produces

`t_epsilon=epsilon G^(-1)(theta0+G(-1/epsilon))->0`.

The retained pressure is precisely theta0, whereas the stopped physical
occupation and endpoint converge to the same objects for every
`0<theta0<1`. The corresponding local change of variables at a genuine
transverse crossing gives total atom `|w|` and the same allocation
phenomenon. This is a geometric calibration of the nonlinear limit;
it is not claimed to be an actual stable-row counterexample.

The extension therefore supplies an actual canonical pressure cap and
its true physical endpoint balance. It does not identify the cap with
the Hessian pressure of the stopped marginal, determine a partial
pressure atom from the ordinary endpoint, pay inverse gaps, or close
the target theorem. The remaining distinctions in ACS5 are substantive
and accurately retained.
