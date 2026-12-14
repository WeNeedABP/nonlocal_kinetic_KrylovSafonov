# A universal binary terminal observation

Use the rules of [O](../../2026-12-13-characterization/proof/overlap.tex)
§§1–2 with $\sigma=2s$, $d\ge1$, $0<\lambda<\Lambda$.
Thus the velocity jump multiplier $k(t,x,v,w)$ is even in $w$,
lies between $\lambda,\Lambda$, and its excess above $\lambda$
is supported in a finite annulus depending on the rule. The process
$Z=(X,V)$ has $\dot X=V$. We allow all annular Borel rules first.
The same rule always governs both laws being distinguished.

There is one explicit Borel set $G\subset\mathbb R$, periodic of
period $2\pi$, independent of dimension, order, bounds and horizon,
with this property. For every $T>0$ and any two deterministic
starts at time zero, let $\mu_i^k$ be their laws of $Z_T$.
Then
$$
 \sup_k\left[\mathbb P_0^k(X_T^{(1)}\in G)-
             \mathbb P_1^k(X_T^{(1)}\in G)\right]
          =\sup_k\frac12\|\mu_0^k-\mu_1^k\|_{\rm var}.
 \tag{1}
$$
Here superscript $(1)$ denotes the first coordinate. Either supremum
may use just O's finite dyadic binary rules. In particular for
$T=2$ and the standard starts, the left side is $1-P$ in O.
There is no optimization over terminal tests on the left.
The positive contrast is important.

## 1. The set

Take $n_1=2$, $n_{l+1}=n_l^{2(l+1)}$. Divide the positive integers
consecutively into groups $I_j$, $j\ge1$, with $|I_j|=j^5$.
Write
$$
   E_j=\left\{x:\ \frac1{j^5}\sum_{l\in I_j}\cos(n_l x)>\frac1j\right\},
   \qquad
   G=\bigcup_{j\ {\rm odd}}\left(E_j\setminus\bigcup_{h>j} E_h\right).
$$
Thus an odd last occurrence gives output one.

For all sufficiently large $l$ assign the disjoint intervals
$$
 [u_l,v_l]=[T-n_l^{-1/l},T-n_l^{-1}].
$$
They approach $T$. Define the forecast $Y_t=X_t^{(1)}+(T-t)V_t^{(1)}$
and
$$
 c_\sigma=\int_{\mathbb R^d}(1-\cos w_1)|w|^{-d-\sigma}\,dw,\qquad
 q_l(t)=\lambda c_\sigma n_l^\sigma(T-t)^{1+\sigma}/(1+\sigma).
$$
Then $Q_l=q_l(u_l)\to\infty$, $r_l=q_l(v_l)=O(n_l^{-1})$.
Constants in the proof may depend on $d,\sigma,\lambda,\Lambda,T$.

Within the $l$th interval use either the base multiplier $\lambda$
throughout (off), or the following rule (on). Fix
$\delta=\min(1/8,\Lambda/\lambda-1)$. Add $\lambda\delta$
precisely where
$$
    1\le q_l(t)\le2,\qquad
    1\le |n_l(T-t)w|\le2,\qquad \cos(n_l Y_{t-})<0 .
 \tag{2}
$$
These are Borel conditions on time, pre-state and proposed mark,
even in the mark. Each finite selection has a common finite
annulus. During (2), $T-t\asymp n_l^{-\sigma/(1+\sigma)}$
and $|w|\asymp n_l^{-1/(1+\sigma)}$. The expected number of
proposals in this region, if the base order is a different
$\sigma'<\sigma$, is bounded by $C n_l^{(\sigma'-\sigma)/(1+\sigma)}$
by integration of the Lévy density over the time and mark bands.

## 2. Conditional gains

Let $\mathbb E_u$ denote conditioning at $u=u_l$, and abbreviate
$n=n_l$, $v=v_l$, $q=q_l$. For $k=\lambda$ the generator including
transport on $e^{ihnY_t}$ is $q'(t)|h|^\sigma$ times the same
test. Indeed transport preserves $Y$ and a mark adds $(T-t)w_1$.
Any excess at most $\lambda\delta$ changes the drift by at most
$\delta |q'(t)||h|^\sigma$, using evenness and $1-\cos\ge0$.
The compensated jump formula and scalar integrating factor thus give
$$
  |\mathbb E_u e^{ihnY_t}|
     \le e^{-|h|^\sigma(Q_l-q(t))}+\delta ,
     \qquad u\le t\le v,\quad h=1,2 .
 \tag{3}
$$
This formula uses only bounded trigonometric tests of the forecast,
whose paired small-jump increments have a quadratic bound and whose
large-jump increments are bounded. In particular the jump formula
can be applied directly to the scalar integral of $(T-t)dV_t^{(1)}$.

Put
$$
 p_\sigma=\frac1{c_\sigma}
       \int_{1\le |w|\le2}(1-\cos w_1)|w|^{-d-\sigma}dw>0.
$$
Under (2), for $C_t=\cos(nY_t)$ the extra generator is precisely
$\delta p_\sigma |q'(t)|(-C_{t-})_+$ on $1\le q(t)\le2$,
zero outside. From $(-C)_+\ge(C^2-C)/2$ for $|C|\le1$
and (3) we get there
$$
  \mathbb E_u(-C_t)_+\ge
     \frac14-\frac34(e^{-Q_l+2}+\delta)\ge\frac18
$$
for large $l$. The same applies to left limits for almost every time.

Integrating to $v$ therefore gives, on an on interval,
$$
 \mathbb E_u C_v\ge -e^{-Q_l+r_l}
          +\frac{\delta p_\sigma}8\int_1^2 e^{-z+r_l}dz
          \ge c>0.
$$
On an off interval $|\mathbb E_u C_v|\le e^{-Q_l+r_l}$.
Finally, for any rule after $v$, even one using the whole contrast,
$$
 \mathbb E |e^{inY_T}-e^{inY_v}|^2\le 2(\Lambda/\lambda) r_l
$$
by integrating the real part of the generator relative to the
starting phase at $v$.

When all intervals of group $j$ are on, the probability of missing
$E_j$ at $Y_T=X_T^{(1)}$ tends to zero. When they are all off,
the probability of $E_j$ is at most $Cj^{-3}$ for large $j$.
Indeed the average of $C_{v_l}-\mathbb E_{u_l}C_{v_l}$ over
the group (with the corresponding frequency in each summand)
has $L^2$ norm at most $2j^{-5/2}$ by orthogonality of
martingale differences on ordered disjoint intervals.
Replacing $C_{v_l}$ by $C_T$ in the averages costs at most
$C\max_{l\in I_j}\sqrt{r_l}$ in $L^2$, smaller than every
power of $1/j$. The off conditional means are likewise smaller
than every power, and Chebyshev's inequality proves both assertions.
They hold uniformly over the earlier and later rules and starts.
In particular, if all groups after $j$ are off, the probability
that any later group occurs is $O(j^{-2})$.

## 3. Writing the result of a phase test into the final bit

Fix an annular rule $k_0$ and any Borel set $A$ of terminal
phase points. By regularity of the sum of its two terminal laws
there is a smooth compact phase function $0\le f\le1$ with
$\mathbb E_i^{k_0}|f(Z_T)-{\bf1}_A(Z_T)|\le\alpha$ for $i=0,1$.
Here $\alpha>0$ is arbitrary.

Let $j$ run through large even integers and $a_j$ be the first
interval start of group $j$. Keep $k_0$ up to $a_j$. Thereafter
use the base rule except as follows.

* Use on throughout group $j$.
* In group $j+1$ use (2) with the additional condition
  $f(Z_{t-})>1/2$.

Use the same construction for both starts, with no hidden state
in these decisions. For each start, couple the original process,
the new process and two reference processes which always choose
on or always choose off in group $j+1$, otherwise matching the
new schedule. They agree up to $a_j$, using common background
and proposal drivers on a common finite annulus. In particular,
whenever the condition on $f$ is constant during group $j+1$
on the new trajectory, the new process agrees to terminal time
with the corresponding reference process, by interlacing.

With probability at least $1-8\alpha-o_j(1)$, all pre-states
of the new process after $a_j$ have their threshold decision
equal to $\mathbf1_A$ of the original terminal phase point.
Indeed, except on probability $8\alpha$, the original terminal
value of $f$ is within $1/8$ of that bit. On each of the new and
old trajectories the oscillation of $f(Z_t)$ after $a_j$ tends
to zero in probability, including left limits.
This follows from the conditional velocity tail
$C(T-a_j)r^{-\sigma}$ at threshold $r$ of O §2 and the
tightness of $V_{a_j}$, since the position oscillation is at most
$(T-a_j)\sup_{a_j\le t\le T}|V_t|$.

By §2, up to probability $o_j(1)$ the first reference has
last occurrence $j+1$, and the second has last occurrence $j$.
These are unconditional bounds, so the threshold event need
not be independent of either reference law. In the coupling
the new value of $\mathbf1_G(X_T^{(1)})$ consequently agrees
with the old value of $\mathbf1_A(Z_T)$ except on probability
at most $8\alpha+o_j(1)$ for each start. Let $j$ increase
and $\alpha$ decrease, then take the supremum over $A,k_0$ to
obtain the lower bound of (1). The upper bound is immediate.

The approximation and binary randomization of O §2 work for the
fixed Borel payoff $\mathbf1_G$, because discrepancy under common
drivers controls every bounded test and one deterministic binary
field attains at least the averaged signed difference. This proves
(1) for either rule class.

The set $G$ depends only on the integer sequence and thresholds above.
For $\Lambda>\lambda$, O thus tests goodness using the optimized
signed difference of this one terminal bit. A comparison of the
optimized values across three orders is still needed for connectedness.
