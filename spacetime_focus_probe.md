# Spacetime occupation for focused kernels: an exact obstruction to upgrading N10

**Status: new auxiliary derivations, self-reviewed; independent audit pending.** This file investigates the projected spacetime occupation question, not the target backward Holder estimate. It proves a uniform spacetime modulus for the entire finite-shell N10 family, even though that family has no uniform-integrability bound at its common terminal time. It also classifies closed affine focal coordinates and makes the elementary repeated-window obstruction quantitative. Kernels with genuinely different, coupled focal times remain unresolved.

The N10 construction is in `source_checks.md`; its audited section blob was `44d0fe0c8a010ef11947d7846560613621e8a0bb`. Only its explicit focused-coordinate dependence and its finite-proposal process construction are used here. The new estimates do not require the FT1 concentration theorem.

## SF1 — A preserved independent initial velocity prevents spacetime concentration in N10

Set `P=2pi` and `0<T0<1`; N10 uses `T0=3/4`. Let `X0,V0` be independent uniforms on `[0,P)`, independent of the jump noise. Consider any of the N10 processes

\[
dX_t=V_t\,dt,\qquad
K(t,x,v,v+w)=k(t,(x+(T_0-t)v)\bmod P,w),
\quad 0\le t<T_0.
\tag{SF1.1}
\]

Assume the process has the finite-proposal construction used in N10: below some positive radius, which may depend on the kernel, the velocity jumps form an additive process with deterministic coefficients; the remaining jumps are proposed from a finite-rate state-independent Poisson measure and accepted at probabilities depending only on time, the displayed circle coordinate, and the proposed increment. The same conclusion allows arbitrary time dependence of these acceptance probabilities. All finite-shell N10 kernels satisfy this assumption. In particular no uniform smallest shell radius is required across the family.

Write `a(t)=T0-t`, `J_t=V_t-V0`, and

\[
\theta_t=(X_t+a(t)V_t)\bmod P.
\]

Then the real spatial law at each `0<=t<T0` has a density satisfying

\[
\|\rho_t^x\|_{L^\infty(\mathbb R)}
\le\frac1{P(T_0-t)}.
\tag{SF1.2}
\]

The bound is independent of the shell count, all frequencies, their time dependence, and all density concentration in the velocity variable. In particular it is uniform over the kernels selected by N10.

### Proof of the independent-variable representation

The initial angle

\[
\theta_0=(X_0+T_0V_0)\bmod P
\]

is Haar and independent of `V0`: conditional on any value of `V0`, translation of the uniform `X0` modulo `P` is still Haar. Thus the pair `(theta0, external jump noise)` is independent of `V0`.

The pathwise product rule gives

\[
d(X_t+a(t)V_t)=a(t)\,dV_t=a(t)\,dJ_t.
\tag{SF1.3}
\]

In the finite-proposal construction, the additive small-jump increments of `J` depend only on external noise. At each proposed large jump, acceptance is a function of the current `theta`, time, proposed increment, and its external acceptance mark. Therefore the coupled pair `(theta,J)` is a measurable functional of `theta0` and external noise alone. This follows recursively through the finitely many proposal times; the additive intervals do not require knowing `V0`. Consequently the whole pair of paths `(theta,J)` is independent of `V0`.

This argument is stronger than saying only that `theta` has an autonomous generator. The joint independence of `J` from the remaining initial variable is the useful extra structure. It remains true when the coefficient creates complicated correlations between `theta_t` and `J_t`.

At time `t`, the circle projection of position obeys

\[
X_t\bmod P
=\bigl[\theta_t-a(t)J_t-a(t)V_0\bigr]\bmod P.
\tag{SF1.4}
\]

Condition on `(theta,J)`. The last term is the independent uniform variable `V0` multiplied by `-a(t)`. Since `0<a(t)<1`, its law modulo `P` is uniform on an arc of length `Pa(t)` and has density at most `1/(Pa(t))` with respect to circle Lebesgue measure. Translating and averaging cannot increase that supremum. Thus the folded spatial law has that bound.

For every real Borel set `A` of finite Lebesgue measure, its projection modulo `P` has circle Lebesgue measure at most `|A|`: decompose `A` into its intersections with the period cells and take the union of their translations. Hence

\[
\mathbb P(X_t\in A)
\le\mathbb P(X_t\bmod P\in A\bmod P)
\le\frac{|A|}{Pa(t)}.
\]

This proves real-space absolute continuity and (SF1.2). No first velocity moment, joint phase-space density, or estimate on a density derivative is needed.

### Direct applicability to N10

For N10,

\[
k_N(t,\theta,w)=c_N b_N(\theta,(T_0-t)w)|w|^{-1-\sigma}.
\]

Below `r_N=1/(T0 n_max)`, this is the constant small-jump kernel `c_N a0 |w|^{-1-sigma}`. Above `r_N` it has the required finite dominating proposal measure. Its acceptance probability depends only on `theta` and external marks. The deterministic selection of `c_N` does not involve the random initial state. Thus every N10 kernel satisfies SF1 exactly, with the same initial law already specified there.

## SF2 — Uniform weak-L2 and strong-Lp spacetime bounds for the full N10 family

Let `E` be any Borel subset of `[0,T0] times R` with finite two-dimensional Lebesgue measure. The associated spatial occupation satisfies

\[
\mathbb E\int_0^{T_0}\mathbf1_E(t,X_t)\,dt
\le\min\left\{T_0,\,2\sqrt{|E|/P}\right\}.
\tag{SF2.1}
\]

Indeed, for `0<h<=T0`, discard the terminal layer of length `h` using the probability-mass bound. On the remaining times, (SF1.2) gives

\[
\mathbb E\int_0^{T_0}\mathbf1_E(t,X_t)\,dt
\le h+\frac{|E|}{Ph}.
\]

Choose `h=sqrt(|E|/P)` when this is at most `T0`; otherwise the total occupation is at most `T0`, which also satisfies the displayed square-root bound. Null sets are handled by taking `h` to zero. This proof applies to arbitrary time-dependent spatial sections, not just a fixed spatial set.

The spacetime spatial occupation has a jointly measurable density `rho^x(t,x)`. For every `1<p<2`, mass one at each time and (SF1.2) yield

\[
\begin{aligned}
\int_0^{T_0}\!\int_{\mathbb R}\rho^x(t,x)^p\,dx\,dt
&\le P^{1-p}\int_0^{T_0}(T_0-t)^{1-p}\,dt\\
&=\frac{P^{1-p}T_0^{2-p}}{2-p}.
\end{aligned}
\tag{SF2.2}
\]

The square-root set estimate also gives a uniform weak-`L^2` bound. No strong endpoint `L^2` claim is made. The arbitrarily concentrated terminal-time marginal in N10 is compatible with these estimates because the terminal time has zero occupation measure.

**Consequence.** Adding more microscopic shells, changing their frequencies arbitrarily rapidly, or creating further velocity microstructure through the same focused coordinate cannot turn N10 into a projected-spacetime concentration counterexample. This is an exact, quantitative obstruction for this defined family, stronger than the earlier single-frequency terminal-aperture heuristic.

## SF3 — Why a closed affine phase has only one focal time

Consider a continuously differentiable affine phase in one dimension,

\[
Z_t=b(t)X_t+a(t)V_t+d(t),
\]

on an interval where `b(t)` never vanishes. Suppose the jump coefficient depends on the state only through this phase, so its jump part closes in `Z`. For the entire phase generator to close, its deterministic transport drift must also be a function of `t` and `Z`, independent of the other linear coordinate.

The drift before jumps is

\[
b'(t)x+[b(t)+a'(t)]v+d'(t).
\]

For fixed time this linear function is constant on every level line of `b x+a v+d` if and only if there is a scalar `gamma(t)` such that

\[
b'=\gamma b,\qquad b+a'=\gamma a.
\]

The constant part can be absorbed into a deterministic drift depending only on time. Dividing by the nonzero `b` gives

\[
\left(\frac ab\right)'=-1,
\qquad \frac{a(t)}{b(t)}=\tau_*-t
\tag{SF3.1}
\]

for one constant `tau_*`. Thus every nonsingular closed affine phase has exactly one possible spatial focal time. Multiplying the phase by an arbitrary nonzero time-dependent factor and adding a translation do not create additional focal times.

A sawtooth choice of the focal time breaks this closure at its resets. A smoothly moving focus `tau(t)` leaves the additional transport drift `tau'(t)V_t`. Such choices may still be useful, but they are no longer instances of the autonomous-coordinate reduction that makes N10 and SF1 exact. The classification does not exclude nonlinear phases, additional state variables, or constructions that deliberately exploit this extra drift.

## SF4 — Quantitative cost of repeated fresh-phase terminal apertures

Here is a precise version of the earlier repeated-window scaling obstruction. It is deliberately restricted to phases that must create a fixed amount of concentration anew; it is not a theorem about all multi-focus kernels.

Let a microscopic finite-shell generator on the circle be

\[
G=a_0L_0+\varepsilon\sum_{j=1}^J\cos(n_jy)L_{n_j},
\qquad n_{j+1}>2n_j,
\quad n=\max_j n_j.
\]

Let `P_q^*` be its probability semigroup. Its action on the Haar density satisfies

\[
G^*1=-\varepsilon q(1)\sum_jn_j^\sigma\cos(n_jy),
\qquad
\|G^*1\|_{L^1(H)}\le C_{\sigma,\varepsilon}n^\sigma.
\tag{SF4.1}
\]

The last bound uses the geometric separation of the frequencies. The finite-shell adjoint semigroup acts on `L^1`, and its Markov property is an `L^1` contraction. Since the smooth density `1` lies in its generator domain,

\[
\|P_q^*1-1\|_{L^1(H)}
\le q\|G^*1\|_{L^1(H)}
\le C q n^\sigma.
\tag{SF4.2}
\]

If an initial circle probability `eta` has total variation distance at most `beta/4` from Haar, while at time `q` some set `A` satisfies `H(A)<=beta/4` and `eta P_q(A)>=beta`, contraction and (SF4.2) imply

\[
q n^\sigma\ge c_\beta>0.
\tag{SF4.3}
\]

Here `beta>0` is fixed. The distinction between total variation conventions changes only the fixed constant.

In a focusing block of physical duration `ell`, with fixed multiplicative coefficient `c` bounded above and below, the exact clock is

\[
q=\frac{c\ell^{1+\sigma}}{1+\sigma}.
\]

Therefore creating the specified fresh concentration requires

\[
\ell\ge c_\beta n^{-\sigma/(1+\sigma)}.
\tag{SF4.4}
\]

Now consider any collection of disjoint focusing blocks in a time interval of total length `T`, each satisfying this fresh-phase assumption. Suppose a proposed spacetime witness uses only terminal apertures of widths at most `L/n_j`, where `n_j` is the largest microscopic frequency used in block `j`, and `L` is fixed. If `n_j>=n_min`, then, regardless of the number of blocks,

\[
\begin{aligned}
\mathbb E\int\mathbf1_{\text{witness}}(t,X_t)\,dt
&\le\sum_j\min\{\ell_j,L/n_j\}\\
&\le C_{\beta,L}\,n_{\min}^{-1/(1+\sigma)}\sum_j\ell_j\\
&\le C_{\beta,L}T\,n_{\min}^{-1/(1+\sigma)}.
\end{aligned}
\tag{SF4.5}
\]

Thus this family of repeated terminal-aperture witnesses cannot carry a fixed positive occupation as its frequencies increase. This covers variable block lengths and frequencies, rather than only an equally spaced sawtooth.

**Limits of SF4.** It does not prove that all projected concentration is confined to terminal apertures. Nor does it assume that the required near-Haar initial phase condition automatically holds at later blocks. Inherited microscopic correlations can violate that condition. SF4 only proves the obstruction for the defined fresh-phase/aperture mechanism. SF1--SF2, in contrast, are exact whole-spacetime statements for the entire single-focus N10 family and require no aperture assumption.

## SF5 — The unresolved escape: genuinely coupled different focal times

The most direct way to escape SF1 is to make later coefficients depend on another focal coordinate. Its initial value is not independent of the same initial velocity once the earlier focal coordinate has been revealed. Indeed, for two distinct constants `tau1,tau2`,

\[
[(X_0+\tau_2V_0)-(X_0+\tau_1V_0)]\bmod P
=[(\tau_2-\tau_1)V_0]\bmod P.
\]

The right side is a nonconstant deterministic function of the continuously distributed `V0`. Hence the pair of focal angles cannot be independent of `V0`. The independence argument proving SF1 cannot simply be applied after introducing the second angle.

Two possible mechanisms were examined but not completed:

1. **Phase inheritance at a focus reset.** Changing a focus by `h` changes the phase by `hV`. To preserve microscopic concentration through this change, the velocity must have suitable conditional concentration modulo the corresponding phase period. Global velocity-slab estimates do not control such conditional periodic sets. The existing invariant-density construction supplies receiving-velocity concentration, but it does not prove the required joint phase alignment. This missing joint estimate is load-bearing.
2. **Hierarchies of different focal times.** A new very fine shell can create concentration in a phase `x+(tau_j-t)v`. Away from `tau_j`, this phase oscillates rapidly in velocity. A plausible obstruction is that integrating over velocity washes out the new factor except near its focal time. Existing weak two-scale convergence does not establish the strong projected-marginal estimate needed to prove that claim. It must not be substituted for a quantitative velocity averaging statement.

There is an additional design constraint: physical shell locations for two different focal times are proportional to `1/(n_j|tau_j-t|)`. Fixed separation of their nominal frequencies does not automatically keep these moving shells disjoint for every time. Summing full-amplitude shell families without controlling such overlaps can violate the prescribed upper ellipticity bound. Time partitioning or a rigorously controlled overlap rule would be needed in a genuine multi-focus construction.

## Current result and next precise task

**Established here:** the actual N10 family satisfies a uniform square-root occupation modulus on arbitrary spacetime sets, and uniform strong `L^p` spatial-spacetime density bounds for every `1<p<2`. Its fixed-time concentration therefore cannot by itself be promoted to spacetime concentration by adding shells within the same focused coordinate. Closed affine phases have only one focus, and fresh-phase repeated terminal apertures satisfy the quantitative vanishing bound (SF4.5).

**Unresolved:** the projected spacetime occupation modulus for the full increment-even elliptic class. A concrete next test is a two-focus, two-shell-block process with coefficients assigned to disjoint time blocks: determine whether the conditional velocity phase at the first block's endpoint permits the second block to preserve spatial concentration away from both terminal apertures. The calculation must track the joint focal-angle/velocity law and cannot use only its marginal concentration. None of the results here is presented as a failure of the target Holder estimate.
