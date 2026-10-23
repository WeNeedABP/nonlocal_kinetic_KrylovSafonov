# Independent audit of the velocity-slab barriers

CANDIDATE_VERSION: `velocity_slab.md`, VS1–VS5. The final audited version is Git blob `3f65b913c359299715b94c7002dc9d2f8d9a5619`. The initial assigned version was `4b57fbac414bedd67102ea72294b3dd287177030` (VS1–VS4). VS5 was inspected after its addition at `0ad20586d1bddb743bc9f45f432c278e9b2bacd6`. The explicit pure-jump repair to VS3 was inspected at `6a96672ef059185e3bfd819878998ae2ce73a3a5`; the final version additionally corrects VS3.2's expectation over a possibly random initial velocity, and that correction was inspected directly.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written mathematical audit by the independent `/root/finite_time_audit` worker, assigned by `/root`; the candidate author is `/root/proof_route`. The reviewer read the complete initial candidate, then VS5 and the repaired process hypothesis, and reconstructed all estimates below. The reviewer had already read `mathematical_research_goal.md` in full and the complete exact target in `checkpoint.md`. No author confidence labels, formal proof assistant, numerical experiment, or external regularity theorem supplies the verdict.

The governing-procedure hash was `64805277286a091ae28f0cbea6b485e5fb8ce8d3`; the checkpoint/target hash was `e8579ff43849f6f1b0240c342d22cd8875721d6d`. The initial candidate was first inspected at 2026-10-23T12:47:44Z and the pure-jump repair at 2026-10-23T12:50:50Z. Hashes are exact Git blob hashes from `git hash-object --no-filters`.

## Scope and disposition

SCOPE_CHECKED_AND_NOT_CHECKED: Checked VS1's power barrier for arbitrary measurable even one-dimensional kernels; VS2's projection for the full multidimensional increment-even class; VS3's stopped occupation estimate under its now explicit pure-jump semimartingale assumptions; VS4's capped deterministic barrier and comparison; and VS5's deterministic oscillatory-source estimate. The final conditional projected-occupation observation in VS5 is checked under all VS3 assumptions together with the literal transport `dX_t=V_t dt`.

No process existence theorem for arbitrary measurable kernels is asserted or audited. No occupation estimate for arbitrary measurable phase-space sets, density bound, oscillation-reduction lemma, or resolution of the exact target Hölder problem follows from this audit.

VERDICT: **NO_GAP_FOUND for VS1–VS5 at the final audited hash, with the process consequences conditional on the explicit VS3 characteristics and existence. The original literal VS3 hypothesis had a missing characteristic; the inspected pure-jump repair closes that issue.**

ISSUES:

1. **Original VS3, repaired:** A jump compensator and zero compensated drift do not exclude a continuous local-martingale component. Its Itô Hessian term was missing from the stated Dynkin argument. For example, a stable process plus independent Brownian velocity of arbitrarily large variance has the stated jump compensator and zero drift but violates the asserted parameter-only Lyapunov moment bound VS3.2. This is a concrete failure of that intermediate bound under the original wording, not a refutation of VS3.1 under intended pure-jump assumptions. The new requirement that velocity be a pure-jump semimartingale with zero continuous covariance removes the extra term and repairs the argument.
2. **Minor initial-law notation, repaired:** If `V_0` is random, VS3.2 must have `E psi_q(V_0)` on its right, or the deterministic upper bound `(1+R_0^2)^{q/2}`. Its original unaveraged right side was correct only for deterministic initial velocity. The final inspected version includes the expectation. The final occupation estimate is unaffected because the proof only uses `|V_0|<=R_0`.

## VS1: reconstructing the positive tail versus the negative part

Put `b=r+|y|` and initially take `p in [sigma/2,sigma)`. On a segment joining `y` to `y+w`, with `|w|<=b/2`, one has `r+|y+theta w|>=b/2`. The displayed exact derivative

\[
\phi_r''(u)=p(r^2+u^2)^{p/2-2}[r^2+(p-1)u^2]
\]

therefore gives

\[
|\delta_w^2\phi_r(y)|\le C_\sigma b^{p-2}|w|^2.
\]

All factors are uniform over this range of `p`, since `0<p<2`. Integration of this bound on `|w|<=b/2` costs `C_sigma Lambda_1 b^{p-sigma}/(2-sigma)`. On the complement the negative part is at most `2 phi_r(y)<=2b^p`, with integrated cost `C_sigma Lambda_1 b^{p-sigma}/sigma`. This verifies VS1.2 without assuming convexity of the power; in particular it also covers `p<1`.

For `|w|>=Lb`, both shifted absolute values are at least `|w|-b`. Choose `L>=4` and `L^{-sigma/2}<=1/4`. Then

\[
\frac{\delta_w^2\phi_r(y)}{|w|^p}
\ge2[(1-1/L)^p-L^{-p}]
\ge2[(3/4)^2-1/4]=5/8\ge1/2.
\]

Including the factor one half in the operator and both signs of the increment, the positive tail contributes at least

\[
\frac{\lambda_1}{2(\sigma-p)}L^{p-\sigma}b^{p-\sigma}.
\]

Set `epsilon=sigma-p>0` and choose it small enough that `epsilon<=sigma/2`, `L^{-epsilon}>=1/2`, and `lambda_1/(4epsilon)>=2 C_sigma Lambda_1`. Such a strictly positive choice is possible at every fixed structural parameter set. The remaining lower bound is at least

\[
\frac{\lambda_1}{8\varepsilon}b^{-\varepsilon}.
\]

Thus the stated value of `c` is safe. Bounding both signs by the same local Taylor estimate and the far growth `C(|w|^p+b^p)` proves the matching absolute upper bound, with a finite constant allowed to depend on the selected `epsilon`.

The principal value exists: the second difference is absolutely integrable locally because `sigma<2` and at infinity because `p<sigma`. Increment evenness converts the usual radially truncated principal value into that second-difference integral. No base-variable or angular continuity is used.

## VS2: projection and Fubini

For fixed `(t,x,v)`, write `w=ue+z` with `z` perpendicular to `e`. For `u!=0`, direct scaling gives

\[
\int_{e^\perp}|ue+z|^{-d-\sigma}\,dz
=c_{d,\sigma}|u|^{-1-\sigma}.
\]

The constant is positive and finite, including the stated dimension-one convention. Changing `z` to `-z` and using full increment evenness gives `k_e(-u)=k_e(u)`; pair symmetry is never invoked.

The second difference of `phi_r(e dot v-a)` depends only on `u`. Its full integral is absolutely convergent: near the origin it is bounded by a constant times `|w|^2`, and in the tail by a constant times `1+|w|^p`. Fubini is therefore legitimate before grouping the positive and negative parts. Equivalently, absolute integration against the projected kernel follows from the one-dimensional estimates above. The value at `u=0` is irrelevant to integration. Applying VS1 with `lambda_1=c_{d,sigma}lambda` and `Lambda_1=c_{d,sigma}Lambda` proves VS2.1 for every direction uniformly.

## VS3: stopped localization under the repaired characteristics

The pure-jump, zero-drift hypothesis ensures that Itô's formula has exactly the collision generator specified in the file. Symmetric finite-annulus truncation cancels the linear increment term, also when `sigma>=1`. No Markov property or coefficient continuity enters this calculation.

For `q in (0,sigma)`, the Hessian of `psi_q(v)=(1+|v|^2)^{q/2}` is bounded on increments of size at most `(1+|v|)/2` by `C(1+|v|)^{q-2}`. The local second-moment integral and the far `q`-power and constant terms each give

\[
|\mathcal L_K\psi_q(v)|
\le C(d,\sigma,q,\Lambda)(1+|v|)^{q-\sigma}\le C.
\]

Let `tau_n=tau wedge inf{t:|V_t|>=n}`. On the pre-exit region, the small-increment stochastic integral is integrable after the usual localization, and the large-jump contribution has finite expectation because `q<sigma`. Dynkin's formula therefore gives

\[
\mathbb E\psi_q(V_{\tau_n})
\le\mathbb E\psi_q(V_0)+CT
\le(1+R_0^2)^{q/2}+CT.
\]

This estimate includes the terminal overshoot; it does not evaluate the kernel after stopping. Nonexplosive finite-valued càdlàg paths are bounded on compact time intervals, so `V_{tau_n}` tends almost surely to `V_tau`. Fatou proves the terminal moment bound. Choosing `q in (p,sigma)` also gives uniform integrability of the stopped `p`-power barrier values, since their `q/p` moments are uniformly bounded.

For fixed `r`, VS1.4 bounds the barrier generator by `C r^{-epsilon}` at every pre-stop base point. Dominated convergence in the time integral and uniform integrability at the terminal time therefore pass the localized Dynkin identity to `tau`. The terminal expectation is bounded by `C(1+T)` using the initial bound, `|a|<=A`, and the moment just proved. VS2 gives

\[
c\,\mathbb E\int_0^\tau(r+|e\cdot V_t-a|)^{-\varepsilon}dt
\le C(1+T).
\]

On the slab the integrand is at least `(2r)^{-epsilon}`, establishing VS3.1. Values at `V_t` or `V_{t-}` give the same Lebesgue-time integral. Stopping at a spatial or velocity exit is allowed because all generator evaluations occur before the stopping time, and the overshoot estimate already includes the terminal jump.

## VS4: the cap and the exact comparison argument

The chosen cap level `M=(1+R^2)^{p/2}` exceeds `phi_r(y)` on `|y|<=R` for every `r<=1`. At the equation's base velocities, `|y|<=A+1<R`, so the capped function is smooth there. A jump seeing a nonzero discarded tail must have `|w|>=R-|y|>=R/2`. Its discarded value is nonnegative and at most `C|w|^p`. Consequently

\[
0\le\mathcal L_k(\phi_r-F_r)(y)
\le\frac{C\Lambda_1}{\varepsilon}R^{-\varepsilon}.
\]

Projection gives the same estimate for the full kernel. Since the cap radius is fixed only after selecting `epsilon`, it may be chosen so this is at most `(c/2)Q_A^{-epsilon}`. With `b=r+|y|<=Q_A`, this error is at most `(c/2)b^{-epsilon}`. Thus VS4.2 follows with the claimed sign.

For `W_r=(2^{1+epsilon}/c)r^epsilon(M-F_r)`, the kinetic derivative is zero and

\[
(\partial_t+v\cdot\nabla_x-\mathcal L_K)W_r
\ge2^\varepsilon\left(\frac r{r+|y|}\right)^\varepsilon.
\]

This is nonnegative everywhere in the base region and at least one when `|y|<r`. The supremum bound is `C r^epsilon` because `M` is fixed independently of `r`.

The precise comparison uses all the boundary data stated in VS4. For a bounded cylinder with time base `t_0`, subtract `W_r+delta(t-t_0)` from `u`. Its operator is at most `-delta`. If this difference is positive somewhere, choose a time `b` before the final time at which it is positive and maximize on the cylinder truncated at `b`. The continuous upper-trace or limsup boundary condition excludes the initial and spatial boundary; the exterior-velocity condition and `W_r>=0` exclude all exterior velocities. The positive maximum is therefore at an equation point. There the spatial gradient vanishes, the time derivative is nonnegative (including a maximum at the upper time endpoint), and every velocity jump difference is nonpositive. Thus its kinetic operator is nonnegative, contradicting `-delta`. Letting `delta` decrease to zero proves the bound.

No value on the terminal time face is required. Conversely, the argument would not apply without exterior-velocity control or the specified lateral/initial traces; the candidate explicitly retains these assumptions. Nonsmooth cap points outside the base velocity region do not affect local principal-value existence or this comparison.

## VS5: oscillatory-source estimate

Write `A=partial_t+v dot grad_x-L_K`. At moderate frequencies the constant source bound and a linear time barrier control the real and imaginary parts of `u`, since the time length is at most one.

If `|omega|>2|xi|`, the denominator has magnitude at least `|omega|/2` on the support of `chi`. The compactly supported corrector amplitude `g=chi/[i(omega+xi dot v)]` therefore has its full `C^2` norm bounded by `C_chi/|omega|`. Evenness and the two-sided order of the kernel give `||L_K g||_infinity<=C_chi/|omega|`, uniformly in every base point. Since

\[
A(e^{i(\omega t+\xi\cdot x)}g)
=e^{i(\omega t+\xi\cdot x)}(\chi-\mathcal L_Kg),
\]

the remainder has source of this order and boundary magnitude at most `||g||_infinity`. A constant boundary barrier plus a linear time barrier yields the stronger inverse-frequency bound.

In the other large-frequency regime, `|omega|<=2|xi|`, so `e=xi/|xi|` and `a=-omega/|xi|` satisfy `|a|<=2`. The resonance cutoff makes `g` globally `C^2`, including the resonance where it is identically zero nearby. Differentiating gives

\[
\|D^jg\|_\infty\le C_\chi|\xi|^{-1}\delta^{-1-j},
\qquad j=0,1,2.
\]

Splitting the second-difference integral at radius `delta` yields respectively

\[
C_\chi|\xi|^{-1}\delta^{-3}\delta^{2-\sigma},
\qquad C_\chi|\xi|^{-1}\delta^{-1}\delta^{-\sigma},
\]

so both are bounded by `C_chi |xi|^{-1}delta^{-1-sigma}`. The source left after the corrector is supported in the slab of width `2delta`, apart from this collision error. Apply VS4 with `A=2`, slab width `2delta<=1`, and coefficient `||chi||_infinity`; add the constant boundary barrier and linear time barrier. Apply the real comparison separately to both signs of the real and imaginary parts. The corrector amplitude and its boundary cost `C_chi|xi|^{-1}delta^{-1}` are absorbed by the collision-error term because `delta<=1`. Therefore

\[
\|u\|_\infty\le C_\chi
\bigl(\delta^\varepsilon+|\xi|^{-1}\delta^{-1-\sigma}\bigr).
\]

For sufficiently large `|xi|`, choose `delta=|xi|^{-1/(1+sigma+epsilon)}`; it is then at most one half. The two terms match and give exponent `eta=epsilon/(1+sigma+epsilon)`. The remaining frequencies fall in the moderate regime. Since `|omega|<=2|xi|` in this branch, the stated combined-frequency bound follows.

For the optional stopped-process consequence, assume the full repaired VS3 hypotheses and `dX_t=V_t dt`. Itô's formula for `zeta(t)e^{i(omega t+xi dot X_t)}g(V_t)`, with a fixed smooth time cutoff `zeta`, has the same corrector term and an additional `zeta' g` term. Endpoints are bounded by `2||zeta||_infinity||g||_infinity`; the additional integral by `||zeta'||_1||g||_infinity`; and the collision integral by `T||zeta||_infinity||L_Kg||_infinity`. VS3 bounds the residual resonant slab. These terms give the same exponent with constants also depending on the cutoff, stopping horizon, and initial bounds. This calculation does not require derivatives of the measurable kernel.

## Source and target boundary

SOURCE_AND_HYPOTHESIS_CHECKS: The pointwise integrations, projection, Itô/localization argument, and maximum-principle proof are supplied directly above. The strict inequalities `0<sigma<2`, `p<sigma`, and the choice of a higher moment `p<q<sigma` are each used. The full increment-even kernel class is preserved: no replacement by a scalar coefficient or pair-symmetric kernel occurs. The process statement remains conditional on existence with the specified characteristics.

These conclusions control single velocity slabs and a family of oscillatory forcing problems with strong zero boundary data. Fourier decay of one positive exponent does not by itself imply a uniformly integrable spacetime density or a backward Hölder estimate. The exact target remains unresolved by these auxiliary statements.
