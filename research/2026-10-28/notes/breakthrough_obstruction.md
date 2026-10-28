# Adversarial investigation of unrestricted projected occupation

27 October 2026. 

## Outcome and scope

I found neither an admissible counterexample to uniform projected occupation nor a proof of the unrestricted estimate. In particular, none of the forward concentration constructions inspected below disproves backward Hölder regularity. The strongest actual counterexamples in the notes concern terminal marginals or fixed-clock overlap of cone-killed laws, whereas the intended projected occupation estimate integrates over a positive time interval.

The proposed unrestricted assertion is, for a fixed `0 < sigma < 2`,

$$

 \sup_{\epsilon,k,z_0}\mathbb E_{z_0}
 \int_0^{T\wedge\tau}1_E(t,X_t)\,dt
 \le \Omega(|E|),\qquad \Omega(q)\longrightarrow0,

$$

with exact transport `dX=V dt`, centered even jump kernels comparable with `|w|^{-d-sigma}`, constant coefficient below the microscopic cutoff, bounded normalized comparison stops, and all deterministic starts. Mixtures of those starts obey the same estimate if it holds. A putative failure must use genuinely coupled time-position dependence and cannot merely transplant a final-time concentration result.

All repository reads were read-only. Sources below were fetched at commit `433ec0b23e0a38760bbd57f5706912891cf84a43`, or, for the last stationary-profile check, `055480d0f65a62d408e1dc4648bffb9277e7092a`. Exact copies have prefix `work/bo_` in this workspace. The listed claims were reconstructed from the text, but this investigation is not formal verification.

## 1. The low-variance interface is a genuine quantitative reduction

In spatial dimension one, let `m,j,q` denote the zeroth, first, and second velocity moments of a positive killed occupation law, with `|v| <= R` before killing. The bounded-test weak equations have the form

$$

 \partial_t m+\partial_x j=g_0,
 \qquad \partial_tj+\partial_xq=g_1,

$$

where the total variations of `g_0,g_1` are bounded uniformly. One must use smooth bounded velocity tests equal to `1,v` in the stopped velocity range: this avoids assuming moments of a potentially heavy-tailed exit overshoot.

The interaction identity in `moment_interaction.md` gives, after nonnegative convolution,

$$

 \int(m_\eta q_\eta-j_\eta^2)\,dt\,dx\le C_I.

$$

Write the conditional mean and variance as

$$

 u=\frac{dj}{dm},\qquad
 \mathcal V=\frac{dq}{dm}-u^2.

$$

Two applications of Cauchy--Schwarz imply

$$

 ((\sqrt{\mathcal V}\,m)*\rho_\eta)^2
 \le m_\eta q_\eta-j_\eta^2.

$$

Consequently `sqrt(V) m` has an `L^2(dt dx)` density, of norm at most `sqrt(C_I)`. This yields the useful explicit estimate

$$

 \boxed{
 m(E)\le \sqrt{C_I|E|/\delta}
       +m(E\cap\{\mathcal V<\delta\}),\qquad\delta>0.
 }

$$

Thus an unrestricted proof would follow from any uniform bound

$$

 m\{\mathcal V<\delta\}\le\Psi(\delta),
 \qquad\Psi(\delta)\to0,

$$

provided such a bound is valid after a harmless initial layer and with the same actual killed laws. More generally, it is enough to control the part of the low-variance region that lies in small projected sets. A total low-variance estimate may be stronger than necessary.

For any weak limit whose killed equations and moment bounds pass to the limit, the singular projected component is monokinetic:

$$

 \mu(dt,dx,dv)=m(dt,dx)\,\delta_{u(t,x)}(dv)
 \quad\text{on }m_{\rm sing}.

$$

This is a reduction, not a contradiction. The center `u(t,x)` is only measurable with respect to the possibly singular marginal. It is not known to be a classical Burgers field, to satisfy a one-sided spatial derivative bound, or to have a sufficiently regular graph for a chain rule.

The smooth diagnostic pressure identity is

$$

 \partial_t p+\partial_x(up+c_3)+2p\,u_x=\mathcal A,
 \qquad p=m\mathcal V,
 \qquad\mathcal A\gtrsim\lambda a^{2-\sigma}m

$$

for jumps truncated at a fixed radius `a`. The compression term `2p u_x` and the third central-moment flux are uncontrolled. Positive local variance production does not by itself bound mass in low conditional variance. For the full law, large-jump and exit terms must also be retained.

## 2. Known concentration constructions do not yet produce projected concentration

### 2.1 A single focus has a uniform spacetime estimate

The actual finite-shell focusing construction uses the phase

$$

 \theta_t=X_t+(T_0-t)V_t\pmod P.

$$

It can concentrate the terminal spatial phase at `T_0`. Nevertheless, `spacetime_focus_probe.md` proves, for its prescribed independent uniform initial position and velocity mixture, the bound

$$

 \|\rho_t^x\|_\infty\le [P(T_0-t)]^{-1},\qquad t<T_0,

$$

and hence

$$

 \mathbb E\int_0^{T_0}1_E(t,X_t)\,dt
 \le \min\{T_0,2\sqrt{|E|/P}\}.

$$

The key variable `theta_t-(T_0-t)(V_t-V_0)` remains independent of the initial uniform velocity. This is a full-family result, uniform in the number and positions of the radial shells; it is not merely a heuristic that the focal time has measure zero.

An affine phase `b(t)X+a(t)V+d(t)` whose generator closes in that phase must satisfy

$$

 (a/b)'=-1

$$

where `b` is nonzero. It therefore has a single fixed focal time. A moving focal time introduces an extra transport term depending on `V`.

### 2.2 Fresh repeated foci have an incompatible time budget

For a fresh phase at frequency `n`, generating a fixed non-Haar bias requires operational time at least a constant times `n^{-sigma}`. A physical focusing block of length `ell` supplies operational time of order `ell^{1+sigma}`. Thus

$$

 \ell\gtrsim n^{-\sigma/(1+\sigma)}.

$$

Its useful terminal aperture has duration at most a constant times `1/n`. For disjoint fresh blocks the total aperture occupation therefore tends to zero as the smallest frequency tends to infinity. The remaining possible escape is inherited microscopic correlation across coupled foci; the fresh-phase estimate does not cover it.

### 2.3 Independent multi-phase accumulation also fails in its stated class

`multifocus_probe.md` proves structural Fourier decay of the actual stopped projected occupation for every linear `(t,x)` phase in dimension one. In particular, two opposite velocity phases whose sum is a high-frequency pure spacetime phase cannot have independent non-Haar limiting laws with fixed nonzero corresponding Fourier coefficients.

For an exact dissociated Riesz-product projected density, this Fourier decay makes its amplitudes square summable and bounds its `L^2` norm. Thus a nondecaying independent product of phase biases cannot produce the required concentration.

Neither assertion implies unrestricted uniform integrability. Fourier-decaying singular measures exist, and a general feedback law need not have an exact dissociated product representation.

### 2.4 A position-independent velocity latch loses a rapidly written bit

`radial_relay_probe.md` gives scalar velocity total-variation coupling for a position-independent future velocity kernel. If a bit is written into nearby velocity states during a time `tau_w`, then a common position-independent latch lasting `tau_r` reduces its distinction at the scale

$$

 C(\tau_w/\tau_r)^{\gamma/\sigma}.

$$

This rules out a fast write followed by a much longer velocity-only read. It does not cover a read that continues to use spatially retained information.

`spatial_to_velocity_full_kernel_write_20261026b.md` shows that the fast write itself is real and is compatible with the original full kernel and a bounded classical predictor. Its static periodic read branch, however, has a compulsory Haar-reset channel at rate comparable with `rho^{-sigma}`. A nearly surely retained static branch therefore has a residence time much shorter than its high-accuracy write time. The conclusion is limited to branch residence, and does not rule out active correction using `X`.

## 3. Same-kernel terminal cone overlap is false; integrated overlap remains open

`kinetic_terminal_position_concentration_20261026b.md` constructs one full admissible kernel with cone-dependent shifted focusing phases. Launch one population in each of two separated velocity cones and kill each when it leaves its own cone. Both terminal masses are at least `1-C T`, but their maximal common terminal spatial submeasure tends to zero.

This is an actual obstruction to a proposed uniform **fixed-clock terminal overlap theorem for cone-killed receivers**, even when both receiver populations use the same original kernel. It must not be dismissed by saying that both populations solve the same equation.

The example does not disprove a time-integrated overlap estimate, an overlap statement allowing genuine communication through cone exits, or the backward Hölder target. A proof using receiver laws must specify exactly which of these objects it controls.

## 4. Jump emission and singular-current geometry do not presently close the gap

### 4.1 What the exact original renewal construction proves

`original_renewal_cone_emission_20261026b.md` reserves real finite-intensity reset marks from the original compensator. Each mark initiates a child segment of the same actual path, stopped after a fixed age or a cone exit. Its emitted occupation `eta_J` satisfies

$$

 \eta_J\ll\nu,

$$

where `nu` is the original projected occupation. Interior births give a quantitative positive lower bound on the **total mass** of emission in each cone.

This provides genuine positive-duration transverse curves, with no auxiliary process substitution. But two measures `eta_0,eta_1 << nu` can be mutually singular while each has positive total mass. There is no proved reverse domination, no proved positive common submeasure, and therefore no proved pair of independent Alberti representations of the same positive measure. A geometric renewal resolvent preserves the same one-way implication and does not repair it.

### 4.2 Collision sources can be boundary fluxes of other components

The positive collision-potential formula for `sigma>1` is exact, but its conjugation with transport produces a mixed term of the same kinetic order. It cannot be discarded as a lower-order source.

Likewise a jump out of a singular monokinetic component can create an absolutely continuous current whose boundary divergence is supported on that singular component. One may not take the singular part of the forward equation term by term and discard the incoming/outgoing flux. `singular_current_branch_probe_20261025.md` gives an explicit pressureless incoming-flow example illustrating this issue.

For finite polyhedral singular networks the relevant score divergence is supported on vertices, whereas occupation lies on edges; an absolutely continuous collision source cannot be supported there. But weak limits of vertex measures can become absolutely continuous with respect to limiting edge/Hessian measures. The finite-network argument is not a general chain rule for arbitrary singular currents.

### 4.3 Deterministic moving tubes are already ruled out

The terminal barrier `terminal_velocity_barrier.md`, blob `46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`, proves a terminal velocity-slab bound for the entire full kernel class, uniform in the deterministic center and direction. It also gives a quantitative occupation bound for a tube around **any deterministic Borel spatial path**, without differentiating the path. Hence countable families of fixed trajectories and a single moving thin tube cannot support a counterexample.

The remaining geometric possibility would have to be an uncountable, substantially fragmented family with a center correlated with the current position. Replacing the deterministic center in the terminal barrier by `u(t,X_t)` is invalid.

## 5. Stationary homogeneous counterexamples: what is excluded

The root asked whether a bounded degree-zero kinetic homogeneous stationary profile could refute the full all-order theorem at small `sigma` and fixed large contrast.

### 5.1 Classical continuous puncture profiles are excluded in every dimension

`stationary_profile_extension.md`, blob `9d28016b82da95f1b612aa1fa9eeccbca9e6bdc5`, proves the following. If `U` is bounded and continuous on punctured phase space, locally `C^1_X C^2_V` there, satisfies

$$

 V\cdot\nabla_XU\le\mathcal M^+U,

$$

and attains its global maximum away from the puncture, then it is constant. This is separately reconstructed in `stationary_profile_audit.md`, blob `db2077069dc64c070dae4886767cfd16285f28bf`; I read both complete texts.

For degree-zero homogeneity,

$$

 U(r^{1+\sigma}X,rV)=U(X,V),

$$

continuity on the compact anisotropic unit surface guarantees an attained global maximum. The attained-maximum theorem therefore excludes a nonconstant profile.

The argument is robust to the puncture. It uses the exact maximizing even kernel, finite cutoff processes, and two forced baseline jumps. Their terminal control matrix is invertible; the control skeleton can avoid the phase-space origin. After conditioning on the large proposal configuration, small accepted jumps remain a centered martingale with maximal second moment `O(rho^{2-sigma})`. This gives a fixed positive probability of reaching any chosen open sublevel set without visiting the puncture, contradicting the stopped maximum defect as the microscopic cutoff vanishes.

This uses no uniform smoothness in a sequence of profiles. Thus a proposed discontinuous angular limit cannot simply be declared covered: passing from smooth approximants to a useful continuous limit is precisely a missing compactness step. Conversely, presenting such a discontinuous candidate without an actual bounded-source classical approximation is not a counterexample under the original hypotheses.

### 5.2 Dimension one has the stronger stationary estimate

`stationary_holder.md`, blob `6284deb73f74ef832b40ac7e9d3773ce692776c7`, proves an arbitrary-contrast stationary Hölder estimate in dimension one for the whole radial kernel class and every `0<sigma<2`. Its key crossing/coarea argument treats fixed phase-space sets; its nonzero-velocity patch treats `x` as a signed parabolic clock. I read the full argument, including the tail induction.

Consequently a bounded stationary one-dimensional classical sequence with uniformly bounded source and norm cannot violate every positive Hölder exponent at fixed parameters. A genuinely time-dependent mechanism or a higher-dimensional stationary mechanism would be needed to bypass this restriction.

### 5.3 Existing exponent ceilings do not imply failure of every positive exponent

The radial logarithmic-plateau profile in `stationary_subcritical_growth_profile_20261027a.md`, blob `422f31fa0df72017524b771b3fd8ead71fa72006`, supplies profiles of exponent `beta` at contrast of order `1/beta`. This gives an upper ceiling of order `1/Gamma` on an admissible exponent at sufficiently large fixed contrast `Gamma`.

Its construction does not let `beta` tend to zero while holding `Gamma` fixed. At an angular or radial plateau near a maximum, the positive second-difference mass used to balance the negative mass is proportional to `beta`; maintaining the balance costs a contrast proportional to `1/beta`. Taking `beta=0` destroys that balance and yields an attained-maximum obstruction. No fixed-contrast zero-exponent counterexample follows.

## 6. A possible geometric escape that did not become a construction

A collection of velocity bins could, in principle, move through a thin Kakeya-type arrangement of tubes, retaining broad velocity support while its projected spacetime union has small area. This is a better adversarial test than repeatedly focusing all velocities at one point.

The scales do not currently close. A bin of width `b` remains coherent over a natural time `b^sigma`; the integrated small-noise spatial scale is `b^{1+sigma}`. Writing arbitrary tube offsets spread over a much larger spatial scale during that time would require changing the bin or a much longer preparation. A finite-shell focusing write controls an offset modulo its own microscopic period; many distinct velocity bins wind across that period during the read time and dephase. Overlapping long writes would have to preserve inherited correlations and respect the upper bound on the sum of shell amplitudes.

This is not a candidate counterexample. It only identifies one place a truly coupled construction would need an additional mechanism. Pure geometric fans with freely bendable curves are too weak a model: arbitrary curves can merge, while the actual process must preserve the centered jump compensator and both stable bounds at every state and scale.

## 7. Requirements for any claimed breakthrough

A successful unrestricted proof or counterexample should explicitly preserve the following constraints.

1. **The same actual law.** All receivers, insertions, or clocks must come from the original coefficient, or from one fixed admissible small-jump modification whose classical comparison error vanishes. A reference heat kernel or an invented velocity average cannot replace the actual law.
2. **Positive physical time.** A terminal concentration or fixed-clock disjointness result must be converted into occupation on a set of times of positive total length.
3. **Arbitrary projected sets.** Single tubes, linear phases, or finite unions with a complexity-dependent constant do not cover small-measure sets with arbitrarily many components.
4. **Conditional geometry.** Monokinetic singularity is only a measurable statement about a position-correlated center; deterministic-center barriers do not apply after conditioning on `X`.
5. **Original jump balance.** The lower stable floor and upper ellipticity bound must hold simultaneously across all active scales. Summing independent focusing controls can violate the upper bound.
6. **Fixed parameters.** A sequence whose ellipticity ratio tends to infinity does not refute a theorem with constants depending on that ratio.
7. **Classical approximation.** A discontinuous profile or measure solution is relevant to the original estimate only after the operator, source, global norm, tails, and approximation interface are all controlled.
8. **Direction of implication.** Failure of projected occupation, if eventually established, would refute that sufficient proof method. It would not automatically refute backward Hölder regularity.

The cleanest presently visible unresolved mathematical interface remains a quantitative exclusion of concentrating low-conditional-variance mass, or a same-clock common-component theorem for original-law cone emissions. Neither has been proved in this investigation.
