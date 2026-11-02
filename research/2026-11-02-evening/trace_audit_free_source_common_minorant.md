# Independent audit of the common free-source minorant

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Source: `entropy_free_source_common_minorant.md`, final frozen blob
`ee66a906a68eb65d12fa3de8e548b38e25aa2fb1`.
Verdict: **NO_GAP_FOUND in FCM1--7.** FCM1--6 were first audited
at `9159df613c7240d9859af02c64aac94d795b8240` and are unchanged.

The actual even annular channel is obtained by legitimate thinning under
the full stable lower row. Ordinary compensation is first applied with
the initially measurable label and the predictable marked birth/output
test. Only after obtaining that nonnegative compensated integral does the
proof restrict to the future compact-path event. This is a measure lower
bound, not an illicit use of a future event inside compensation. In
particular no large actual source jump is claimed to occur on a path
that remains velocity-bounded after that jump.

On each retained path and each designated postvelocity v, X_s-sv is a
strictly decreasing absolutely continuous function. Its speed is between
v_*-R and 2v_*+R. The initial and final bounds give exactly the claimed
common output interval. The annular jump density and the inverse-speed
Jacobian therefore yield the coefficient lambda(2v_*+R)^(-2-sigma).
Integrating over velocities and good paths gives the common measure and
its unnormalized mass, with no omitted rare-event factor.

Since that output minorant is dominated by each ACTUAL colored birth
measure, its Radon--Nikodym derivative evaluated at the output selects a
bounded actual birth submeasure. Disintegration over the common output
then couples actual births with the same postvelocity and the precise
free-characteristic position/time relation. No actual future path coupling
is needed for this step.

FCM6 correctly retains the JOINT marked compact-position submeasure before
disintegration. Restricting only the output would not have guaranteed the
compact birth positions used later. The interval
[-Tv_*/2,-2M] has length at least Tv_*/4 when Tv_*>=8M and is swept by every
retained path. The resulting mass is at least c p lambda T v_*^-sigma.
The compact birth positions then give |t_1-t_0|<=2M/v_* for each paired
birth. All these statements retain the fixed physical birth window.

The final profile comparison is the triangle inequality integrated against
the actual common birth mass. FCM itself correctly treated the sharp
free-characteristic modulus as a separate premise. The companion note
`trace_sharp_characteristic_birth_modulus.md` now proves it on these actual
birth supports from exact U martingality and conditional stable increments,
including the common-null-set step for random paired later times.

The asymptotic caveat is correct: shrinking the original birth window loses
a coefficient of order T^(1+sigma)log(1/T), and the fixed-window improvement
has guaranteed coefficient of order v_*^-sigma log v_*. Both vanish in
their respective limits. No contradiction with an arbitrary O(alpha)
source error follows without an additional quantitative balance. The note
does not substitute free overlap for actual future communication.

## Supplemental audit of the first-source cap, FCM7

The strict condition v_*>3R gives a=v_*-R>2R. A path whose entire velocity
range stays in [-R,R] cannot have a physical jump of size at least a;
its marked source count is therefore zero throughout. The predictable
first-source flag consequently equals one on every retained good path.
Compensating with that flag FIRST and only then restricting the resulting
nonnegative measure preserves the previously proved minorant exactly.
There is no new cap-probability loss and no future indicator inside the
actual compensation identity.

The first-event actual clock has total mass at most one. The optional
postvalue identity, or optional sampling of M_T against the retained-past
signed indicator 1_(tau<=T)sgn(M_tau-I), pays its entire absolute source
fidelity by E|M_T-I|. This includes the actual postjump phase and original
unclipped martingale; its clipped deficit and overshoot supply O(alpha).
The same joint birth-submeasure disintegration remains legal.

Together with BCM this yields FCM14 with a genuine O(alpha) upper bound
for this particular first-source fidelity. Its final quantitative warning
is still necessary: the guaranteed minorant-times-logarithmic-gain
coefficient tends to zero as v_* increases and has not been shown to exceed
the terminal-error constant. The cap pays an interface, not that inequality.
