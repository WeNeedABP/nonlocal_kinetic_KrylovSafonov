# Audit of the full linear-crossing time modulus

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact audited source: `carrier_packing_linear_crossing_time_modulus.md`,
blob `b6cdffac7110803c6e991539f6a579ce0e79cc2d`.
Verdict: PASS in its stated scalar near-constant row class.

I read its supporting NPT and AAP proofs and the LPC/PRC7 meeting
interfaces. NPT supplies a fixed untruncated power 1-a below one;
AAP supplies the positive powers and their growth/optional estimates.
No extra global first velocity moment is needed.

At a first retained visit with c<=|Y|<=B, the positive angular potential
has conditional future expectation at most C_q(1+B^q). Its spatial
growth exponent q/(1+sigma) is smaller than q, so integration of the
relative velocity over the remaining fixed horizon is paid by the
same B^q bound. The local-floor large-mark error is constant for this
fixed q. The test uses the summed relative row; it does not bound
the individual velocities separately.

The first-hit event inclusion is exact. If |Y_(t0)|>2B, reaching the
patch requires a relative increment of size at least B. If initially
|Y_(t0)|<=2B and that maximal-increment event fails, all speeds up to
the hit are bounded by 3B, so |D_(t0)|<=3Bh. Buffered PTC and the
conditional upper-row maximal estimate therefore give LTM5. LPC
excludes jumps at a fixed spatial level and tangencies; with the
closed retained speed range and c>0 this also pays the attained
first-hit stopping convention. One can separate orientations and
then pass c down to zero.

The tower estimate at that stopping source yields LTM6. The second
term C B^(q-sigma)h is absorbed by B^(q+beta)h^beta because B>=1,
q<sigma, and h<=1. Fixed-level estimates are applied separately to
the levels in the convolution support; the constants are uniform
on a larger fixed compact level set. No simultaneous all-level
polarity assertion is required for this coarea step.

Interpolation on the measure eta_delta(D)dt dP uses weights
q/(a+q), a/(a+q), producing exactly
B^[a(q+beta)/(a+q)] h^[beta a/(a+q)]. The untruncated positive-power
bound pays the remaining tail by B^(-q). Equating the exponents
gives kappa=beta a/(q^2+2aq+a beta), and theta=kappa q, as stated.

Outgoing-segment Fatou counts one unit at every transverse crossing.
LPC identifies these with all fixed-level meetings; deterministic
interval endpoints have zero meeting probability by PTC. PRC7's
conditional BV representation then gives the stated expected rank
variation bound. All uses of actual meeting times retain the already
proved representative and stopping conventions.

There is a quantitative improvement by choosing different positive
powers for the bounded-speed patch and its tail. It is proved in
`direct_linear_crossing_two_exponent_gain.md`; it does not invalidate
any claim in the source. Neither version supplies domination by
ordinary spacetime occupation or resolves the unrestricted target.
