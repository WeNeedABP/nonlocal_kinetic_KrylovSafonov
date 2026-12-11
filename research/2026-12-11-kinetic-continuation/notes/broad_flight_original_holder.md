# A short flight from a broad genuine jump and the original Hölder estimate

**BFO39, version 1.** Restricted target theorem. Use KOC39,
[kinetic_occupation_compactness.md](kinetic_occupation_compactness.md),
blob 468ce0fb22a01da028b84de90ea0b6638959d55a. The proof uses its
positive-age spatial $L^2$ bound twice, on very different scales.
It does not assume a transition density or positive-measure support
for either phase law.

**Conclusion.** Write $\sigma=2s$, $\theta=\lambda/\Lambda$.
There is a dimensional $c_d>0$ for which the exact target has an
affirmative answer throughout
$$
             0<\sigma\le {c_d\theta\over\log(e/\theta)}.       \tag{1}
$$
No extra coefficient hypothesis is used. The exponent is existential.
In $d\ge2$ this improves the dependence on small $\theta$ in the
two-mark theorem ASH29. In $d=1$ the earlier linear sector remains
stronger. No assertion for general intermediate orders follows.

## 1. Positivity of limits

Use the time/space normalization of KOC39. Work first with the
following particularly simple true processes, which suffice below.
A state-independent stable background of multiplier $\sigma$ is
augmented by thinning a Poisson proposal of finite rate for the
residual row on a finite symmetric annulus. The annulus, rate and
measurable deterministic state-dependent acceptance may vary from
process to process. Always retain the two uniform multiplier bounds,
evenness, full background and $X'=V$. Between proposal times the
path is the integrated additive background. This constructs the
process successively, with ordinary independent future increments
of the driving Poisson measures. The same description applies after
a specified proposal or background jump. Only the velocity noise has
jumps. Uniformly on starts in a bounded ball, KOC39 gives strong
$L^1(dt\,dx)$ precompactness of the spatial occupations on
$I=[1/2,1]$.

We claim any such limit has strictly positive density almost everywhere
on $I\times\mathbb R^d$. Here are details addressing the dependence
on the small flight time. For any bounded Borel set $E$ of positive
Lebesgue measure in $(1/2,1)\times B_M$, trim the time interval by
a fixed positive amount at both ends, retaining positive measure.
Keep the name $E$ for the trimmed set. We give a uniform positive
lower bound for the mass assigned to $E$, allowed to depend on $E$.

Choose $R$ so that the pre-state $|X|+|V|\le R$ has probability at
least $1/2$ at every deterministic time, by KOC39 (8). For small
$h>0$, at times $s$ in $[1/2,1-2h]$ use background jumps from
such pre-states, thinned to have absolute postvelocity $u$ uniform
in $B_{D/h}$ at total rate $c h^\sigma$. Here $D>2(M+R+1)$ is
fixed. This is possible since the density
$\sigma|u-V_{s-}|^{-d-\sigma}$ dominates $c h^{d+\sigma}$ on
that ball. Independent marks for thinning can be added without
changing physical trajectories. Retain only the first such jump.
The probability of having previously used one is at most $c h^\sigma$
by compensation. Thus its time and prehistory law has time marginal
between $(c/4)h^\sigma ds$ and $c h^\sigma ds$ on the displayed
interval for small $h$, and the conditional postvelocity is uniform.
This uses only predictable eligibility. Equivalently compute the
expectation by inserting the selected Poisson jump at $s$, with the
previous no-selection indicator, then running the unchanged future.
The assertion follows from independence of future increments for
finite-rate proposals and Poisson compensation for the background
(approximate the marked subchannel by omitting $|w|\le\epsilon$
and use its bounded selected rate). There is no conditioning on future
quietness in the intensity.

For each such record average observation times $t=s+h\tau$ with
$1\le\tau\le2$ uniformly, and retain as a positive submeasure the
future event
$$
              \sup_{s\le l\le s+2h}|V_l-u|\le B r,\qquad
                          r=h^{1/\sigma}.
$$
By KOC39 (8) this event has conditional probability at least $1/2$
for every launch, with $B$ fixed large. Divide the resulting measure
by $c h^\sigma$, and call it $\zeta_h$ on $(t,x)$. The original
occupation dominates $c h^{1+\sigma}\zeta_h$ since at most one
record is used and the time density in the window is $1/h$.

**Uniform $L^2$ bound.** Condition on $s$ and the prehistory, writing
$x_0=X_s$. Partition the velocity ball into pieces of cubes of side
$r$ and centers $u_j$. Each has probability at most $C(hr)^d$.
On one nonempty piece, subtract the free flight with velocity $u_j$
and divide velocity by $r$, space by $hr$, and elapsed time by $h$.
The transformed row satisfies the identical KOC39 bounds by
$hr^{-\sigma}=1$. The transformed initial velocity is bounded and
the position is zero. On the retained event, the new velocity stays
in a fixed ball and the new position stays in a fixed ball. Its
occupation is therefore dominated by the unrestricted one with a
fixed nonnegative smooth velocity cutoff equal to one on that ball.
KOC39 on $[1,2]$ (a fixed kinetic dilation of its unit interval)
bounds the resulting $L^2(d\tau\,dy)$ norm by a fixed constant.

Returning to $(\tau,x)$ multiplies that norm by $(hr)^{-d/2}$.
The tubes $|x-x_0-h\tau u_j|\le C hr$ have bounded overlap at each
$\tau\in[1,2]$. Squaring the weighted sum thus costs at most a fixed
constant times $(hr)^{-d}$ times the sum of squared piece masses,
which is bounded uniformly in $h$. This holds for every prehistory.
Average over prehistories at fixed $s$ and use the upper rate bound.
If $g_s(\tau,x)$ denotes that weighted density, the density of
$\zeta_h$ is
$$
                  \int_1^2 g_{t-h\tau}(\tau,x)d\tau ,
$$
with $g_s=0$ outside the launch interval. Cauchy--Schwarz and the
change of variable $s=t-h\tau$ prove the uniform space-time $L^2$
bound. Conditional densities can be taken jointly measurable by
differentiation of the measure kernels.

**Lower bound on tests.** On that event,
$|X_{s+h\tau}-x_0-h\tau u|\le2Bhr$. For any nonnegative continuous
test $\phi$ compactly supported inside the trimmed ambient cylinder
(or a slightly wider one inside $(1/2,1)\times B_{M+1}$),
uniform continuity gives
$$
 \int\phi\,d\zeta_h\ \ge\
             c_1\int\phi(t,x)\,dt\,dx-C\omega_\phi(2Bhr).      \tag{2}
$$
Indeed the uniform $u$ makes $x_0+h\tau u$ have a density bounded
below on $B_{M+1}$, uniformly in $x_0,s,\tau$. Keep half the ideal
test using the conditional event probability, subtract the uniform
modulus error, and integrate the lower time rate. The trimmed times
are covered for every $\tau$ when $h$ is small enough. Constants
are independent of the process. Approximate $1_E$ by one such test
in both $L^2$ and $L^1$. The uniform density bound pays the $L^2$
error. Taking $h$ sufficiently small after choosing the test gives
$\zeta_h(E)\ge c_1|E|/2$. Now fix this $h$ before any sequence limit.
This proves the positivity claim, including for sets with empty
interior. It follows that two sequences of the indicated laws starting
in bounded sets cannot have spatial overlap
$\int\min(m_0,m_1)dt\,dx$ tending to zero on $I$: take simultaneous
strong limits and use positivity on a finite box. Here $m_i$ are
their spatial occupation densities.

## 2. Reduction directly from the classical problem

We include the localization to avoid an ancient-profile regularity
assumption. This uses the same-time idea of STF and the spatial
ambiguity observation of SPR35, with no change to the original equation.
Work at the physical tuple with (1), shrinking its dimensional constant
to ensure $\sigma\le1/2$. Fixed kinetic dilations and a fixed multiple
of time and position permit the KOC normalization. Equivalently one
may work on the original domain and apply the preceding occupation
argument after normalization on any fixed positive time interval.
In either case all buffers and constants can depend on the tuple.

Suppose no uniform positive interior exponent exists. For each small
$\alpha>0$ the uniform equal-time estimate with distance
$\rho=|\Delta v|+|\Delta x|^{1/p}$, $p=1+\sigma$, and exponent
$\alpha$ must fail on the patch
$[3/8,1)\times B_{5/8}\times B_{5/8}$. We justify this implication.
If the slice bound held there, normalize the two data bounds to have
sum at most one. At an interior free characteristic use translated
coordinates $(x,v)$ moving with its central velocity. For a small
time difference $l$ set $r=l^{1/\sigma}$ and use the phase penalty
$$
 C_0 r^\alpha\{\langle v/r\rangle^q-1+
                    \langle x/r^p\rangle^{q/p}-1\},
                    \qquad \alpha<q<\sigma ,
$$
where $\langle y\rangle=(1+|y|^2)^{1/2}$. On a fixed buffered
phase patch the maximum after subtracting this penalty and the
minimum after adding it are achieved at $|v|\le Cr$, $|x|\le Cr^p$,
with error from the central value at most $Cr^\alpha$, by the slice
bound. At any maximizing point the transport of the penalty costs
$Cr^{\alpha-\sigma}$, and its velocity integral costs the same by
scaling and $q<\sigma$. Compare to the penalty on a fixed inner
velocity ball and bound all remaining actual tails by the data bound.
The upper envelope has upper derivative at most $C r^{\alpha-\sigma}+C$,
and the lower one has the opposite bound. This follows by compactness
of the set of winners and the classical time derivative, or by a
one-dimensional touching test. The inner extremal inequalities used
here hold everywhere: truncate at a fixed buffered mark radius, bound
the outer tail absolutely almost everywhere by Fubini and the essential
data bound, then use continuity of the transport and inner extremals.
For this small-order range local classical first derivatives already
give domination at zero. This also accounts for exceptional source
values. Integrating over $l$ proves the characteristic bound $C l^{\alpha/\sigma}$.
Comparing at equal time for the remaining displacement yields the
Euclidean exponent $\alpha/p$ on the target. Fixed larger separations
are bounded by the data. This proves the implication.

Choose $\alpha_n\downarrow0$, $0<\alpha_n<\sigma/4$, and normalized
classical solutions with slice seminorm on that patch tending to
infinity. We describe the choice of pairs more precisely. Work on
the larger region $1/4<t\le t_n<1$, $|x|,|v|<3/4$, where the cap
$t_n$ includes the offending pair. Use
$$
 b(t,x,v)=\min(1,t-1/4,3/4-|x|,3/4-|v|)
$$
and the supremum $S_n$ of the quotient of the slice difference by
$\rho^{\alpha_n}$ multiplied by the smaller $b$ to the power
$\alpha_n/\sigma$. It is finite for the individual classical input
by compact interior regularity and can be made to diverge by the
fixed buffers of the offending pair. Choose pairs within a factor
$1-o(1)$ of $S_n$. Denote their distance by $r_n$, smaller weight
by $b_n$, and positive value gap by $A_n$. Put
$R_n=b_n^{1/\sigma}/r_n$. Then
$$
 A_n\ge (1-o(1))S_n R_n^{-\alpha_n},\qquad R_n\to\infty,
              \quad A_n^{-2}R_n^{-\sigma}\to0.                \tag{3}
$$

Use backward elapsed time about the low endpoint $(t_*,x_*,v_*)$,
reflecting position for forward flight. Specifically evaluate the
solution at
$$
        (t_*-r_n^\sigma t,\ x_*-r_n^\sigma t v_*-r_n^p x,\
                                  v_*+r_n v)
$$
and subtract the low value and divide by $A_n$, to obtain $U_n$.
The anchors have values 0 and 1 and bounded normalized coordinates.
On $0\le t\le1$, $|x|,|v|\le cR_n$ all the original weights are
at least $b_n/2$ for small fixed $c$ and large $n$, by
$r_n^\sigma/b_n=R_n^{-\sigma}$ and $b_n\le1$.
Thus at equal times on this box
$$
             |\Delta U_n|\le (1+o(1))\rho^{\alpha_n}.          \tag{4}
$$
In fact the coefficient is at most $2^{\alpha_n/\sigma}/(1-o(1))$.
Extend $U_n$ smoothly by cutoff beyond a smaller box, with absolute
bound $2/A_n$, keeping it unchanged on the half box. Here a smooth
cutoff preserves the given classical regularity. This modification
is used only with the explicit tail error below.

On the quarter box $D_t=\partial_t+v\cdot\nabla_x$ and the physical
velocity generator satisfy
$$
              |D_t U_n+L_{q_n} U_n|\le\epsilon_n\to0           \tag{5}
$$
for a measurable even row between the fixed bounds, equal to the
lower constant off a finite annulus. Indeed restrict the rescaled
equation to marks up to $cR_n/4$. The entirety of the original
discarded tail and of the substituted tail costs
$C A_n^{-1}R_n^{-\sigma}$ using the global-in-velocity bound,
and the source costs $r_n^\sigma/A_n$. Take the inner extremal
inequalities from almost everywhere to everywhere by continuity as
above. On this fixed classical stage the contribution of marks inside
a sufficiently small radius can be made uniformly less than $1/n$,
by bounded local first derivatives and $\sigma<1$. On the remaining
annulus interpolate between the two even extremizers for the paired
velocity increments to realize the clipped desired value. If their
values agree take either. This is a measurable row, extended by the
lower constant outside the test region. The sign in (5) follows by
differentiating the displayed backward coordinates. No claim of
agreement of the new row with the original on exceptional sets, or
of a symmetry in source and receiver, is required.

## 3. Vanishing energy forces incompatible occupations

Run two independent full processes as in Section 1 from the anchors
with this row. Stop each upon first leaving the quarter box or at
time 1, evaluating the cutoff function at the actual postjump state.
Exit probability is $O(R_n^{-\sigma})$ by KOC39 (8) and flight.
The two stopped evaluations at time 1, denoted $Y_i$, differ from
their initial values plus square-integrable martingales by at most
$\epsilon_n$, by (5) and the finite-variation jump formula. At each
fixed stage the cutoff and its first derivatives are bounded, so the
compensated jump squares are integrable. On either exit the contribution
to $\mathbb E|Y_1-Y_0|^2$ is $o(1)$ by (3). On no exit use (4).
The terminal phase distances of the full laws have uniformly bounded
moments of order $3\sigma/4$ by (8), so
$\limsup \mathbb E|Y_1-Y_0|^2\le1$ (use the uniform integrability of
$\max(1,\rho)^{2\alpha_n}$). Since $\mathbb E(Y_1-Y_0)=1+o(1)$,
independence proves both variances tend to zero. The stopped
martingale isometry and the drift error therefore give, for both laws,
$$
 \sup_t\mathbb E|U_n(t\wedge T_i,Z_{t\wedge T_i})-i|^2=o(1),
 \quad
 \mathbb E\int_0^{T_i}\!\!\int
       |\Delta_w U_n(t,Z_{t-})|^2q_n(t,Z_{t-},w)
                       |w|^{-d-\sigma}dw\,dt=o(1).           \tag{6}
$$
These costs include all jumps through the stop.

Let $b_n^*(t,x)$ be the mean over $u\in B_1$ of the projection of
$U_n(t,x,u)$ onto $[0,1]$. For each fixed $R$ at senders $|V|\le R$
the true postvelocity density on $B_1$ is at least
$\lambda(1+R)^{-d-\sigma}$. Jensen, the contraction of projection
and (6) imply
$$
 \int_I\!\int |b_n^*(t,x)-i|^2 m_i^n(t,x)\,dxdt
                \le o_R(1)+ C R^{-\sigma}.
$$
Here $m_i^n$ are the full spatial densities from Section 1. The
remainder includes the velocity tail by (8) and the vanishing
probability of a prior exit. Let $n$ tend to infinity first and then
$R$ to infinity. Since $b^2+(1-b)^2\ge1/2$, this forces the spatial
overlap to tend to zero, contradicting Section 1. The contradiction
proves the claimed restricted target estimate.

## Relation to the earlier investigation

The equal-time quotient and characteristic comparison follow the
strategy of STF (13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43). The
common spatial test is the elementary part of SPR35
(38964f4d982e8d9c0745faa7ac9ad0a7fbc78ec3). ASH29
(4cb588b3b00b872aac4c22cea02941683ebfabaa) instead joins two
asynchronous marks using a Riesz potential. All steps needed above
are given directly for (1). The unresolved issue outside this range
is KOC39's absorption or a replacement for spatial compactness.
