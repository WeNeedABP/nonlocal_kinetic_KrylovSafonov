# Small coefficient changes can change projected occupation by a fixed amount

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: complete auxiliary extension, author checked; independent review
requested. This concerns changes of the **kernel**, not changes of initial
position for one kernel, and is not a counterexample to the target.

Input: `variable_reference_stability.md` (VRS), frozen
`88f7f8ba2e73634805bc5db12243e4e862e49b84`, especially VRS2–VRS5,
the nonnegative construction VRS7, and its saved audit. The new work is
the kinetic two-scale passage and the fixed projected-source separation.
The original VRS statement detects endpoint separation through velocity;
the conclusion here uses only time and position.

## VPO1. Precise assertion

Fix \(d=1\), \(0<\sigma<2\), and any strict interval
\(0<\lambda<\Lambda\). Fix once and for all an even probability density
\(\rho\), supported on \([-1,1]\) and positive on \((-1,1)\); it may
be a smooth bump or the uniform density. Start every process from

\[
                   X_0=0,\qquad V_0\sim\rho(v)\,dv.
\]

There exist pairs of actual kernels
\(K_j^i(v,w)=k_j^i(v,w)|w|^{-1-\sigma}\), \(i=0,1\), such that

\[
 \lambda\le k_j^0\le k_j^1\le\Lambda,
 \qquad k_j^i(v,w)=k_j^i(v,-w),
 \qquad\|k_j^1-k_j^0\|_{L^\infty(v,w)}\longrightarrow0,       \tag{VPO1.1}
\]

and both multipliers equal \(\lambda\) for \(|w|<\delta_j\), with
\(\delta_j>0\). They are smooth in the base velocity and independent
of time and position. Each process is the unique explicit additive
small-jump/finite-proposal construction, with \(dX_t=V_tdt\).

For one fixed nonzero smooth \(\chi\ge0\), supported in \((1/2,1)\),
and one fixed smooth bounded function of position, the projected
occupation expectations differ by a structural positive amount. In
particular, with the position test \(\cos x\),

\[
 \left|E_0\int_0^1\chi(t)\cos X_t\,dt
             -E_1\int_0^1\chi(t)\cos X_t\,dt\right|
                         \ge c_*>0.                         \tag{VPO1.2}
\]

The constant is independent of \(j\). The same assertion holds after
killing both motions on exit from one fixed sufficiently large phase
box, with a possibly smaller constant. A fixed compactly supported
smooth position test can also replace the cosine after localization.

Thus no modulus tending to zero in the **multiplier** sup norm can
bound differences of these projected occupation potentials uniformly
over this class. This is not convergence in the unweighted sup norm of
the singular density \(K\), which is not the object in (VPO1.1).

## VPO2. The saved microscopic gate construction

Use real increment measure \(\nu(dw)=|w|^{-1-\sigma}dw\), and set

\[
 a=(\lambda+\Lambda)/2,\qquad
 \kappa=(\Lambda-\lambda)/4,\qquad 0<\eta<\kappa/2.
\]

Let \(L_0\) be the constant stable generator and \(L_n\) its part on
\(1/n\le|w|<2/n\). Let \(L_M\) be its part on \(3\le|w|<4\).
On the circle of length \(2\pi\), the generators

\[
 M_0=aL_0,\qquad M_1=aL_0+\eta(1+\cos y)L_1
\]

have unique invariant probabilities \(\pi_0\) (Haar) and
\(\pi_1=\pi_\eta\), characterized by their trigonometric stationarity
identities. VRS7 proves that, for \(\psi(y)=-\cos y\),

\[
 \int\psi\,d\pi_0=0,
 \qquad m_\eta:=\int\psi\,d\pi_1\ge c\eta>0.             \tag{VPO2.1}
\]

Take a smooth gate \(\Phi_N\in[0,1]\) of the average
\(N^{-1}\sum_i\psi(y_i)\), zero below \(m_\eta/4\) and one above
\(m_\eta/2\). Chebyshev's inequality, for example with
\(N\ge128/m_\eta^2\), gives

\[
 p_i:=\int\Phi_N\,d\pi_i^{\otimes N},
                    \qquad p_1-p_0\ge3/4.                  \tag{VPO2.2}
\]

For finite integers \(n_1>2\), \(n_{j+1}>2n_j\), define

\[
 k^0(v,w)=a+\kappa\Phi_N(n_1v,\ldots,n_Nv)
                              1_{\{3\le|w|<4\}},
\]
\[
 k^1(v,w)=k^0(v,w)+\eta\sum_{j=1}^N(1+\cos(n_jv))
                              1_{\{1/n_j\le|w|<2/n_j\}}.
                                                                  \tag{VPO2.3}
\]

Disjointness of the increment shells gives the pointwise bounds
\(a\le k^0\le k^1\le a+\kappa<\Lambda\) and
\(0\le k^1-k^0\le2\eta\). There is no factor \(N\) in the latter
bound. All lists and gates are finite before an actual process is used.

## VPO3. Kinetic two-scale averaging without a first velocity moment

The following extends VRS3. Fix the old finite frequency list and add a
new frequency \(n\to\infty\), with a smooth coarse gate \(A(v,nv)\)
in place of the last gate. It is bounded between zero and one. The old
and new constructions have respectively the new microscopic generator
\(M_0\) or \(M_1\). The joint kinetic laws converge weakly, uniformly
on bounded time intervals, to the laws in which the new microscopic
shell is removed and the coarse gate is replaced by

\[
                  \overline A_i(v)=\int A(v,y)\,d\pi_i(y).
                                                                  \tag{VPO3.1}
\]

Here is a direct proof that works also for \(\sigma\le1\). Use the
characteristic coordinate

\[
                            Y_t=X_t-tV_t.
\]

A velocity increment \(w\) sends \((Y,V)\) to \((Y-tw,V+w)\);
there is no continuous transport term in these coordinates. Thus the
generator on \(e^{i\xi Y+i\zeta V}\) has the same jump symbol as the
velocity frequency
\(b(t)=\zeta-t\xi\). In particular the generator is bounded by
\(C\Lambda\sup_{t\le T}|b(t)|^\sigma\), uniformly in the new
frequency. Evenness cancels its sine part. No expectation of \(|V|\)
is used.

For a fixed \(0<r<\min(1,\sigma)\), the usual split into compensated
jumps of size at most one and finite larger jumps gives

\[
 E\sup_{t\le T}|V_t|^r\le C_T,
 \qquad E\sup_{t\le T}(|X_t|^r+|Y_t|^r)\le C_T,             \tag{VPO3.2}
\]

uniformly over all kernels here. For the first estimate use the
small-jump second moment and the finite integral of \(|w|^r\) on
\(|w|>1\); for the second use
\(\sup|X|\le T\sup|V|\) and \(Y=X-tV\).
These bounds give tightness. Equicontinuity of the characteristic
moments just established gives, after a countable Fourier extraction,
weak convergence of the one-time laws uniformly in time along a
subsequence, to a continuous probability curve \(\mu_t\).

Lift the spacetime laws to
\((t,Y,V,nV\bmod2\pi)\). Their weak limits have first marginal
\(dt\,\mu_t(dY,dV)\). To identify the last coordinate, use the
time-tested Fourier functions

\[
 \zeta_0(t)e^{i\xi Y+i\zeta V+i\ell nV},
                 \qquad\ell\in\mathbb Z,
                 \quad\zeta_0\in C_c^1((0,T)),
\]

and divide the weak evolution identity by \(n^\sigma\). The relevant
jump frequency is \(\ell n+\zeta-t\xi\). Uniformly on the time strip,

\[
 n^{-\sigma}c_\sigma|\ell n+\zeta-t\xi|^\sigma
                      \longrightarrow c_\sigma|\ell|^\sigma,
\]
\[
 n^{-\sigma}L_n\text{ symbol}
              =q\bigl(\ell+(\zeta-t\xi)/n\bigr)
                      \longrightarrow q(\ell),              \tag{VPO3.3}
\]

where \(q(s)=\int_{1\le|w|<2}(1-\cos(sw))\nu(dw)\).
Every old finite-shell term and the coarse gate have bounded total
rates while this limit is taken, so vanish after division by
\(n^\sigma\), even on the high-frequency tests. The time-test
derivative vanishes as well.

Varying the slow Fourier frequencies and the time test identifies the
conditional fast law, for almost every \((t,Y,V)\), by
\(\int M_i e^{i\ell y}\,d\pi=0\) for every integer \(\ell\).
The microscopic uniqueness/core statement from VRS identifies it with
\(\pi_i\). The lifted limit is therefore exactly

\[
                  dt\,\mu_t(dY,dV)\,\pi_i(dy).             \tag{VPO3.4}
\]

Now pass the slow Fourier evolution identity. The newest shell acting
on bounded slow frequencies is at most
\(C n^{\sigma-2}|\zeta-t\xi|^2\), and disappears. Equation
(VPO3.4) averages the coarse gate to (VPO3.1); the old finite terms
pass by continuity. This is the forward equation for the claimed
averaged kinetic law.

For completeness its uniqueness is the same bounded-perturbation
argument as in VRS, now with the additive kinetic semigroup as the
reference. In characteristic coordinates that reference has explicit
Fourier multiplier

\[
 \exp\left[-a c_\sigma\int_s^t|\zeta-r\xi|^\sigma dr\right].
\]

The remaining old shells and averaged gate are bounded jump operators
on \(C_0(\mathbb R^2)\), with a fixed finite norm on the time strip.
The variation-of-constants series is bounded termwise by
\(T^m\|B\|^m/m!\). It gives the unique evolution; equivalently the
corresponding mild measure equation gives uniqueness by Gronwall in
total variation. Fourier inversion and approximation pass the weak
identities above to that mild equation. Thus every subsequence has the
same limit. No choice between nonunique martingale solutions occurs.

Finally \((X,V)=(Y+tV,V)\) is a continuous change of variables on each
compact time/state set, and (VPO3.2) controls its tails. This proves
the asserted joint kinetic weak convergence and the convergence of
bounded continuous time-position occupation tests.

## VPO4. A fixed position observable detects the coarse-rate change

Apply VPO3 successively, sending \(n_N\to\infty\) first with the
earlier frequencies fixed, then \(n_{N-1}\), and so on. The iterated
limits have additive velocity generators

\[
                         aL_0+\kappa p_iL_M,
                         \qquad i=0,1.                     \tag{VPO4.1}
\]

This is an iterated finite-parameter construction, not a simultaneous
independence assumption. The same nested finite choices approximate
both limits with arbitrarily small prescribed error for the one
occupation test being considered.

Put

\[
 q_M(\theta)=\int_{3\le|w|<4}(1-\cos(\theta w))\nu(dw),
 \qquad Q(t)=\int_0^t q_M(r)\,dr.
\]

For the additive limit started from the fixed density \(\rho\),

\[
 E_i\cos X_t=
 \widehat\rho(t)
 \exp\left[-\frac{a c_\sigma t^{1+\sigma}}{1+\sigma}
                    -\kappa p_iQ(t)\right].                \tag{VPO4.2}
\]

Indeed \(X_t=tV_0+\int_0^t(t-s)dL_s\), and the additive Lévy
characteristic exponent integrates over \(t-s\). The fixed initial
density satisfies \(\widehat\rho(t)\ge\cos1>0\) for \(0\le t\le1\).
Also \(Q(1/2)>0\), because \(q_M(r)>0\) for every \(r>0\).

The mean value formula for the exponential and (VPO2.2) yield, for
every \(1/2\le t\le1\),

\[
 E_0\cos X_t-E_1\cos X_t
 \ge d_*:=\frac34\kappa\cos1\,Q(1/2)
 \exp\left[-\frac{a c_\sigma}{1+\sigma}-\kappa Q(1)\right]
                         >0.                               \tag{VPO4.3}
\]

Fix any nonzero \(\chi\in C_c^\infty((1/2,1))\) with
\(0\le\chi\le1\), and set \(D_*=d_*\int\chi>0\).
The two limiting occupation tests differ by at least \(D_*\).
Choose the finite separated frequencies so that each actual test is
within \(D_*/8\) of its limit. These choices can also impose any
prescribed lower bound on the first frequency.

## VPO5. Exact cutoff, unique real laws, and localization

For the finite list just chosen, replace the common coefficient \(a\)
by \(\lambda\) only on \(|w|<\delta<1/n_N\). This is the same repair
as VRS5, preserving nonnegativity and the \(2\eta\) multiplier
difference. The repaired generators are \(A_\delta+B_i\), where
\(B_i\) is one fixed finite jump operator and \(A_\delta\) is an
additive kinetic generator.

The additive repaired velocity can be coupled to the coefficient-a
stable velocity by adding the independent removed small-jump process.
Its expected squared supremum is at most
\(C_T\delta^{2-\sigma}\); its integrated-position difference is at
most \(T\) times its velocity supremum. Thus the additive kinetic
semigroups converge strongly on \(C_0\), uniformly on bounded time
intervals. The bounded-perturbation series transfers convergence to
\(A_\delta+B_i\), for this already fixed finite list. Tightness extends
it to the bounded occupation test above. Choose \(\delta\) so that
each additional error is at most \(D_*/8\). The final actual test
difference is then at least \(D_*/2\).

Take any \(\eta_j\downarrow0\), making these finite choices for each
\(j\). All resulting real processes have an additive coefficient-\(\lambda\)
small-jump part and finitely many dominating proposals for larger
jumps. Their laws are fixed by that construction, and are Feller and
unique for each kernel. This proves VPO1.1–VPO1.2 with
\(c_*=D_*/2\).

The uniform moment bound (VPO3.2) gives

\[
 P\{\sup_{t\le1}(|X_t|+|V_t|)>R\}\le C R^{-r}.
\]

Choose one fixed \(R\), independent of \(j\), so that the change of
each bounded occupation test on killing at this exit is at most
\(D_*/16\). The killed test difference remains at least
\(3D_*/8\), in particular positive. The same estimate permits a
fixed smooth position cutoff equal to one on \([-R,R]\). Consequently
the discontinuity is detected by a fixed smooth projected source,
and persists for actual killed occupation on a fixed phase box.

The optional VRS8 strengthening also survives: take the first
frequency to infinity. Then
\(\sup_v\int w^2(k_j^1-k_j^0)\nu(dw)\to0\), so the generator
difference tends to zero uniformly on bounded \(C^2_v\) test classes.
For \(\sigma<1\), the corresponding added-jump total-variation rate
also tends to zero. These smallness statements still coexist with
the fixed projected occupation separation.

## VPO6. Exact limitation for continuation arguments

Let \(\nu_j^i(dt,dx)=\chi(t)dt\,P_i(X_t\in dx)\). These measures
have the same fixed time marginal and total mass. The fixed cosine
separation implies a positive bounded-Lipschitz distance. For every
same-time coupling of their full masses,

\[
 \int\min(1,|x-y|)\,d\mu
 \ge\frac12\left|\int\cos x\,d(\nu_j^0-\nu_j^1)\right|
 \ge D_*/4,                                               \tag{VPO6.1}
\]

since \(|\cos x-\cos y|\le2\min(1,|x-y|)\).
Thus even uniform **weak spatial transport** stability of projected
occupation under small multiplier perturbations is false here.

For SAC's backwards spatial drift \(-V\), use \(X\mapsto-X\) and
physical time \(t_0-t\). The cosine is unchanged. The same example
therefore applies to a projected backward occupation potential.

Both kernels lie in an arbitrarily narrow fixed strict ellipticity
interval and are independent of position, a subclass with a saved
Hölder theorem. The instability is compatible with that theorem:
starting-point regularity for one operator differs from continuity
between a varying family of operators. In particular this does not
refute same-kernel overlap, parameter openness proved by TVA, or the
exact target. It specifically excludes a homotopy step based on an
operator-uniform resolvent continuity modulus in the multiplier sup
norm, even when the source depends only on physical time and position.
