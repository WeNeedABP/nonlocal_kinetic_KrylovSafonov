# Common-noise conditioning destroys a uniform random-clock overlap bound

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: complete auxiliary candidate, author checked; independent review
requested. This refutes the STRONG conditional-noise bridge in RSF, including
its clock-averaged version. It does not refute the unconditioned overlap in
CSO or the exact Holder target. In fact every kernel constructed below is
independent of the spatial base variable, a class already covered by XH.

Complete inputs read:

- `invariant_measure_probe.md`, blob
  `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, especially Section 2 and IM2;
- `fixed_initial_forward_concentration_20261025b.md` (FIC), blob
  `250b9711a583fab99f4065d3afe7f30d28383f69`, including the uniform reset
  mixing estimate for EVERY initial probability;
- `causal_clock_one_jump_overlap_20261027a.md` (CJO), blob
  `a814b5760e8f238884ed2adca0b676dfc19fa492`;
- `residual_jump_shooting_folds_20261027a.md` (RSF), blob
  `e91a160582fe0935900730cb1d8eba53aae7b48a`.

The parent suggested examining CJO's multiplicity bridge and the exact
initial-law scope of FVA. The construction below uses the stronger FULL
all-scale lower-bound concentration input FIC, not FVA's weaker kernel class.
Its new ingredient is a very short velocity-writing stage, followed by pure
common additive noise and observation at an unknown later clock.

## CCO1. Precise statement and the conditioning being disproved

Fix any order `0<sigma<2` and any strict physical ellipticity pair
`0<lambda<Lambda`. Work in dimension one, with backwards drift `X'=-V`.
There are kernels `K_N(t,v,w)`, independent of x and even in w, with

\[
 \lambda |w|^{-1-\sigma}\leq K_N(t,v,w)
                       \leq\Lambda |w|^{-1-\sigma},             \tag{CCO1.1}
\]

and the following properties.

Each kernel is the sum of a state-independent even Levy density `mu_N(w)`
and a nonnegative adaptive finite-proposal density. All adaptive proposals
occur before a deterministic time `tau_N -> 0`. Below the smallest selected
shell, the kernel is exactly the constant stable density
`a_0 |w|^{-1-sigma}`, with `a_0=(lambda+Lambda)/2`.

Use ONE realization omega of the additive Levy path and all adaptive
proposal times, increments and uniforms for the entire family of initial
velocities. Start at either `x_0=1` or `x_1=0`, with the SAME initial law

\[
                  \rho(v)={1\over8}{\bf1}_{[-4,4]}(v).          \tag{CCO1.2}
\]

The initial velocity is independent of that complete noise in each marginal.
Let `mu_i^{s,omega}` be the conditional image of rho under the actual
position at time `s`, as in RSF1. It has the finite-branch density
`p_i(s,omega,x)` for every individual finite proposal history.

Then

\[
 \mathbb E\int_1^2
        \|\mu_0^{s,\omega}\wedge\mu_1^{s,\omega}\|\,ds
                              \longrightarrow0.               \tag{CCO1.3}
\]

The clock can be an independent uniform variable on `[1,2]`, sampled only
after the coefficient and the complete process are specified. It is not
known by any acceptance rule. The same conclusion holds for any observation
clock with a fixed bounded density on this interval.

Moreover, the expected sum of the absolute values of ALL finite adaptive
proposal increments before time two tends to zero. This includes rejected
proposals and therefore bounds the variation of every accepted branch
simultaneously. There is no omitted lower stable noise and no anticipative
policy. No small-total-variation assertion is made about the additive
baseline when `sigma>=1`.

There are events `G_N` with `P(G_N)->1` such that the weighted product in
CJO3 has both a positive lower bound and a finite upper bound on `G_N`,
uniformly in N. Nevertheless, for every fixed `K<infinity`,

\[
 \liminf_{N\to\infty}\mathbb E\left[{f1}_{G_N}
   \int_1^2\!\int s\,p_0p_1\,
               {f1}_{\{p_0+p_1>K\}}\,dx\,ds\right]>0.        \tag{CCO1.4}
\]

Thus the conditional weighted-product uniform-integrability premise
suggested in CJO4 is false even in the full all-scale class. Its failure
does not imply failure of the actual UNCONDITIONED common mass, because
averaging the noise can restore overlap before the minimum is taken.

## CCO2. The microscopic input, with an almost-full mass conclusion

Put `epsilon=(Lambda-lambda)/2`. IM2 supplies, for each sufficiently large N,
disjoint shells

\[
 S_{N,j}=\{1/n_j\leq|z|<2/n_j\},\qquad n_{j+1}>2n_j,
\]

and the circle generator with multiplier

\[
 b_N(y,z)=a_0+\varepsilon\sum_{j=1}^N
                       \cos(n_jy){\bf1}_{S_{N,j}}(z).          \tag{CCO2.1}
\]

Its invariant probability pi_N and a compact circle set `F_N` satisfy

\[
        H(F_N)\leq C/N,\qquad \pi_N(F_N)\geq1-C/N.             \tag{CCO2.2}
\]

Here and below C may depend on the fixed order and ellipticity tuple.
To obtain a compact set from IM2's Borel set, use inner regularity of pi_N
and spend another `1/N` of its mass; its Haar measure does not increase.
Choose `eta_N>0` small enough that its closed circle neighborhood satisfies

\[
                       H(F_N^{\eta_N})\leq 2C/N.               \tag{CCO2.3}
\]

This is possible by continuity from above of Haar measure on the compact
circle. We may decrease eta_N to be at most one.

FIC1 proves a reset rate `gamma>0` independent of N such that

\[
     \|\nu P_t^N-\pi_N\|_{\rm TV}\leq e^{-\gamma t}            \tag{CCO2.4}
\]

for EVERY initial probability nu on the circle. Choose a finite `T_N>=1`
such that `exp(-gamma T_N)<=1/N`. No invariant or concentrated initial law
is used in what follows.

## CCO3. Compress the write stage and realize it with common actual noise

For a scale `delta_N>0`, to be chosen LAST in this section, set

\[
                    \tau_N=\delta_N^\sigma T_N.               \tag{CCO3.1}
\]

Write `S_N=union_j S_{N,j}`. Define the state-independent baseline

\[
 \mu_N(w)=\big[a_0-\varepsilon
                    {\bf1}_{S_N}(w/\delta_N)\big]
                                      |w|^{-1-\sigma}.         \tag{CCO3.2}
\]

It lies between the full stable densities of strengths lambda and a_0.
Use it at all times. Before tau_N, add

\[
 R_N(v,w)=\varepsilon\sum_j
    [1+\cos(n_jv/\delta_N)]
       {\bf1}_{S_{N,j}}(w/\delta_N)|w|^{-1-\sigma};             \tag{CCO3.3}
\]

after tau_N, set R_N to zero. The resulting kernel is (CCO2.1) at the
scaled variables before tau_N, and is the baseline afterwards. Equations
(CCO3.2)--(CCO3.3) prove (CCO1.1) pointwise.

Let L be the additive process with density mu_N. Independently, before
tau_N propose increments with density

\[
       2\varepsilon {\bf1}_{S_N}(w/\delta_N)|w|^{-1-\sigma}.
\]

At a mark in shell j, accept with probability
`[1+cos(n_j v/delta_N)]/2`, using a fresh uniform. This is an ordinary
finite Poisson proposal process for each N. The same proposal history and
uniforms can be used for every initial v. No derivative or uniform bound
on its number of branches is assumed.

Let Z_N be the sum of the absolute values of ALL proposal increments.
Define the finite microscopic number

\[
 D_N=2\varepsilon\int_{S_N}|z|^{-\sigma}\,dz,
 \qquad A_N=N T_N(1+D_N).                                    \tag{CCO3.4}
\]

Direct scaling of the Poisson compensator gives

\[
              \mathbb E Z_N=\delta_N T_ND_N.                  \tag{CCO3.5}
\]

For `sigma<1`, D_N is even bounded uniformly in N, since all shells are
inside `|z|<2`. For the other orders it need not be, but it is finite for
every already fixed N. No bound uniform in N is needed for the next choice.

Choose delta_N so small that

\[
 \begin{gathered}
 \delta_N\leq1/N,\qquad
 \tau_N<1/2,\qquad
 A_N\delta_N\leq {1\over100N},\qquad
 \tau_N A_N\leq\eta_N/2.                                    \tag{CCO3.6}
 \end{gathered}
\]

Every condition is achievable because N, T_N, A_N and eta_N are fixed
before delta_N tends to zero and sigma is positive. With

\[
                G_N=\{Z_N\leq A_N\delta_N\},                 \tag{CCO3.7}
\]

Markov's inequality and (CCO3.5) give `P(G_N^c)<=1/N`. Also
`E Z_N<=A_N delta_N/N<=1/(100N^2)`, proving the claimed vanishing
proposal variation. The baseline was never suppressed or conditioned
to be small.

At the end of the write stage, scaling the circle generator yields

\[
       \mathbb P\{V_{\tau_N}/\delta_N\bmod2\pi\notin F_N\}
                                                        \leq C/N.        \tag{CCO3.8}
\]

Indeed its circle time is exactly T_N, and (CCO2.4) applies to the
projection of the fixed initial law (CCO1.2), whatever that projection is.

## CCO4. Exact conditional branches and the good velocity image

Condition on the complete baseline path and the finite proposal history.
For each initial v, write

\[
 A(v)=\sum_{r\leq\tau_N}\Delta J_r(v),\qquad
 B(v)=\sum_{r\leq\tau_N}r\,\Delta J_r(v),                     \tag{CCO4.1}
\]

where the accepted increments depend measurably on v through the actual
thinning rule. On each accepted/rejected branch b, these are constants
`A_b,B_b`. With

\[
                         C_s=-\int_0^sL_r\,dr,
\]

the exact post-write shooting formula is

\[
 F_i(s,v)=x_i-s[v+A(v)]+B(v)+C_s,\qquad 1\leq s\leq2.         \tag{CCO4.2}
\]

This identity is valid for every sigma; additive paths are cadlag and
locally bounded, so their time integral exists even when their jump
variation is infinite. On G_N, simultaneously on every branch,

\[
 |A_b|\leq A_N\delta_N,\qquad
 |B_b|\leq\tau_NA_N\delta_N\leq\eta_N\delta_N/2.               \tag{CCO4.3}
\]

Define the good initial-velocity subset and its complement mass by

\[
 \mathcal D_N(\omega)=
 \{v\in I:[v+A(v)+L_{\tau_N}]/\delta_N\bmod2\pi\in F_N\},
 \quad
 \beta_N(\omega)={1\over8}|I\setminus\mathcal D_N(\omega)|.
                                                                    \tag{CCO4.4}
\]

The law in (CCO3.8), together with independence of initial velocity and
noise, says

\[
                           \mathbb E\beta_N\leq C/N.          \tag{CCO4.5}
\]

Define the random receiving fan at time s by

\[
 E_i^N(s,\omega)=x_i+C_s+sL_{\tau_N}
                   -s\delta_N(F_N^{\eta_N}+2\pi\mathbb Z).   \tag{CCO4.6}
\]

On G_N, (CCO4.2)--(CCO4.4) imply
`F_i(s,v) in E_i^N(s,omega)` for every `v in mathcal D_N` and every
`s in [1,2]`. Consequently

\[
                    \mu_i^{s,\omega}((E_i^N)^c)
                                      \leq\beta_N(\omega).   \tag{CCO4.7}
\]

The same random translation occurs in both fans. It is allowed to depend
on the conditioned additive path; this is exactly why these fans do not
give small deterministic receiving sets for the unconditioned law.

## CCO5. The unknown observation clock reduces the conditional common mass

We use the following elementary periodic averaging bound. If E is any
circle Borel set of Haar measure h, `|a|>=1`, and y is arbitrary, then

\[
                 \int_1^2 {\bf1}_{E+2\pi\mathbb Z}(y+a/s)ds
                                                  \leq C h.  \tag{CCO5.1}
\]

To prove it, put `u=y+a/s`. The inverse Jacobian is at most `4/|a|`;
the u interval has length `|a|/2` and intersects at most
`|a|/(4pi)+2` periods. Each full or partial period contributes at most
`2pi h`. The resulting upper bound is `(2+16pi/|a|)h`, which is
bounded by a fixed constant times h. No boundary regularity of E is used.

For fixed omega in G_N and each fixed initial v, the acceptance branch
has already been completely decided before time one. In (CCO4.2),
membership of `F_0(s,v)` in the OTHER fan `E_1^N(s,omega)` is equivalent to

\[
 {v+A(v)+L_{\tau_N}\over\delta_N}
       +{x_1-x_0-B(v)\over s\delta_N}
                  \bmod2\pi\in F_N^{\eta_N}.                  \tag{CCO5.2}
\]

The numerator `x_1-x_0-B(v)` has magnitude at least `1/2`, while
delta_N can be taken below `1/2`. Thus (CCO5.1) applies uniformly in
v, the branch, and omega. Integrating the initial probability yields

\[
        \int_1^2\mu_0^{s,\omega}(E_1^N(s,\omega))ds
                           \leq C H(F_N^{\eta_N})\leq C/N.    \tag{CCO5.3}
\]

For any two probability measures and any measurable E,
`||mu_0 wedge mu_1|| <=mu_0(E)+mu_1(E^c)`. Apply this with the fan
of population one. Equations (CCO4.7) and (CCO5.3) give, on G_N,

\[
 \int_1^2\|\mu_0^{s,\omega}\wedge\mu_1^{s,\omega}\|ds
                                     \leq C/N+\beta_N(\omega). \tag{CCO5.4}
\]

Outside G_N use the trivial upper bound one. Taking expectations and
using (CCO4.5) proves (CCO1.3), with rate at most C/N.

This proof expressly uses that a branch is fixed before the later clock.
It does not give the acceptance rule any knowledge of that clock.
The clock averages through increasingly thin periodic receiving fans;
it does not supply a lower overlap once many branches are available.

## CCO6. Product cancellation survives, but its uniform integrability fails

We first add an upper bound to CJO3. Suppose its branch offsets satisfy
`|B_i,b|<=b_0` and `2b_0<=Delta/2`. With the notation there, each matching
shift has inverse Jacobian bounded above by `2s_1^2/Delta`. Hence

\[
 \int_{s_0}^{s_1}\!\int s p_0p_1\,dx\,ds
                \leq {2c_0^2s_1^2\over\Delta}L^2.             \tag{CCO6.1}
\]

Indeed expand the product over all branch pairs, change from s to its
matching shift separately in each nonnegative term, enlarge its shift
domain to the whole real line, and cancel the two branch partitions.
The remaining integral is `integral |I intersect(I+z)| dz=L^2`.
The same proof with one initial-velocity submeasure of mass beta gives

\[
 \int_{s_0}^{s_1}\!\int s p_0p_1^{\rm bad}\,dx\,ds
                    \leq {2c_0s_1^2L\over\Delta}\,\beta.       \tag{CCO6.2}
\]

These estimates do not count branches. In particular, rare conditioning
events cannot by themselves produce unbounded weighted product mass under
these offset assumptions: their contribution is at most (CCO6.1) times
their probability.

For the present construction, on G_N the offsets in (CCO4.3) make CJO3's
common matching interval contain a fixed interval of length `1/4`, for
all sufficiently large N. With `c_0=1/8`, `L=8`, `Delta=s_0=1` and
`s_1=2`, its product lower bound and (CCO6.1) give

\[
 {1\over96}\leq
 Q_N(\omega):=\int_1^2\!\int s p_0p_1\,dx\,ds\leq8,
                         \qquad \omega\in G_N.               \tag{CCO6.3}
\]

The upper numerical constant is deliberately loose. By (CCO6.2), the
contribution involving the population-one initial submeasure
`I\setminus mathcal D_N` is at most `8 beta_N`. All its remaining
receivers lie in E_1^N.

On G_N all conditional positions lie in `|x-C_s|<=10`, by
(CCO4.2), the fixed support I, and (CCO3.6). Set

\[
 \mathcal E_N(\omega)=
 \{(s,x):1\leq s\leq2,\ |x-C_s|\leq10,
                                    \ x\in E_1^N(s,\omega)\}.
\]

Its clock-space Lebesgue measure obeys, uniformly on G_N,

\[
                   |\mathcal E_N(\omega)|
                  \leq C[H(F_N^{\eta_N})+\delta_N]\leq C/N.  \tag{CCO6.4}
\]

To check this, at each s count the periods of length `2pi s delta_N`
intersecting an interval of length twenty. The phase translation involving
L_tau_N has no effect on this count.

Combining (CCO6.2)--(CCO6.4),

\[
 \mathbb E\left[{\bf1}_{G_N}
        \int_{\mathcal E_N(\omega)}s p_0p_1\,dx\,ds\right]
                         \geq {1\over96}(1-1/N)-C/N.          \tag{CCO6.5}
\]

On `{p_0+p_1<=K}` use `p_0p_1<=K^2/4`. Its contribution to (CCO6.5)
is at most `C K^2/N`. For each fixed K this tends to zero, proving
(CCO1.4), with lower limit at least `1/96`.

Equivalently the weighted products put a fixed positive amount of mass
on random clock-space sets whose expected Lebesgue measure tends to zero.
The underlying probability spaces may be coupled arbitrarily across N;
the displayed expectation and density-tail criterion do not require such
a coupling.

## CCO7. Exact scope and relation to the target

The two starts use ONE kernel, ONE common initial velocity law, and ordinary
nonanticipating Markov rules. The full lower bound survives at every time
and every increment scale. The example therefore closes the proposed
loophole in which small total finite-jump variation, initial velocity
averaging, an unknown observation clock, and the all-scale lower bound
would force a lower bound AFTER conditioning on all common noise.

It does not construct two mutually singular actual projected occupation
laws. Their actual densities are `E p_i`, whereas (CCO1.3) bounds
`E min(p_0,p_1)`. Concavity of the minimum gives

\[
           \mathbb E\min(p_0,p_1)\leq
                         \min(\mathbb E p_0,\mathbb E p_1),
\]

with no reverse structural inequality. The random common additive
translation in (CCO4.6) is a specific source of this difference.
In this particular example, unconditioned positive overlap holds even
on the SAME observation interval `[1,2]`, for an elementary reason.
After tau_N the baseline contains an independent constant stable
component of strength lambda. Its contribution to position during
`[tau_N,s]` has characteristic function

\[
 \exp\left[-\lambda c_\sigma|\xi|^\sigma
               {(s-\tau_N)^{1+\sigma}\over1+\sigma}\right].   \tag{CCO7.1}
\]

It is independent of the remaining position center. The latter family
is tight uniformly in N and `1<=s<=2`: delete just this post-write
additive component and apply the usual even-kernel upper-bound maximal
estimate to the remaining velocity, initially in `[-4,4]`. Integrating
that velocity bounds the remaining position on the same event. Choose
a fixed M such that the remaining center lies in `[-M,M]` with probability
at least one half, for both starting positions and all N,s.

The scalar stable densities in (CCO7.1) are continuous and strictly
positive, uniformly on a fixed compact set because
`1/2<=s-tau_N<=2`. For completeness, strict positivity follows by splitting
from the stable Levy measure a finite, everywhere positive continuous
subdensity, for example a sufficiently small multiple of
`(1+w^2)^(-(1+sigma)/2)`. The event of exactly one such jump contributes
the convolution of an everywhere positive continuous density with the
remaining probability law. Continuity of the full stable density follows
from its integrable Fourier transform, and scaling gives the uniform
compact lower bound as the scale parameter ranges in a compact interval.

Consequently there is a fixed `c_*>0` such that both UNCONDITIONED
position densities are at least `c_*` on `[-1,1]`, for every `s in [1,2]`
and all sufficiently large N. Their same-clock occupation common mass
therefore stays bounded below, while (CCO1.3) tends to zero. This proves
the distinction directly, without assuming the target Holder theorem.

For RSF, any additional survival gate only restricts the two conditional
submeasures, and cannot increase their common mass. Thus it does not
repair this conditional bridge. A successful actual-law coupling would
need to retain some baseline randomness while matching, couple residual
noises differently, or use another interface; conditioning on one complete
common noise and then coupling only the initial velocities is insufficient.

Finally, FVA's existing example already starts from a fixed full velocity
density (indeed a fixed phase-square density). Its state-uniform capture
estimates also permit deterministic initial position. It established
projected concentration under an upper bound plus one annular lower
channel, not mutual separation in the full class. CCO uses FIC instead
and proves only the explicitly stronger-CONDITIONING obstruction above.
