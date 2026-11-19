# Independent audit of GDC32: the original selector's logarithmic Dini cost

Date: 2026-11-19 UTC. Auditor: `/root/receiving`.
Audited source: [native_global_selector_logarithmic_dini_cost.md](../notes/native_global_selector_logarithmic_dini_cost.md).
Frozen source Git blob: `5e8c18538b2565a7d02e6f1447126a5ebef8e320`.
Verdict: **NO_GAP_FOUND** in the actual-law entropy refinement and its stated limitations.

## 1. Inputs read and exact selector

I read GDC32 in full, reread the complete UGL32 and FSR32 local sources, and fetched and read the complete EAD source at blob `c768eb6483a15983af4500de266b21f73296f129`. I checked that EAD's exact residual action is the critical weighted norm with min(1,|w|^sigma)nu(dw), rather than the unweighted jump-rate norm.

For sigma < kappa < 1, the selector uses the original full union-envelope row and the source-integrable regularizer min(|w|^kappa,1). The ellipticity interval and additive source constant are exactly those in FSR32. No low-height replacement of the row occurs in this note.

## 2. Capped radial integral and source payment

The global square-root metric Lipschitz estimate gives

|delta_w^2 U| <= 4 sqrt(U A_Q)|w| + 2 A_Q|w|^2

at every finite-height sender. On |w| <= 1 this yields the stated capped selector bound. Its radial square-Dini integral is exactly B^2/(2 beta) for B <= 1 and (log B + 1/2)/beta for B >= 1. In particular, keeping the cap changes the dependence on the large metric constant from a power to a logarithm.

The elementary bound L(u) <= 6 A_Q sqrt(1+u), with A_Q >= 1, proves GDC6. The full outer-mark contribution is finite and retained.

UGL's class-D conditional source supermartingale implies E U(t wedge tau) <= b_0 + a t. Since U is nonnegative, the stopped live log moment is bounded by the log moment at t wedge tau, and Jensen gives GDC8. Tonelli then proves GDC9 with no artificial height stop and no derivative norm of the original fields.

## 3. Actual marginal flux and entropy

The continuation from the literal honest exit state has midpoint row m. Its actual predictable intensity may remember the exit flag; this is explicitly retained.

Disintegration of the marked flux with respect to current phase produces a measurable even effective row in the same ellipticity interval. One can construct this on finite mark annuli and use the common bounded Radon–Nikodym density, or condition the predictable mark intensity directly in the observer formulas. Conditional Jensen proves GDC7. Since fixed deterministic times carry no jumps and occupation ignores jump times, predictable pre-jump phase versus fixed-time marginal phase creates no additional term.

EAD3–5 use the actual weak forward flux and its conditional moments. They do not require changing the process or asserting uniqueness for the effective phase-only row. Thus the full physical occupation conclusion applies to the original pasted law. The statement correctly concerns phase-time absolute continuity and integrability, without claiming every specified terminal marginal has a density or that two laws possess a common part.

The original upper-row maximal estimate supplies the initial and later spare moments, including literal exit overshoots, needed by EAD's lower entropy edge.

## 4. Conditional restart and intrinsic scaling

Conditioning on an event in the past of a stopping time, with a pointwise entrance-height bound H_0 on that event, preserves the conditional source estimate with entrance H_0. This uses optional sampling before conditioning; no inverse event-probability factor is introduced. The hypothesis is not future-selected, and a compact entrance gives the stated moment control.

I also checked the exact scale change directly. With u=r w, the rescaled residual norm is

integral_(|u|<r) |q(u)-m|^2 |u|^(-d)du
+ r^sigma integral_(|u|>=r) |q(u)-m|^2 |u|^(-d-sigma)du.

The second integral over r <= |u| < 1 is bounded by the original Dini integral because (r/|u|)^sigma <= 1; the remaining outer tail is bounded. This proves GDC12. The change of physical time then contributes the indispensable factor r^(-sigma). Small unnormalized action on a shrinking physical interval is therefore not a scale-invariant law comparison.

## 5. Parameter comparison and the shrinking-time calibration

The displayed compatible metric choices imply log A_Q <= C_sigma L + C log(2+H) + C_S by direct substitution. This is an upper bound for the chosen metric, not a uniform bound over arbitrary sharper metrics.

For separated unit-scale spatial anchors, |X_s-x_i-sv_i| <= T sup_(u<=T)|V_u-v_i| and the upper-row maximal inequality give the stated C T^(1+sigma) escape probability. Disjoint neighborhoods of the two free flights then bound any common terminal spatial submeasure by the sum of those escape probabilities. Keeping physical time in the occupation adds the further factor T. This validates the stated obstruction to comparing only the displayed O(T) retention certificate with small-time common mass; it is not a lower bound on the actual retention error.

Finally, the state-independent calibration has exact critical action of order sqrt(T_n), while the normalized velocity characteristic functions converge to those of the distinct a_1 stable law. Since characteristic functions are bounded tests and total variation is unchanged by dilation, same-horizon total variation cannot tend to zero. The calibration does not satisfy or purport to refute all native two-color constraints.

## 6. Scope

The gain is an unchanged-law square-Dini and occupation entropy bound with logarithmic metric dependence, honest exit continuation, and valid past-conditioned restarts. A communication lower bound or a signed native comparison still must defeat the same-horizon retention error. Neither entropy alone nor vanishing unnormalized action proves this.
