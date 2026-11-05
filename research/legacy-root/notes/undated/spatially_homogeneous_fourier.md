# Spatial Fourier contraction for arbitrary radial kernels independent of position

**Status: COMPLETE AUXILIARY CANDIDATE, author checked; independent audit requested.** This proves a cutoff-uniform Fourier-semigroup estimate for the full ellipticity interval when the kernel is independent of x. Radius, direction, time, and base-velocity dependence are arbitrary measurable. The spatial independence is an additional hypothesis, so this is not the unrestricted target. The root worker owns the separate local Holder consequence.

The coalescing velocity coupling used below is SCP1–SCP6 in `scalar_coupling_probe.md`, frozen `45292c4a2feb92d0188446803beb88193493c48b`, with its all-dimensional extension FC5 in `focusing_coupling_probe.md`, frozen `d23a8fa861a6001693c303b3f300c2a46d23c454`. A separate audit of those files reports NO_GAP_FOUND. The steering, equal-mass restriction, complex cancellation, scaling, and semigroup iteration are proved here.

## SHF1 — Exact operator and theorem

Fix `d>=1`, `0<sigma<2`, and `0<lambda<=Lambda`. Let `delta>0`, and let the Borel increment coefficient satisfy

\[
k_\delta(t,v,w)=k_\delta(t,v,-w),\qquad
\lambda\le k_\delta\le\Lambda,\qquad
k_\delta(t,v,w)=\lambda\quad (|w|<\delta).
\tag{SHF1.1}
\]

There is no x dependence. The velocity process has generator

\[
L_t\phi(v)=\operatorname{P.V.}\int
[\phi(v+w)-\phi(v)]k_\delta(t,v,w)|w|^{-d-\sigma}\,dw.
\]

It is the explicit full additive lambda-stable process plus accepted finite proposals of intensity `(Lambda-lambda)1_{|w|>=delta}|w|^{-d-sigma}dw dt`; when `Lambda=lambda` the additional proposals are absent. The process is nonexplosive and its path laws are Borel in the starting time and state. These facts follow directly from the independent-noise recursion; no limiting rough process is invoked.

For `s<t`, `xi in R^d`, and a bounded Borel complex-valued terminal function f, define

\[
P_{s,t}^{\xi}f(v)
=\mathbb E_{s,v}\left[
\exp\left(i\xi\cdot\int_s^t V_r\,dr\right)f(V_t)\right].
\tag{SHF1.2}
\]

The norm below is the operator norm on bounded Borel functions with their pointwise supremum norm. There are `C,c>0`, depending only on `d,sigma,lambda,Lambda`, such that

\[
\boxed{\qquad
\|P_{s,t}^{\xi}\|_{\infty\to\infty}
\le C\exp[-c(t-s)|\xi|^{\sigma/(1+\sigma)}].
\qquad}
\tag{SHF1.3}
\]

The constants are independent of delta, every coefficient oscillation scale, the starting time, and the starting velocity. The velocity-valued complex measure

\[
M_{s,t,v}^{\xi}(A)
=\mathbb E_{s,v}\left[
e^{i\xi\cdot\int_s^t V_rdr}\mathbf1_{\{V_t\in A\}}\right]
\]

has total variation bounded by the same right-hand side, by the definition of the complex-measure variation norm.

## SHF2 — The velocity coalescence input

The audited coupling gives structural constants

\[
0<\gamma<\min(1,\sigma),\qquad C_0<\infty,
\]

such that two copies of the **same** scalar-in-state velocity evolution (SHF1.1), from any pair `u,u'` at a common time, have a measurable full-path coupling with meeting time tau, synchronous after meeting, satisfying

\[
\mathbb P(\tau>H)
\le C_0\min\left(1,|u-u'|^\gamma H^{-\gamma/\sigma}\right),
\tag{SHF2.1}
\]

and, for `beta=gamma/2`,

\[
\mathbb E\sup_{r\le\tau}|V_r-V'_r|^\beta
\le C_0|u-u'|^\beta.
\tag{SHF2.2}
\]

The estimate holds in every dimension by FC5. “Same evolution” allows arbitrary Borel time dependence and arbitrary base-velocity dependence. Its explicit shifted-minimum channels reset the velocity difference to zero or double it, while the unmatched even residual is supported above delta. Thus the coupled paths are measurable in the initial pair and time; at equal starts the synchronous choice is used immediately. The construction has no unaddressed explosion at the diagonal, as proved in SCP4.

Spatial independence is crucial: after the velocity values meet, the entire future velocity kernels agree, even when the two accumulated spatial integrals differ. This fact will be used only after the two steering branches have been chosen.

## SHF3 — Uniform two-branch steering over unit time

Fix a unit vector e and `0<eta<1/16`. From any starting time and velocity `v_0`, write

\[
S=\int_0^1(V_r-v_0)\,dr.
\]

There is a structural number `p_eta>0`, independent of delta, the coefficient, starting time, velocity, and e, such that each of the disjoint path events

\[
E_\pm=
\left\{|V_1-v_0|<\eta,\quad
\left|S\mp\tfrac\pi2e\right|<\eta\right\}
\tag{SHF3.1}
\]

has probability at least `p_eta`. We prove this directly, retaining the actual future state-dependent dynamics.

First translate the velocity by `v_0`; the translated coefficient is still in the same class. For the plus event, the two-jump skeleton with jumps `pi e` at time `1/4` and `-pi e` at time `3/4` has terminal velocity zero and integral `pi e/2`. Reversing both jumps gives the minus skeleton. Choose disjoint time windows about these two times and mark balls about the two specified jumps, all with radii `c eta`, where the fixed c is small enough that every such skeleton has terminal velocity and integrated-position error below `eta/4`. This follows immediately from the linear map

\[
(t_1,t_2,w_1,w_2)
\longmapsto\big((1-t_1)w_1+(1-t_2)w_2,\ w_1+w_2\big).
\]

Choose a radius `r_0<1`, to be decreased below. Split the original jump driver at `|w|=r_0`. All jumps larger than r_0 can be represented by the independent finite proposal measure

\[
dt\,|w|^{-d-\sigma}dw\,du,
\quad |w|>r_0,\quad0<u<\Lambda,
\]

with acceptance `u<=k_delta(t,V_{t-},w)`. The small driver consists of the additive symmetric part and, when needed, the remaining finite proposals below r_0; it is independent of this large proposal configuration. This decomposition works whether delta is smaller or larger than r_0.

Require exactly two large proposals, one in each selected time/mark neighborhood, with both u marks below `lambda/2`, and no other large proposal. Both prescribed jumps are accepted for every possible state. The probability is a strictly positive number bounded below in terms of the structural parameters and eta: the time windows have positive length, the mark balls remain in a fixed annulus around radius pi, and the total large-proposal rate is `Lambda |S^{d-1}| r_0^{-sigma}/sigma`. Rotation invariance of the reference measure makes the lower bound uniform in e.

Condition on the complete large-proposal configuration. The accepted small-jump sum M is still a square-integrable martingale for the conditional filtration. The small noise drivers are independent of the conditioned data, their acceptance remains predictable, and evenness cancels every finite-annulus drift. Including the infinite additive component causes no problem: it is the ordinary compensated small-jump limit. Uniformly in the conditioned configuration,

\[
\mathbb E\left[\sup_{r\le1}|M_r|^2
\,\middle|\,\text{all large proposals}\right]
\le C_{d,\sigma}\Lambda r_0^{2-\sigma}.
\tag{SHF3.2}
\]

The actual velocity minus its two-jump skeleton is M, and the integrated-position error has size at most `sup|M|`. Choose r_0 sufficiently small that the conditional probability of `sup|M|>=eta/2` is at most one half. Multiplying this conditional success probability by the positive large-proposal probability proves (SHF3.1), with a lower bound `p_eta>0`. This is not subtraction of an unconditional error from a rare steering event.

The events in (SHF3.1) themselves are Borel functions of the velocity path, irrespective of the proposal realization used to prove their probabilities. They are disjoint because their integrated-position centers are separated by pi and `2eta<pi`.

## SHF4 — Equal-mass sublaws and cancellation of an arbitrary terminal function

We now fix all parameters structurally. Choose A large enough that (SHF2.1), for two velocities in `B_eta(v_0)` and

\[
H=A\eta^\sigma,
\]

gives a failure probability at most `1/16`; this choice is independent of eta. Then choose eta small enough that `eta<1/16`, `H<=1`, and

\[
C_0(2\eta)^\beta H^\beta\,8^\beta\le1/16.
\tag{SHF4.1}
\]

Such an eta exists because the left side is `C A^beta eta^{(1+sigma)beta}`. Fix the total block length `L_0=1+H` and take any number

\[
0<p\le\min(p_\eta/2,1/4).
\]

Let `mathbb P` be the original velocity-path law on the steering interval `[0,1]`, from one fixed starting time and velocity. Put `m_\pm=mathbb P(E_\pm)>=p_eta`, and form the two subprobability measures

\[
\nu_\pm=\frac p{m_\pm}\,\mathbb P\big|_{E_\pm}.
\tag{SHF4.2}
\]

They both have mass p. Their disjoint support makes

\[
\nu_{\rm rest}=\mathbb P-\nu_+-\nu_-
\]

a nonnegative subprobability of mass `1-2p`. Extend each sublaw after time one with the original Markov velocity evolution. This decomposition is exact: no change of the marginal transition kernel is made.

For the purpose of estimating the sum of the two distinguished contributions, couple their normalized past laws `nu_+/p` and `nu_-/p`, for example independently. Conditional on the two realized pasts, their terminal velocities lie in the same ball `B_eta(v_0)`. Couple their future velocity paths over the common time interval `[1,1+H]` by SHF2. Each future marginal, conditional on its past, has exactly the original velocity law from its current velocity. The preceding different integrated positions do not enter its coefficient.

Let tau be the relative meeting time during this future interval. After meeting the two future velocities agree. By (SHF2.2) and Markov's inequality,

\[
\mathbb P\left(\left|\int_1^{1+H}(V_r^+-V_r^-)dr\right|>1/8\right)
\le 8^\beta H^\beta C_0(2\eta)^\beta\le1/16.
\tag{SHF4.3}
\]

Together with the meeting estimate, with conditional probability at least `7/8` both terminal velocities are equal and the future integrated-position difference has norm at most `1/8`. The estimates are uniform in the two pasts, so the same assertion holds after averaging them. On this good event the total scalar phase difference, for Fourier direction e, is within

\[
2\eta+1/8\le1/4
\]

of pi. The common deterministic contribution from the initial velocity cancels between the branches.

For any complex-valued terminal f with `||f||_infinity<=1`, equality of terminal velocities on the good event gives

\[
\left|e^{i e\cdot\int_0^{L_0}V_r^+dr}f(V_{L_0}^+)
+e^{i e\cdot\int_0^{L_0}V_r^-dr}f(V_{L_0}^-)\right|
\le1/4.
\]

On its complement this modulus is at most two. Therefore the expected modulus of the paired normalized contributions is at most `1/4+2/8=1/2`. Multiplying by their common mass p, and bounding the rest sublaw by its mass, proves

\[
|P_{s,s+L_0}^{e}f(v_0)|
\le(1-2p)+p/2\le1-p.
\tag{SHF4.4}
\]

This is valid for arbitrary bounded Borel complex terminal f, not only the constant function. It is the uniform operator contraction needed for iteration.

All conditional laws used here are concrete and measurable. The steering path kernel is Borel in the initial parameters; its two event probabilities are positive Borel functions, and (SHF4.2) is normalized restriction to Borel events. Their product supplies a measurable past coupling. The explicit velocity coupling in SHF2 supplies a Borel future kernel from the endpoint pair. Concatenating these kernels gives the described full-path coupling. No selection of a nonmeasurable optimal coupling, conditioning on a null event, or assumption of spatial mixing is involved.

## SHF5 — Kinetic scaling and time iteration

For `xi!=0`, put

\[
r=|\xi|^{-1/(1+\sigma)},\qquad e=\xi/|\xi|.
\]

Starting at time s and velocity `v_0`, rescale the velocity path by

\[
\overline V_u=(V_{s+r^\sigma u}-v_0)/r.
\]

Its coefficient is

\[
\overline k(u,z,w)
=k_\delta(s+r^\sigma u,v_0+rz,rw),
\]

which satisfies the same ellipticity and evenness bounds and has cutoff `delta/r`. The phase is

\[
\xi\cdot\int_s^{s+L_0r^\sigma}V_tdt
=L_0r^\sigma\xi\cdot v_0
+e\cdot\int_0^{L_0}\overline V_u du.
\]

The first term is a deterministic factor of modulus one. The terminal function becomes `z mapsto f(v_0+rz)` and keeps its supremum norm. Thus (SHF4.4) gives

\[
\|P_{s,s+L_0|\xi|^{-\sigma/(1+\sigma)}}^\xi\|_{\infty\to\infty}
\le1-p
\tag{SHF5.1}
\]

for every starting time, with the same p.

Because V is a Markov process independent of position, the additive phase has the exact composition rule

\[
P_{s,t}^{\xi}=P_{s,u}^{\xi}P_{u,t}^{\xi},\qquad s<u<t.
\tag{SHF5.2}
\]

Every interval, including a remaining partial block, has operator norm at most one. Applying (SHF5.1) to all full blocks gives

\[
\|P_{s,t}^{\xi}\|_{\infty\to\infty}
\le (1-p)^{\left\lfloor (t-s)|\xi|^{\sigma/(1+\sigma)}/L_0\right\rfloor}
\le\frac1{1-p}
 \exp\left[-\frac{-\log(1-p)}{L_0}
       (t-s)|\xi|^{\sigma/(1+\sigma)}\right].
\]

This proves SHF1.3. At xi=0 the trivial norm bound one is sufficient. Arbitrary measurable time variation is harmless because the same one-block constants apply to every shifted time interval. Reversing the physical time parameter or the sign of the spatial transport changes only the Fourier sign and gives the same estimate.

## SHF6 — Spatial density consequence

For a kinetic path `X_t=x+int_s^t V_r dr` from any deterministic `(x,v)`, its spatial marginal characteristic function is `exp(i xi dot x)P_{s,t}^xi 1(v)`. Hence it is integrable in xi by SHF1.3. Fourier inversion gives a continuous bounded spatial density and

\[
\left\|\frac{d\mathcal L(X_t)}{dx}\right\|_\infty
\le C(t-s)^{-d(1+\sigma)/\sigma},\qquad t>s.
\tag{SHF6.1}
\]

For completeness, one may convolve the spatial law with a Gaussian approximate identity, use the integrable Fourier bound and dominated convergence for the densities, and then identify the weak limit with the original law. This avoids assuming spatial absolute continuity beforehand. The estimate is uniform in starting velocity, delta, and the entire x-independent coefficient family. Killing before exit only decreases projected occupation; it does not require a separate Fourier equation for the killed process.

The proof uses spatial independence precisely in the future coupling after equal velocities and in the composition rule on velocity functions. For a general x-dependent kernel, the two steering branches have different positions and their future velocity operators need not coincide. The same-velocity coupling and the cancellation step would then be unjustified. No unrestricted x-dependent conclusion is claimed.
