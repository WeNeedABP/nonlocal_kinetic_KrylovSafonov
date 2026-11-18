# Fixed-profile high powers force the scalar age clock to diverge

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NHP31**, version 1.
Status: proved obstruction to one specified sourcewise scalar method.
It is neither a native-law counterexample nor a counterexample to the
repository's Holder target.

This note tests the proposal to make a literal cap receiver small by
using h^n, while holding the receiver-ratio cap h_receiver/h_sender
below a fixed number 1+eta>1. For a fixed radial observer profile and
fixed covariance shape, the best possible sourcewise clock cannot remain
bounded as n tends to infinity. An arbitrary scalar amplitude or overall
covariance rescaling does not repair this obstruction.

## 1. Frozen inputs and the exact minimized current

NFC31, file native_common_fold_strict_curvature_near_cap.md, Git blob
56d129073524b79e267918b34ce2af341689fe97, proves on the actual common
CPB law that the bounded feature h satisfies

\[
 0<h\le1,\qquad {\cal B}h\ge(q_0/2)A_h,\qquad q_0\le q\le q_1.
 \tag{NHP1}
\]

At a source with h>=a=(1+eta)^{-1}, its true ratios x=h_+/h and
y=h_-/h lie in [0,1+eta]. For the power h^n and paired observer ratios
R_+,R_-, the complete physical current, after removing Gh^n/2, has
the rigorous lower scalar model

\[
 T_n(q,x,y;R_+,R_-)
 =q[R_+x^n+R_-y^n-2-nD]+q_0 n|D|,
 \quad D=x+y-2.                                      \tag{NHP2}
\]

Let \(\tau_n(R_+,R_-)\) denote its infimum over the stated q,x,y.
The method considered here inserts this infimum separately for each
output and mark. No assertion is made that one actual field can realize
all those minimizing ratios simultaneously.

NSG31, native_supergaussian_near_cap_clock.md, Git blob
5d8a6aeeaa2817bcc368e81c5416fb669339b3a2, uses this model for its
finite ordinary age clock at a fixed power n and sufficiently small
cap slack. It does not assert uniformity as n tends to infinity.

## 2. A feasible zero-curvature choice has nonpositive current

Let \(\phi:\mathbb R^{2d}\to\mathbb R\) be a fixed radial, convex,
strictly increasing function of the radius, tending to infinity.
Let B be any fixed injective 2d-by-d mark matrix and put

\[
 R_\pm(U,w)=e^{\phi(U)-\phi(U\mp Bw)}
           =e^{-b/2\pm\xi},
\]
\[
 b=\phi(U+Bw)+\phi(U-Bw)-2\phi(U)\ge0,\qquad
 \xi=\tfrac12[\phi(U+Bw)-\phi(U-Bw)] .                 \tag{NHP3}
\]

For each fixed U the set

\[
 {\cal G}_U=\{w:\max(R_+(U,w),R_-(U,w))>1\}           \tag{NHP4}
\]

is bounded: either inequality requires \(|U\mp Bw|<|U|\).
Consequently \(M_U=\sup_{{\cal G}_U}|\xi|\) is finite.

For every n>1 such that

\[
 \tanh(M_U/(n-1))\le\eta,                              \tag{NHP5}
\]

choose on this gain set

\[
 x=1-\tanh(\xi/(n-1)),\qquad
 y=1+\tanh(\xi/(n-1)).                               \tag{NHP6}
\]

These are nonnegative, at most 1+eta, and have D=0. Direct substitution
gives exactly

\[
 R_+x^n+R_-y^n
 =2e^{-b/2}\cosh(\xi/(n-1))^{1-n}\le2.               \tag{NHP7}
\]

Thus T_n<=0 there, for every admissible q. Outside the gain set choose
x=y=1, obtaining T_n=q(R_++R_--2)<=0. Therefore

\[
 \tau_n(R_+(U,w),R_-(U,w))\le0
 \quad\hbox{for every }w,
 \quad\hbox{whenever NHP5 holds}.                    \tag{NHP8}
\]

The apparent freedom at w=0 is harmless. At fixed U and finite n,
the minimized function is bounded below by -C_U min(|w|^2,1).
For example, on a small mark ball smoothness and convexity of
s->s^n, together with the positive D penalty at R_+=R_-=1,
give the quadratic lower bound by completing the linear receiver
perturbation; the compact receiver interval supplies the far bound.
Equivalently this follows from the exact scalar formulas in NFS28.
Thus the full stable integral is well defined for smooth profiles such
as the NSG profile, and

\[
 I_n(U)=\int\tau_n(R_+(U,w),R_-(U,w))|w|^{-d-\sigma}dw
 \le0
 \quad\hbox{for every sufficiently large }n
 \quad\hbox{at each fixed }U.                        \tag{NHP9}
\]

Only the sign is needed below. Even if a more general profile gave an
infinite negative integral, that would strengthen the stated obstruction.

## 3. Unbounded positive shape dilation forces an unbounded clock

Suppose the standardized observer shape has dilation S(U) and
\(\sup_U S(U)=+\infty\). A sourcewise scalar clock with arbitrary
nonnegative physical amplitude c_n must satisfy

\[
 c_n I_n(U)-S(U)\ge-\gamma_n\quad\hbox{for every }U.
 \tag{NHP10}
\]

For any fixed M>0 choose U with S(U)>M. For all sufficiently large n,
NHP9 gives c_n I_n(U)<=0, independently of the choice of c_n.
It follows that gamma_n>M. Therefore

\[
                         \gamma_n\longrightarrow+\infty.
 \tag{NHP11}
\]

This includes all overall covariance rescalings. Replacing B by s_n B
changes the stable integral by the positive factor s_n^sigma. The
supremum of |xi| over the gain set is unchanged after the mark change
of variables. Such a rescaling is exactly an allowed c_n in NHP10.

For NSG31's radial profile
\(\phi(U)=(1+|U|^2)^{p/2}\), its fixed covariance shape has an unbounded
positive shape dilation along at least one direction. Indeed its
symmetric dilation matrix has positive trace 2Q, where
Q=d(1+2/sigma), so it has a positive eigenvalue. Along a corresponding
ray, S(U) tends to infinity like a positive multiple of |U|^p.
Thus NHP11 applies to the NSG family at every fixed positive cap slack.

For an explicit zero-cross covariance family in one spatial coordinate,
write the physical basis as e_b=(1,1)/sqrt(2), e_c=(1,-1)/sqrt(2), and
let Q_1=1+2/sigma. For any B_*>Q_1, choose

\[
 \Gamma_{B_*}=
 \begin{pmatrix}2B_*^2-1&-B_*\\-B_*&1\end{pmatrix},
 \quad\det\Gamma_{B_*}=B_*^2-1>0.                    \tag{NHP12}
\]

In standardized coordinates with the physical mark in the first
coordinate, its symmetric dilation has diagonal entries
Q_1+B_* and Q_1-B_*; its cross entry is zero. Thus

\[
 S(U)=-Q_1+\frac p2(1+|U|^2)^{p/2-1}
 [(Q_1+B_*)U_1^2+(Q_1-B_*)U_2^2],                  \tag{NHP13}
\]

and the positive ray is explicit. Tensoring with I_d gives the same
conclusion in every d. The scalar covariance amplitude remains free.

## 4. What this rules out, and what it leaves open

The following particular plan cannot yield a uniform ordinary clock:
keep eta>0 and a radial profile/covariance shape fixed, let n tend to
infinity so cap receivers are at most a^n, and tune only the overall
observer scale or physical amplitude. Its sharp separately minimized
sourcewise clock must diverge.

This is consistent with the exact-cap diagnostic eta=0. At eta=0 the
choice NHP6 is inadmissible unless xi=0. The limits eta down to zero and
n to infinity need not commute. Numerical exact-cap n=infinity values
cannot certify a fixed-positive-slack high-power construction.

The result does not address n-dependent profile shapes or cap slacks,
nor an argument retaining the shared receiver across all outputs and
horizons as in JFR31. In particular it does not disprove a signed,
law-averaged estimate using the actual common field. It identifies
why a proposed bounded gamma_n cannot be assumed in the fixed-shape
power-sink route; it does not resolve the target.

