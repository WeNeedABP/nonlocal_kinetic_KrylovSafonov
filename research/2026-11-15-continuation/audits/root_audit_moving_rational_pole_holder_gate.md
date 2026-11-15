# Independent audit of arbitrary moving rational poles

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND in the stated proper class**.

Full source reviewed:
`../notes/alternate_moving_rational_poles_reduce_to_uniform_parabolic_velocity_control.md`,
Git blob `62f4b733dac915989f2589fe1b71aac48fe18b7a` (RMP v1).
The complete inherited XIH theorem and its independent interface audit
were also read, at blobs `94d5aba1342b871016686e06c4137afea11b685e`
and `c7f67091f5850bac927673bf26b7548d2c4cdea8`. This review uses
their explicitly recorded, separately audited reduction/NDF inputs;
it does not claim to reprove those historical arguments here.

The exact identity `partial_a z_a^k=(k/(2a))(z_a^(k+1)-z_a^(k-1))`
shows that the complete physical time derivative has angular degree
at most `m+1`, even with arbitrary pole speed. Thus interior physical
PDE nodes recover its norm without an estimate of `a'`. The exterior
extrapolation is applied to this time derivative at each fixed time;
its time-varying weights are not differentiated. Because `a(t)<=a_*`
and `m<=C_*a_*^(-r)<=C_*a(t)^(-r)`, the RVC all-order exponent
condition bounds the extrapolation error uniformly and proves `|A'|`.

The relative amplitude satisfies the actual variable-rate inequality
`D'<=-c[ma(t)]^(-sigma)D+CF`. Replacing the damping by its smaller
constant value `c[ma_*]^(-sigma)` is legitimate. It yields amplitude
`Ca_*^[sigma(1-r)]F` after time `1/4`, not the stronger instantaneous
pole bound that would be unjustified. Each individual positive C1
pole has a positive minimum, enough for the Dini/Lipschitz comparison;
no family-uniform minimum is used.

The angular tail estimate applied to `g_x` bounds the ACTUAL transport
forcing by `Cma(t)omega D<=Ca_*^[-r(1+sigma)]F`. At each fixed
original position, `g` is therefore a full-tail ordinary velocity
parabolic solution with this bounded source. Extending it constantly
in a dummy position variable puts it exactly in XIH's class. Fixed
time rescalings and a finite cover give its already Euclidean exponent
on the desired later strip. For example two original time windows
`[1/4,3/4]` and `[1/2,1]`, followed by continuity at their common
interior endpoint, cover `(1/2,1)` with structural constants. Source
null sets are handled first at almost every original position by
Fubini and then at every position by classical continuity.

Writing `beta=sigma(1-r)` and `gamma=r(1+sigma)`, interpolation
of this parabolic estimate with amplitude `a_*^beta` gives exponent
`alpha_par*beta/(beta+gamma)=alpha_par*sigma(1-r)/(sigma+r)`.
Spatial Bernstein and the frequency balance give the other exponent
`sigma(1-r)/(1+sigma)`. The Lipschitz tail `A(t)` is harmless.
If `ma_*` is not small, `a_*` is bounded below and both `m,omega`
are structurally bounded; the fixed-position parabolic argument then
works directly without needing a lower bound on the current pole.

RMP's stated exponent and uniformity are therefore supported. The
spatially constant tail, maximal-pole/frequency balance and subcritical
degree-growth assumptions remain essential to this version. The
original full-class question is not resolved by the result.
