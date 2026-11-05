# Two short ballistic resets give polynomial finite-rate overlap

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete finite-rate coupling candidate, author checked;
independent review requested. The velocity excursion grows with the
finite proposal rate. This is not the fixed-domain CSO lower bound.

Inputs: BCR's exact anticipative mark coupling and actual finite-proposal
construction; the elementary even-kernel maximal displacement estimate.
The new choice is a short flight of length `(1+N)^{-1}` and a wide
first reset followed by a bounded second reset. Suppressing the finite
remainder then has constant cost instead of `exp(-C N)`.

## SBR1. Precise class and conclusion

Fix d, `0<sigma<2`, positive ellipticity constants, and B>=1. The SAME
actual kinetic kernel, with backward drift `dX=-V dt`, acts on both
populations. Assume

\[
 K(z,h)=\nu_0(h)+R(z,h),\qquad
 0\le R(z,h)\le\overline R(h),\qquad
                         \int\overline R(h)\,dh\le N<\infty,              \tag{SBR1.1}
\]

where nu_0 is state independent and even, with

\[
 \ell|h|^{-d-\sigma}\le\nu_0(h)\le U|h|^{-d-\sigma}.
\]

The complete K is increment even and bounded above by
`Lambda |h|^{-d-sigma}`. This includes each TVA realizing kernel and
its SAC residual: after removing J use the positive even baseline
`lambda |h|^{-d-sigma}-J(h)`, which still has lower bound lambda/2,
and keep its original finite adaptive remainder. The baseline need
not be an exact stable power at every increment.

For any two starting phase states with `|x_i|+|v_i|<=B`, the actual
unkilled full-phase laws at time one have common mass at least

\[
                    c_B(1+N)^{-(d+2\sigma+2)}.               \tag{SBR1.2}
\]

The same lower bound, with another structural constant, holds for
their projected occupation measures on a common time interval inside
`[0,1]`, killed in a domain

\[
              B_{L_B}^{x}\times B_{C'_B(1+N)}^{v},            \tag{SBR1.3}
\]

where L_B is independent of N. Common initial probability laws supported
in the same bounded phase set are also allowed by averaging the
pointwise coupling. The construction uses only original jumps and
retains exact marginal laws; it is not coadapted.

## SBR2. Carve two reset channels from one common baseline

For a velocity radius R>=1, set

\[
 j_R={\ell\over4}(3R)^{-d-\sigma},\qquad
 D_R(h)=j_R\mathbf1_{|h|<3R}.
\]

Then `nu_0-D_R` is a positive state-independent even Levy density,
still bounded below by `(ell/2)|h|^{-d-sigma}` and above by the same
stable upper bound U. Its actual additive Levy process can be shared
between the copies.

Let H_R and H_1 be the uniform probability laws on velocity balls
B_R and B_1. At source velocities `|v|<=2R`, split off two independent
destination reset channels with rates

\[
 \kappa_1={j_R|B_R|\over4}\asymp R^{-\sigma},\qquad
 \kappa_2={j_R|B_1|\over4}\asymp R^{-d-\sigma}.              \tag{SBR2.1}
\]

Their increment densities are respectively
`kappa_1 H_R(v+h)` and `kappa_2 H_1(v+h)`. Each has height j_R/4 and
is supported in `|h|<3R`; their sum is dominated by D_R. Outside the
source gate `|v|<=2R`, each clock does nothing.

The remaining finite density

\[
 R(z,h)+D_R(h)
 -\mathbf1_{|v|\le2R}
       [\kappa_1H_R(v+h)+\kappa_2H_1(v+h)]
\]

is nonnegative and dominated by `overline R+D_R`. Its proposal rate
is at most `N+q_R`, with `q_R=int D_R <= C R^{-sigma}`. The carved
remainder is allowed to be non-even; the complete marginal generator
is the unchanged original K and is even.

## SBR3. A short flight and exact phase meeting

Choose a sufficiently small fixed `delta_0<=1/8` and a sufficiently
large fixed C_B, depending only on the displayed structural parameters
and B. Put

\[
              \delta={\delta_0\over1+N},\qquad R={C_B\over\delta}.          \tag{SBR3.1}
\]

Use common clocks for the two reset types and common additive noise
L with Levy density `nu_0-D_R`. Retain the event that:

1. the first wide-reset clock U lies in `[0,delta/4]`;
2. the first bounded-reset clock S lies in `[3delta/4,delta]`;
3. no additional wide-reset clock occurs before S;
4. no proposal of the remaining finite density occurs before S;
5. `sup_{r<=S}|L_r|<=R/8`.

The last event observes only noise up to S. Conditional on both clock
times, its probability is at least 3/4 after the structural choices,
by

\[
       \mathbb P\{\sup_{r\le\delta}|L_r|>R/8\}
                              \le C\delta R^{-\sigma}.       \tag{SBR3.2}
\]

Before U, the common additive noise cancels in the pair difference,
so `Delta X_U=x_0-x_1-U(v_0-v_1)`. At U, couple the two H_R marks,
conditional on the later clock S, so that their velocity difference is

\[
                       V_U^0-V_U^1={\Delta X_U\over S-U}.    \tag{SBR3.3}
\]

The shift has norm at most `C B/delta`, while R=C_B/delta. With C_B
large it is at most R/4. The overlap of H_R with this translate is
therefore at least a fixed `m_d>0`; use that translated matched part
and couple the leftover probability densities arbitrarily.

For EVERY choice of the future clock and both pre-reset histories,
each individual wide mark has exactly law H_R. Thus each marginal
mark remains independent of its future clock and has the required
conditional reset distribution. This is the same anticipative joint
coupling device as BCR; choosing a matching control without preserving
these marginal distributions would not suffice.

On the retained event, all velocity increments between U and S are
the common additive ones. Hence their difference is constant and
(SBR3.3) gives

\[
                              X_S^0=X_S^1.
\]

Both velocities stay in the source gate: before U they are bounded
by `B+R/8`, and after the wide reset by `R+R/4`. At S use one common
H_1 mark. The entire phase state now agrees, with common velocity in
B_1. Synchronize all subsequent original noise and proposals. Since
the time and phase state agree and the kernel is the same, the paths
remain equal forever.

## SBR4. Probability, travel distance, and occupation

The clock and no-proposal probability, followed by the matching and
bounded-baseline-noise probabilities, is bounded below by

\[
 c\,\kappa_1\kappa_2\delta^2
   \exp[-(N+q_R+\kappa_1+\kappa_2)\delta]
           \ge c\,\delta^2R^{-d-2\sigma}.                  \tag{SBR4.1}
\]

Here `N delta<=delta_0`, and the other rates times delta are uniformly
bounded. Substituting (SBR3.1) proves (SBR1.2). This construction handles
arbitrary dimension; the translated overlap is that of two d-dimensional
balls, not a one-dimensional crossing argument.

Although the velocity reaches order R, its duration is at most delta.
The entire pre-meeting spatial displacement is at most `C delta R`,
which is independent of N. Thus all successful paths before S lie in
one fixed spatial ball. After the bounded second reset, the complete
original even kernel has a structural probability, say at least 3/4,
of keeping its velocity in a fixed ball for the remaining interval
through time one.
The maximal inequality uses the stable upper bound and starts from
B_1; it is uniform in N and in the measurable coefficients. Enlarge
the fixed spatial radius to contain that subsequent bounded-speed
motion, and choose `C'_B>=2C_B/delta_0` in the velocity radius large enough.

The clock/no-proposal/noise events and matching marks used above reveal
no noise after S. Conditional on the meeting, the original shared
future construction therefore gives that survival bound. Since
`S<=1/8`, the shared surviving occupation on, for example, `[1/2,3/4]`
is a common positive submeasure. Its mass is bounded below by a fixed
multiple of (SBR4.1), proving the killed-occupation version (SBR1.3).
Any fixed SAC discount only multiplies the bound by another positive
constant.

## SBR5. Exact limitation for the research target

BCR keeps a fixed velocity domain and pays an exponential no-proposal
cost over a fixed flight. SBR trades that cost for velocity excursions
of size `1+N` and obtains a polynomial success probability. This does
not improve the fixed-domain CSO assertion as stated: its processes
are killed on leaving a fixed velocity ball, so the wide first reset
would already kill them when N is large.

For a global ancient profile one may instead enlarge its equation and
clipping regions, but WCR's near-[0,1] allowance then grows with the
velocity radius, and TVA supplies no quantitative relation between its
finite proposal rate and the desired approximation error. A comparison
of `alpha` with the polynomial loss in N must therefore be proved;
it cannot be assumed by an unquantified diagonal choice. The result is
an exact finite-rate bridge and a sharper parameter tradeoff, not an
all-order Holder conclusion.
