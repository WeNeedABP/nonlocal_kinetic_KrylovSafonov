# Simultaneous native minimum fibers and their logarithmic time budget

Date: 2026-11-05. Author: `/root/native_overlap`.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The spatial projections of the two colors remain distinct; no overlap
theorem or resolution of the target is claimed.

## 1. Inputs and what is new in this formulation

The classical extrema/receiving inequality is already proved in NED,
`../../2026-11-04-window/core_native_extremal_receiver_damping.md`, blob
`5bcb69b2ed326f6bc21c831ec5c039bf549c037c`, especially NED1–2. The proof
below reconstructs its minimum-sign version and retains its zero-gap
far-tail passage. It does not claim that estimate as new.

The additional interfaces recorded here are:

1. Applying that estimate to the positive **normalized** native fields
   of the merged time–phase barrier gives a logarithmic time budget.
2. Helly compactness and the **same common epigraph subsequence** identify
   the limiting global phase minima, including their possible singular
   downward variation.
3. Both colors therefore have finite minimum fibers at the **same
   almost-everywhere times**, with quantitative simultaneous good-time
   bounds and original receiving values. No path selection is needed.

Other retained inputs are FLR
(`../../2026-11-04-window/challenge_native_finite_locus_reduction.md`,
`9b1d427185a693d19b7930ff652bf8a839cddb37`) and the local new source
proof `native_overlap_merged_time_phase_barrier.md`, frozen
`b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`.

## 2. Native hypotheses and confinement of every minimum

Fix a finite strip `[0,H+1]`, leaving a future buffer. For each color
`i in {0,1}`, use its positive native classical fields `h_{j,i}` from
MTP4–5. On every fixed source compact they satisfy

\[
 h_{j,i}\ge\Psi_0\ge1,
 \qquad
 T h_{j,i}+L_{k_j}h_{j,i}\le a(t)+\varepsilon_j,
 \qquad a(t)=\frac{C}{2+t},\qquad\varepsilon_j\longrightarrow0.
                                                               \tag{GMT1}
\]

For a fixed strip, the source error includes the uniform difference
between `C(2+t)^(2alpha_j/sigma-1)` and `a(t)`, as well as the original
source divided by alpha. The original row and the actual receiving
values are unchanged. Source inequalities may hold only essentially,
and distant receivers may be Borel, as in NCI/NED.

Each color has a time-zero native anchor of height at most `M_{0,i}`,
uniformly in `j`. Put `A(t)=integral_0^t a(s)ds` and
`M_0=max_i M_{0,i}`. We first justify global phase minima without
assuming a uniform phase bound on their locations.

Choose `M_*=M_0+A(H+1)+(H+1)+2`. By uniform coercivity of `Psi_0` on the
fixed strip, choose one sufficiently large closed phase box `K_H`
containing both anchors and such that `Psi_0>M_*` outside its interior
at every admitted time. Choose the native index after this fixed
source compact. The function

\[
 m_{j,i}(t)=\min_{z\in K_H}h_{j,i}(t,z)
\]

is locally Lipschitz in time for each `j`, since the field is classical
on a neighborhood of that compact. While `m_{j,i}<M_*`, every
minimizer lies in its interior and is a **global phase minimizer**:
every exterior value is greater than `M_*` by (GMT1).

At almost every such time, the elementary minimum-envelope derivative
identity gives, at **every** minimizing `z=(x,v)`,

\[
 \partial_t h_{j,i}(t,z)=m_{j,i}'(t),
 \qquad \nabla_x h_{j,i}(t,z)=0.                           \tag{GMT2}
\]

The derivative identity follows by testing the same minimizing phase
point in the minimum at `t+u`, for positive and negative `u`. All
receiving velocities at the same `(t,x)` have height at least
`m_{j,i}(t)`. The NED minimum-sign argument in the next section implies
`m_{j,i}'<=a+epsilon_j`. Integrating up to a hypothetical first crossing
of `M_*`, with `epsilon_j<=1`, yields

\[
 m_{j,i}(t)\le M_{0,i}+A(t)+\varepsilon_j t<M_*
 \qquad(0\le t\le H+1).
                                                               \tag{GMT3}
\]

This contradicts that crossing. Hence all minima are global for the
whole strip, (GMT3) holds throughout, and their positions lie in the
same fixed compact. For later notation choose a uniform finite upper
bound `M_H` for all these minima, for example
`M_H=M_0+A(H)+1` after increasing `j` so `epsilon_j H<=1`.

## 3. Exact fixed-radius receiver and defect inequalities

Fix a finite receiving radius `R` before the native index, so every
receiver used below is classical. At every minimizing point, for
almost every time,

\[
 m_{j,i}'(t)+\lambda
 \int_{|q|\le R}
 [h_{j,i}(t,x,v+q)-m_{j,i}(t)]\nu(dq)
 \le a(t)+\varepsilon_j.                                 \tag{GMT4}
\]

For a pointwise source cap, this follows directly from (GMT1), (GMT2),
increment evenness, and nonnegativity of every receiving excess.

Here is the essential-source version, which is needed to avoid
evaluating a Borel row on a null contact set. At nearby equation
points `(s,z')`, every receiver is bounded below by the same global
minimum `m_{j,i}(s)`. Therefore the part outside `R` is bounded below by

\[
 -\Lambda[h_{j,i}(s,z')-m_{j,i}(s)]\nu(|q|>R).
\]

The finite-radius lower Pucci expression is continuous on the
classical source/receiver compact: near zero use the local velocity
Hessian, and on finite annuli use continuity. The displayed far-tail
error tends to **zero** at the minimum because `m_{j,i}` is continuous
and `h_{j,i}(t,z)=m_{j,i}(t)`. At that minimum every second difference
is nonnegative. Passing equation points to it gives (GMT4). This is
precisely NED2 with signs reversed. No full positive Borel far tail
has been passed at a finite native index.

Define, at differentiability times,

\[
 g_{j,i}(t)=a(t)+\varepsilon_j-m_{j,i}'(t)\ge0.             \tag{GMT5}
\]

It simultaneously bounds the receiving excess in (GMT4) at **all**
global minimizers. Since `m_{j,i}>=1`, its integrated budget is

\[
 \int_0^H g_{j,i}(t)\,dt
 =m_{j,i}(0)-m_{j,i}(H)+A(H)+\varepsilon_jH
 \le M_{0,i}-1+C\log\frac{2+H}{2}+\varepsilon_jH.          \tag{GMT6}
\]

The same identity applies on any smaller interval with its actual
endpoint minima. The logarithmic horizon growth comes from the new
barrier source, not from an alteration of NED's argument.

For a fixed absolute receiving ball `B_R(0)`, let `V_H` bound all
minimizing velocities. Put `D_R=R+V_H+1`. Choose the classical receiving
radius in (GMT4) at least `D_R`. Since the stable density is at least
`D_R^(-d-sigma)` on this receiving ball,

\[
 \int_{B_R}h_{j,i}(t,x,u)\,du
 \le |B_R|m_{j,i}(t)
       +\lambda^{-1}D_R^{d+\sigma}g_{j,i}(t).             \tag{GMT7}
\]

This bound is on the **same actual prelimit fiber** as the minimizing
source. At a common time it applies simultaneously to both colors,
whose spatial minima may differ.

## 4. Common good times before any native limit

Let `I` be a positive-length interval in `[0,H]`, and let `L>0`.
Discard the null sets where either minimum is not differentiable,
and set

\[
 G_j(I,L)=\{t\in I:g_{j,0}(t)\le L,\ g_{j,1}(t)\le L\}.
\]

Writing the two bounds in (GMT6) as `B_{j,0}(H), B_{j,1}(H)`,
Chebyshev's inequality gives

\[
 |G_j(I,L)|\ge |I|-
                   \frac{B_{j,0}(H)+B_{j,1}(H)}{L}.      \tag{GMT8}
\]

For every time in this set and every minimizing phase point of
either color, (GMT7) is bounded by
`|B_R|M_H+lambda^(-1)D_R^(d+sigma)L`, uniformly in the native index.
Thus both CFE envelope initializations can be performed at the
**same actual time**, with one fixed receiver bound, before taking
the native limit. The two positions are still unrelated.

## 5. Identification of the limiting phase minima

Use the joint epigraph subsequence of FLR and MTP for the two colors.
The scalar functions

\[
 q_{j,i}(t)=m_{j,i}(t)-A(t)-\varepsilon_jt
\]

are nonincreasing and uniformly bounded on the fixed strip. Helly
selection, applied to both on a further common subsequence, gives
nonincreasing limits `q_i`, with convergence at every continuity
point of `q_i`. Choose the right-continuous representatives on the
interior of the strip. This extraction does not change the already
existing epigraph limits `h_i`.

Let `m_i(t)=min_z h_i(t,z)`. These minima exist and are finite. To see
finiteness at a fixed time, choose prelimit minimizing points in the
uniform phase compact and take a convergent subsequence; the epigraph
lower bound gives a finite limiting point. The coercive lower bound
then gives an attained minimum.

At a continuity time `t` of `q_i`,

\[
 m_i(t)=A(t)+q_i(t).                                     \tag{GMT9}
\]

For the upper inequality, take prelimit minimizers at exactly `t`,
use their compactness and the epigraph lower bound. For the lower
inequality, recover a finite minimum of `h_i` by points
`(t_j,z_j)` on the same index subsequence. Their heights tend to
`m_i(t)`, while `h_{j,i}(t_j,z_j)>=m_{j,i}(t_j)`. For any fixed small
`delta>0`, monotonicity sandwiches `q_{j,i}(t_j)` between
`q_{j,i}(t-delta)` and `q_{j,i}(t+delta)` for all large `j`.
Choose those endpoints as continuity points, pass `j`, and then
send `delta` to zero. This proves the opposite inequality.

The same argument at any interior time gives
`m_i(t)>=A(t)+q_i(t+)`. Conversely choose continuity times decreasing
to `t` and minimizing phase points there; compactness and lower
semicontinuity give `m_i(t)<=A(t)+q_i(t+)`. Thus, with the stated
right-continuous convention,

\[
 m_i(t)=A(t)+q_i(t)\quad\text{at every interior time}.     \tag{GMT10}
\]

In particular `m_i-A` is right-continuous and nonincreasing. Its
distributional defect is the **nonnegative measure**

\[
 \mu_i=a(t)\,dt-Dm_i=-Dq_i\ge0.                         \tag{GMT11}
\]

On compact subintervals, `g_{j,i}dt` converges weakly to this measure
after the common subsequence. Indeed `m_{j,i}` converges to `m_i`
almost everywhere and in local `L1`, and (GMT5) can be tested against
a compactly supported smooth scalar function. Its mass inherits the
logarithmic bound in (GMT6), by testing inside the strip and then
increasing the test supports.

The singular part of `mu_i` has **not** been discarded. Downward
jumps and singular continuous variation are possible. At almost
every time the finite derivative exists, and the absolutely
continuous density is

\[
 g_i(t)=a(t)-m_i'(t)\ge0,\qquad
 \int_0^H g_i(t)dt\le B_i(H),
 \quad B_i(H)=M_{0,i}-1+C\log\frac{2+H}{2}.              \tag{GMT12}
\]

This follows also by lower semicontinuity of the scalar measures.
For endpoint conventions one may first work on `[delta,H-delta]`
and then decrease `delta`; the source strip has the specified buffer.

## 6. Simultaneous limiting contact fibers

At a time where both `m_i` are differentiable, choose any global
phase minimizer `z_i=(x_i,v_i)` for each color. A differentiable scalar
function has a local **C1 lower support** with its derivative at that
time: subtract from its tangent an even C1 function that is `o(|u|)`
and dominates the absolute differentiability remainder. Such a
function is obtained, for example, by smoothing an increasing modulus
on successive dyadic intervals, with value and derivative tending
to zero at the center.

Apply this to `m_i`. A support `phi_i(t)` independent of phase lies
below all of `h_i`, because `h_i(t,z)>=m_i(t)`. It touches at every
chosen minimizing phase point and has

\[
 \partial_t\phi_i=m_i'(t),\quad
 \nabla_x\phi_i=0,\quad D_v^2\phi_i=0.                  \tag{GMT13}
\]

This uses the natural kinetic test class `C1` in time and space and
`C2` in velocity. FLR's patched-test inequality extends to this class:
strictify a local contact by a quartic phase/time penalty, approximate
the C1 temporal support in C1 by smooth functions, and recover nearby
strict smooth contacts. Their first transport derivatives converge,
and their velocity Hessians are uniformly bounded and converge to
the prescribed jet. Fatou on fixed receiving annuli gives the same
inequality at the original contact; then increase the outer radius.
Equivalently one can perform the same strict-contact recovery directly
on the native classical fields. No second time derivative occurs in
the equation or the passage.

For the patched test at radius `r`, all receiving excesses outside
that ball are nonnegative, and the inner test is constant in velocity.
The limiting source inequality therefore gives

\[
 \lambda\int_{|q|>r}
 [h_i(t,x_i,v_i+q)-m_i(t)]\nu(dq)\le g_i(t).
\]

Let `r` decrease to zero. Monotone convergence yields the full
limiting receiving-excess estimate

\[
 \lambda\int_{\mathbb R^d}
 [h_i(t,x_i,v_i+q)-m_i(t)]\nu(dq)\le g_i(t)<\infty.      \tag{GMT14}
\]

In particular the same-time receiving fiber is finite almost
everywhere, and the limiting version of (GMT7) holds at every such
minimum. Both colors possess these contacts at the **same
full-measure set of times**, without asserting equality of their
positions or velocities. The limiting good-time estimate is

\[
 |G(I,L)|\ge |I|-\frac{B_0(H)+B_1(H)}{L}.                \tag{GMT15}
\]

Exact C-infinity temporal lower support at these same times is not
claimed: differentiability of a BV function alone does not supply
that stronger jet. The explicitly justified `C1_t/C2_v` class is
sufficient for (GMT14) and native contact recovery.

## 7. Quantitative spatial separation at simultaneous minima

For completeness, this source budget sharpens the *known separation*,
not the missing overlap. The exact same-time gauge from STF is

\[
 \rho_0((x,v),(y,w))
   =\bigl(|v-w|^8+|x-y|^{8/(1+\sigma)}\bigr)^{1/8}.
\]

At a simultaneous differentiability time, (GMT14) makes both
receiving fibers finite almost everywhere in a common ball `B_R`.
The FLR separation applied with the **same** receiving velocity gives

\[
 |x_0-x_1|^{1/(1+\sigma)}
 \ge \exp[-h_0(t,x_0,u)-h_1(t,x_1,u)]
 \quad\text{for almost every }u\in B_R.                 \tag{GMT16}
\]

Average the logarithmic inequality and use (GMT7). With
`c_{H,R}=D_R^(d+sigma)/(lambda |B_R|)`, every pair of spatial
minimum locations satisfies

\[
 |x_0-x_1|
 \ge\exp\{- (1+\sigma)
       [m_0(t)+m_1(t)+c_{H,R}(g_0(t)+g_1(t))]\}.         \tag{GMT17}
\]

Thus simultaneous good times have a definite positive spatial
separation depending on the fixed-strip height and defect threshold.
This estimate does not prevent a collision on an exceptional time
trace: integrable logarithmic approach costs can coexist with a
single collision. The singular part of (GMT11) is another reason
not to replace ordinary-time control by an unsupported trace claim.

## 8. Continuation point

The new reduction provides actual same-time prelimit and limiting
minimum fibers with a logarithmic total source/receiver budget.
For instance, on a long limiting interval `[H,2H]`, a subset of
measure at least `H/2` has both defect densities bounded by
`2(B_0(2H)+B_1(2H))/H=O(log(2+H)/H)`. This statement takes the native
limits on each fixed `2H` first, or uses a previously constructed
all-finite-horizon limiting diagonal.

No spatial propagation has been proved. One still needs a mechanism
that makes these two source-paid fibers interact with finite height,
or a law/path argument with its own justified contact or collision
trace. Merely selecting their minimum locations continuously, adding
a degree argument to an unconstrained flow, or deleting the singular
defect measure would not supply that mechanism.
