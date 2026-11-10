# Positive-age focal concentration and the temporal cost of the diluted block

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **DTE**.
Status: auxiliary actual-law transfer and two explicit temporal
countertests; independent audit requested.

DNC is a frozen full-current diagnostic. This note tests whether its
single concentrated active block can occur on one genuine fixed-horizon
native evolution. The answer is negative for two separate, precise
reasons. First, an existing actual-law power-concentration theorem
excludes the whole one-block prior at positive age. Second, if that
frozen prior is nevertheless used as a new initial distribution, its
static field continuation spends order 1/log(1/tau) transport work
within time 3 tau. The elementary transport-invariant continuation
instead loses its bit fidelity and spends that order of original
velocity curvature within time of order sqrt(tau).

These conclusions do not exclude replicated blocks, broad nonuniform
microstripes, arbitrary native current obstructions, or arbitrary
time-dependent classical field continuations. No density or overlap
theorem is inferred.

## 1. Exact archived concentration theorem being used

Read in full:
\[
\begin{array}{ll}
{\rm PTC}:&
\text{research/2026-10-28-continuation/}\\
&\text{source_power_terminal_projection_concentration.md},\\
&\text{blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca};\\[2pt]
{\rm PTC\ audit}:&
\text{source_power_terminal_projection_concentration_audit.md},\\
&\text{blob e186a2682c2534d91c2c9efce5d7206a1a6d5408};\\[2pt]
{\rm PTC\ second\ audit}:&
\text{source_power_terminal_projection_concentration_coupling_audit.md},\\
&\text{blob 42a7a25cae5f99aa48b277d21672b37f973daebf}.
\end{array}
\]
Both audits have verdict NO_GAP_FOUND for the stated auxiliary theorem.
The full prerequisite FCR was also read:
\[
 \text{counter_bv_focal_rigidity.md},\qquad
 \text{blob 775a04e4550b65c10e010bb23cd901c08bf592b7}.
\]
These are repository sources, not a newly asserted terminal-density result.

PTC assumes an ACTUAL kinetic semimartingale dX=V dt, no continuous
velocity martingale part, zero drift for symmetric velocity truncation,
and an actual predictable increment-even jump density between
lambda nu and Lambda nu, nu(dw)=|w|^(-d-sigma)dw.
It requires no initial density, moment, Markov property, or coefficient
regularity. There are structural theta>0 and C such that, for any
fixed terminal elapsed time t>0 and linear projection a.X_t+b.V_t,
\[
 \sup_z {\mathbb P}(|a\cdot X_t+b\cdot V_t-z|\le r)
 \le \min\left(1,C(r/A_t^{1/\sigma})^\theta\right),
\quad
 A_t=\int_0^t|b+(t-s)a|^\sigma ds.                   \tag{DTE1}
\]
The assertion is conditional after a birth or stopping base time when
the corresponding future interval is available. It applies to the full
original continuation, including its actual receiving tails.

For clarity about its mechanism: FCR gives a fixed positive original-law
probability of an endpoint displacement away from any known target at
the stable time scale. PTC combines this escape with the original
maximal tail estimate in a concentration-function recursion over radius
bands. The exponent may be small. The deterministic focal clock cancels
transport exactly and reduces to that scalar recursion. None of these
arguments assumes a terminal density.

## 2. Transfer to the exact natural cohort and ordinary/recent mixture

Use GSR's genuine product birth and full natural Doob continuation.
On each observed original-birth fiber, its path likelihood up to the
fixed horizon T is bounded by the fixed B_T from GSR10.
The original row is still the one to which DTE1 applies.
The transformed row itself is generally not even; we do NOT apply
PTC directly to that changed row.

Let c=L-tau and
\[
 Y_c^L=X_c+\tau V_c,\qquad L\in[L_0,2L_0],\quad
 0<\tau\le L_0/2 .
\]
For any unit e, DTE1 with a=e and b=tau e has operational duration
\[
 A_{c,\tau}
 =\int_0^c(\tau+c-s)^\sigma ds
 =\frac{L^{1+\sigma}-\tau^{1+\sigma}}{1+\sigma}
 \ge A_*>0,                                        \tag{DTE2}
\]
where A_* depends only on L_0,sigma.
Thus the original focal projection has a uniform power bound Cr^theta,
and bounded likelihood gives
\[
 \sup_z {\mathbb P}^g(|e\cdot Y_c^L-z|\le r)
       \le C_T r^\theta,\qquad 0<r\le1.              \tag{DTE3}
\]
This is fiberwise, with the same constants. For a finite fiber of mass
M_s, multiply the right side by M_s. No extra spatial birth truncation
or moment is needed for this concentration transfer.

Now use precisely BSC's normalized ordinary/recent mixture:
\[
 \Xi_h(c)=E^g[W_h(c)\delta_{Z_c}],\quad
 W_h=1-h+hL_h,\quad
 0\le W_h\le1+N_c/a,\quad E^gW_h=1,\quad 0<h\le1.
\]
The actual constant reset count N has all Poisson moments uniformly on
the fixed horizon. For any q>1, Holder gives
\[
 \begin{split}
 \Xi_h\{|e\cdot Y_c^L-z|\le r\}
 &\le \|W_h\|_{L^q({\mathbb P}^g)}
       {\mathbb P}^g(|e\cdot Y_c^L-z|\le r)^{1-1/q}\\
 &\le C_q r^{\theta(1-1/q)} .
 \end{split}                                       \tag{DTE4}
\]
For finite fibers the same calculation is homogeneous of degree one
in M_s. No independence between the count and the phase is asserted.
In particular q=2 yields exponent theta/2, uniformly in h.

Add the independent TBC noise W_tau, retaining the actual order of
the observation. Translation and averaging preserve every supremum
small-ball bound. Therefore, with P_(L,h)=Xi_h H_tau,
\[
 \boxed{\quad
 \sup_y P_{L,h}(\tau)(B_r(y))
       \le C_q r^{\theta(1-1/q)},\qquad 0<r\le1 .
 \quad}                                             \tag{DTE5}
\]
A Euclidean ball is contained in any one of its directional slabs,
so DTE4 suffices for DTE5 in every dimension. The same statement
holds with the original birth coordinate retained and then integrated.

This estimate concerns the un-stopped phase continuation used by BSC.
Stopping the CLASSICAL FIELD at its old exit does not alter the phase
law or the count here. A literal subpopulation dominated by this law
also obeys the finite-measure estimate, without being renormalized.

## 3. The single DNC block cannot occur at positive native age

In DNC, d=sigma=1 and the active mass is
\[
 p_\tau=1/\log(e/\tau).
\]
Its observation is O=tau^2 Z_I+W_tau on that component, where the
truncated Cauchy inputs and W_tau/tau^2 converge to nondegenerate
fixed Cauchy laws. Hence for some fixed R_* and c_*>0,
\[
 P_{\rm DNC}(|O|\le R_*\tau^2)\ge c_*p_\tau
 \quad\text{for all sufficiently small }\tau.        \tag{DTE6}
\]
If this output were a genuine positive-age natural mixture on the
fixed characteristic above, DTE5 with q=2 would imply
\[
 c_*/\log(e/\tau)\le C(R_*\tau^2)^{\theta/2}
                    =C'\tau^\theta,
\]
which is impossible as tau tends to zero.

More quantitatively, any actual prior containing a comparable active
block at this focal scale can give that single block mass at most
C tau^theta. Consequently the frozen one-block current scale
mass/tau is at most C tau^(theta-1), an integrable clock for that
particular single-block mechanism. This last observation is only a
mass/scale diagnostic, not an upper bound for a general actual current.

Thus DNC's complete frozen constraints do not make it a candidate
counterexample on the actual fixed-horizon cohort. Its single focal
concentration is already excluded BEFORE using native CPB curvature
or transport work. Many small blocks distributed in space, and broad
nonuniform striped priors, are not excluded by this argument. A power
small-ball bound is not a density, mutual-overlap, or conditional
velocity-spreading theorem.

## 4. Actual evolution of the static DNC field spends transport work

This calculation starts the DNC prior as a NEW initial distribution.
It is an explicit local test of that field extension, not a way of
circumventing the positive-age exclusion above.

Retain DNC's smooth bounded field
\[
 f(x,v)=b_{\alpha,\tau}(x)+\alpha^2\phi(v)/\sqrt5,
 \qquad p_\tau=1/\log(e/\tau),
\]
and its immutable bit. On the active color-0 support,
X_0 lies between .75 tau and 1.25 tau and V_0 lies in [-1.05,-.95].
Color 1 has the reflected supports. The whole central spatial step
has height
\[
 a_{\alpha,\tau}=(\tau/C_0)^{\alpha/2}\longrightarrow1,
 \qquad \alpha\log(C_0/\tau)\longrightarrow0.         \tag{DTE7}
\]
Continue using ANY common increment-even original row in the fixed
DNC bounds. In particular one may use the exact time-dependent FPR
selector formed from this unchanged f, with its prescribed positive
regularizer. Keep all actual jumps.

The original maximal estimate, uniformly in the starting phase, gives
\[
 {\mathbb P}\!\left(
 \sup_{0\le u\le3\tau}|V_u-V_0|>.1\right)\le C\tau.
 \tag{DTE8}
\]
On the complementary event the velocity keeps its sign and has
magnitude between .85 and 1.15. At time 3 tau, every active trajectory
has crossed from one flat side of the central step to the other,
and it stays in the central fixed spatial region while doing so.
Since X is absolutely continuous and monotone on this event,
\[
 \int_0^{3\tau}|V_u b'(X_u)|\,du
      \ge a_{\alpha,\tau}.                          \tag{DTE9}
\]
There is no collision derivative in this integral:
T f=(partial_u+v partial_x)f=v b'(x).
Consequently the actual original law satisfies
\[
 \boxed{\quad
 E\int_0^{3\tau}|T f(u,Z_u)|\,du\ge c p_\tau,\qquad
 E|f(Z_{3\tau})-I|\ge c p_\tau .
 \quad}                                             \tag{DTE10}
\]
The background contributes nonnegative work and error.
All constants are fixed for sufficiently small parameters.

The same conclusions hold for the natural Doob continuation started
from this same frozen compact-velocity prior. For each fixed incoming
v, the exact likelihood is
g(V_u)/g(v) exp(-int_0^u V_pot).
On the initial compact velocity support it is uniformly bounded above;
therefore the bad-event probability in DTE8 remains O(tau).
No product-birth cancellation is needed for this short compact-start
comparison. All paths and receiving marks remain the same.

Since p_tau/alpha tends to infinity under DTE7, DTE10 contradicts an
O(alpha) fixed-horizon transport/fidelity budget for this static field
extension. An initial count multiplier 1+N only increases the original
nonnegative work. Both time 3 tau and the whole crossing lie in any
fixed positive future buffer when tau is small. There is no terminal
cap or exit shortcut.

## 5. The elementary transport-invariant repair spends collision work

A natural attempted repair is to transport the field exactly:
\[
 \widetilde f(u,x,v)
       =b_{\alpha,\tau}(x-u v)
                             +\alpha^2\phi(v)/\sqrt5 .
 \tag{DTE11}
\]
It is bounded and classical for every fixed alpha,tau, and
T tilde f=0 identically. At u=0 it is the same DNC field.
Use again any common original increment-even continuation in the
fixed row bounds, including the exact FPR selector formed from
tilde f at each time.

Set
\[
 A_u=X_u-uV_u,\qquad dA_u=-u\,dV_u.                  \tag{DTE12}
\]
The symmetric truncation drift vanishes. In d=sigma=1 the deterministic
operational clock of A is u^2/2. Its time-changed actual jump density
has the original fixed scalar Cauchy bounds, even when the row depends
on the full actual history.

Let
\[
 u_\tau=\sqrt{8\tau}.
\]
Its operational duration is 4 tau. Apply the selected original-jump
argument of FCR2 at jump scale 4 tau to this scalar process.
Select the same EVEN pair of mark channels near +-4 tau, suppress
only residual marks larger than a fixed small fraction of 4 tau,
and request exactly one selected jump directed toward the opposite
bit side. This direction is determined by the known initial bit;
the actual physical row remains common.

The changed-law suppression density is bounded by a fixed constant,
independent of tau. The selected-event probability is fixed positive.
The residual quadratic bound and a union bound leave a fixed positive
ORIGINAL-law probability that the residual displacement is at most tau.
For color 0, starting A_0<=1.25 tau, a selected negative jump of
magnitude at least 3.5 tau then gives
\[
 A_{u_\tau}\le1.25\tau-3.5\tau+\tau
                \le-1.25\tau .
\]
The reflected statement holds for color 1. Thus each active color
has a fixed positive probability to land on the wrong flat side of b.
All directions in this calculation are events of one common even-row
law; no label-dependent generator has been introduced.

It follows that
\[
 E|\widetilde f(u_\tau,Z_{u_\tau})-I|
       \ge c p_\tau.                                \tag{DTE13}
\]
The bounded alpha^2 velocity term cannot change this conclusion.

For the original even law, binary absolute error is affine on [0,1],
and T tilde f=0. Its bounded classical Dynkin identity and
|L_q tilde f|<=C A_(tilde f) therefore imply
\[
 \begin{split}
 C E\int_0^{u_\tau} A_{\widetilde f}(u,Z_u)\,du
 &\ge E|\widetilde f(u_\tau,Z_{u_\tau})-I|
                   -E|\widetilde f(0,Z_0)-I|\\
 &\ge c p_\tau-C\alpha.
 \end{split}
\]
Hence
\[
 \boxed{\quad
 E\int_0^{u_\tau} A_{\widetilde f}(u,Z_u)\,du
                         \ge c' p_\tau
 \quad}                                             \tag{DTE14}
\]
for small parameters. This is full original velocity curvature,
including all receiving tails. It violates an O(alpha) native
curvature budget on the same actual law.

The fidelity conclusion DTE13 also transfers to the natural Doob
law started from the compact DNC velocity prior. Intersect the selected
event with |V_(u_tau)-V_0|<=.1. The original maximal estimate makes
the removed probability O(u_tau), which is smaller than half the
fixed selected-event probability for small tau. On the intersection,
g(V_(u_tau))/g(V_0) exp(-int V_pot) is bounded below by a fixed positive
constant. Therefore the same O(p_tau) terminal bit error holds under
the actual natural law. DTE14 itself is specifically the original
even-law curvature conclusion; no original negative square is
transplanted to the changed law.

For a general stable order the same selected-clock computation has
physical scale tau^(sigma/(1+sigma)); DTE's stated DNC construction
uses sigma=1, so u_tau=sqrt(8 tau) is the exact scale needed here.

## 6. What the temporal test establishes

The static continuation fails through actual transport work.
The explicit free-transport continuation fails through actual jumps
and full curvature. Both failures are quantitative and occur within
a vanishing part of a fixed available horizon. They show why the
instantaneous DNC budgets cannot simply be continued by either
elementary extension.

They do not prove that every imaginable time-dependent extension of
every dispersed frozen diagnostic violates CPB. A proof for arbitrary
native classical fields would have to combine the actual transport,
collision, source, and immutable-bit constraints without selecting a
new field or a new prior at each scale. The remaining current problem
still has that precise temporal obligation.

Additional exact current-run sources:
- DNC, diluted_fpr_cauchy_current_with_frozen_native_deficits.md,
  33a3ec774873e748fc2344ae209a381696b9b25a.
- GSR, natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4:
  bounded product-start likelihood and exact compact-state likelihood.
- BSC v2, ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e:
  the actual W_h mixture, count, and independent ballistic observation.
- CPB, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d:
  actual transport/curvature budgets and the strict future buffer.

No authoritative target quantifier or coefficient convention is changed.
