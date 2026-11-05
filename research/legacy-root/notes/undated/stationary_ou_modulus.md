# An origin-centered modulus for stationary OU extremal equations

Version SOM1, 2026-10-24. **Written auxiliary candidate; independent review
pending.** This supplies a stationary regularity input for the single-time-
harmonic profile test. It is not a time-dependent Holder theorem.

The dependency is the complete audited ST2–ST4 at
`stationary_holder.md`, frozen blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7`. The changes in its drift and
scaling are verified explicitly below; no nonzero-velocity Galilean
stationarity assertion is used.

## SOM1 — Statement for a compact drift family

Fix `0<sigma<2`, `0<lambda<=Lambda`, and fixed positive a,b with a-b=1.
For `0<=epsilon<=1`, write
\[
 B_\varepsilon
  =(V+a\varepsilon X)\partial_X+b\varepsilon V\partial_V.
\]
Let u be bounded on `(-1,1)_X x R_V`, classical with continuous first X
and second V derivatives locally in `(-1,1)^2`, and suppose
\[
 \mathcal M^-u-H\le B_\varepsilon u
       \le\mathcal M^+u+H\quad\hbox{a.e. in }(-1,1)^2.
                                                               \tag{SOM1.1}
\]
There are structural `R0>0`, `beta in (0,min(1,sigma))`, and C, uniform in
epsilon, such that
\[
 \operatorname{osc}_{\{|X|<r^{1+\sigma},\ |V|<r\}}u
   \le C(M+H)r^\beta,\qquad0<r\le R_0,             \tag{SOM1.2}
\]
where M is the essential supremum on the full strip. Constants may depend
on `sigma,lambda,Lambda,a,b` only. In the profile application
`a=(1+sigma)/sigma` and `b=1/sigma`, so this is structural dependence only.

As in ST1, global clipping to [-M,M] changes no interior value and preserves
the almost-everywhere inequalities by Fubini. All bounds can therefore be
taken pointwise. Only an origin-centered oscillation estimate is claimed.

## SOM2 — Uniform crossing and oscillation improvement

The backward drift is `dX=-(a epsilon X+V)dt`,
`dV=-b epsilon Vdt+dJ`. The response in X to a velocity jump w, after
elapsed time s, is `g_epsilon(s) w`, where
\[
 g_\varepsilon(s)
  ={e^{-a\varepsilon s}-e^{-b\varepsilon s}\over\varepsilon}
 \quad(\varepsilon>0),
 \qquad g_0(s)=-s.                                \tag{SOM2.1}
\]
This extends continuously to epsilon=0. On every fixed compact interval of
positive s, it is uniformly negative for `epsilon in [0,1]`.

Prescribe a positive velocity mark u near time 1/8, then a negative mark
`-J u` near time 1/2. At time 3/8 the first response is uniformly negative.
Choose J large enough that the response at time one is uniformly positive
for every epsilon in [0,1]. Then choose u small enough that all skeleton
velocities and positions have magnitude less than 1/4. This is possible
because all responses scale linearly in u, and the drift is nonexpanding in
the separate homogeneous X and V coordinates; also
`|X_t|<=|X_0|+integral_0^t |V_s|ds` when estimating the driven X component.
Finally choose a fixed rho small enough that every initial point in C_rho
and small fixed time/mark windows preserve the strict crossing margins.

The independent large-proposal and conditional small-martingale construction
in ST2 applies without change. The deterministic convolution of the small
martingale is bounded by a structural multiple of its maximum, uniformly in
epsilon. Thus a fixed positive-probability event stays inside
`D=(-1/2,1/2)^2`, crosses the spatial projection of C_rho, and has speed
\[
 |X'_t|=|a\varepsilon X_t+V_t|\le (a+1)/2.
\]
The coarea and stopped-landing argument ST3 consequently gives
`P(hit A before exit and time one)>=c |A|` for every closed
`A subset closure(C_rho)`, with constants uniform in epsilon and in the
microscopic cutoff.

The nonnegative cutoff comparison also survives exactly. At comparison
bases, `G=chi(V)(1-u)` equals 1-u and chi'=0, so
`B_epsilon G=-B_epsilon u`. Its exterior velocity values are smaller than
those of 1-u. Therefore
\[
 B_\varepsilon G-\mathcal M^-G\ge-H
\]
almost everywhere, and then everywhere by continuity of the compact
velocity test and its extremals. The same statement holds with 1+u.
The selected minimizing kernel can be replaced by lambda below a
test-dependent cutoff, with error tending uniformly to zero on closure(D).
The actual finite-perturbation OU process gives the stopped comparison.
Neither the linear velocity drift nor the X drift contributes an extra
cutoff error at these bases.

Thus there are fixed `rho,delta_*,epsilon_0>0` such that the complete
oscillation improvement ST3.4 holds for this entire compact drift family:
global bound one and source at most epsilon_0 imply
`osc_(C_rho)u<=2(1-delta_*)`.

## SOM3 — Scaling and nonlocal tails

Under the stationary kinetic scaling
`(X,V)=(r^(1+sigma)Y,rW)`, multiplication of the equation by r^sigma
turns its drift into
\[
 W\partial_Y+\varepsilon r^\sigma
                  (aY\partial_Y+bW\partial_W)
 =B_{\varepsilon r^\sigma}.                       \tag{SOM3.1}
\]
This remains in the same family. The kernel bounds and increment evenness
are unchanged, and the source gains r^sigma. Hence every rescaled equation
in the nested-interval induction has the same uniform oscillation lemma.

Choose `q=rho/2` and beta by ST4.1 with the new uniform constants. The
nested intervals give exactly the global receiving-velocity envelope
`|u_k|<=2q^-beta max(1,|V|)^beta-1`. Clipping to [-1,1] changes the
collision term at `|V|<1/2` by the same integrable tail ST4.3, which tends
to zero with beta. Inside the comparison box the function is unchanged, so
all drift derivatives are unchanged as well. The further radius-1/2 scaling
reduces epsilon again and decreases the source. Thus the complete ST4
induction applies, proving SOM1.2 after fixed normalization.

In particular, let a bounded globally classical complex function F obey
\[
 (-B+L_k)F=i\omega F+R,\qquad |R|\le E,
 \qquad \|F\|_\infty\le M,
                                                               \tag{SOM3.2}
\]
for any admissible even measurable kernel and `B=B_1`. Its real and
imaginary parts satisfy SOM1.1 with error `H<=omega M+E`. Therefore
\[
 |F(z)-F(z')|
 \le C((1+\omega)M+E)r^\beta
 \quad(z,z'\in C_r),\quad 0<r\le R_0.             \tag{SOM3.3}
\]
This applies at every fixed frequency, with no derivative bound on F or on
the kernel. It is an origin-centered modulus only; its role is to compare
two endpoints of a controlled return with the same small X coordinate and
small velocity coordinates.
