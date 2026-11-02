# Independent audit of the decoupled-power crossing time modulus

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `direct_linear_crossing_two_exponent_gain.md`, blob
`42c193fc93d575425a48bc67af0a2310b0868687`.
Result: **NO_GAP_FOUND** in LTG1--3.

The patch and tail powers need not be the same. Interpolation on
the relative-speed patch uses only NPT's fixed power 1-a and the
chosen small positive 1+q. The high-speed tail can use a separate
fixed 1+q_* estimate. Equating the two resulting B powers gives
exactly LTG2, and its limit as q decreases to zero is LTG3.

For the endpoint refinement, the actual positive-power conditional
barrier cost is at most C(1+B^q)/q uniformly in small q. A single
larger sub-stable moment controls all the needed increment moments;
the spatial PTC exponent, row window and transport scale do not
change with q. Thus LTG4 retains just one factor 1/q. At q=a/L the
logarithm of the ratio of the patch power factor to B^beta h^beta
is bounded on 1<=B<=h^-1, exactly as calculated in LTG2. The remaining
constant is at most C_a L. Balancing with the fixed q_* tail gives
the stated exponent and logarithmic power, with B in that permitted
range for all sufficiently small h.

The outgoing-meeting and conditional rank-BV passages retain the
same fixed-level and buffered-strip scope. This is a stronger time
modulus, not absolute continuity in time and not velocity-fiber
source domination.
