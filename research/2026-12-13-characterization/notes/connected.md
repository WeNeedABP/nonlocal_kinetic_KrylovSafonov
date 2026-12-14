# How far can one witness persist in the order?

Here T means the manuscript *thresholds.tex* in
research/2026-12-13-thresholds/proof, version at 2cb76a3d.
Use its normalization, domains, classical convention and symmetric
kinetic distance $d_b$ throughout. The letter $b$ denotes the **full**
order $2s$. Write $T_0=\partial_t+v\cdot\nabla_x$,
$J_b(dw)=|w|^{-d-b}dw$ and
$L_{b,k}f=\tfrac12\int\Delta_w f\,k(z,w)J_b(dw)$ as in T.
Fix $0<m<M<2$ and a finite contrast ceiling $\bar R$.

The following gives both sides of a logarithmic scale for varying
the order while keeping one witness. It precludes a global
interpolation argument that would reuse a singular family at two
fixed distinct orders, even allowing different optimizing rows at
each order. It leaves connectedness of the bad orders open.

## 1. Two equations for one profile

**Lemma.** Suppose $m\le a\le b\le M$, $0<\epsilon<1$, and the same
bounded classical $f$ satisfies on $Q$
\[
 T_0 f=L_{a,k_a} f+h_a=L_{b,k_b} f+h_b,\qquad
 0\le k_a\le1-\epsilon,\quad 1\le k_b\le\bar R .
\]
The multipliers are measurable and increment-even. Then
\[
 [f]_{C^\gamma(d_b,Q_*)}
 \le C\big(\|f\|_{\infty,D}+\|h_a\|_{\infty,Q}+\|h_b\|_{\infty,Q}\big).
 \tag{1}
\]
Here the seminorm uses the denominator $d_b^\gamma$, and
$C,\gamma>0$ depend only on $d,m,M,\bar R,\epsilon$.

*Proof.* Subtraction on $|w|\le1$ gives the multiplier
$k_b-|w|^{b-a}k_a\in[\epsilon,\bar R]$ at order $b$. Extend it by
one for $|w|>1$ to obtain $\ell$. After normalizing the right hand
data to one we have
\[
 |L_{b,\ell}f|\le C,\qquad |T_0 f-L_{b,k_b}f|\le1
 \tag{2}
\]
almost everywhere. The first constant includes all discarded tails,
bounded uniformly since $a,b\ge m$.

Here are details giving the precise compactness and Liouville facts
needed for (2). Fix $\gamma<\min(1,m)/2$, to be decreased only in
terms of the listed parameters. Assume (1) fails. Apply the
weighted rescaling of T §3 to solutions with unbounded $d_{b_j}$
seminorms, $b_j\to b$ along a subsequence. As there, clip at the
essential bound one, which preserves interior values and both
equations almost everywhere. With $C_0$ a common quasi-triangle
constant, take the weight $\beta$ equal to the distance to the
complement of $(1/4,\infty)\times B_{3/4}\times B_{3/4}$ capped
at one. Cap the time of the pair search below one after including
a violating pair. Write $S_j\to\infty$ for the supremum of the
seminorm quotients times the smaller weight to power $\gamma$.
This is finite at each stage by individual classical regularity.
Choose a pair within factor $1-\gamma$ of this supremum, later
point $z_j$, distance $r_j$, smaller weight $\beta_j$, gap $D_j$.
Then $L_j=\beta_j/r_j\to\infty$ and
$D_j\ge S_j L_j^{-\gamma}/2$. As in T (7),
\[
 u_j(z)=\frac{f_j(z_j\circ\delta_{r_j}^{b_j}z)-f_j(z_j)}{D_j},
 \quad
 |u_j(z)-u_j(z')|\le
 \frac{(2C_0)^\gamma}{1-\gamma} d_{b_j}(z,z')^\gamma
\]
for $t,t'\le0$ and both distances to the origin at most $cL_j$.
Both errors in (2) become $O(r_j^{b_j}/D_j)=o(1)$, with unchanged
multiplier bounds. The limit $u$ after local uniform extraction on
$t\le0$ satisfies the global version of this seminorm bound.
It has gap one at distance one from zero by taking a subsequence
of the rescaled second anchors.

For bounds $p,P$ let $\mathcal M^\pm_{p,P}$ be the upper and lower
extremals at order $b$, with plus the supremum. On every fixed
$(t,x)$ slice of the limit,
\[
 \mathcal M^-_{\epsilon,\bar R}u\le0\le
 \mathcal M^+_{\epsilon,\bar R}u .
 \tag{3}
\]
On $t<0$ the limit also has
\[
 \mathcal M^-_{1,\bar R}u\le T_0u\le\mathcal M^+_{1,\bar R}u.
 \tag{4}
\]
Both statements are in the contact sense. At a smooth upper contact
one uses the upper extremal and patches with the touching test function
on small velocity increments, keeping the actual function outside.
At lower contacts use the lower extremal. To see this, truncate
both inequalities first at fixed $K>1$ as in T (9). On compact
sets of senders the lost tails cost at most
$C_{\rm set} K^{\gamma-m}+o_j(1)$ by the growth bound up to
$c'L_j$, then $O(D_j^{-1}L_j^{-b_j})$. The truncated inequalities
with this error extend everywhere by interior continuity, including
the top. At strict contacts take nearby extrema of $u_j$ minus the
test, in velocity alone for (3), in all variables for (4).
Monotonicity permits the patch inside a fixed small radius. The
inner integrals converge by a quadratic majorant and the outer
annulus integrals by local uniform convergence. Send $K$ to infinity.
Strict contacts suffice by small quadratic perturbation. This also
justifies (3) at any single chosen time and position.

We give a short elliptic argument to show every slice in (3) is
constant. Otherwise take a pair within factor $1-\gamma$ of its
positive finite $\gamma$ seminorm. By translating, dilating by
the pair distance and dividing by its gap, the resulting function
$W$ on $\mathbb R^d$ still satisfies (3) and
\[
 W(0)=0,\qquad W(e)=1,\quad |e|=1,\qquad
 [W]_{C^\gamma}\le(1-\gamma)^{-1}.
\]
For $\delta>0$ take a maximum $p$ of $W-\delta|v-e|^2$ and a
minimum $q$ of $W+\delta|v|^2$. We have $W(p)\ge1$, $W(q)\le0$.
For $\gamma$ sufficiently small depending on $\delta$,
$|p-e|,|q|\le1$. Indeed the excesses over the anchor values at
distance $t$ from the respective anchors are bounded above by
$(1+t)^\gamma/(1-\gamma)-1$, and its ratio to $t^2$ tends uniformly
to zero on $t\ge1$ as $\gamma\downarrow0$.

Use the quadratic contacts in (3) patched at radius one.
For $1\le|w|\le L$, with $L>8$, the positive part of $\Delta_w W(p)$
and negative part of $\Delta_w W(q)$ are bounded by $2\delta |w|^2$,
the same bound as for the patched tests inside. Beyond $L$ use
$4|w|^\gamma$. Hence
\[
 \int_{1<|w|<L}\big((\Delta_w W(p))^-+
                  (\Delta_w W(q))^+\big)J_b(dw)
 \le C(\delta L^2+L^{-m/2}).
\]
On $4<|y|<5$ both $|y-p|,|y-q|$ lie between 2 and 7. The reflected
value $W(2p-y)$ exceeds $W(p)$ by at most $63\delta$ by the upper
quadratic, and $W(2q-y)\ge W(q)-63\delta$. Thus
\[
 1\le W(p)-W(q)\le
   (\Delta_{y-p}W(p))^-+(\Delta_{y-q}W(q))^++126\delta .
\]
Integrating on this common annulus gives a contradiction by choosing
$L$ large, then $\delta$ small, then $\gamma$ sufficiently small.
These choices are uniform.

So $u=U(t,x)$. Tests independent of $v$ in (4) give
$\partial_t U+v_0\cdot\nabla_x U=0$ in the viscosity sense for
each $v_0$. In flight coordinates $V(t,y)=U(t,y+tv_0)$ satisfies
$V_t=0$. If $V(t_2,y_0)>V(t_1,y_0)$ for $t_1<t_2<t_3<0$, maximize
$V-\eta/(t_3-t)-A|y-y_0|^2$ on
$[t_1,t_3)\times\overline B_1(y_0)$. Small $\eta>0$, then large
$A$, exclude the initial and spatial boundaries by continuity.
The resulting upper test has strictly positive time derivative,
a contradiction. Use $-V$ for the reverse inequality. All points
at distinct negative times can be connected by choosing $v_0$.
Continuity gives constancy through time zero, contradicting the gap.
This proves (1).

**Theorem 1 (necessary width bound).** Now suppose both multipliers
lie in $[1,R]$, $1\le R\le\bar R$, with $m\le a<b\le M$. Write
$H_i=\|h_i\|_{\infty,Q}$ and $D_0=\|f\|_{\infty,D}$. For any
$z,z'\in Q_*$, $\Delta=d_b(z,z')$, one has
\[
 |f(z)-f(z')|\le
 C(\Delta/r)^\gamma\big(D_0+r^b(H_a+H_b)\big)
 \quad\text{if}\quad
 0<r\le r_0,\qquad Rr^{b-a}\le1-\epsilon .
 \tag{5}
\]
In fact pull back at the later point $(t_0,x_0,v_0)$ by
\[
 (t,x,v)\mapsto
 (t_0+r^b(t-1),x_0+r^b(t-1)v_0+r^{1+b}x,v_0+rv).
\]
For $r_0$ small the boxes map inside the original boxes. The lower
order multiplier gains the factor $r^{b-a}$, both sources gain
$r^b$, and the distance becomes $\Delta/r$. For $\Delta/r$
sufficiently small uniformly the pulled back pair belongs to the
core including its top, where (1) applies by continuity. Otherwise
boundedness gives (5).

In particular suppose $\|f\|_\infty\le1$ and the gaps are bounded
below by $\eta>0$ in a sequence with $\Delta\to0$. Choosing
$r=K_\eta\Delta$ with $CK_\eta^{-\gamma}<\eta/2$ gives the alternative
\[
 R(K_\eta\Delta)^{b-a}>1-\epsilon
 \quad\text{or}\quad H_a+H_b\ge (K_\eta\Delta)^{-b}.
 \tag{6}
\]
For fixed distinct orders the minimum possible joint residual is
therefore of size $\Delta^{-b}$ up to constants for gaps in $(0,1]$.
A fixed smooth velocity bump dilated to distance $\Delta$ gives the
matching upper bound by the symmetric quadratic increment estimate.
For uniformly bounded residuals at both orders, even varying $a,b,R$,
(6) yields
\[
 \limsup_{\Delta\to0}
 \big((b-a)\log(1/\Delta)-\log R\big)\le0
 \tag{7}
\]
by first noting $b-a\to0$ and then letting $\epsilon\downarrow0$.
The same holds with $\log(1/|z-z'|)/(1+b)$ in place of
$\log(1/\Delta)$ by the definition of $d_b$.

For T's polynomial tests take $H_i$ to be the optimized source norm
from T §2. If the same test and pair satisfy T's strict witness test
at integer $n$ at both orders, normalize the larger data norm to
one. The gap exceeds $n|z-z'|^{1/n}$ and is at most two.
Thus $l=\log(1/|z-z'|)>n\log(n/2)$. From (5) with
$r=\min\{r_0,((1-\epsilon)/R)^{1/(b-a)}\}$,
\[
 \gamma l/(1+b)-l/n+\log n
 \le C_\epsilon+\gamma\log(R/(1-\epsilon))/(b-a).
\]
Consequently $b-a=O(1/(n\log n))$ uniformly on the compact
parameters. This obstruction concerns reuse of a test with the same
pair. Two independent tests have no such restriction.

## 2. Quantitative transfer at bad parameters

**Lemma (controlled profiles).** At any bad $(d,b/2,R)$ in the stated
compact parameters, for *every* sufficiently small $r>0$ there is a
whole-strip classical solution $0\le w\le1$ with multiplier in
$[1,R]$, zero source, and a pair in $Q_*$ with $d_b$ distance $r$
and gap at least $1/2$. Moreover
\[
 \sup_{0\le t\le1}\|D^2_v w(t)\|_\infty\le C r^{-P}.
 \tag{8}
\]
All constants and the upper threshold for $r$ can be chosen in terms
of $d,m,M,\bar R$. Any fixed gap below one can replace $1/2$ with
constants also depending on that gap.

*Proof.* We quantify T §§3–4. At a fixed bad pair the blowup
sequence in T §3 may be taken with parameters fixed, since every
positive exponent fails. Fix $r$ and take
\[
 N=1/r,\qquad c=\log(4/3),\qquad \gamma=c/\log(1/r).
\]
As usual take $r$ sufficiently small that $\gamma\le\gamma_0$
with $0<2\gamma_0<\min(1,m)$. The strip profiles $U_j$ in T (8)
are obtained by taking
$N^{-\gamma}u_j(N^b(t-1),N^{1+b}x,Nv)$ from the weighted blowup.
Thus on any fixed phase ball for sufficiently large $j$,
\[
 |U_j(z)-U_j(z')|\le \frac{(2C_0)^\gamma}{1-\gamma}
                          d_b(z,z')^\gamma,\qquad
 |U_j(t,Z)|\le C\langle Z\rangle^\gamma,\qquad Z=(x,v).
 \tag{9}
\]
Their local uniform limit $U$ has $U(1,0)=0$ and a gap
$N^{-\gamma}=3/4$ at distance exactly $r$ from $(1,0)$.
Take all limits in $j$ at fixed $r$. On each fixed ball the
oscillation bound on $U$ tends to one from above as $r\to0$ by (9).

Use the feedback equation of T §4 with cutoff $e$ and smoothing
parameter $e^{b+1}$. Write $\rho=1/32$ for a fixed target accuracy.
We verify that a power $e=r^A$ suffices to approximate $U$ within
$\rho$ on $[0,1]\times\{|Z|\le2\}$. Take the barrier
$\Psi=\delta \exp((C_q+1)t)\langle Z\rangle^q$ from that section with
$\gamma_0<q<\min(1,m)$ and $\delta>0$ small enough that $\Psi<\rho/4$
on this box. As in T §4.3 the doubled maxima use senders in a ball
of fixed radius $C_\delta$ independent of $r$. Indeed the guide
is the endpoint extension of $U$ multiplied by a cutoff between zero
and one and mollified at scale $e$ with a nonnegative unit mass
kernel. Its growth constant in (9) is uniform irrespective of the
cutoff radius, hence so is that of the solutions by comparison.
Then $\Psi$ and the penalty $k|Z-Z'|^2/2$, $k\ge1$, dominate the
two growth bounds outside a fixed ball. Take a cutoff equal to one
on $|Z|\le C_\delta+3$ and zero on $|Z|\ge C_\delta+4$.
The guide $G_e$ has range in an interval of length $1+\rho$
containing zero for small $r$ by (9). The solution $w_e$ stays
in that interval by T §4.3. Moreover on $|Z|\le C_\delta+1$
\[
 \|G_e-U\|_\infty \le C_\delta e^{\gamma/(1+M)}
            =C_\delta\exp(-Ac/(1+M)).
\]
Here the same bound holds across time endpoints by taking the
nearest time inside the interval. All phase derivatives of order
$i$ of the guide are bounded globally by $C_i e^{-i}$.

For clarity consider a claimed excess $w_e-U>\rho$ on the small
box, or the reversed excess. At the doubled maximum of T §4.2
(applied to the negatives in the reversed case) the value is at
least $\rho/2$ for large $j$. With $k=r^{-B}$, (9) gives
\[
 |Z-Z'|\le C_\delta k^{-1/2},\qquad
 k|Z-Z'|^2/2\le C_\delta k^{-\gamma/(2(1+M))}
       = C_\delta\exp(-Bc/(2(1+M))).
\]
The second bound also controls the absolute difference of the
two $U_j$ values at the same time. Choose $B$ large so these
last bounds are smaller than $\min(\delta/8,\rho/16)$.
Then take $A>B/(2-M)$ large enough for the guide error to be below
$\rho/16$. This forces positive time and the correct extreme
feedback at the maximizing point for small $r$, using
$U_j\to U$ on the fixed ball. T §4.2 now gives after $j\to\infty$
\[
 3\delta/4\le C k e^{2-M}+Ce+C_\delta K^{\gamma-m}.
\]
Indeed the costs come respectively from the separate inner
quadratic contacts, the smoothed positive part, and the tails
beyond $K$, with the doubled comparison ball larger than
$K+C_\delta$. First choose $K$ large independently of $r$,
then $r$ small, a contradiction. Translate both anchor times
back by a sufficiently small common amount to put them in
$Q_*$ while preserving distance and losing less than $\rho$
in the gap, using continuity. Subtract the lower endpoint of
the bounding interval and divide by $1+\rho$. The resulting
solution has gap at least $(3/4-3\rho)/(1+\rho)>1/2$.
Choosing smaller fixed $c,\rho$ gives the assertion for other gaps.


It remains to bound derivatives. The existence argument in T §4.1
gives finite phase derivative norms at every order for each fixed
$e$, with no useful rate there. In sheared variables
$W(t,y,v)=w_e(t,y+tv,v)$ write $S(t,l)$ for the baseline evolution,
$N_l$ for the finite nonlinear remainder of T §4.1, and $D$ for
phase differentiation.

First, for $0<h\le t\le1$ and $i=1,2$,
\[
 \|D^i S(t,t-h)F\|_\infty\le C_i h^{-i(1+1/m)}\|F\|_\infty .
 \tag{10}
\]
To prove this split off the independent jumps larger than $h^{1/b}$,
whose translation average contracts the norm. The remaining law,
after writing $l=t-h+hs$, $j=h^{1/b}w$, has the form
\[
 (h^{1+1/b}Y-(t-h)h^{1/b}V,\ h^{1/b}V),
\]
where $(Y,V)$ has characteristic function
\[
 \exp\!\left(-\int_0^1\int_{|w|\le1}
 (1-\cos((\eta-s\xi)\cdot w))J_b(dw)\,ds\right).
\]
This follows first on finite annuli by the Poisson formula and then
by the variance bound in T §4.1. The exponent with sign reversed
is at least $c|(\xi,\eta)|^m-C$ for $|(\xi,\eta)|\ge1$.
Indeed restoring the tail adds a bounded quantity and the full
integral is a positive continuous multiple depending on $b$ of
$\int_0^1|\eta-s\xi|^b ds$, uniformly positive on the unit sphere
by compactness. The first derivatives of the truncated exponent
grow at most linearly by $|\sin u|\le|u|$, and derivatives of
order at least two are bounded by the small-jump second moment
up to order-dependent constants. Thus the characteristic functions
are uniformly Schwartz, as are their densities by Fourier inversion.
In particular the first two derivatives of the densities have
uniformly bounded $L^1$ norms. The inverse linear transformation
has norm at most $C h^{-1-1/b}$, giving (10).

Set $M_i=\sup_{0\le t\le1}\|D^i W(t)\|_\infty$ for $i=1,2$.
The chain rule gives
\[
 \sup_l\|D^i N_l(W(l))\|_\infty
 \le C e^{-M-1} M_i + P_i(e^{-1},M_1,\ldots,M_{i-1}),
 \tag{11}
\]
where each $P_i$ is a fixed polynomial with nonnegative coefficients.
Indeed $N_l$ uses only a measure of mass at most $C e^{-M}$ and
translations commuting with $D$. The smoothed positive part
$p_\mu(u)=u\,b_0(u/\mu)$ with $\mu=e^{b+1}$ and smooth transition
$b_0$ of T has bounded first derivative and second derivative
$O(e^{-M-1})$. Its values on the bounded increments are bounded.
The feedback $b_0((G_e-w_e)/e)$ contributes at most $C/e$ as a
coefficient of the top derivative of $W$. All other factors use
only lower derivatives, the bounded shear, and the polynomial guide
bounds.

Take $h=c_1 e^{M+1}$ with $c_1$ small. For $t\ge h$ restart the
integral equation at $t-h$ and apply (10) to the initial term.
For $t<h$ differentiate the original initial guide instead.
In either case commute derivatives through the remaining integral,
whose length is at most $h$. Then
\[
 M_i\le C_i(e^{-i}+h^{-i(1+1/m)})
       +\tfrac12 M_i+h P_i(e^{-1},M_1,\ldots,M_{i-1}).
\]
Induction proves polynomial bounds in $e^{-1}$. Undoing the bounded
shear and the normalization and using $e=r^A$ proves (8).
The same proof works for any fixed number of phase derivatives
by the corresponding higher chain rule and (10).

**Theorem 2 (sufficient width with slack).** Let $(d,b/2,R)$ be bad.
For any $R'>R$, for every sufficiently small $r>0$ there is one
whole-strip profile $0\le f_r\le1$ with a gap at least $1/2$ in
$Q_*$ at distance comparable to $r$ in $d_b$, for which **all**
full orders
\[
 |a-b|\le c_2/\log(1/r)
 \tag{12}
\]
admit multipliers in $[1,R']$ with
$\|T_0 f_r-L_{a,k_a}f_r\|_\infty\le C r^\nu$ for some $\nu>0$.
The profiles and pairs are common to these orders. Constants can
depend on $d,m,M,\bar R,R'/R$. The same statement with any prescribed
fixed gap less than one also holds.

*Proof.* Enlarge the compact order interval slightly inside $(0,2)$
and denote its endpoints by $m',M'$. Set
$\lambda_0=\sqrt{R'/R}$ and $\kappa=\lambda_0^{-1/b}$.
With $w$ from (8), use
$f_r(t,x,v)=w(t,\kappa x,\kappa v)$. This has order $b$ multiplier
$\tilde k$ in $[\lambda_0,\lambda_0 R]$ by change of variables.
The anchor pair is scaled in phase by $\kappa^{-1}$ and remains
in $Q_*$ for small $r$, since it was near $(1,0,0)$ and the time
shift could be arbitrarily small. Its distance stays comparable
to $r$. The polynomial derivative bound persists.

Choose $D>P/(2-M')$ and $0<c_2<(\log\lambda_0)/D$.
For $r^D\le |j|\le r^{-D}$ take
$k_a(z,j)=\tilde k(z,j)|j|^{a-b}$, which gives exactly the same
integrand and stays in $[1,R']$ by (12). Elsewhere take $k_a=1$.
Using (8) on the inner ball and boundedness on the exterior gives
\[
 \|T_0 f_r-L_{a,k_a}f_r\|_\infty
 \le C(r^{D(2-M')-P}+r^{Dm'}).
\]
This proves the assertion. Each $d_a$ distance in (12) is also
comparable to $r$ by the powers in its definition. In particular
(7) makes the logarithmic order of this overlap optimal, without
identifying its best leading constant.

One may allow $R'=R'(r)>R$ converging to $R$, with the same
$\nu$ and constants uniform for bounded $R'/R$ by taking
$c_2=\log(R'/R)/(4D)$. Conversely if such profiles exist even on
a sequence $r\to0$ at the central order with $R'(r)\to R$, local
uniformity at good parameters in T rules out goodness of $(d,b/2,R)$.
The argument establishes a finite-scale neighborhood property.
It does not transfer badness to any fixed neighboring order.


## 3. A finite search at prescribed scales on compact order ranges

Here is one consequence for the variational characterization. It
uses fixed precision margins, without having to certify violations of
viscosity inequalities. Work on any rational rectangle
$[m,M]\times[1,\bar R]$ in the $(b,R)$ plane, still with
$0<m<M<2$. At stage $n$ partition the rectangle by rational boxes
of side at most $n^{-3}$, using equal subdivisions in each coordinate
and thus $O(n^6)$ boxes. In each box test just **one** order, its
midpoint, and one contrast, its upper endpoint plus $1/n$.
There is an effective $n_0$ and a finite test below for each such
sample for $n\ge n_0$, with the following properties.

* Every box meeting the bad set passes.
* Every compact subset of the good region eventually meets only
  failing boxes.

In particular, after taking cumulative intersections, the passing
closed boxes give decreasing finite unions whose intersection is
exactly the bad set in the rectangle. A compact subrectangle with
only good parameters is eventually certified by an empty intersection
with this union. For a fixed rational contrast one only needs the
order subdivision. This is an alternative interior version of the
one-sided search of *finite_tests.tex* in the same directory as T.
Here the mesh refers to the number of **parameter** evaluations.
The function search at each evaluation is very large.

To prove this take $r=2^{-n}$ and $\tau=\min(1,m)/2$. If a box
contains a bad point then Theorem 2 provides at its sample a common
profile with gap at least $1/2$ at Euclidean separation
$\le C r^{2\tau}$ and source at most $1/16$ for all sufficiently
large $n$. Indeed $R'/R\ge1+1/(n\bar R)$, so the width (12)
dominates $n^{-3}$ uniformly. Use compact order margins $m',M'$
as there. The anchor points lie strictly inside the spatial and
velocity core with fixed margins and may approach the time cap.
We next detail how to replace these profiles by a finite list
without losing the gap and source bounds by much.

Fix an integer $L\ge2$ so large that
$2(\bar R+1)\int_{|j|>L}J_a(dj)<1/16$ for all $m\le a\le M$.
Multiplying the profile by T's $\chi(v/L)$ has no effect on its
core gap or transport in $Q$, and changes the operator in $Q$ by
at most $1/16$. The possible first time derivative of the
untruncated profile on
\[
 \mathcal D=[0,1]\times[-1,1]^d\times[-3L,3L]^d
\]
needs a quantitative modulus before polynomial approximation.

We verify this modulus for the exact feedback solution of the
controlled profiles lemma, before the bounded affine transformations
of Theorem 2. Write $\operatorname{poly}(1/r)$ for an upper bound
by a fixed power times a constant independent of $n$ and the tuple.
On every fixed larger box, derivatives in phase through order four
are bounded by $\operatorname{poly}(1/r)$ by (10)–(11).
The equation for $w_e$ bounds $\partial_t D^i w_e$ for phase
orders $0\le i\le2$ by $\operatorname{poly}(1/r)$ on each such
box. Indeed for the baseline small jumps differentiate the paired
differences using two extra phase derivatives. Large jumps and
the nonlinear part use the global phase bounds and the finite
measure on $|j|>e$, and the transport term costs a bounded velocity
factor on the box. The sheared existence proof in T §4.1 justifies
these differentiations. To bound the time variation of
$\partial_t w_e$ at fixed absolute accuracy $\zeta>0$, use the
equation and discard the **entire** tail $|j|>J$ of its right hand
side at both times with error $\le\zeta$, for $J=J(\zeta)$ fixed
by the uniform range and multiplier bounds. On $|j|\le J$,
use the preceding bounds on the enlarged box, the Lipschitz
constants of the transition and smoothed positive part, and
$\|\partial_t G_e\|_\infty\le C/e$ from mollification. The baseline
on $|j|\le1$ uses the bound for $\partial_t D_v^2 w_e$.
This gives the modulus
$\zeta+C_\zeta r^{-P_\zeta}|t-t'|$.
The other first derivatives, the function and its second velocity
derivatives are Lipschitz on the box with polynomial constants.
The same estimates persist under the bounded transformations
to $f_r$. Thus on $\mathcal D$ the quantities
$f_r,\nabla_{t,x,v} f_r,D^2_v f_r$ have polynomial bounds and
moduli $\zeta+C_\zeta r^{-P_\zeta}|z-z'|$ for any fixed $\zeta>0$.

On the affine unit cube use tensor Bernstein polynomials of
degree $N=2^{A_1 n}$ in each variable, $A_1$ a fixed large
integer. As in T §2 the differentiated sums use averages of
derivative samples along the small difference grid segments
and factors differing from one by $O(1/N)$. For example two
derivatives in the same direction have factor $1-1/N$, and two
in distinct directions have factor one. The mean distance of
each sample to the evaluation point is $\le C/\sqrt N$ by the
binomial variance and grid offsets. Hence the uniform error in
the listed quantities is bounded by
$C\zeta+C_\zeta r^{-P_\zeta}/\sqrt N$ after increasing the power,
including affine rescaling. Choose $\zeta$ small then $A_1$ large.
Round every Bernstein control value to a multiple of $N^{-4}$
in $[0,1]$. This costs $O(N^{-2})$ in these norms by the same
finite difference formulas. Multiplying by $\chi(v/L)$ leaves a
controlled error on the entire domain including the exterior,
since the cutoff is supported inside the velocity cube. A fixed
sufficiently small approximation tolerance gives operator and
transport error together $\le1/8$, uniformly by integration of
the Hessian error near zero and the sup error outside, and value
error $\le1/32$. The candidate has range in $[0,1]$ on $D$.
It therefore has least source norm at most $1/4$ at the sampled
parameters by freezing the realizing multiplier for the profile.

Enumerate **all** such quantized tensor polynomials and multiply
by the fixed cutoff. For the pairs use an interior rational core
grid with mesh $N^{-4}$ and require $0<|z-z'|\le r^\tau$.
Grid points within $C N^{-4}$ of the constructed anchors exist,
including at times near one by rounding inward. The derivatives
of any candidate on the box are $O(N)$ at first order by its
bounded control values. For large $n$ and $A_1$ the gap thus
survives above $3/8$ and the separation requirement is satisfied.
Rational powers in the separation test can be compared by raising
to integer powers. Accept a candidate and pair if the gap exceeds
$1/3$ and an upper bound for the optimized source norm from T §2
to absolute accuracy $1/8$ is below $1/2$. Use the finite quadrature
and extrema bounds in T §2, refining to that fixed absolute accuracy
before making the rational comparison. This is a terminating test
even at equality to a decision threshold. Accept the box if any
candidate passes. The number of possible coefficient arrays is
$(N^4+1)^{(N+1)^{1+2d}}$.

The choices $A_1,n_0$ above are effective for rational input bounds.
For clarity, the quasi-triangle constant may be any integer larger
than $\max(4,2^{1/m})$. In the guide and transition constructions
use normalized smooth bumps obtained from
$\exp(-1/(1-|x|^2))$ on the unit ball, extended by zero, integrating
a one-dimensional bump for transitions. Bounds through each fixed
derivative follow from polynomial multiples of the exponential and
a lower bound for the normalizing integral on the half ball.
For (10), a uniform positive lower bound on the full stable symbol
at unit frequency follows by integrating on a ball of radius $1/4$
about the unit frequency vector. On the unit phase sphere
$\int_0^1|\eta-s\xi|^2ds\ge 1/16$ by the least eigenvalue of the
two by two quadratic form. Since $|\eta-s\xi|\le2$, the $b$-power
integral is at least $1/64$. The derivative bounds for the Fourier
transform then give explicit integrable majorants for inversion
and integration by parts through order $2d+2$, hence for each
needed density derivative norm. All cutoff, tail and barrier
bounds above use elementary powers and moments, with sphere area
bounded by $d\,2^d$. For example the doubled maximizers are
confined by absorbing a fixed multiple of
$\langle Z\rangle^{\gamma_0}+1+|Z-Z'|^{\gamma_0}$
into $\delta\langle Z\rangle^q+|Z-Z'|^2/2$ outside a large ball.
Each smallness choice may use strict rational bounds. No modulus
for the preliminary subsequence convergence in T is needed,
since $j\to\infty$ always precedes taking a quantitative bound
on $r$. All subsequent scale requirements hold for every
$n\ge n_0$ by the displayed power bounds, $\gamma=c/(n\log2)$
and the lower bound on $\log(R'/R)$, which is at least
$1/(2n\bar R)$ in the application.

Conversely if passing boxes meet a compact set of good parameters
for infinitely many stages, their sampled tuples have a subsequence
converging to a good point. T's local uniform estimate would make
all their accepted gaps tend to zero, since each candidate realizes
an allowed equation with bounded data and the separation is
$\le r^\tau$. This proves both claims. The test gives neither an
effective rate of convergence of the resulting outer sets nor a
finite certificate of badness.


## 4. Quantitative consequences across orders

First suppose $(b/2,R)$ is bad and $R'>R$ is fixed. At a good
$(a/2,R')$ nearby write $C_\alpha(a,R')$ for any valid Euclidean
estimate constant with exponent $\alpha>0$. Apply Theorem 2 with
$r=\exp(-c_2/|a-b|)$. The unit-range profiles have data norm at
most two and Euclidean separation $\le C_* r^{\min(1,m)}$. Therefore
\[
 C_\alpha(a,R')\ge
 \tfrac14 C_*^{-\alpha}
 \exp\!\left(\frac{\alpha\min(1,m)c_2}{|a-b|}\right)
 \tag{13}
\]
for all sufficiently small nonzero $|a-b|$. This bounds the price
of a fixed exponent on approaching a bad order from a good side,
assuming the lower contrast is already bad there.

Second, let $B\subset[m,M]$ be any nonempty set of bad full orders
at contrast $R$ and let $\mathcal N(B,h)$ be the least number of
intervals of length $h$ covering $B$. Fix $R'>R$. Say that a
profile $0\le f\le1$ covers an order $a\in B$ at scale $r$ if
it is classical with a multiplier in $[1,R']$, source norm at most
one, and a gap $\ge1/2$ at Euclidean distance at most $r$ in $Q_*$.
Write $P(B,r)$ for the least number of profiles together covering
$B$. Then, for all sufficiently small $r$,
\[
 P(B,r)\asymp
 \mathcal N\big(B,1/\log(1/r)\big)
 \tag{14}
\]
with constants uniform in $B$. For the lower bound (6) applies
whenever a single profile covers $a<b$, using just the pair for
$b$. Its kinetic distance is at most $C r^{1/(1+M)}$. Thus the
orders covered by one profile have diameter at most
$C'/\log(1/r)$. For the upper bound apply Theorem 2 at full orders
in $B$ using scale $r^{2/\min(1,m)}$ there, so Euclidean distances
are $\le r$. This covers intervals of radius
$c'/\log(1/r)$ about those orders. Subdivide a minimal interval
cover into a bounded number of smaller intervals per original
interval and choose a center in $B$ from each nonempty part.
This proves (14). Thus on a nontrivial bad interval even with
fixed contrast slack the number of needed profiles is of order
$\log(1/r)$. Distinct witness pairs in a single profile cannot
avoid this cost.

