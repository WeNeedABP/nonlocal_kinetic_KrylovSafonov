# Independent audit of the projected-potential bridge

**CANDIDATE_VERSION:** Complete PP1–PP5 in
`projected_potential_bridge.md`, Git blob
`97f18f53ff0425574eb01974ecea36dc177a4be7`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate spawned LLM reviewer, not
the candidate author. The reviewer read the whole initial candidate,
blob `7e765b43613f35b0924e4ec2d91528753b4acc7d`, and the whole revised
candidate. The reviewer read the load-bearing NP2–NP3 calculations, the
CB7a construction, and Sections 1–6 of the scalar entropy proof. A further
separate worker inspected PP1–PP4 and NP2–NP3 in parallel. That worker
inherited this task's context; no blinded or formal review is claimed.
The present reviewer reconstructed PP5 and the changed stopping convention
directly. Prior project status and audit labels were visible but were not
used as mathematical evidence. This is written LLM scrutiny, not formal
verification or expert certification.

Dependencies inspected at these current source versions:

- `near_local_potential.md`: `678204e0f5294b988b38365e4d0a6a7eed1d1013`,
  specifically NP2–NP3.
- `scalar_entropy.md`: `b38f928464bd6784d3904bd2f47507a0cd29cb7c`,
  specifically the triangular smoothing, scalar coefficient comparison,
  posterior variance, and entropy rectangle.
- `conditional_holder_bridge.md`: `2cd23572809bca17986841017590f6810fba2d10`,
  specifically CB7.

**SCOPE_CHECKED_AND_NOT_CHECKED:** PP1–PP5 in one spatial and one velocity
dimension, `1 < sigma < 2`, fixed positive ellipticity bounds, and the
explicit CB7 processes with the stable lower component retained below the
microscopic cutoff. These processes start strictly inside a fixed bounded
comparison box and are killed at its exit or a positive finite horizon.
The review includes the entropy comparisons, transformed killed-law
equation and measure-source bound, moment identities, and the conditional
entropy criterion. NP2–NP3 are inspected as dependencies, not the unrelated
later claims in that file.

The signed flux estimate PP5.4 remains an unproved hypothesis. No
unconditional projected-occupation bound, unrestricted Holder theorem,
general small-flux absorption theorem, or joint entropy estimate for the
unsmoothed original law is established.

**VERDICT: NO_GAP_FOUND** in the revised frozen PP1–PP5.

**ISSUES:** The initial PP3 stopping convention omitted the horizon atom
from its description while allowing killing at that horizon. The reviewer
and parallel subreviewer identified this ambiguity. The revised version
specifies an interior start, `tau = exit wedge T`, zero extension for
`t >= T`, the entire stopping measure including surviving mass at `T`,
and the original initial trace. This repairs the endpoint issue. No
remaining material mathematical gap was located.

## PP1–PP2 and the compact potential

Convolution in velocity preserves the projected measure exactly. For each
conditional prior `pi_y`, the convolution `q_y = j_beta * pi_y` has integral
one. If the projection has a density, the displayed disintegration gives
the product density `m(y) q_y(v)`. Conversely, a base-null set times the
whole velocity line has zero product Lebesgue measure, so product absolute
continuity of `g` implies absolute continuity of its unchanged projection.
The support inequality PP1.1 follows from unit mass and support in
`[-1,1]` of the convolution increment, with no assumption on the original
velocity conditional measures.

The triangular formula in NP2 gives, for `n = 0,1,2`,

\[
\int |y|^n j_\beta(y)\,dy
=2\beta\int_0^1r^{-1-\sigma}
  \int_0^r y^n(r-y)\,dy\,dr
=\frac{2\beta}{(n+1)(n+2)(n+\beta)}.
\]

These are exactly its stated mass and moments. The singularity
`|y|^(beta-1)` has finite logarithm-weighted integral for fixed `beta > 0`.
Jensen applied to the convex function `r log(1+r)`, followed by translation
invariance of the velocity integral, proves PP2.1 uniformly in the prior.

The upper entropy comparison uses
`Psi(z) <= z[1+log(1+z)]` and
`1+mq <= (1+m)(1+q)`. After integration, the remaining
`m log(1+m)` is at most `Psi(m)`, giving PP2.2 with the displayed mass
error. For the reverse comparison, support in an interval of length `V`
gives `integral Psi(g) >= V Psi(m/V)`. Also

\[
\Psi(m)\le m+m\log(1+m)
\le [1+\log\max(1,V)]m+m\log(1+m/V)
\le [1+\log\max(1,V)]m+V\Psi(m/V).
\]

Thus PP2.3 is valid. The constants may depend on the fixed `beta`; no
uniform entropy comparison as `beta` tends to zero is asserted.

## PP3: stopped law, exit sign, and scalar transformation

The CB7 processes have coefficient `lambda` below the microscopic cutoff
and a bounded measurable coefficient above it. They retain full ellipticity;
they are not the zero-small-jump finite-activity processes of FA1. This
distinction is essential to the lower coefficient bound after applying NP3.

For an interior start, path right continuity gives `tau > 0` almost surely.
For a smooth space-time test, the stopped Dynkin identity has terminal term

\[
\mathbb E\phi(t\wedge\tau,Z_{t\wedge\tau})
=\int\phi(t,z)\mu_t(dz)
 +\int_{(0,t]}\phi(s,z)\eta_{\rm exit}(ds,dz).
\]

Subtracting the second term gives the killed forward equation
`T mu = L_k^* mu - eta_exit`. The minus sign is therefore correct.
The stopping measure records the post-jump state at a velocity overshoot
and the boundary state at a continuous exit. No boundary density is needed.
When the law is extended by zero at and after `T`, the same measure must,
and in the revised version does, include the surviving paths killed at `T`.
Its total mass is at most one. The initial trace is the original point mass.

For each pre-exit law, the positive small-jump potential satisfies
`lambda g/beta <= N_< <= Lambda g/beta` as measures. Radon–Nikodym
comparison yields `N_< = a g/beta`, with a measurable coefficient in the
stated interval, extended arbitrarily on zero-measure regions. The NP2
distributional identity `partial_v^2 J = beta A_<` follows by testing the
triangular second-difference formula. Hence

\[
J L_{k,<}^*\mu=A_<(ag),
\qquad [T,J]\mu=\partial_xF.
\]

Applying `J` to the killed equation and then writing
`A_< = A_0-A_>` gives precisely PP3.2, including both negative source
terms `-A_>(ag)` and `-J eta_exit`.

In dimension one the stable rate for `|w| >= 1` is `2/sigma`.
The total variation of gain minus loss is at most twice the rate times
the coefficient-weighted mass. Therefore

\[
\|G_>(t)\|_{\rm TV}\le4\Lambda/\sigma,
\qquad \|A_>(ag_t)\|_{\rm TV}\le4\Lambda/\sigma.
\]

Convolution by `J` contracts total variation, and the stopping measure
costs at most one. This verifies `1 + 8 Lambda T/sigma`, independently
of the microscopic cutoff or radial complexity.

All NP3 potential and flux computations are linear in a positive input
measure. For mass `m_t <= 1`, conditional Cauchy–Schwarz gives the more
precise bound

\[
\int\frac{|SF_t|^2}{Sg_t}
\le m_2m_t\le m_2,
\qquad m_2=\frac{\beta}{6(2+\beta)}.
\]

Likewise `||F_t||_TV <= integral |y| j_beta(y)dy`. Bounded pre-exit
velocities and the compact support of `J` place `g_t` in a fixed enlarged
velocity interval; a closed interval containing the allowed velocities
can be used for this support assertion. Singular spatial projections do
not invalidate these measure comparisons.

## PP4: retained flux and moment cancellation

Substitute `v=u+y` in the two integrals. The integrand of `v g-F` is
`v-(v-u)=u`, proving PP4.1 exactly. Convolution by a positive probability
kernel preserves convexity wherever the integral is finite. The evenness
of `j_beta` gives `integral y j_beta=0`, and therefore

\[
\int v^2g=\int u^2\mu+m_2m_t,
\qquad \int F=0,
\qquad \int vF=m_2m_t.
\]

The added second moment is canceled by the flux in the momentum transport
identity. No additional pressure or velocity randomness for the original
law follows from smoothing alone.

## PP5: coefficient variance for subprobabilities

The SE9 commutator is linear and requires no mass normalization. With
`c=lambda/2`, it transforms the full scalar equation into the equation
for `p_h` displayed in PP5. If `m_t>0`, positivity of the smoothing kernel
gives `p_h>0` and
`lambda-c <= q_h <= Lambda-c`. If `m_t=0`, both smoothed measures vanish
and all relevant coefficient energies vanish as well.

At each fixed physical time, `p_h` and
`Q_h=S_h[(a-c)g_t]` solve the same auxiliary equation. The scalar proof's
denominator regularization and nonnegative dissipation argument therefore
give

\[
\int_\varepsilon^1 F_{B_h}(p_h,q_h)\,dh
\le R_\varepsilon(t)-R_1(t)
\le(\Lambda-c)^2m_t\le(\Lambda-c)^2,
\qquad R_h=\int Q_h^2/p_h.
\]

Only a zero lower bound for `R_1` is needed. The vertical coefficient
comparison from SE11 is homogeneous in the density and is unchanged.
Integration in physical time thus contributes a structural constant times
`T`, regardless of the time variation or loss of total mass.

## Most fragile step reconstructed: finite-measure source and entropy BV rule

Fix `h>0`. Convolution by `S_h` turns every finite spatial measure into
an `L1` density and contracts its total variation. Disintegrate the signed
source against the projection of `|mathcal S|` to physical time. The
smoothed source is an `L1`-valued measure with an integrable density against
that scalar time measure. Pullback by the kinetic shear is an isometry
on `L1` at each time, so it has the same variation bound after removing
transport.

The other right-side terms have Bochner-integrable `L1` densities in
physical time for fixed `h`: the stable generators act on the smoothing
kernel, and the spatial flux uses an integrable derivative of that kernel.
The characteristic integral equation consequently supplies scalar BV
representatives for almost every phase-space point, by Fubini. No general
Radon–Nikodym property of arbitrary `L1`-valued BV curves is being assumed.

The mass bound gives `0 <= p_h <= B_h = C h^(-N)`, with
`N=1+2/sigma`. On this interval,

\[
\sup|\Psi'|=1+\log(1+B_h)
\le C(1+|\log h|)=:\ell_h.
\]

Thus the entropy functional is `ell_h`-Lipschitz in `L1` on this range.
For the absolutely continuous part of the characteristic equation, the
ordinary pointwise chain rule and Fubini apply. For the continuous-singular
source part its entropy variation is bounded by `ell_h` times source
variation. At a source atom, both the left and right densities lie in
the same bounded nonnegative range, and

\[
|\mathscr H(p_h^+)-\mathscr H(p_h^-)|
\le\ell_h\|p_h^+-p_h^-\|_1
\le\ell_h\|S_h\mathcal S(\{t\})\|_1.
\]

The estimate therefore uses the entropy difference across the jump; it
does not multiply a source atom by an unspecified value of `Psi'(p_h)`.
It also controls a singular continuous time source, not only atoms.
Integrating all source costs over auxiliary time gives

\[
\int_\varepsilon^1\ell_h\,dh\,\|\mathcal S\|_{\rm TV}
\le C\|\mathcal S\|_{\rm TV},
\]

because `integral_0^1 |log h| dh` is finite. This verifies PP5.1 for the
entire measure source, including the repaired horizon atom.

## Entropy rectangle, signed flux, and the conditional consequence

For fixed `h`, spatial integration by parts in the smoothed flux term is
legitimate: `F_h` and its derivative are integrable, while `p_h` and its
derivatives are bounded. It gives exactly
`- integral F_h partial_x log(1+p_h)`, with the sign in PP5.2.
The constant term of `Psi'` contributes zero to diffusion and spatial
flux; any mass change belongs to the already controlled source.

Let this signed flux contribution at fixed `h,t` be `Phi_h(t)`. The
physical entropy inequality, in the sense of time measures, has the form

\[
d\mathscr H(p_h)+E_{M_h}(p_h)\,dt
\le C N_0(p_h,q_h)\,dt+\Phi_h(t)\,dt
   +\ell_h\,d\nu_{\mathcal S},
\]

after dropping the additional nonnegative vertical entropy dissipation.
The auxiliary identity remains
`-partial_h H(p_h)=E_(B_h)(p_h) <= E_(M_h)(p_h)`, since auxiliary
smoothing preserves each fixed subprobability's mass. Integration over
`[0,T] times [epsilon,1]` gives

\[
\begin{aligned}
\int_0^T\mathscr H(p_\varepsilon)\,dt
\le{}&\int_\varepsilon^1\mathscr H(p_h(0))\,dh
 +\int_0^T\mathscr H(p_1)\,dt
 -\int_\varepsilon^1\mathscr H(p_h(T))\,dh\\
 &+CT+C\|\mathcal S\|_{\rm TV}+\mathcal I_\varepsilon.
\end{aligned}
\]

The terminal entropy is nonnegative (and is zero after the prescribed
horizon killing). A density of mass at most one and supremum at most
`C h^(-N)` has entropy at most `1+log(1+C h^(-N))`. This controls both
remaining boundary terms, including a singular spatial initial point,
and proves PP5.3 with the coefficient of the signed flux integral equal
to one. For each fixed positive epsilon, the integral is finite by the
kernel derivative bounds and the uniform total variation bound on `F_t`.

If PP5.4 is supplied with constants uniform in the actual cutoff laws,
initial interior points, and epsilon, absorption gives uniform entropy
of `S_epsilon g`. Approximate-identity convergence and lower
semicontinuity of the nonnegative superlinear entropy give absolute
continuity and the same entropy bound for the spacetime measure `dt g_t`.
PP1, or the reverse comparison PP2.3 on the fixed enlarged velocity strip,
then gives a projected occupation modulus. The usual entropy split into
densities below and above a threshold makes this modulus quantitative.
The CB7 implication can then be applied within its stated classical
domain; the backward-transport convention is equivalent by spatial
reflection.

This last paragraph is an implication, not a proof of PP5.4. Nothing in
the coefficient-variance or measure-source estimates controls the signed
integrated flux by itself. The remaining analytic estimate and the full
target are unresolved.
