# Summable fractional overlap for senders with low original future cost

**JOC29 v1.** This gives an upper bound at exactly the mark order for a
specified cheap part of the *ordinary original population*. All scales
are charged simultaneously. The restriction to senders with low future
cost is essential to the proof.

## A finite-prefix original potential

Use the original common Markov family, both original conditional bit laws,
ground $g$, and finite horizon prefix of MCF1–6 and PCL1–13. No births,
deaths, or mean-cost replacement from the later sections of MCF are used.
The true row is increment-even with multipliers in $[\lambda,\Lambda]$.
Keep $T$, $M$, $u=T-t>0$, $z=\log(\tau_*/u)$ and the finite end time
$t_f=T-\tau_*e^{-M}$. The following identities concern one such horizon
first. All laws are ordinary original laws, including any original birth
state needed for their continuation. Fixed bit probabilities may instead
be incorporated into constants.

For each color $i$ let

$$
A_t^i=\int_{t_0}^t g(V_s)b_i^T(s,X_s,V_s)\frac{ds}{T-s},
\qquad U_i(t,x,v)=g(v)K_i^T(t,x,v).
$$

Under the conditional path law, $U_i(t,Z_t)$ has the version
$U_t^i=\mathbb E_i[A_{t_f}^i\mid\mathcal F_t]-A_t^i$. This is a
nonnegative càdlàg supermartingale on the finite prefix, with terminal
value zero and $0\le U_t^i\le C M$. Here $0<g\le C$ and $b_i^T$ is
bounded. If $N^i_t=\mathbb E_i[A_{t_f}^i\mid\mathcal F_t]$, the
square formula with continuous $A^i$ gives

$$
\mathbb E_i[N^i]_{t_f}-\mathbb E_i[N^i]_{t_0}
=2\mathbb E_i\int_{t_0}^{t_f} U^i_{s-}\,dA_s^i
  -\mathbb E_i (U^i_{t_0})^2
\le C M\,\mathbb E_i A_{t_f}^i.                                    \tag{1}
$$

In particular the *whole sum* of squared changes of $U^i$ at physical
jumps after $t_0$ is paid by (1). There is no claim that all martingale
energy comes from those jumps. The state value after an actual marked jump
is the same $gK_i^T$ by the original strong Markov continuation. One can
enumerate jumps on finite mark annuli to apply this assertion at genuine
stopping times. Prejump values use $U^i_{t-}$. In $dt$ integrals this
agrees almost everywhere with the ordinary current-state version. These
conventions avoid assuming continuity of the Borel value in phase.

## The matched receivers force a paid change

Take a subinterval $I$ in PCL's range, with $z$ above its fixed lower
threshold and $z<M$. Restrict senders by a predictable compact prehistory
gate as in FEF29. With $|w|\le1$, both true postvelocities stay in a
fixed compact on which $g\ge g_*>0$. Growing native boxes must contain
these actual sender and receiver compacts. The original full continuation,
including PCL's displacement alternative, is retained. PCL13 gives a
number $c_*>0$ such that paired opposite-bit true receivers with identical
forecast $y'=x_i+u(v_i+w_i)$ satisfy

$$
 U_0(t,x_0,v_0+w_0)+U_1(t,x_1,v_1+w_1)
 \ge L(t),\qquad L(t)=c_*g_*\min(z,M-z).                            \tag{2}
$$

Let $\mu_{i,t}^{\,c}$ be the unnormalized sender forecast distribution of
$x+uv$ restricted by this prehistory gate and $U^i_{t-}\le L(t)/4$.
It is an ordinary-time submeasure. Fix a compact output cube $K$.
For any measurable $0<r_0(t)\le u(t)$ put $r_j(t)=2^{-j}r_0(t)$ and
define the blurred overlap of these **same senders** by

$$
B_c(t,r)=r^{-d}\int_K
   \min\{\mu_{0,t}^{\,c}(B_r(y)),\,\mu_{1,t}^{\,c}(B_r(y))\}\,dy .
$$

Then

$$
\int_I L(t)^2 u(t)^\sigma\sum_{j\ge0}
                r_j(t)^{-\sigma} B_c(t,r_j(t))\,dt
\le C M\sum_i\mathbb E_i A_{t_f}^i .                                 \tag{3}
$$

To prove this, at each scale $r=r_j(t)$ draw actual marks with the
state-dependent thinned output density
$\lambda u^\sigma r^{-d-\sigma}\mathbf1_{\{|F-y|<r\}}\mathbf1_K(y)$,
where $F=x+uv$. The channel includes both cheapness and compact gates.
It is dominated by the physical compensator after $y=F+uw$.
Disintegrating over $(t,y)$ and taking the smaller of the two mass
densities gives a common output as in FEF29. Its intensity, integrated
in $y$, equals $\lambda u^\sigma r^{-\sigma}B_c(t,r)$.
Each marginal is dominated by its corresponding gated channel.
The source values sum to at most $L/2$ and the two postvalues sum to
at least $L$ by (2). Thus the sum of squared changes at a paired record
is at least $L^2/8$, without a comparison between the two past paths.

There is no separate bracket budget at each scale. At one source and
one nonzero $w$, the sum of all unnormalized channel densities in
physical mark coordinates is bounded by

$$
\lambda u^{d+\sigma}\sum_{j:\ |uw|<r_j}r_j^{-d-\sigma}
 \le \frac{\lambda}{1-2^{-d-\sigma}}\,|w|^{-d-\sigma}.
$$

The two thinning factors in each coupling are at most one. Therefore
the integrated sum of all its marginal squared changes costs only a
structural multiple of the actual mark bracket in (1). First sum a finite
family and then use monotone convergence. This proves (3). MCF6 also
allows integration of the right side over its declared horizon interval,
with one factor $M$ and the fixed original cost bound.

## What is required to remove the gate

For almost every admissible time away from $L(t)=0$, (3) gives
$B_c(t,r_j)=o(r_j^\sigma)$. For the full two conditional sender laws on
the SFB compact gate, FEF29 (1) instead gives $B_{\rm all}(t,r)\ge c r^\gamma$
with $\gamma=\sigma-\varepsilon$. This uses exactly the same forecast,
observation cube and elapsed time when the original MCF family satisfies
the bounded-start hypotheses of FEF. The lower estimate cannot be
transferred to the cheap submeasures by dropping their indicator.
At each scale,

$$
0\le B_{\rm all}-B_c
\le |B_1|\sum_i\mathbb P_i
  (U^i_{t-}>L(t)/4,\ \text{compact gate}).
$$

This follows from the Lipschitz property of the scalar minimum and
integration of a ball indicator in $y$. Markov's bound from the original
mean cost has no factor $r^\gamma$. The required new obligation is a lower
bound on this particular cheap overlap at enough scales, or a payment of
the *actual* high-cost contribution after the two local masses have been
matched. For example, a bound by $o(r^\gamma)$ on the actual difference
along the relevant scales would contradict (3) on a positive-measure
time band. No such bound has been proved here.

Sources: MCF v1 (6089f1d8d659daccad4dc4132495015b6910bfac), PCL v1
(220cbeaefadbd7f3d512ba72298355b5877ae06d) and FEF29 v1
(b195755a5ba85d219d70d19528dd701c0a9de40b). The use of a future
potential and its original mark bracket keeps the law the same at
source, receipt and continuation.
