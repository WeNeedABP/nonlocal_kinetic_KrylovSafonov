# Rate-limited stopping recovers genuine affine tent contacts

Author: `/root/kinetic_abp`, 2026-10-25.

Status: complete author-checked auxiliary probe, awaiting whole review.
It concerns d=1 and `0<sigma<1`. The rate-limited stopping value retains
every actual velocity jump with the target upper stable bound. A direct
supercaloric comparison barrier proves an explicit open set of incoming
affine-branch contacts. Thus the compact-tent obstruction to instantaneous
velocity concavification does not apply to this value construction.
No general contact-set estimate or projected occupation theorem is proved.

The motivation came from `/root/uniform_switching`'s suggestion to use an
actual supercaloric obstacle value rather than instantaneous mean-preserving
velocity splits. The proof below does not invoke a projected Green bound,
a density theorem, or the desired Holder estimate.

## RTC1. Smooth compact-tent obstacles and the controlled stopping value

Fix `a_0=1/4`, `a=1/64`, and `epsilon=1/16`. Let psi_n be smooth
nonnegative compactly supported approximations of

\[
 \psi_0(v)=(1-|v|/a_0)_+,
\]

obtained by convolution with an even mollifier of width `n^(-2)`.
They satisfy `0<=psi_n<=1`, a uniform Lipschitz bound `1/a_0`, and
agree exactly with the affine tent on any fixed compact subinterval
of `(-a_0,0)` once n is sufficiently large. In particular on

\[
 I=[-4a,-3a]
\]

they are affine and at least 3/4 for all sufficiently large n.

Choose a fixed smooth compactly supported spatial bump phi with
`0<=phi<=1`, maximum one, and

\[
 \phi(\xi)=1-\xi\quad (1/8\le\xi\le15/16),
 \qquad \phi(\xi)\le\epsilon\quad(\xi\ge15/16).
 \tag{RTC1.1}
\]

For example, smoothly round the peak before 1/8, keep the displayed
linear segment, and smoothly decrease to zero after 15/16. Extend it
smoothly and compactly on the left. Fix a small time T_0>0 below, and
choose smooth nondecreasing eta with `eta(0)=0` and `eta=1` on
`[T_0/2,T_0]`. Define

\[
 u_n(t,x,v)=\eta(t)\phi(nx)\psi_n(v),\qquad0\le t\le T_0.
 \tag{RTC1.2}
\]

For each starting point `(t,x,v)`, consider actual backward kinetic
paths

\[
 t_q=t-q,\qquad dX_q=-V_qdq,
\]

whose velocities are pure-jump semimartingales with no continuous
martingale part and whose jump compensator has the even coefficient
`lambda<=k_q(w)<=Lambda` against `|w|^(-1-sigma)dw dq`, with zero
drift in the symmetric convention. Predictable controlled dependence
on the history is allowed. Define

\[
 \Gamma_n(t,x,v)
   =\sup\mathbb E\,u_n(t-\tau,X_\tau,V_\tau),
 \tag{RTC1.3}
\]

where the supremum is over admissible actual laws and stopping times
`0<=tau<=t`. The class is nonempty, since it includes the constant
stable kernel. This definition does not assert existence for every
prescribed Borel coefficient; it may equally be made for any specified
collection of constructed laws. The argument below is uniform over
the entire actual-law class and its symmetric small-cutoff versions.
Plainly `u_n<=Gamma_n<=1` by immediate stopping.

Unlike instantaneous concave splitting, changing the velocity by order
one here takes its actual jump-rate cost. The following barrier makes
the effect on contacts concrete.

## RTC2. A uniform Lipschitz supercaloric comparison barrier

Choose a fixed smooth nondecreasing function F_0 with

\[
 0\le F_0\le1-\epsilon,\quad
 F_0(v)=0\ (v\le-2a),\quad
 F_0(v)=1-\epsilon\ (v\ge-a).
\]

All velocity functions used below have a common Lipschitz constant
K depending only on this F_0 and a_0. A bounded function B taking
values in [0,1] and with that velocity Lipschitz constant satisfies

\[
 |L_k B(t,x,v)|
 \le 2\Lambda\left({K\over1-\sigma}+{1\over\sigma}\right)
 =:C_0,
 \tag{RTC2.1}
\]

for every admissible base coefficient. Indeed use
`|B(v+w)-B(v)|<=K|w|` on `|w|<=1` and at most one outside.
The integral is absolutely convergent because sigma<1. The same bound
holds after any symmetric small-jump truncation. No coefficient
continuity or moment of the full velocity law is needed.

Set `C=C_0+1` and define, on the halfline `x>x_L=1/(8n)`,

\[
 B_n(t,x,v)=\min\{1,\max\{u_n(t,x,v),
                    \epsilon+Ct+F_0(v)\}\}.
 \tag{RTC2.2}
\]

The min/max operations preserve the same uniform velocity Lipschitz
bound. Take `n a epsilon>=C_0`. On every smooth active branch,

\[
 T B_n-L_k B_n\ge0,
 \qquad T=\partial_t+v\partial_x.
 \tag{RTC2.3}
\]

Here is the complete branch check.

- If `B_n=1`, it is a global velocity maximum at that base, so
  `L_k B_n<=0`; its active constant transport derivative is zero.
- If the floor `epsilon+Ct+F_0(v)` is active below one, its transport
  derivative is C, which dominates RTC2.1.
- If `B_n=u_n` lies strictly above the floor and below one, then
  `v<-a` (otherwise the floor is already at least one) and
  `u_n>epsilon`. Hence `phi(nx)>epsilon`. On the whole halfline
  where this is possible, RTC1.1 gives `phi'(nx)=-1`. Since eta is
  nondecreasing,

\[
 T u_n=\eta'\phi(nx)\psi_n-nv\eta\psi_n
       \ge n a\eta\psi_n\ge n a u_n
       \ge n a\epsilon\ge C_0.
\]

At a floor/obstacle tie below one both active transport derivatives
satisfy the same lower bound. At an upper-cap tie the collision is
nonpositive, so the constant branch also has the required sign.
These checks justify the a.e. transport inequality through the
piecewise smooth interfaces; equivalently use the elementary
min/max chain rule along the continuous transport part of a path.

For sigma<1 the velocity paths have locally finite jump variation:
`integral_(|w|<=1)|w| |w|^(-1-sigma)dw<infinity`. The velocity dependence
of B_n is Lipschitz. Thus its jump chain rule is absolutely summable
in expectation, and RTC2.3 gives the stopped supermartingale
inequality for `B_n(t-q,X_q,V_q)`. It may also be proved first for
finite cutoffs and then by the absolute jump bounds. This keeps every
subsequent actual jump; there is no free-flight substitution.

## RTC3. The left boundary is covered, and contacts are exact

Let theta be the first time the backward path reaches x_L from the
right. On `{theta<infinity}`, continuity of X implies
`X_theta=x_L`. Its incoming left velocity limit must satisfy
`V_(theta-)>=0`: if it were strictly negative, then `dX=-Vdq` would
be strictly positive just before theta, preventing a first approach
to the lower spatial boundary.

This hitting time is predictable, since X is continuous. The velocity
jump compensator has no time atoms, so V has no jump at theta almost
surely. Hence `V_theta>=0`, and the floor in RTC2.2 is at least one.
Thus the boundary value seen by any first-exiting actual path is
`B_n=1`, dominating every later possible reward. This argument uses
the accessible transport boundary; it does not impose B_n=1 at
unreachable negative-velocity boundary states.

For any stopping time tau, use the supermartingale inequality up to
`tau wedge theta`. On `tau<=theta`, the reward is at most B_n at that
time. On `tau>theta`, the future reward is at most one, which equals
the boundary B_n value. Therefore

\[
 \mathbb E\,u_n(t-\tau,X_\tau,V_\tau)
       \le B_n(t,x,v)
       \quad(x>x_L).
 \tag{RTC3.1}
\]

The argument is uniform over the controlled actual laws. Taking the
supremum yields `Gamma_n<=B_n` on this halfline.

Choose T_0 sufficiently small that `epsilon+C T_0<=1/4`.
On the open rectangle

\[
 T_0/2<t<T_0,\qquad 1/(4n)<x<1/(2n),\qquad -4a<v<-3a,
 \tag{RTC3.2}
\]

one has eta=1, `phi(nx)>=1/2`, `psi_n(v)>=3/4`, and F_0(v)=0.
Consequently `u_n>=3/8>epsilon+Ct`, so `B_n=u_n`. Since immediate
stopping gives the opposite inequality,

\[
 \boxed{\quad \Gamma_n=u_n\quad\text{throughout RTC3.2}.\quad}
 \tag{RTC3.3}
\]

These are genuine positive contacts on a fixed velocity band where
the compact tent is affine. They persist uniformly as its rounded
tip width `n^(-2)` tends to zero.

## RTC4. The recovered contact source has nonvanishing projected mass

On RTC3.2,

\[
 T u_n=-nv\psi_n(v)\ge(9a/4)n.
\]

The original collision `L_k u_n` is uniformly bounded by a constant
independent of n: at fixed `(t,x)`, the velocity profile is a factor
in [0,1] times psi_n, with its uniform Lipschitz bound. The same holds
for the increment-even extremal operator `M^+u_n`. Thus for all large n,

\[
 T u_n-\mathcal M^+u_n\ge c n
       \quad\text{on RTC3.2}.
 \tag{RTC4.1}
\]

In particular, any nonnegative measurable projected function G_n(t,x)
that bounds the positive original source at every genuine obstacle
contact must satisfy

\[
 \|G_n\|_\infty\ge c n,\qquad
 \int G_n(t,x)dt\,dx\ge c_*>0,
 \tag{RTC4.2}
\]

where c_* is independent of n. The second inequality follows from
the fixed time length and the spatial width `1/(4n)` of the explicit
contact rectangle. No reaction-measure representation of Gamma_n is
needed for this implication.

The instantaneous causal concave envelope can remove these compact
tent affine branches from its contacts because it can redistribute
velocity at no elapsed-time cost. The actual rate-limited envelope
cannot do so in this example. Its comparison barrier counts the
bounded collision gain and the order-n inward transport source, so
the previously hidden source is retained on a quantitatively large
contact strip.

This is a positive benchmark for that envelope choice. Constructing
a general nonlinear obstacle solution, proving a general contact-set
coverage inequality, and bounding its projected source occupation
remain separate obligations. In particular RTC4.2 is not a general
ABP estimate and does not resolve the target Holder problem.
