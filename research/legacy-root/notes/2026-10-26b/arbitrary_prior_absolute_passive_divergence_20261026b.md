# Arbitrary-prior absolute passive budgets are not uniformly finite

Date: 26 October 2026. Author: `/root/assignment_coupling`.
Status: written auxiliary proof, self-checked; independent review requested.
The rare-leaf hierarchy was suggested by
`/root/clock_hessian/general_prior_passive`; the proof below does not require
isolating different leaves from one another.

This concerns the frozen-prior passive current in UCE/BFR/TPA. It does not
settle or refute the exact target in `launch_message.txt`. In fact every
current constructed below is nonpositive, so its sign is favorable in a
signed upper estimate. The result rules out an arbitrary-prior extension
that pays this current in absolute value.

## APD1. Statement and exact copied-clock interface

Fix \(0<\alpha<1\), \(0<a_0<a_1<\infty\), and \(H>0\). Use the full
isotropic stable-clock covariance in one spatial/velocity dimension, with
clock Lévy measure

\[
\nu(dq)=c_\alpha q^{-1-\alpha}\,dq,\qquad c_\alpha>0.
\]

For copied horizon \(h\) and amplitude \(a\), let \(C_h^a\) denote the
nondegenerate two-dimensional Gaussian covariance of the existing copied
clock. For equal hidden velocities zero, the sufficient observation statistic
is \(S=O_y+\mu_h O_v\). Its conditional distribution given hidden position
\(Y\) is \(N(Y,\tau_h^a)\), and the copied-clock scaling gives

\[
(\tau_h^a,\mu_h)\stackrel{\rm law}=
\big(2a h^{2+1/\alpha}B,\ h M\big),
\qquad 0<B<\infty,\quad 0<M<1\quad\hbox{a.s.}        \tag{APD1.1}
\]

Here \(B\) is the unit-clock spatial Schur complement and \(M\) its
regression coefficient. Only this previously established marginal scaling
and the almost-sure strict inequalities are used; no joint-in-h scaling or
positive moments are assumed.

Concretely, for an alpha-stable subordinator S on [0,1], write
\(A_j=\int_0^1 r^j\,dS_r\), j=0,1,2. In the orientation with negative
position/velocity covariance one has
\(M=A_1/A_0\) and \(B=A_2-A_1^2/A_0\). The clock has finite mass and
positive mass in every nonempty interval almost surely. Therefore
\(0<M<1\) and \(B>0\), by strict weighted variance. Stable scaling and
the covariance prefactor 2a give (APD1.1). This is the same full-copy
convention used in BFR/TPA and PRO3 of
`passive_prior_reveal_and_rare_label_obstruction_20261026b.md`.

At every hidden state use the SAME odd additive velocity map
\(T_q(b)=b\), with \(b\sim N(0,q)\). Thus the statistic changes from \(S\)
to \(S+J\), where \(J\sim N(0,\mu_h^2q)\) independently of the prestate
and its observation, conditional on the copy.
If the admissible derivative interval does not contain one, use any fixed
positive slope c in that interval and replace Q below by Q/c^2; the same
argument and conclusions hold with constants depending on c.

There are finite phase priors \(P_N\), all supported in one fixed compact
set, with colors in \(\{0,1\}\) and the same color probability
\(\pi=1/32\), for which

\[
\mathcal A(P_N):=
\int_{a_0}^{a_1}\frac{da}{a}\int_0^H dh
\int_0^\infty\nu(dq)\,
\mathbb E_{\rm copy}|T_{h,a,q}(P_N)|
\ge c\sqrt{\frac{N}{\log(N+1)}}\longrightarrow\infty. \tag{APD1.2}
\]

The constant is independent of \(N\). The same lower bound holds with q
restricted to one fixed bounded interval \((0,Q_{\max})\). Each finite
prior can be assigned its colors by a smooth function of physical position
with values in \([0,1]\). There is also a single countably supported prior
for which \(\mathcal A=\infty\), with a measurable attached color.

## APD2. Exact sign and a global posterior comparison

For an arbitrary spatial prior with attached binary color L, let
\(m(s)=\mathbb E[L\mid S=s]\) be its pre-posterior. Its passive first
variation is

\[
T=\mathbb E\left[
2L m(S+J)-m(S+J)^2-2L m(S)+m(S)^2\right].
\]

Since J is independent of (L,S), Bayes orthogonality gives exactly

\[
T=-\mathbb E\big[(m(S+J)-m(S))^2\big]\le0.             \tag{APD2.1}
\]

Indeed, expanding the square leaves the cross term
\(2\mathbb E[(L-m(S))(m(S+J)-m(S))]\), which vanishes after averaging J
conditional on S. This identity concerns the infinitesimal Poisson mixture
first variation, not a finite posterior recomputation.

Suppose the prior has weight \(w_0=1-\pi\ge15/16\) at Y=0 with color zero,
and all remaining positions have color one and total weight
\(\pi\le1/16\). Writing \(\varphi_\tau\) for the centered Gaussian density,
the posterior odds are

\[
\frac{m(s)}{1-m(s)}
=\frac1{w_0}\sum_k p_k
\exp\left(\frac{d_k s}{\tau}-\frac{d_k^2}{2\tau}\right).
                                                               \tag{APD2.2}
\]

For every real d, completing the square gives

\[
\frac{ds}{\tau}-\frac{d^2}{2\tau}\le\frac{s^2}{2\tau}.
\]

Therefore if \(0\le s\le\sqrt{\tau_-}\) and
\(\tau_-\le\tau\le\tau_+\), then

\[
\frac{m(s)}{1-m(s)}\le\frac{e^{1/2}}{15}<\frac13,
\qquad m(s)\le\frac14.                                  \tag{APD2.3}
\]

Conversely, if one positive-color atom has mass p and position
\(d=\sqrt{2\tau_+\log(8/p)}\), then for every \(s\ge d\),

\[
\frac{m(s)}{1-m(s)}
\ge\frac p{w_0}\exp\left(\frac{d^2}{2\tau_+}\right)
=\frac8{w_0}\ge8,
\qquad m(s)\ge\frac89.                                  \tag{APD2.4}
\]

All other positive-color atoms HELP the second bound. The first bound uses
only their total mass. Consequently there is no geometric isolation error
to estimate when many rare leaves are present.

## APD3. One block using the actual copied-clock distribution

By (APD1.1), choose deterministic \(0<B_-\le B_+<\infty\) and \(m_*>0\)
such that

\[
E_*:=\{B_-\le B\le B_+,\ M\ge m_*\},\qquad
\mathbb P(E_*)=:p_*>0.                                  \tag{APD3.1}
\]

Such an event exists by a countable union of the almost-sure sets in
(APD1.1). Set

\[
\kappa=1+\frac1{2\alpha},\qquad
\tau_-=2a_0B_-,\qquad
\tau_+=2a_1 2^{2\kappa}B_+,\qquad
Q=\frac{4\tau_+}{m_*^2}.                                \tag{APD3.2}
\]

Fix any scale \(h_n>0\), and consider the rectangle

\[
h_n\le h\le2h_n,\qquad
Qh_n^{1/\alpha}\le q\le2Qh_n^{1/\alpha},\qquad
a_0\le a\le a_1.                                       \tag{APD3.3}
\]

For each fixed h the copied-clock distribution can be represented by
(APD1.1), so that on E_*,

\[
\tau_-\le\frac{\tau_h^a}{h_n^{2\kappa}}\le\tau_+,
\qquad
\frac{\mu_h^2q}{h_n^{2\kappa}}\ge4\tau_+.               \tag{APD3.4}
\]

Suppose a color-one atom has mass \(p_n\) and position

\[
d_n=h_n^\kappa\sqrt{2\tau_+L_n},\qquad
L_n=\log(8/p_n).                                         \tag{APD3.5}
\]

Apply APD2 after scaling the statistic by \(h_n^\kappa\). On the event
that the hidden atom is zero and

\[
0\le S\le h_n^\kappa\sqrt{\tau_-},\qquad J\ge d_n,
\]

one has \(m(S)\le1/4\) and \(m(S+J)\ge8/9\). Hence the square in
(APD2.1) is at least 1/4. Conditional on E_* and the zero atom, the
probability of the first event is at least the positive structural constant

\[
b_*:=\mathbb P\left(0\le N(0,1)\le\sqrt{\tau_-/\tau_+}\right)>0.
\]

The two events are independent. By (APD3.4),

\[
\mathbb P(J\ge d_n)\ge
\mathbb P\left(N(0,1)\ge\sqrt{L_n/2}\right)
\ge c\frac{e^{-L_n/4}}{\sqrt{L_n}}
=c\frac{p_n^{1/4}}{\sqrt{L_n}}.                         \tag{APD3.6}
\]

The last inequality holds for \(L_n\ge2\), which will always be the case.
For completeness, integrate the standard Gaussian density over
\([x,x+1/x]\) for \(x\ge1\); its value there is bounded below by
\((2\pi)^{-1/2}e^{-x^2/2-3/2}\), yielding
\(c x^{-1}e^{-x^2/2}\).

Combining these bounds, and including the probability w_0 of the zero atom,
gives uniformly on (APD3.3)

\[
\mathbb E_{\rm copy}|T_{h,a,q}|
\ge c p_* w_0 b_*\frac{p_n^{1/4}}{\sqrt{L_n}}.          \tag{APD3.7}
\]

The sign identity (APD2.1) holds outside E_* as well; no cancellation can
remove this lower bound. The integral of the block measure is exactly

\[
\int_{a_0}^{a_1}\frac{da}{a}
\int_{h_n}^{2h_n}dh
\int_{Qh_n^{1/\alpha}}^{2Qh_n^{1/\alpha}}\nu(dq)
=\log(a_1/a_0)\frac{c_\alpha}{\alpha}
Q^{-\alpha}(1-2^{-\alpha}),                            \tag{APD3.8}
\]

independently of n. This is the crucial physical-horizon/noise-scale
Jacobian; the lower bound does not lose a factor h_n.

## APD4. Priors and divergence

Let

\[
h_n=H4^{-n},\qquad
p_n=\frac1{32n(n+1)},\qquad
L_n=\log(256n(n+1)),
\]

and use (APD3.5) for d_n. Then \(\sum_{n\ge1}p_n=1/32\),
\(d_n>0\), \(d_n\to0\), and all d_n are distinct and bounded. For
example \(d_{n+1}/d_n=4^{-\kappa}\sqrt{L_{n+1}/L_n}<1\).
Choose a fixed \(d_*>\sup_n d_n\).

Define the finite prior P_N by

* mass 31/32 at (Y,V)=(0,0), color zero;
* mass p_n at (d_n,0), color one, for 1<=n<=N;
* mass 1/[32(N+1)] at (d_*,0), color one.

These masses sum to one, and the color-one mass is always 1/32. All priors
are supported in \([0,d_*]\times\{0\}\). Since each finite support is
separated from zero, a smooth position function in [0,1] can equal zero
at zero and one at every positive atom. No derivative bound is claimed.

The h intervals \([h_n,2h_n]\) are disjoint and lie in (0,H). APD3 gives

\[
\mathcal A(P_N)\ge c\sum_{n=1}^N
\frac{[n(n+1)]^{-1/4}}{\sqrt{\log(256n(n+1))}}
\ge c'\sqrt{\frac N{\log(N+1)}}.                       \tag{APD4.1}
\]

For the last inequality retain n between ceil(N/2) and N; bounded small N
are absorbed into the constant. Every used q is at most
\(Q_{\max}=2Q(H/4)^{1/\alpha}\). Hence the divergence is entirely at small
h and small q, not at infinity.

Dropping the extra atom d_* and retaining all rare atoms gives a single
countable prior with the same mass and color bounds. APD2 applies to its
Gaussian mixture by nonnegative summation, and APD3 applies to each n.
Tonelli's theorem then yields \(\mathcal A=\infty\). This infinite prior's
attached color is measurable but not continuous at zero. The finite smooth
versions already disprove any uniform absolute bound.

## APD5. Exact scope for the ongoing research

This result is stronger than the failure of a Shannon-weighted binary
absolute estimate in PRO3: the mixing probability is fixed here, and even
an unweighted constant independent of the number of atoms is impossible.
It is consistent with the fixed-probability TWO-ATOM full-rectangle bounds
BFR/TPA. It also explains why their extension through the revealed ordered
pair must retain the reveal-defect current: that defect need not have a
uniform absolute budget.

The example does not obstruct an upper bound for the signed passive
current, its positive part, or the exact entropy balance that retains its
negative contribution. Here \(T\le0\) pointwise in all scales. In the
countable version its signed integral is \(-\infty\), not a positive
obstruction. No adversarial kinetic solution, loss of Hölder continuity,
or cutoff-uniform limiting equation is asserted. Any construction seeking
a positive arbitrary-prior obstruction must still control its negative
complement; a universal absolute estimate cannot provide that control.
