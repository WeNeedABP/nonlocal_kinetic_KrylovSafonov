# A two-sided angular oscillation criterion about a time-dependent Lévy reference

**TLO29 v1, 18 November 2026.** This gives the target interior
estimate for another coefficient class. Both signs of deviation are
admissible, the angular exceptional directions may depend on the
actual base, and the reference multiplier may vary measurably in
time and mark. The time hypothesis below explicitly follows a shrinking
kinetic observation. The proof uses SPK29 and the CB7 classical bridge.

Write \(\sigma=2s\). Suppose an even deterministic multiplier
\(m(t,w)\in[\lambda,\Lambda]\) and a measurable \(g(t,r)\in[0,1]\)
satisfy, at every equation base \((t,x,v)\) for almost every \(r>0\),
\[
 \fint_{\mathbb S^{d-1}}\!
 |q(t,x,v,r\omega)-m(t,r\omega)|\,d\omega\le\Lambda g(t,r).          \tag{1}
\]
Here \(q\) is the actual multiplier of \(|w|^{-d-\sigma}\) and the
sphere has normalized surface measure (two equally weighted points
when \(d=1\)). Define
\[
 k_\sigma(l)=e^{(2-\sigma)l}\  (l<0),\qquad
 k_\sigma(l)=e^{-\sigma l}\  (l\ge0).
\]
There is a structural \(\eta_*>0\) with the following property.
Assume that for both signs, every center time \(T\), and
\(0<h_0<h_1\), the envelopes, extended to the whole time line with
zero deficit outside the original time interval, obey
\[
 \int_{h_0}^{h_1}\frac{dh}{h}\int_{\mathbb R} k_\sigma(l)
          g(T\pm h,h^{1/\sigma}e^l)\,dl
                  \le M+\eta_*\log(h_1/h_0),\qquad M<\infty.         \tag{2}
\]
Then the desired Euclidean interior Hölder bound holds on the exact
target domains in CB7's classical convention, with exponent and
constant depending on \(d,\sigma,\lambda,\Lambda,M\). Independently,
any existing global conservative predictable kinetic law with the
same deterministic envelopes (1)–(2), symmetric truncation drift
zero and no continuous velocity martingale, satisfies SPK29's
buffered projected occupation bound with spatial-set exponent
\(\sigma/(2\sigma+d-1)\). Its spatial spacetime law is in \(L^2\)
on buffered strips if \(d=1\).

For example, it suffices to have \(g(t,r)\le G(r)\) and
\(\int_a^b G(r)dr/r\le M_0+\eta_0\log(b/a)\). Fubini and a change
of variable in \(\log h\) give (2) with
\(M=\sigma\|k_\sigma\|_1M_0,\ \eta_* \ge \|k_\sigma\|_1\eta_0\).
Both upward and downward fluctuations through the full allowed range
on sparse radial bands or small base-dependent angular sectors are
included. The baseline itself can switch between \(\lambda\) and
\(\Lambda\) on arbitrary measurable sets of times and marks at zero
cost. A per-time radial budget with no common \(G\) cannot simply
be substituted into this Fubini calculation: a band tracking the
radius \(h^{1/\sigma}\) of one fixed horizon is seen at every
logarithmic age for that horizon.

## 1. Nonautonomous reference tests

For \(s<T\), \(h=T-s\), let \(p^m_{s,T}\) be the density of the
independent symmetric Poisson integral of \(((T-u)w,w)\) over
\(s<u<T\) with intensity \(m(u,w)\nu(dw)\,du\).
Use the usual symmetric compensation. Set
\(S_h=\operatorname{diag}(h^{1+1/\sigma}I,h^{1/\sigma}I)\) and
\(Q=d(1+2/\sigma)\). In coordinates scaled by \(S_h\), the reference
law is the convolution of the fixed, positive, unit-time isotropic
kinetic stable density of amplitude \(\lambda\) with the independent
scaled remainder of multiplier \(m-\lambda\). The constant-row
upper derivative and lower density estimates in Hou--Zhang, Theorem
1.1 (1.13)–(1.14), give \(|D p^\lambda_1|+|D^2p^\lambda_1|
\le C p^\lambda_1\). These relative estimates pass through any
positive convolution. The scaled remainder is tight uniformly:
split its deterministic even velocity increments at \(Lh^{1/\sigma}\)
and use the compensated small-jump maximal and large-jump counting
bounds. Its scaled position is bounded by its scaled maximum
velocity increment. Thus for every fixed normalized compact ball
the scaled convolution has a positive uniform infimum, by restricting
the remainder to a sufficiently large fixed ball. Its global ceiling
is at most \(\|p_1^\lambda\|_\infty\).

For center \((y,z)\) use the backward reference test
\(P_s(x,v)=p^m_{s,T}(y-x-hv,z-v)\). It solves the backward additive
reference equation. For measurable \(m\) the time derivative is needed
only almost everywhere. One rigorous verification uses its Fourier
integral with exponent
\(-\int_s^T\int[1-\cos(((T-r)\xi+\zeta)\cdot w)]m(r,w)d\nu dr\).
On any compact \(s\)-interval before \(T\), the isotropic lower
part gives integrability of every fixed polynomial frequency factor,
uniformly there by kinetic scaling. Differentiate at Lebesgue times
and integrate with the kinetic drift, or use the integral identity
in time under the stopped jump formula. The same verification works
in the reflected kinetic chart. The dependence of \(m\) on time
requires no regularity of any latent state.

## 2. Pay the far positive arrivals by the supremum over centers

Fix \(A>2\). For \(|w|\le Ah^{1/\sigma}\), the relative Hessian
and gradient bounds applied along the shift \((-hw,-w)\) yield
\[
 |\delta_w^2P_s(x,v)|\le C_A P_s(x,v)
                         \min(1,|w|^2h^{-2/\sigma}).                 \tag{3}
\]
Use the paired Taylor formula up to scaled length one. Above one
and below \(A\), the log-gradient translation bound controls both
shifted positive densities. No absolute relative bound of this
form is used beyond \(A\).

Write \(U(s)=\sup_{y,z}E P_s(X_s,V_s)\), for the actual unconditioned
law and this fixed \(T\). The common reference is independent of
the center. A countable dense set of centers suffices by continuity;
\(U\) is bounded on every compact subinterval before \(T\).
Inside the cutoff, (1) and (3) bound the absolute generator
difference in expectation by
\[
 {C_A\Lambda\over h} U(s)
           \int_{\mathbb R}k_\sigma(l)g(s,h^{1/\sigma}e^l)\,dl .
\]
The full radial integral after \(r=h^{1/\sigma}e^l\) is exactly
the displayed weight, up to the surface normalization.

For \(|w|>Ah^{1/\sigma}\), use \(|q-m|\le\Lambda\).
Each shifted test \(P_s(X_s,V_s\pm w)\) is exactly the same
backward test at shifted output center \((y\mp hw,z\mp w)\).
Consequently every one of these expectations is at most \(U(s)\),
including large positive incoming jumps from remote senders.
Integrating the four unsigned terms bounds this tail contribution by
\(C\Lambda A^{-\sigma} U(s)/h\). The supremum is taken after the
physical expectation; it requires a single deterministic \(m\) for
all these centers. The signed pointwise comparison at just one
fixed center would not justify this step.

Apply the actual stopped test identity, then localization and the
bounded generator bounds on compact time strips. Take the supremum
of the integral inequality over centers and use Gronwall, starting
at any deterministic initial time. For \(t_0<s<T\) this gives
\[
 U(s)\le C(T-t_0)^{-Q}e^{C_A\Lambda M}
       \left({T-t_0\over T-s}\right)^\zeta,\qquad
 \zeta=C_A\Lambda\eta_*+C\Lambda A^{-\sigma}.                        \tag{4}
\]
Choose \(A\) first to make the second contribution below
\(1/(4\sigma)\), and then \(\eta_*>0\) so that
\(\sigma\zeta\le1/2\). All constants are structural apart from \(M\).
The reference lower bound on its normalized core now gives the
SPK29 phase rectangle estimate of mass at most \(C h^{Q-\zeta}\)
on a buffered strip. Indeed take \(T=s+h\), center \(z=v_*\),
\(y=x_*+h v_*\) for a rectangle about \((x_*,v_*)\). The prefactor
at physical age at least \(a>0\) grows at most polynomially in
\(1/a\) on fixed finite horizons.

## 3. Project the actual coefficient and retain the true exit

SPK29 §§2–3 need the phase rectangle bound and a uniform total
variation bound on the actual signed coefficient at each mark.
Here \(A_{s,w}=E[1_{s<\tau_B}(q_s(w)-m(s,w))\delta_{(X_s,V_s)}]\)
has variation bounded by \(\Lambda\mu_s^B\). Thus its doubly
smoothed Fourier input obeys SPK29 (6)–(8) with \(\Lambda\) in
place of the small multiplier. In its Duhamel formula the scalar
reference multiplier for spatial frequency \(\xi\) is now
\[
 \exp\!\left\{-\int_s^t\int(1-\cos((t-l)\xi\cdot w))
                    m(l,w)\,d\nu\,dl\right\}
 \le e^{-c\lambda|\xi|^\sigma(t-s)^{1+\sigma}} .
\]
It is independent of the actual coefficient input and of its Fourier
velocity variable. The age-slab proof bounds it in absolute value
before applying velocity and spatial Plancherel. It therefore gives
the same summable shell power
\(N^{-(1-\sigma\zeta)/(2(1+\sigma))}\), including the same transverse
loss \((1+B)^{(d-1)/2}\). The reference spatial density after a
positive time is a convolution of the projected constant-\(\lambda\)
density with a probability; its buffered \(L^2\) bound follows
immediately. The stopped Duhamel identity subtracts the positive
reference flow from the **actual exiting state** once, exactly as
in SPK29 (11). Velocity exit costs at most \(C_H B^{-\sigma}\).
Optimizing the same \(B\) proves the stated occupation estimate,
and monotone \(L^2\) duality gives the endpoint assertion for \(d=1\).
This argument gives no small multiplicative prefactor on the
signed coefficient norm at full contrast. The constants for
buffering by \(a\) remain polynomial in \(1/a\) by (4) and the
explicit power bounds in SPK29. Splitting off the first duration
\(a\), then optimizing it, gives a uniform positive power of
spacetime volume also for the normalized near-start PO requirement.

## 4. Classical coefficient selection with two-sided costs

Use CB7's essential clipping and local compact-velocity supersolution
\(G\) for the oscillation comparison. The constrained lower extremal
operator minimizes the angular pairing of the even score
\(F(\omega)=\delta^2_{r\omega}G\) with \(q\) at each \(t,r\).
Starting from \(m\), the optimal perturbation has the form
\(-\operatorname{sgn}(F)b\), with \(0\le b\le c_F\): the capacity
is \(m-\lambda\) when \(F>0\), \(\Lambda-m\) when \(F<0\), and zero
when \(F=0\). Choose \(b\) to maximize \(\int |F|b\) under
\(\int b\le\Lambda g(t,r)\) (normalized angle). Use all capacity
if it is affordable, otherwise spend it on \(|F|\) above a weighted
quantile threshold and take a constant fraction on the level set to
fill the remaining budget. A zero budget gives \(b=0\). The rational
threshold construction for the finite measure \(c_F\,d\omega\)
is measurable, treats atoms and preserves evenness. Optimality
follows by comparing \((b-b')(|F|-\text{threshold})\) on both
strict sides. The actual row of the supersolution is admissible,
so the extremal inequality has the required lower sign at almost
every base.

A time-dependent measurable constraint demands a minor change in
the representative argument. At **fixed** time the admissible
angular controls are independent of \((x,v)\). The extremal is
Lipschitz with respect to its whole second-difference input in
weighted \(L^1(d\nu)\), with constant \(\Lambda\). CB7's compact
cutoff and uniform local small-increment bound give continuity
of this input in \((x,v)\) by dominated convergence or its
uniform-integrability substitute. The kinetic derivative is also
continuous in \((x,v)\) in that convention. By Fubini, outside
one deterministic null set of times the extremal inequality
therefore holds at **every** interior \((x,v)\). Such a time
exception integrates to zero along every physical law in the
stopped Dynkin comparison. Joint continuity in time of the
constrained extremal is unnecessary.

Replace the selector on \(|w|<\delta\) by \(m(t,w)\). This only
uses up less of the two-sided budget. The absolute generator
error is bounded by \(C\delta^{2-\sigma}\sup|D_v^2G|\) on the
comparison compact, or tends to zero by CB7's uniform absolute
second-difference convention. Extend by \(m(t,w)\) outside the
comparison region. The resulting process is realized by interlacing
the deterministic time-inhomogeneous additive small-jump driver with
finitely many larger proposals. Independent increments and the
time-augmented restart give the same stopped comparison as CB7.
The possible true overshoot is still evaluated at its actual
receiving velocity. Under a physical time reflection and kinetic
rescaling the envelopes become \(m(t_* \pm a^\sigma t,aw)\),
\(g(t_*\pm a^\sigma t,ar)\). Condition (2) is unchanged by the
substitution \(h'=a^\sigma h\), explaining the two signs in its
statement. CB2–CB6 and the NB2 tail iteration apply with the uniform
PO just proved, sending the solution-dependent cutoff error to zero
within each oscillation step. This proves the stated proper-class
classical estimate.

Inputs: SPK29 v1 f8a562a19145681079b7d8df9257dab9020c3e22; LDK29
v1 c44256055bf1c5d1f7e64df8e23d0f7d08370732; CB7 audit
459c2645d03de762cdd828034494921b31aad6ec. The only source-kernel
bound used above is the isotropic constant-row case of Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*, Theorem 1.1,
https://arxiv.org/html/2410.18614v2 . The unrestricted target does
not impose (1)–(2).
