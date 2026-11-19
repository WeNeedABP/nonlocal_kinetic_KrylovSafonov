# Independent audit of PZG31: zero jump gap and disjoint true images

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/root_compatible_lift_zero_jump_gap_spatial_calibration.md`,
PZG31 version 1, exact blob
`2fde948636011d1e5e03565c8c0de1b18649c45e`.

Verdict: **NO_GAP_FOUND for the stated auxiliary calibration.**
Its original off-contact source fails, so it does not contradict
PJL source inheritance or provide a native counterexample.

Writing a=c-v and r=x-y, minimization of
`(r-s a)^2/(2delta)+b a^2` gives
`a=s r/(2b delta_s)`, with `delta_s=delta+s^2/(2b)`.
The minimized value is exactly `r^2/(2delta_s)`. Thus PZG1--2 have
the correct signs, and the envelope is independent of c. The fixed
time-strip bounds on delta_s allow the uniform CML well-localization
argument: the two genuine spatial images lie within O(1/M) of the
two disjoint well lattices.

Because the minimizing spatial problem is independent of c, the
candidate `(Y,V+w)` at center c+w is itself a global minimizer.
The complete receiving gap is therefore zero for EVERY w, including
at a chosen true endpoint of a tie. Both original and envelope
velocity second differences also vanish. In particular neither the
PJL jump gap nor its margin-selector curvature extension gives an
algebraic control of this spatial noncontact defect.

At a smooth branch, differentiating delta_s gives
`U_t=-s U_x^2/(2b)`. Since
`V=c-s U_x/(2b)` and `M F_i'(Y)=U_x`, the compatible material
identity is exactly `U_t+c U_x=V M F_i'(Y)`. The selected height
and compact-center source bounds are uniform in M, but depend on
the fixed geometric parameters and the center gate, as stated.

The chosen common constant-row stable center is a genuine process;
no Gaussian bridge identity or unstated large velocity moment is
assigned to it. Common center noise still does not make the actual
minimizing-position images intersect. Finally the original field
has zero velocity generator everywhere and material derivative
`M v F_i'(y)`, which violates a fixed upper source on a fixed compact
where this quantity is positive. The note preserves this decisive
failure of the native premise and correctly limits its conclusion
to the proposed algebraic substitution for the spatial gap.
