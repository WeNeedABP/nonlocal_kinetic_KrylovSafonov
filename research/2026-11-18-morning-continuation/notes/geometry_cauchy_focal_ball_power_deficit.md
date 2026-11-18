# A fixed Cauchy row makes one deterministic focal ball polynomially thin

18 November 2026. FPH29 v1. Auxiliary sharpness test for SFB29. A fresh
scope and proof audit is requested.

## Statement

For every \(d\ge1\), \(\sigma=2s=1\), strict fixed contrast
\(0<\lambda<\Lambda\), \(T>0\), and fixed spatial target \(y\), there is
**one** deterministic measurable, original increment-even row
\(q(t,x,v,w)\in[\lambda,\Lambda]\) and an actual conservative kinetic
law for it such that
\[
    {\mathbb P}_{x_0,v_0}\{|X_T-y|<r\}
                    \le C_T r^{d+\delta}\qquad(0<r<r_0).             \tag{1}
\]
Here \(\delta>0\) depends only on \(d,\lambda,\Lambda\). The row works
for every initial phase at time zero. The upper bound is even uniform
over those phases. All physical jumps and their true receiving states
remain present. The law and row are fixed before \(r\) is chosen.

Thus a prescribed-ball lower estimate with exponent \(d+\eta\) for
every \(\eta>0\) cannot hold for all rows and every center at a
deterministic positive time. This obstruction at one center neither
establishes mutual singularity nor gives a classical Hölder
counterexample. Earlier FTS/TFO focus results show that complete
deterministic-time spatial laws can even be singular, through a different
mechanism. Here the conclusion is an explicit positive power deficit at
one center and arbitrary strict contrast.

## 1. Exact Poisson profile and strict movable curvature

Write \(D=d+1\), \(\nu(dw)=|w|^{-d-1}dw\),
\(P(z)=(1+|z|^2)^{-D/2}\), and
\[
 L_\nu P(z)=\tfrac12\int\delta_w^2P(z)\,\nu(dw),\qquad
 \delta_w^2P(z)=P(z+w)+P(z-w)-2P(z).
\]
Put \(b_d=\int(1-\cos w_1)\nu(dw)>0\); the symbol of \(L_\nu\)
is \(-b_d|\xi|\). The exact identity is
\[
       L_\nu P+b_d(dP+z\cdot\nabla P)=0.                            \tag{2}
\]
Indeed \(u^{-d}P(z/u)\) has Fourier transform, up to one constant,
\(e^{-u|\xi|}\). To check this, write \(P\) as the gamma mixture of
\(e^{-s|z|^2}\) with weight \(s^{(d-1)/2}e^{-s}\), take its Gaussian
Fourier transform and obtain \(\int_0^\infty s^{-1/2}
e^{-s-|\xi|^2/(4s)}ds\). For \(a=|\xi|>0\), differentiation in \(a\)
and the substitution \(s=a^2/(4z)\) show the derivative is minus the
integral, whose value at zero is \(\sqrt{\pi}\). Differentiation in
\(u\) at one now gives (2).

Choose a fixed smooth radial \(0\le\chi\le1\), zero on \(B_{1/2}\)
and equal to one outside \(B_1\). For some \(c_d'>0\),
\[
       \tfrac12\int\chi(w)|\delta_w^2P(z)|\,\nu(dw)
                      \ge c_d' P(z)\qquad \text{for all }z.          \tag{3}
\]
At sufficiently large \(|z|\), use \(|w+z|<1/2\); there
\(\delta_w^2P(z)\ge\inf_{B_{1/2}}P-2P(z)\ge c>0\), and the stable
mass of this ball is bounded below by \(c|z|^{-d-1}\).
On the remaining fixed compact choose a fixed large annulus in \(w\)
so \(P(z+w)+P(z-w)\le P(z)\), uniformly. Its positive stable mass
proves the compact case.

For \(u>0\) small, take \(\psi(z)=z/\sqrt{z^2+u^2}\). Since
\(z\psi(z)\ge |z|-u\), the lower bound (3) and the finiteness of
\(\int\chi\,d\nu\) give, for some structural \(c_*>0\),
\[
 \tfrac12\int \chi(w)\psi\big(\delta^2_wP(z)/P(z)\big)
                          \delta_w^2P(z)\,\nu(dw)\ge c_*P(z).        \tag{4}
\]
Set \(m=(\lambda+\Lambda)/2,\ e=(\Lambda-\lambda)/2,\ A=m b_d\), and
\[
 k(z,w)=m-e\chi(w)\psi\big(\delta^2_wP(z)/P(z)\big).
\]
This single smooth-in-\(z\) normalized row is even in \(w\) and lies
in the fixed original bounds. Equations (2) and (4) imply that
for \(0<\delta\le e c_* /(2A)\), reduced below one if desired,
\[
       L_{k(z,\cdot)}P(z)
          +A\{(d+\delta)P(z)+z\cdot\nabla P(z)\}\le0 .              \tag{5}
\]

## 2. The physical row and its law through the focus

For \(0\le t<T\) write \(h=T-t\), \(R(t)=Ah^2/2\), and set
\[
 q(t,x,v,w)=k\!\left({x+h v-y\over R(t)},\,{h w\over R(t)}\right).
                                                                        \tag{6}
\]
Use the constant \(m\) at and after \(T\). Formula (6) is one deterministic
measurable state row. All its dependence on the base variables is smooth
on each substrip bounded away from \(T\); it is exactly \(m\) for
\(|w|<A h/4\). There is no small-oscillation assumption.

On every closed substrip inside \([0,T)\) its nonconstant marks have a
strictly positive lower physical cutoff. Construct the exact law there
with the state-independent \(m\)-stable small marks and finite upper
proposals on the remaining marks, accepted with probability
\(q/\Lambda\); use the full compensated small-jump convention. The
annular drift is zero by evenness. Concatenating these constructions
on successive deterministic strips increasing to \(T\) gives a single
law on \([0,T)\) with the stated characteristics. On the full finite
horizon the count of actual marks larger than one has finite expectation,
and the compensated smaller-mark martingale has uniformly bounded second
moment. The former has an almost surely finite limit as a finite sum,
and the latter has a càdlàg terminal limit by martingale convergence.
Thus \(V\) has a finite left limit at \(T\), \(X'=V\) extends continuously,
and one can set \(V_T=V_{T-}\), then continue with the constant row.
No finite activity assumption is made up to the focus, and no
independent weak uniqueness assertion is needed.

For \(Y_t=X_t+(T-t)V_t-y\), \(dY_t=(T-t)dV_t\). The physical
generator of \(R^{-(d+\delta)}P(Y/R)\), on every compact substrip, is
\[
 h R^{-(d+\delta)-1}
       [L_k P+A\{(d+\delta)P+z\cdot\nabla P\}](Y/R)\le0 .             \tag{7}
\]
The symmetric truncation maps to symmetric truncation with zero
annular drift. Bounded tests on a substrip and localization give the
supermartingale expectation bound
\[
 E P(Y_t/R(t))
       \le [R(t)/R(0)]^{d+\delta}P(Y_0/R(0)),\qquad t<T.             \tag{8}
\]

## 3. Passing to the true terminal law at each radius

For every stable-bounded even row \(\widetilde q\) at Cauchy order,
\[
                   |L_{\widetilde q}P(z)|\le C P(z).                 \tag{9}
\]
For bounded \(z\) use the ordinary paired Taylor bound and positive
minimum on compacts. For \(|z|=b\ge4\), the marks \(|w|\le b/2\)
cost \(C b^{-D-2}\int_{|w|\le b/2}|w|^2\nu(dw)\le C b^{-D-1}\).
For the exterior, its outgoing term costs \(C P(z)/b\), and the
incoming term is at most \(C b^{-D}\int P\) after even pairing.
Since \(D=d+1\), the integral is finite and (9) follows.

Given \(0<r<R(0)\), let \(t_r\) be defined by \(R(t_r)=r\).
This chooses only an observation time, with no change of (6).
On \([t_r,T]\), apply (9) to the fixed-scale test \(P(Y_t/r)\).
Its drift is bounded above by \(C (T-t)P(Y_t/r)/r\) with the full
actual row. Gronwall's inequality and continuity of the expectation
at the endpoint give
\[
 E P(Y_T/r)\le
  \exp\!\left({C\over r}\int_{t_r}^T(T-t)\,dt\right)
         E P(Y_{t_r}/r)
        \le e^{C/A}\big[r/R(0)\big]^{d+\delta}.                      \tag{10}
\]
Here the exponential is independent of \(r\), because that last
operational interval has exactly size \(r/A\). Finally \(Y_T=X_T-y\)
and \(P\) has a fixed positive infimum on \(B_1\). Equation (10)
gives (1). The use of the last fixed-scale test prevents substituting
an uncontrolled future terminal distribution for an earlier forecast.
