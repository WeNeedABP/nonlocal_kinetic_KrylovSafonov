# Independent audit of moment interaction and Burgers-centered slabs

CANDIDATE_VERSION: `moment_interaction.md`, MI1–MI2, Git blob hash `eac872ed9584705971170a3f79db6be08550a871`. The final additional process candidate is `projected_source_probe.md`, PS3a, at `77aa986bc3d0813ed1aed8c16b398826d2948ba2`. It was initially read at `2e80b7a861b0bb4d2216282d5098e32b266a464f`; the explicit pure-jump characteristic repair was inspected at `84ec6ac11d6ab68f96a543e6d5bd8b7be448dde8`; and the final version additionally restates PS3a's stopping and bounded-velocity assumptions, which were inspected directly.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent mathematical review by `/root/finite_time_audit`, assigned by `/root`, of arguments authored by `/root/partial_audit`. The reviewer read both files in full, reconstructed the requested MI1–MI2 and PS3a arguments, and checked the cited free-transport example in `averaging_probe.md`, AP2. The previously inspected capped barrier in `velocity_slab.md` is reused with its exact sign and constants checked below. No author status labels, numerical experiments, or formal proof assistant provide the verdict.

Sources were first inspected at 2026-10-23T13:24:18Z and hashes rechecked at 2026-10-23T13:27:49Z. The additional dependency hashes were `velocity_slab.md` at `3f65b913c359299715b94c7002dc9d2f8d9a5619` and `averaging_probe.md` at `4f11e8a0970433da58810c17ad0a5ed2713cc84f`. The exact target had already been read at checkpoint hash `e8579ff43849f6f1b0240c342d22cd8875721d6d`.

## Scope and verdict

SCOPE_CHECKED_AND_NOT_CHECKED: Checked MI1's smooth interaction identity and estimate; the extension, traces, and mollification in MI2; the weighted-marginal weak `L^2` limit and monokinetic singular-part conclusion; and PS3a's moving-center barrier for all `0<sigma<2`. PS3a is read with the bounded-velocity stopping assumptions of PS2: `tau<=T`, `|V_t|<=R_v` before stopping, and the specified kernel characteristics valid there. The process is an existing nonexplosive pure-jump semimartingale with zero continuous local-martingale covariance, zero compensated velocity drift, and literal transport `dX_t=V_t dt`.

MI3 and PS1–PS4 outside PS3a were read for context but are not assigned complete audit verdicts here. No construction of a process, killed weak equation, regularity of the conditional mean, general projected occupation estimate, or exact-target resolution is included.

VERDICT: **NO_GAP_FOUND for MI1–MI2, and for PS3a under the repaired process characteristics and the explicitly inherited bounded stopping-region assumptions.**

ISSUES: The original process preamble did not explicitly exclude a continuous local-martingale covariance. Such a component adds an Itô Hessian term which is not controlled in this proof. The author repaired the preamble to require zero continuous covariance and a pure-jump semimartingale; that repair was inspected. The author also restated PS3a's inherited stopping, bounded-velocity, and pre-stop kernel assumptions directly, and that clarification was inspected. No unresolved material issue was found in the audited statements, including the moment limit and monokinetic deduction.

## MI1: interaction identity and integrability

For compactly supported smooth data the primitive satisfies

\[
\mathcal M_t=-j+G_0,\qquad \mathcal M_x=m.
\]

Differentiation of `I=integral Mcal j` and the equation `j_t=-q_x+g_1` give

\[
I'=\int(mq-j^2)+\int G_0j+\int\mathcal M g_1.
\]

The sign of the determinant term is positive: integration by parts changes `-integral Mcal q_x` into `integral m q`. Positivity of the moment matrix makes `mq-j^2>=0`. The estimates

\[
0\le\mathcal M\le M,\quad
\int|j|\le RM,\quad
\|G_0(t)\|_\infty\le\|g_0(t)\|_1,\quad
|I(t)|\le RM^2
\]

therefore give exactly MI1.3 after integration in time.

For merely integrable smooth data, the spatial boundary argument can be made without assuming pointwise decay at infinity. Multiply all three moments by a nonnegative cutoff `chi_n(x)` equal to one on `[-n,n]`, with derivative bounded by `C/n`. The moment matrix stays positive and the mass bounds persist. The new sources are

\[
g_{0,n}=\chi_ng_0+\chi_n'j,
\qquad g_{1,n}=\chi_ng_1+\chi_n'q.
\]

The added source norms tend to zero because `integral|j|<=RM` and `integral q<=R^2M` at every time. Applying the compact calculation and Fatou to `chi_n^2(mq-j^2)` proves the stated estimate. Thus the argument also proves integrability of that nonnegative determinant if it was not known initially.

## MI2: moment equations, endpoint traces, and mollification

The positive kinetic measure has bounded velocity support. Taking fixed bounded smooth velocity tests equal to `1` and `v` near that support makes their transport fluxes exactly `j` and `q`. Increment evenness permits the centered second-difference representation. At base velocities in `[-R,R]`, the local second derivatives and the bounded tails of each test give a uniform bound for its collision generator. Thus the collision contribution is a finite signed spacetime measure. Testing a finite kinetic boundary/source measure against the same bounded tests also gives finite signed sources; no velocity-overshoot moment is used.

The endpoint traces required for extension by zero follow from the stated distributional equations and bounds. For a compactly supported smooth spatial test `phi`, the map `t -> integral phi m_t` has distributional derivative equal to a finite signed measure: the flux term is bounded by `||phi'||_infinity R M dt`, and the source term has finite total variation. The corresponding assertion for `j_t` uses `q` and `g_1`. These scalar maps are of bounded variation and have one-sided traces. A countable determining class and the uniform mass bounds identify finite Radon moment traces with norms at most `M` and `RM`. Possible mass escaping to spatial infinity does not enlarge these bounds.

Adding the endpoint measures to the sources therefore gives

\[
\|\widetilde g_0\|\le\|g_0\|+2M,
\qquad
\|\widetilde g_1\|\le\|g_1\|+2RM.
\]

Convolution with a nonnegative normalized spacetime mollifier preserves the positive moment matrix, `|j_epsilon|<=R m_epsilon`, and `q_epsilon<=R^2m_epsilon`. The time-slice mass bound also persists for a general spacetime mollifier: integrating its spatial variable gives a nonnegative normalized one-dimensional time kernel, which averages masses at most `M`.

The mollified moments have compact time support. Apply MI1 over a time interval containing that support, so both endpoint interaction terms vanish. The source norms do not increase under convolution. The resulting constant is exactly

\[
RM(\|g_0\|+2M)+M(\|g_1\|+2RM)
=4RM^2+RM\|g_0\|+M\|g_1\|=C_I.
\]

The preceding spatial-cutoff argument justifies the calculation if spatial support is not compact. This proves MI2.1 independently of any pre-existing densities for the unmollified moments.

## Most fragile step reconstructed: the singular-measure limit

Disintegration over the positive projected measure `m` gives bounded conditional moments `u=dj/dm`, `c=dq/dm`, with `|u|<=R`, `0<=c<=R^2`, and conditional variance `V=c-u^2>=0`. Let `nu=sqrt(V)m`, a finite measure because `sqrt(V)<=R`.

At a fixed mollification point `z`, let

\[
d\gamma_z(\zeta)=\rho_\epsilon(z-\zeta)m(d\zeta).
\]

Its total mass is `m_epsilon(z)`. Exact expansion gives

\[
m_\epsilon q_\epsilon-j_\epsilon^2
=m_\epsilon\int V\,d\gamma_z
+m_\epsilon\int u^2\,d\gamma_z
-\left(\int u\,d\gamma_z\right)^2.
\]

The last two terms are nonnegative by Cauchy–Schwarz. Applying the same inequality to `sqrt(V)` gives

\[
m_\epsilon\int V\,d\gamma_z
\ge\left(\int\sqrt V\,d\gamma_z\right)^2
=(\nu*\rho_\epsilon(z))^2.
\]

The zero-mass case has all terms zero and needs no division. Thus the family `nu*rho_epsilon` is bounded by `sqrt(C_I)` in the Hilbert space `L^2(R^2)`.

Take a weakly convergent `L^2` subsequence. For every compactly supported smooth test function, approximate-identity convergence identifies its distributional limit with `nu`; the weak `L^2` limit has the same pairing. Therefore `nu` itself has an `L^2` Lebesgue density, with the asserted norm bound. No tightness or absolute continuity of `m` has been assumed, and no passage of the determinant of measures itself is made.

Write `m=m_ac+m_sing`. Multiplication by the nonnegative measurable weight `sqrt(V)` preserves this Lebesgue decomposition: `sqrt(V)m_ac` is absolutely continuous and `sqrt(V)m_sing` is singular. Since their sum `nu` is absolutely continuous, the singular component vanishes. Hence

\[
V=0\qquad m_{\rm sing}\text{-almost everywhere}.
\]

At such a projected point, the conditional velocity probability has zero variance, so it is the single Dirac mass at its conditional mean. This establishes the claimed monokinetic property precisely on the singular projected part, not on the entire kinetic law.

For every variance threshold `delta>0`, one also has the measure domination

\[
1_{\{V\ge\delta\}}m\le\delta^{-1/2}\nu.
\]

It gives an `L^2` density bounded by `sqrt(C_I/delta)`, as stated. This does not control the low-variance remainder.

## PS3a: the Burgers cancellation and stopped barrier

Retain the PS2 stopping region, the repaired process characteristics, and a bounded `C^1` center `a(t,x)` satisfying `a_t+a a_x=0` and bounded `a_x`. With `y=v-a(t,x)`, literal kinetic transport gives

\[
Ya=a_t+v a_x=y a_x,
\qquad Yy=-y a_x.
\]

For the power `phi_r(y)=(r^2+y^2)^{p/2}`, the exact identity and bound are

\[
|y\phi_r'(y)|
=p y^2(r^2+y^2)^{p/2-1}
\le p(r^2+y^2)^{p/2}.
\]

They hold for every `p>0`, including `p<1`. On the pre-stop region, `|y|<=R_v+||a||_infinity`, so this is uniformly bounded for `0<r<=1`. This is the cancellation absent for a general moving center; it removes the singular derivative factor near `y=0`.

Choose the same capped velocity barrier as in VS4, with cap radius depending on `R_v+||a||_infinity`. It satisfies `W_r>=0`, `||W_r||_infinity<=C r^kappa`, and

\[
-L_KW_r\ge1_{\{|v-a|<r\}}
\]

at every allowed base point. There the cap agrees with the uncapped power, so the transport calculation gives

\[
|YW_r|\le C r^\kappa\|a_x\|_\infty.
\]

The full forward generator is `Y+L_K`, not `Y-L_K`. Its action is therefore bounded above by this transport error minus the slab indicator. Stopped Dynkin's formula and nonnegativity of the terminal barrier give

\[
\mathbb E\int_0^\tau1_{\{|V_t-a(t,X_t)|<r\}}dt
\le\mathbb E W_r(0,X_0,V_0)
+C r^\kappa T\|a_x\|_\infty
\le C(1+T\|a_x\|_\infty)r^\kappa.
\]

The barrier is bounded at an exit overshoot, so no terminal moment is needed. Its cap can be globally smoothed outside a neighborhood of all pre-stop base velocities; only a finite-rate set of jumps can reach that altered region, and uniform convergence passes both the generator and terminal values back to the cap. This supplies a standard precise Dynkin justification despite the nonsmooth minimum in the cap. The pure-jump, zero-continuous-covariance assumption excludes any additional Hessian contribution, and the zero compensated drift assumption excludes an uncontrolled first-derivative contribution.

For the AP2 example, `a=x/t` on the indicated bounded region and `1<=t<=2` has bounded derivatives and solves Burgers. Its free-transport law is supported exactly on `v=x/t`; its occupation of every positive-width centered slab equals the time length. It therefore violates the vanishing-right-side estimate, as claimed. That law has no positive diffusion and is correctly excluded from PS3a's process hypotheses.

## Exact remaining interface

MI2 produces a merely measurable conditional mean on the singular projected marginal. It gives neither a `C^1` extension of that mean nor the Burgers equation with a bounded spatial derivative. PS3a requires exactly those additional properties. The two results therefore cannot yet be combined to eliminate the singular marginal or to prove a uniform projected density estimate. The candidate's warning about this gap is correct and is preserved by this audit.
