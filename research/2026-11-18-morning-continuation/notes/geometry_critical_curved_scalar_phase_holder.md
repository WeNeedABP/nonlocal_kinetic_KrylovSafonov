# A critical curved scalar phase admits the classical Hölder estimate

18 November 2026. CSP29 v1. Direct restricted classical theorem.
Write \(\sigma=2s\). This extends the fixed affine solution phase of
APH1--4 and the one-coordinate stationary equation of PSH1--7.
It imposes a condition on the solution's dependence on spacetime, not
on the sending kernel.

## Statement

Let \(\kappa\in[1/(1+\sigma),1]\). In the domain of the exact target
let \(f\) satisfy its classical hypotheses with the full arbitrary
measurable increment-even row. Assume that, for \(|v|<7/8\), locally
in physical \((t,x)\) the solution has the form
\[
                       f(t,x,v)=F(\psi(t,x),v).                     \tag{1}
\]
A single scalar phase on the full physical cylinder is sufficient.
For the local version take neighborhoods of the output cylinder with
a uniform fixed physical size, truncated at \(t=1\) when necessary.
In each such chart assume
\[
 |D_{t,x}\psi|\le M_1,\qquad [D_{t,x}\psi]_{C^\kappa}\le L,\qquad
                         |D_{t,x}\psi|\ge m_1>0 .                   \tag{2}
\]
All norms and neighborhoods here are Euclidean. The phases and charts
may differ. No restriction is made on exterior receiving velocities
outside the region where (1) was assumed.

There exist \(\alpha>0,C<\infty\), depending on the original tuple
and the displayed chart bounds, such that the exact Euclidean
interior Hölder conclusion holds. The threshold includes the critical
Hölder exponent of the first derivatives, with no smallness premise
on \(L\). For \(\kappa>1/(1+\sigma)\) the obtainable positive exponent
can be taken structural, with chart parameters retained in the
constant. Genuinely independent variation in two or more spacetime
coordinates is outside (1).

## 1. A stationary model with changing normal velocity

First take a bounded classical \(F=F(y,v)\) on one scalar position
interval and the whole receiving velocity space, classical derivatives
needed only on an interior velocity ball. Suppose
\[
 \mathcal M^-F-H\le g(y,v)F_y\le\mathcal M^+F+H,\qquad
                   g(y,v)=a(y)+B(y)\cdot v,                         \tag{3}
\]
almost everywhere. The extremals are the full even velocity
extremals at fixed \(y\). On the scalar interval assume
\(|a|+|B|\le M,\ |B|\ge m>0\), and
\([a]_{C^\kappa}+[B]_{C^\kappa}\le L_1\). All outputs have a fixed
positive two-sided scalar margin. We prove locally on \(|v|\le1/2\)
\[
 |F(y,v)-F(z,w)|\le C(\|F\|_\infty+H)
             (|v-w|+|y-z|^{1/(1+\sigma)})^\beta .                   \tag{4}
\]
An interior equation ball of radius \(3/4\) suffices, with the
fixed radii below chosen accordingly.

At a grazing point \(g(y_0,v_*)=0,\ |v_*|<5/8\), write
\(B_0=B(y_0)\), \(n=B_0/|B_0|\), and take
\[
 y=y_0+c |B_0|r^{1+\sigma}Y,\qquad v=v_*+rV,\qquad 0<c\le1 .
\]
After multiplication by \(c r^\sigma\), (3) has normalized streaming
\(n\cdot V+E_r(Y,V)\), normalized ellipticity \([c\lambda,c\Lambda]\)
and source \(c r^\sigma H\). Indeed
\[
 |E_r|\le C(m,M)L_1 c^\kappa r^{\kappa(1+\sigma)-1}
                  \quad (|Y|\le1,\ |V|\le1).                        \tag{5}
\]
This follows by subtracting
\(a(y_0)+B_0\cdot v_*=0\) before dividing
\(g(y,v)\) by \(r|B_0|\). There is no derivative of \(a,B\) in (5).
When \(\kappa(1+\sigma)=1\), select \(c\) sufficiently small, fixed
at every scale, to make (5) at most a small numerical geometric
tolerance \(\varepsilon_g\). When \(\kappa(1+\sigma)>1\), use \(c=1\)
and start from a sufficiently small fixed radius \(r_0\).
The physical and velocity margins also bound the starting radius.

Here are the changes needed in the established scalar-crossing proof
PSH2--5 (ca515cb48068f2035f7e33d02cae35c98bcd2384).
For the locally selected row, use the backward comparison process
\(dY=-(n\cdot V+E_r(Y,V))dt\). In the saved two-jump skeleton from
the central box, replace \(e_1\) by \(n\). The skeleton with the
unperturbed drift stays a fixed distance inside the comparison box,
first reaching one side of the small scalar target interval and then
the other. Through time one an additional drift of absolute value
at most \(\varepsilon_g\) displaces the scalar path by at most
\(\varepsilon_g\) from the integral of its actual \(n\cdot V\).
The velocity closeness event and the prescribed jump margins from
PSH2 are unaffected. Choose \(\varepsilon_g\) smaller than these
geometric margins. The same entire crossing event then has probability
at least \(p>0\), depending on \(d,\sigma,c\lambda,c\Lambda\), and
\(|Y'|\le1/2+\varepsilon_g\) on it. One may stop at the first box
exit in this comparison; the margin proves it cannot occur on the
successful event.

For a closed phase target \(A\) in that central box, write
\(h_A(y)=|\{v:(y,v)\in A\}|\). The scalar crossing and its bounded
speed give \(\int h_A(Y_t)dt\ge |A|/(1/2+\varepsilon_g)\) on the
event, by the one-dimensional area formula. Subtracting the true
post-hit portion costs at most \(\|h_A\|_\infty P(\mathrm{hit}\ A)\).
The full mark compensator from a pre-stop sender to \(A\) has lower
rate \(c'\,h_A(Y_t)\) exactly as in PSH3. These estimates give
\(P(\mathrm{hit}\ A)\ge c_H|A|\) with the same sort of uniform
constant. No coefficient is evaluated along a fabricated crossing.

For completeness, \(E_r\) in (5) need not be Lipschitz in \(Y\).
In the comparison for each *fixed* classical velocity-cutoff test
\(G\), approximate the streaming coefficient uniformly in the compact
comparison region by a smooth one with the same geometric drift
bound up to an arbitrarily small error. Its contribution to Dynkin's
test is bounded by this approximation error times the locally finite
\(\|G_Y\|_\infty\), and tends to zero before the oscillation lemma is
used. Extend the smooth drift outside the comparison region with a
bounded Lipschitz cutoff. Interlacing the finite residual marks with
the deterministic small stable driver then constructs an actual
comparison law: between residual marks \(V\) is given by the small
driver and the scalar transport ODE has a unique solution for that
path. The minimum even row for \(G\) and its small-mark truncation
are exactly those in PSH4. The cutoff makes the a.e. Pucci inequality
continuous and pointwise in the comparison interior. This approximation
does not require uniqueness for an ODE with merely Hölder drift.

Thus the one-scale oscillation contraction PSH4 holds uniformly at
each of the above centered scales. The receiver growth bound and
the full-tail clipping calculation in PSH5 are unchanged, with
ellipticity bounds \(c\lambda,c\Lambda\). The boxes have fixed aspect
\(c|B_0|\) at a given center and are nested under each further scale
change. The extra drift still satisfies (5) at every scale. We obtain
\[
 \mathop{\rm osc}_{|y-y_0|<c|B_0|r^{1+\sigma},\,|v-v_*|<r} F
       \le C(\|F\|_\infty+H) r^\beta                                \tag{6}
\]
with \(0<\beta<\min(1,\sigma)\), uniformly over eligible grazing
anchors and small \(r\). For \(c=1\) the contraction and chosen
\(\beta\) depend only on the original tuple. The smaller physical
starting radius affects the prefactor.

## 2. Non-grazing velocities and comparison of pairs

At \((y_0,v_0)\), set \(g_0=g(y_0,v_0)\) and \(A=|g_0|>0\).
For small \(A\) use \(r=\vartheta A\) and
\[
           y=y_0+c_1g_0 r^\sigma t,\qquad v=v_0+r u .
\]
Choose the fixed \(\vartheta>0\) sufficiently small so \(4M r<A/8\).
On the normalized fixed rectangle \(|t|\le2,\ |u|\le4\), the remaining
variation of \(g\) from changes in \(y\) is at most
\(C L_1 (c_1 A r^\sigma)^\kappa\). At criticality fix \(0<c_1\le1\)
small enough that this is at most \(A/8\). Above criticality use
\(c_1=1\) and a sufficiently small threshold on \(A\). Consequently
\(g_0/g(y,v)\) is uniformly positive and bounded. The equation is an
ordinary velocity parabolic extremal sandwich with scaled ellipticity
between fixed multiples of \(c_1\lambda,c_1\Lambda\), and source at
most \(C c_1 r^\sigma H\).

The anchor
\[
                  v_*=v_0-g_0 B_0/|B_0|^2
\]
is grazing at \(y_0\) and stays in \(B_{5/8}\) when \(A\) is small.
Its distance from \(v_0\) is at most \(A/m\). Estimate (6) and the
global bounded velocity strip give exactly the PSH6 receiving envelope
relative to \(F(y_0,v_*)\), after dividing amplitude by
\((\|F\|_\infty+H)A^\beta\): the normalized envelope is
\(C(1+|u|)^\beta\) on the *entire* receiving space. For nearby
receivers use (6) with radius a fixed multiple of
\(A(1+|u|)\); for those outside the fixed grazing neighborhood use
the global bound and \(|u|\gtrsim A^{-1}\). The comparison time
width obeys \(|y-y_0|^{1/(1+\sigma)}\lesssim A\). Its source after
this amplitude division is at most \(C A^{\sigma-\beta}\).

Use the same velocity cutoff and the ordinary parabolic theorem
of Chang Lara--Dávila, Theorem 5.1,
<https://arxiv.org/pdf/1109.3247>, as checked and applied in PSH6.
It gives the local estimate in
\(|u-u'|+|t-t'|^{1/\sigma}\), with fixed exponent \(\alpha_0>0\).
Decrease \(\beta\) to be at most \(\alpha_0\). For \(A\) bounded
below, a fixed sufficiently small velocity radius and scalar time
width give the identical estimate with the unscaled amplitude;
uniform positivity of \(g_0/g\) follows from the given moduli and
scalar margin. In this last case one can use \(c_1=1\), shrinking
only the physical rectangle, so above criticality no new exponent
dependence is introduced.

For two outputs write \(D=|v-w|+|y-z|^{1/(1+\sigma)}\) and take
\(A\) to be the larger of their absolute normal speeds. If
\(D\ge c_2 A\) and \(D\) is small, both points lie in one grazing
box of radius \(C D\) from the corresponding anchor, using (6).
If \(D<c_2 A\), compare in the non-grazing rectangle just obtained;
its normalized parabolic distance is at most
\(C[D/A+(D/A)^{1+1/\sigma}]\). Undo the amplitude and use
\(\beta\le\alpha_0\) as in PSH7. The fixed larger-speed rectangle
and boundedness cover the remaining pairs. This proves (4).

## 3. Returning to the physical solution phase

Clip exterior values at their essential bound as in CB7/PSH.
Take a smooth velocity cutoff supported in \(B_{7/8}\), equal to
one in a neighborhood of \(B_{3/4}\). Replacing \(f\) by its
product with this cutoff costs at most \(C\|f\|_\infty\) in the
two-sided generator sandwich on \(B_{3/4}\): changed receiving
velocities are separated from those senders by a fixed positive
distance. The clipped function now has (1) on its whole receiving
space within a physical chart. Thus no phase assumption was made on
the original far velocities. The following chart choices can be
performed on physical neighborhoods smaller than the uniform one
in the statement.

At an output base with \(|\nabla_x\psi|\ge m_1/4\), select its fixed
spatial direction of steepest increase. On a uniform neighborhood
the derivative in that direction stays at least \(m_1/8\).
Keeping physical time and the transverse coordinates fixed gives a
bi-Lipschitz inverse \(x_\parallel=x_\parallel(y)\) with uniform
bounds, on a scalar interval around the output with a uniform
two-sided margin. Nearby choices of the fixed parameters have the
same property on a slightly smaller interval. If \(t\) is very near
one, take those parameter times on its earlier side. The resulting
chart transform has Jacobian bounded above and below.

Apply Fubini to the physical Pucci sandwich in these chart coordinates.
For almost every choice of fixed time and transverse coordinates it
holds for almost every \((y,v)\). Choose one such slice covering
the scalar output interval, and put
\[
 a(y)=\psi_t(t,x_\perp+x_\parallel(y)n),\qquad
 B(y)=\nabla_x\psi(t,x_\perp+x_\parallel(y)n).
\]
Classical derivatives of the common \(F(y,v)\) in the local equation
region follow by this inverse chart. Conditions (2) supply all of
(3)'s bounds, including its \(C^\kappa\) modulus in \(y\).
The discarded parameters do not appear in \(F\) or its extremals.
This gives (4) on a common neighborhood of the output phase.
No value of the original measurable coefficient on an exceptional
physical slice is used.

If the spatial gradient at the base is smaller than \(m_1/4\), the
time derivative has absolute value greater than \(m_1/2\). In a
uniform neighborhood choose constants so that \(\psi_t\) has fixed
sign and \(|\psi_t|>|\nabla_x\psi|+c_3m_1\), \(c_3>0\), using the
Euclidean lower bound in (2). Use \(y=\psi(t,x)\) as the time
coordinate at fixed \(x\). A Fubini-good nearby \(x\)-slice again
supplies (3), and on \(B_{3/4}\) the streaming multiplier has fixed
sign with magnitude bounded below. Orient \(y\) by that sign and
apply directly the ordinary velocity parabolic theorem after dividing
by its positive multiplier and using a local velocity cutoff. If
desired normalize \(y\) further by its value of \(|\psi_t|\) at the
base; in this neighborhood the ratio then lies in a fixed numerical
positive interval. The available physical past, since the output
time exceeds \(1/2\), gives a uniform oriented past margin in this
coordinate. To compare a close pair, center the chart at the endpoint
later in the oriented \(y\)-coordinate. Since that endpoint has
physical time \(<1\), an open set of good nearby \(x\)-slices covers
it and its earlier interval; only the past margin enters the constants.
No uniform future margin at time one is used. If instead the later
endpoint falls in the spatial-gradient regime, its preceding chart
has both margins as already proved.

Finally \(|\psi(t,x)-\psi(s,x')|\le C(|t-s|+|x-x'|)\) on each
uniform chart, so (4), or the nondegenerate parabolic estimate in
the last case, gives a Euclidean Hölder bound after reducing the
exponent to \(\beta/(1+\sigma)\) if necessary. Small pairs lie in one
chart (shrink the uniform physical neighborhoods first), and larger
distances are covered by the original bound. This proves the claim.

The scalar crossing underlying (6) uses that the target in the
artificial evolution is stationary in \(y\). An arbitrary
time-and-position function from the original problem does not have
this scalar structure, and the argument does not establish the
unrestricted estimate.