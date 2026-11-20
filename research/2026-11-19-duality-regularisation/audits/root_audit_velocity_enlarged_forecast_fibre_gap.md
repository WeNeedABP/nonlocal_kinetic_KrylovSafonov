# Independent audit: velocity-enlarged barriers and forecast fibres

Date: 2026-11-19. Auditor: `/root`.

Reviewed source: `../notes/mollification_velocity_enlarged_barriers_forecast_fibre_gap.md`, Git blob `ee167dae433c3a9e5faa803e038b65f3ae69fb4b`. The complete source and its complete small-floor input, `../notes/root_small_floor_barriers_and_two_colour_contact_compactness.md`, blob `dbcd04ebd430f3ff726be9009ba895f32bc24c99`, were read. The latter's original native sharp-profile and approximation hypotheses are retained, not reproved here.

Verdict: **NO GAP FOUND in V1–V13 with the source conventions stated below.** This is an auxiliary theorem for the explicitly specialized pure-spatial anchor pair. It supplies neither a reduction of an arbitrary native pair to that geometry nor a strict communication/source inequality.

## Full-tail source scaling and exact births

The identity `D_L J_a w=J_(a/L)(Lw)` is exact. The stable measure changes by `L^sigma`, so applying the original full paired-integral estimate with coefficient `a/L` proves V3 for every mark, including its large tail. The material derivative is `(Lv).grad_x B_1/L`, proving V4. The future-prediction test uses coefficients `a=t-r`, which remain in a fixed bounded strip; its complete original jump generator therefore gives V5 with source `C_delta L^sigma`. Dividing the barrier and comparison corrections by the original alpha gives V7. This is a structural upper bound with L fixed, not a vanishing source.

For anchors `(0,0)` and `(e,0)`, both opposite radii remain exactly one. Thus the zero own births in V6 really are preserved. This verification would fail for unequal anchor velocities, as Section 4 explicitly acknowledges.

## Uniform finite-alpha geometric separation

Writing `M=max(R0,R1)`, the velocity difference is at most `2M/L`. The position difference is at most `eta+2 C_f M/L`. The triangle inequality for the concave spatial power, followed by `M^(1/q)<=max(1,M)`, gives V8 with the displayed epsilon. There is no hidden compactness assumption on the two points.

The original unit same-time modulus gives `U(z0)-U(z1)>=-D^alpha`, so substitution into V6 has exactly the sign in V9. For M at least one, the larger enlarged barrier is exactly `M^alpha`; the second is bounded below by `exp(-c_delta alpha)`. For M below one both floor bounds apply. These two cases give V10, with at most `2 c_delta` after division by alpha. In particular the proof never expands an unbounded radius in alpha. The lower limit as alpha decreases is `log(1/epsilon)-2 c_delta` for fixed geometric parameters. The order L, eta, then alpha is legitimate.

## Compactness and the contact equation

On a bounded forecast strip, the original radius divided by `|v|` tends to one and the enlarged radius divided by `|v|` tends to L. At fixed positive alpha, their power difference is coercive. For uniform small-alpha low contacts, choose fixed `a_L>b_L>1` below/above those respective asymptotic ratios. Since

    (a_L^alpha-b_L^alpha)/alpha
      =integral_(log b_L)^(log a_L) exp(alpha u) du
      >=log(a_L/b_L),

V13 is uniform in alpha and valid for `|v|>=1`. Hence every strict contact below a height smaller than `log L` by a fixed margin lies in a common finite velocity compact. Existence of an opposite-colour witness is unnecessary for this specialized one-colour conclusion.

For precision, the forecast contact equation must retain its genuine transport term. If `c=c(t)` and `Y=x+c(t)v`, its drift at a contact is `(1+c'(t))v_contact`. It vanishes for the terminal forecast `c(t)=S-t`. For a fixed c, or another bounded smooth c, it must be included rather than silently set to zero. The source text only asserts literal contact comparison and does not display a contrary zero-drift equation. With this convention the receiver `(Y,v)->(Y+cw,v+w)` leaves the original x unchanged, and simultaneous translation of Y and the Moreau centre preserves their quadratic penalty. The fixed-stage receiver comparison is therefore the correct one.

## Scope

The gap is logarithmic in L while its certified normalized source grows as `L^sigma`. The note correctly retains that mismatch, the original full receiving tail, and the fixed-L, fixed-alpha, then classical-index limit. This audit does not certify that either a small physical horizon or a large enlargement closes a source/communication gate.
