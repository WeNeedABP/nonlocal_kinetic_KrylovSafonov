# Accelerated genuine resets: renewal estimates and a bounded-drift diffusion limit

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **ARH**. Status: complete auxiliary candidate; independent
reconstruction requested. The strong spatial occupation/trace premise remains
open. No unrestricted Hölder theorem is claimed.

This uses the actual fast-ground-state law of FGT and the audited source-start
residual estimates RLB. It supplies their high-rate renewal consequence, including
the full residual drift, the actual likelihood, and the tagged local-equilibrium
argument. A weak diffusion limit is not being substituted for a strong spatial
trace. The older FRF/FSD/FRTC sources already obtained quantitative *observed*
mixing without such a trace; this note does not treat that older missing premise
as solved by additional velocity moments.

## 1. Exact law, scaling, and statement

Fix the structural parameters and a weight
\(g(v)=c\langle v\rangle^{-M}\), with
\(M>\max\{d+2,4\}\), as in RLB. Write
\[
 m=d+\sigma>1,\qquad a=\int r g>0,\qquad
 \eta(v)=\frac{r(v)g(v)}a,\qquad
 \Sigma=\int v\otimes v\,\eta(v)dv.
 \tag{ARH1}
\]
The fixed receiver \(\eta\) is even, strictly positive, has mean zero,
and has a positive definite finite covariance \(\Sigma\). Its moments of
all orders used below are finite. The full transformed family has generator
\(A^g=\mathcal R+a(P_\eta-\operatorname{Id})\), where
\(\mathcal R=v\cdot\nabla_x+L_{\rm res}\) is the conservative residual
family constructed in RLB by removing exactly the genuine constant reset.

For each finite \(n\ge1\), accelerate that marked channel to rate
\(\lambda_n=an\). The resulting **actual** generator is
\[
 A^{(n)}=\mathcal R+an(P_\eta-\operatorname{Id}).
 \tag{ARH2}
\]
The original row, and thus \(\mathcal R\), may also vary with \(n\),
with all structural bounds fixed. It remains one common row for both immutable
initial tags in each experiment. The initial position/tag law is supported in
one compact set, and both tag masses stay bounded away from zero. The initial
velocity is an independent fixed product receiver \(r_0g/\int r_0g\),
as permitted in the final section of RLB; \(\eta\) is the special case
\(r_0=r\). Initial positions and tags may vary with \(n\) and have a
subsequential weak limit. The needed full conservative continuation is an input.

Observe physical times \(s\in[0,nT]\), for one fixed \(T<\infty\),
and put
\[
 X_t^n=X_{nt},\quad V_t^n=V_{nt},\qquad
 Z_t^n=X_t^n+\frac{V_t^n}{an},\quad 0\le t\le T.
 \tag{ARH3}
\]
Its generator on the scaled clock is
\(n v\cdot\nabla_x+nL_{\rm res}+an^2(P_\eta-\operatorname{Id})\).

The conclusions proved below are:

1. Uniform one-time velocity moments through order \(M\), and a uniform
   \(L^p\) occupation bound for the **full residual drift**, for some
   fixed \(p>1\).
2. The expected full residual quadratic jump budget on \([0,nT]\) is
   \(O_T(n^{3/2})\). Its contribution to the corrected-position bracket
   is \(O_T(n^{-1/2})\).
3. The position laws are C-tight, the corrector disappears uniformly in
   probability, and the tagged joint occupation has local equilibrium
   \(\mu_i(dt,dx)\eta(v)dv\) at every subsequential limit.
4. Each limiting tagged position marginal solves a constant nondegenerate
   diffusion equation with a structurally bounded, possibly tag-dependent,
   drift. Consequently its two tags have a quantitative positive overlap on
   any fixed positive observation interval.

Conclusion 4 concerns the **limiting** position marginals. It does not give
uniform integrability of the actual occupations before passage to the limit.

## 2. Acceleration likelihood and the native information budget

In the base transformed law let \(N_s\) count its genuine rate-\(a\)
reset. The deterministic compensator makes this count Poisson relative to the
actual filtration. For finite physical horizon \(H\), the likelihood is
\[
 \mathcal L_{n,H}=n^{N_H}e^{-a(n-1)H},\qquad
 \mathbb E\mathcal L_{n,H}=1.
 \tag{ARH4}
\]
The exponential counting martingale proves that it changes precisely the one
marked channel to rate \(an\), leaving the residual channel unchanged.
It is positive, so the finite-horizon path laws are equivalent. This does not
assert a bound uniform in \(n\).

For every fixed \(q>1\),
\[
 \mathbb E\mathcal L_{n,H}^q
 =\exp\{aH(n^q-qn+q-1)\}.
 \tag{ARH5}
\]
If \(0\le W\le1\) is any specified native path observable and
\(\mathbb E^g W\le B_HD\), Hölder gives
\[
 \mathbb E^{(n)}W
 \le \exp\!\left\{\frac{aH}{q}(n^q-qn+q-1)\right\}
       (B_HD)^{1-1/q}.
 \tag{ARH6}
\]
FGT has \(B_H\le C e^{C_MH}\). With \(H=nT\), the right side is
at most \(C\exp(C_Tn^{q+1})D^{1-1/q}\). Thus any choice
\(n(D)\to\infty\) with \(n(D)^{q+1}=o(\log(1/D))\) retains
vanishing bounded native errors. For example any fixed power
\((\log(1/D))^\theta\), \(0<\theta<1/(q+1)\), works.

This quantitative coupled choice is **conditional on the original native
budget being available through the physical horizon \(H=n(D)T\)**,
with its required receiving-trace buffer and genuine exit observables.
Neither DCA's fixed finite horizon nor ARH by itself supplies that extension.
One may instead take the original native error to zero separately at each
fixed \(n,T\), when only those fixed-horizon budgets are available.

The own posterior must be rebuilt under the accelerated common family; the old
posterior is only a comparison decoder. The cutoff-count hypothesis needed by
FGT's integrable-count OPRT version holds: the residual cutoff rate is at most
\(C_\delta(1+\langle v\rangle^{M-m})\), and the added count has
finite rate \(an\). The uniform moment estimate proved next pays those
counts at every fixed \(n,H\). Hence the transferred bounded decoder error
can be combined with that law's own ordinary posterior and receiving energy.
No unbounded old energy functional is passed through Hölder without a moment
bound. The constant reset remains an actual channel, so its conditional-variance
identity again pays the unweighted spatial risk under the same changed law.

## 3. Renewal identities and uniform moments

For a residual leg started before drawing a fresh \(\eta\)-velocity,
RLB and its product likelihood give, uniformly in the starting \((s,x)\),
\[
 \mathbb E^{\rm res}_{s,x}\langle V_u\rangle^P
       \le C_Pe^{\kappa u},\quad 0\le P\le M,
 \qquad \kappa=a+C_M,
 \tag{ARH7}
\]
for every finite \(u\ge0\). The same assertion holds for the initial
fixed product receiver with a different fixed normalizing constant.
For
\[
 B(v)=C\langle v\rangle^{M-m+1},\qquad
 1<p\le p_*:=\frac{M}{M-m+1}>1,
 \tag{ARH8}
\]
we have \(|b_{\rm res}(s,x,v)|\le B(v)\),
\(\sup_v g(v)B(v)^p<\infty\), and therefore also
\(\mathbb E^{\rm res}B(V_u)^p\le C_pe^{\kappa u}\).
These bounds are not conditional on a specified drawn velocity.

The transition killed at the next accelerated reset is exactly
\(e^{-an u}P^{\rm res}_{s,s+u}\). Equivalently, the last-reset
decomposition of any nonnegative terminal velocity observable \(F\) is
\[
 \begin{aligned}
 \mathbb E^{(n)}F(V_s)
 &=e^{-an s}\mathbb E^{\rm res}_{B}F(V_s)\\
 &\quad+\int_0^s an e^{-an u}
       \int\pi_x\mu^{(n)}_{s-u}(dx)
             \mathbb E^{\rm res}_{s-u,x,\eta}F(V_u)\,du.
 \end{aligned}
 \tag{ARH9}
\]
The total spatial mass is one. This follows from the actual marked reset and
the common strong Markov family; it does not condition future residual motion
to be independent of its next reset duration. Applying ARH7--8 inside this
nonnegative identity, for \(an\ge2\kappa\), gives
\[
 \sup_{s\ge0}\mathbb E^{(n)}\langle V_s\rangle^P\le C_P,
 \qquad
 \sup_{s\ge0}\mathbb E^{(n)}B(V_s)^p\le C_p.
 \tag{ARH10}
\]
The constants are uniform in the original row, in \(n\), and in physical
time. This improvement over an exponentially growing whole-path bound uses
the actual repeated product births.

## 4. Pay all residual legs and the full bracket

Let \(a_2\) be RLB's full transformed quadratic jump rate, which dominates
the residual rate. Put
\(F_{s,x}(u)=\mathbb E^{\rm res}_{s,x,\eta}\int_0^u a_2\,dr\).
RLB gives \(F_{s,x}(u)\le C\sqrt u\) for \(u\le1\).
Its Lyapunov inequality \(\mathcal R\langle v\rangle^2\le C-ca_2\)
also gives \(F_{s,x}(u)\le C(1+u)\) at every finite \(u\), by
the same localized Dynkin argument and the fixed source second moment.
Both statements hold for the first fixed product receiver as well.

For a single leg capped at the next rate-\(an\) reset, its expected full
budget is bounded by
\[
 \int_0^\infty e^{-an u}\,dF_{s,x}(u)
 =an\int_0^\infty e^{-an u}F_{s,x}(u)\,du
 \le C n^{-1/2}.
 \tag{ARH11}
\]
The first equality is the killed residual identity, and the second is Stieltjes
integration by parts. The polynomial bound at large \(u\) removes the
boundary at infinity. A terminal capped leg only reduces this nonnegative
quantity.

There are on average \(1+anH\) starts before physical time \(H\).
Apply ARH11 conditionally at every genuine reset before its fresh velocity
draw, first summing a finite number of starts and then using monotone
convergence. This proves
\[
 \mathbb E^{(n)}\int_0^{nT}a_2(s,X_s,V_s)ds
 \le C(1+an^2T)n^{-1/2}\le C_T n^{3/2}.
 \tag{ARH12}
\]
The residual compensated full-jump martingale \(\mathcal M^{\rm res}\)
is therefore square integrable, and
\[
 \mathbb E\sup_{t\le T}
 \left|\frac{\mathcal M^{\rm res}_{nt}}{an}\right|^2
 \le C_T n^{-1/2}\longrightarrow0.
 \tag{ARH13}
\]
All large receiving marks are included in these formulas.

## 5. Corrected position, tightness, and reset covariance

The full velocity decomposition, with every large-mark compensation retained,
is
\[
 dV_s=b_{\rm res}(s,X_s,V_s)ds+d\mathcal M^{\rm res}_s
       +d\mathcal M^{\rm reset}_s-anV_sds,
 \tag{ARH14}
\]
where the reset martingale has jumps \(u-V_{s-}\) and compensator
\(an\eta(u)du\,ds\). Since \(dX_s=V_sds\), exact cancellation gives
\[
 Z_t^n=Z_0^n+\frac1a\int_0^t b_{\rm res}(nu,X_u^n,V_u^n)du
      +J_t^{n,\rm res}+J_t^{n,\rm reset}.
 \tag{ARH15}
\]
The first martingale is paid by ARH13. The reset bracket is exactly
\[
 \langle J^{n,\rm reset}\rangle_t
     =\frac1a\int_0^t[\Sigma+V_u^n\otimes V_u^n]du.
 \tag{ARH16}
\]
ARH10 makes the drift uniformly bounded in expected \(L^p([0,T])\),
for one \(p>1\), and makes the reset bracket uniformly integrable.
On random intervals of length at most \(h\), Hölder on
\(\Omega\times[0,T]\) bounds drift increments by \(Ch^{1-1/p}\)
in expectation and bracket increments by \(Ch^{1-2/P}\), for any
fixed \(2<P\le M\). These are the required tightness bounds.

The corrector vanishes uniformly in probability. Indeed, on every residual
leg of length at most one, RLB's bounded-stopping-time \(P\)-moment gives
\(\mathbb P(\sup|V|>K)\le C_PK^{-P}\), by stopping at its first
crossing of \(K\). A leg longer than one has probability \(e^{-an}\).
The conditional expected union over at most \(1+an^2T\) starts gives,
for every fixed \(\delta>0\) and \(2<P\le M\),
\[
 \mathbb P\left(\sup_{t\le T}|V_t^n|>\delta n\right)
   \le C_T(1+n^2)[(\delta n)^{-P}+e^{-an}]
   \longrightarrow0.
 \tag{ARH17}
\]
The first product receiver uses its own fixed constant. Every actual leg
longer than one is included in the second term; it is not discarded from
the law. Reset martingale jumps are at most twice the path velocity maximum
divided by \(an\); residual jumps are handled by ARH13. Hence the position
laws are C-tight and every limit is continuous. The same is true of the
corrected-position laws, with the same limits.

For completeness, if \(\Phi\in C_b^2(\mathbb R^d)\), its exact scaled
generator identity divided by \(an^2\) shows
\[
 \sup_{t\le T}\left|\int_0^t
       [\Phi(V_u^n)-\langle\Phi\rangle_\eta]du\right|
       \longrightarrow0\quad\hbox{in probability}.
 \tag{ARH18}
\]
The endpoint is \(O(n^{-2})\). For its residual drift use
\[
 |L_{\rm res}\Phi|
 \le \|\nabla\Phi\|_\infty B(v)
       +\tfrac12\|D^2\Phi\|_\infty a_2,
 \tag{ARH19}
\]
whose divided integrated expectation is \(O(n^{-1/2})\), by ARH10 and
ARH12. The divided reset martingale has maximal second moment \(O(n^{-2})\);
the divided residual martingale is still smaller, using its Lipschitz jump
bound and ARH12. These statements prove ARH18 without an unproved velocity
stationarity assertion. Truncate \(v_jv_k\) smoothly and then use the uniform
\(P>2\) moment in ARH10 to remove the truncation. It follows that ARH16
converges uniformly in probability to \(2t\Sigma/a\).

## 6. Tagged local equilibrium against spatial tests

Let \(I\in\{0,1\}\) be the immutable initial tag. For
\(\psi\in C_c^\infty([0,T]\times\mathbb R^d)\) and
\(\Phi\in C_b^2(\mathbb R^d)\), apply the actual generator to
\(\psi(t,X_t^n)\Phi(V_t^n)\), multiply by \(1_{\{I=i\}}\),
take expectation, and divide by \(an^2\). The result is the exact identity
\[
 \begin{aligned}
 \mathbb E\int_0^T1_{\{I=i\}}\psi(t,X_t^n)
       [\Phi(V_t^n)-\langle\Phi\rangle_\eta]dt
 ={}&-\frac{\mathbb E[1_{\{I=i\}}\psi\Phi]_{t=0}^{T}}{an^2}\\
 &+\frac1{an^2}\mathbb E\int_0^T1_{\{I=i\}}
          \partial_t\psi\,\Phi\,dt\\
 &+\frac1{an}\mathbb E\int_0^T1_{\{I=i\}}
          (V_t^n\cdot\nabla_x\psi)\Phi\,dt\\
 &+\frac1{an}\mathbb E\int_0^T1_{\{I=i\}}
          \psi L_{\rm res}\Phi\,dt.
 \end{aligned}
 \tag{ARH20}
\]
The four terms are respectively \(O(n^{-2})\), \(O(n^{-2})\),
\(O(n^{-1})\), and \(O(n^{-1/2})\). No derivative of the original
measurable row is used. In the last estimate,
\(\int_0^T\mathbb E a_2(nt,X_t^n,V_t^n)dt\le C_Tn^{1/2}\)
is exactly ARH12 after its physical time change.

Let
\[
 \rho_i^n(dt,dx,dv)=dt\,\mathbb P(I=i,X_t^n\in dx,V_t^n\in dv),
 \qquad \mu_i^n=\pi_{t,x}\rho_i^n.
\]
Position tightness and the uniform velocity moments give subsequential weak
limits. Tensor-product tests in ARH20, followed by a monotone-class argument
on compact boxes, identify every such limit as
\[
 \boxed{\qquad \rho_i=\mu_i\otimes\eta.
          \qquad}
 \tag{ARH21}
\]
This is a weak convergence statement for finite occupation measures. It is
not convergence in total variation, and it does not say the prelimit
conditional velocity covariance is bounded below.

## 7. The effective drift is bounded, not merely integrable

Extract also a weak limit of the finite vector measures
\[
 \nu_i^n(dt,dx)=\frac1a\mathbb E[
     1_{\{I=i\}}b_{\rm res}(nt,X_t^n,V_t^n)
                        \delta_{X_t^n}(dx)]dt.
 \tag{ARH22}
\]
They are tight: ARH10 bounds their total variation, while their mass on a
set of small \(\mu_i^n\)-mass is controlled by Hölder and the uniform
\(B(V)^p\) moment. For every nonnegative continuous compactly supported
\(f(t,x)\),
\[
 |\nu_i^n|(f)\le\frac1a\int f(t,x)B(v)\rho_i^n(dt,dx,dv).
\]
Truncate the continuous velocity envelope \(B\). ARH21 identifies its
truncated limit, and ARH10 bounds the truncation remainder uniformly by
\(CK^{1-p}\). Passing to the limit and then \(K\to\infty\) gives
\[
 |\nu_i|\le C_b\mu_i,\qquad
 C_b=\frac1a\int B(v)\eta(v)dv<\infty.
 \tag{ARH23}
\]
Thus \(\nu_i=\bar b_i\mu_i\) with \(|\bar b_i|\le C_b\).
The finiteness also follows directly from the tail:
\(B\eta\) is bounded by \(C\langle v\rangle^{-2m+1}\), and
\(2m-1>d\) because \(d+2\sigma>1\). Neither a limit of the rough
rows nor equality of the two effective drifts is assumed.

This extra use of local equilibrium is necessary. Merely knowing an
occupation \(L^p\) drift bound would not justify communication: in one
dimension, the positive and negative radial parts of an \(N\)-dimensional
Brownian motion, started at radius one, have diffusion coefficient one and
drift \((N-1)/(2x)\) on their respective half-lines. Choose integer
\(N>\max\{p,2\}\). Their drifts have finite expected \(p\)-power
occupation on a fixed horizon, but the two laws stay on disjoint half-lines.
Indeed Brownian motion in \(N\ge3\) does not hit the origin, by the
usual stopped harmonic function \(|y|^{2-N}\); and its Gaussian density
makes the negative radial \(p\)-moment finite for \(p<N\), uniformly
on compact time intervals starting at radius one. This is a diagnostic for
the weaker limit hypotheses, not for ARH23 or the target's actual laws.

## 8. Limiting tagged diffusion equation and positive overlap

Set \(D_0=\Sigma/a\). The limiting tagged time marginals satisfy
\[
 \partial_t\mu_i=D_0:D_x^2\mu_i
                   -\operatorname{div}_x(\bar b_i\mu_i),
 \qquad |\bar b_i|\le C_b,
 \tag{ARH24}
\]
with the limiting initial spatial/tag marginals. Here \(\mu_i\) also
denotes the time-indexed marginal family, with its occupation understood.

To verify ARH24 directly, test ARH15 with a compact smooth function of
\((t,Z_t^n)\). The residual compensated Taylor term is bounded by
\(C(an)^{-2}\mathbb E\int_0^{nT}a_2ds=O(n^{-1/2})\).
For the reset term the second-order part is
\((2a)^{-1}[\Sigma+V_t^n\otimes V_t^n]:D_x^2\varphi\).
Its Taylor remainder tends to zero: use any fixed third moment from ARH10
and that of the reset receiver, obtaining an \(O(n^{-1})\) bound for
smooth tests. ARH17 replaces \(Z^n\) by \(X^n\), with uniform moment
tails paying products with \(V^n\otimes V^n\) and \(B(V^n)\).
ARH20--21 with smoothly truncated quadratic tests then replace the second
moment by \(\Sigma\); ARH22--23 supply the drift term. Initial and terminal
tests pass along the C-tight subsequence. This proves the asserted weak
equation, including its initial data, without asserting pointwise convergence
of any coefficient.

For clarity, bounded Borel drift suffices for the following marginal statement.
Start Brownian diffusion with covariance \(2D_0\) from the specified
initial law and apply the exponential martingale for the bounded drift
\(\bar b_i\). Novikov's bound is immediate on a fixed horizon. This
constructs a solution of ARH24. Its finite-measure solution is unique:
the heat-kernel Duhamel identity for the difference \(\zeta_t\) of two
solutions gives
\[
 \|\zeta_t\|_{\rm TV}
 \le C\|\bar b_i\|_\infty\int_0^t(t-s)^{-1/2}
                                      \|\zeta_s\|_{\rm TV}ds.
\]
On a sufficiently short interval its time supremum is absorbed; iteration
proves uniqueness on \([0,T]\). The Duhamel formula follows first for
smooth terminal tests by the backward heat equation and then by bounded-test
duality; the gradient bound \(\|\nabla p_t\|_1\le Ct^{-1/2}\)
is integrable. Thus the actual limiting marginals equal those constructed
by bounded-drift Girsanov, even though their two drifts may differ.

There is a quantitative overlap independent of those drifts. Under the
drifted law the reverse Girsanov density \(L\) has
\(\mathbb E L^2\le e^{C T}\), where \(C\) depends only on
\(D_0,C_b\). Cauchy--Schwarz implies, for every endpoint event \(A\),
\[
 \mathbb P_i^{\rm drift}(X_t\in A)
       \ge e^{-CT}[\mathbb P_i^{\rm Brownian}(X_t\in A)]^2.
 \tag{ARH25}
\]
For \(t\in[t_0,T]\), \(t_0>0\), and initial positions in a fixed
compact set, both Brownian tagged densities have one positive lower bound
on a fixed spatial ball. Split that ball by any proposed binary classifier.
One of the two pieces has at least half its volume, so ARH25 and the positive
tag masses give a uniform positive classification error. Binary Bayes risk
is at least one half of binary classification error, since
\(ab/(a+b)\ge\frac12\min(a,b)\). Hence the limiting tagged occupation
has a fixed positive risk on the observation interval, with physical scaled
time still revealed.

This is an auxiliary limit overlap. Weak convergence does not transfer
ARH25 back to arbitrary prelimit Borel observation sets.

## 9. The exact pressure and strong-occupation gate

FGT's unweighted moments make the physical spacetime matrix
\[
 \mathsf T_n(ds,dx)=\int (1,v)\otimes(1,v)
                      \mathbb P(X_s\in dx,V_s\in dv)ds
 \tag{ARH26}
\]
finite on \([0,nT]\). Its first row has only the true initial/terminal
divergence. Its momentum-row divergence has the true endpoint terms and
the source \(b_{\rm res}-anv\). ARH10 therefore gives
\[
 \|\operatorname{Div}\mathsf T_n\|_{\rm TV}
       \le C_T(1+n^2).
 \tag{ARH27}
\]
The reset drift is retained; it cannot be deleted by the weak assertion
that the averaged velocity tends to zero. Applying the already-sourced
Serre theorem in PWI gives the ordinary conditional-covariance determinant
bound. On the scaled time interval its right side grows at most as
\(C_T n^{1+2/d}\), rather than being uniform. The calculation is
\(n^{-1}(n^2)^{(d+1)/d}=n^{1+2/d}\).

More fundamentally, neither finite row divergence nor ARH21 supplies PWI's
missing determinant-tail hypothesis
\[
 \sup_n\mu_n\{\det\operatorname{Cov}(V_t^n\mid t,X_t^n)<\kappa\}
                  \longrightarrow0\quad(\kappa\downarrow0).
 \tag{ARH28}
\]
Conditional covariances need not converge when joint laws converge weakly.
Even a uniformly bounded row divergence would not repair that inference:
take finite grid approximations of an absolutely continuous compact initial
phase law and evolve each atom by exact free transport. Every approximating
spacetime occupation lies on finitely many trajectories and is singular;
all velocity moments and all moment-row endpoint divergences are uniformly
bounded. The weak limit is the free transport of the continuous phase law.
Choose an initial position density constant on a sufficiently large box and
an independent compactly supported velocity density; on an interior spacetime
box its limiting phase law is exactly a constant spatial density times that
velocity law, with positive covariance. The approximating conditional laws
are monokinetic except at finitely many trajectory intersections. They have
zero determinant throughout their singular occupation. This example omits
resets and the stable lower row, so it is only a diagnostic for the proposed
moment/divergence/weak-equilibrium inference.

For the native contradiction the needed additional result is **strong tagged
occupation compactness**, or a direct uniform information trace that survives
the exact changes of law and time. For example convergence in total variation
of both tagged occupations to their limits would pass the Brier risk, whose
integrand is Lipschitz in the sum norm, regardless of how native decoders vary.
A compactness theorem combining uniform integrability with a genuine uniform
translation modulus would be another sufficient route.

There is an additional time-scaling obligation. Even if a single physical
failure law has one fixed decoder \(\chi(s,x)\), ARH3 turns it into
\(\chi_n(t,x)=\chi(nt,x)\) on the scaled observation domain. A varying
native \(\alpha,j\) family can also have varying spatial classifiers before
this change of clock. **Uniform integrability plus weak convergence alone does
not pass an arbitrary varying decoder.** It would pass a *fixed* Borel decoder
by continuous approximation in Lebesgue measure, or a decoder proved to converge
in a compatible measure topology; neither extra premise is established here.
Checkerboard tagged densities already show the distinction between weak
convergence with uniform integrability and convergence of Bayes risk.

A fixed-physical-time variant with increasingly broad reset receivers would
avoid the specific replacement \(\chi\mapsto\chi_n\), but its source,
ground-state, moment, and likelihood constants must be rederived; it is not
included in ARH1--25. A merely weak approximation to the limiting diffusion,
or uniform integrability of the nearby corrected coordinate alone, does not
supply any of these missing prelimit statements for \(X^n\).

The fast weight therefore pays an actual full-bracket and local-equilibrium
interface that was unavailable in the old raw stable moment calculation.
It does **not** pay PWI's conditional covariance tail or FRTC's changing-law
noisy trace. A new argument must use the actual stable/resets structure at
the unresolved microscopic observation scales.

## 10. Exact source and audit map

- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  frozen `fae39520f1f63fe17a4e092914784ccfa9e8b9be`; root audit
  `../audits/root_audit_fast_ground_state_and_full_jump_bracket.md`,
  `e90ec477b6f2886374e38c06f4bc840e093b1900`.
- RLB, `source_start_residual_small_time_bracket_and_drift_moments.md`,
  frozen `c44860608dfb7f2ea970a4f48432859ea3b15ba7`; root audit
  `../audits/root_audit_source_start_residual_bracket.md`,
  `8eda4a2d68bff839c903c4fa5f19a3d6d181cad4`.
- PWI, `research/legacy-root/notes/2026-10-27a/projected_weighted_compensated_integrability_20261027a.md`,
  `1d762b3b0f152ea96e8d4ef8a0125599f144223c`; complete audit
  `projected_compensated_integrability_independent_audit_20261027a.md`,
  `65c21a8af723cf8778be0cb04e7e1e543f82d8c4`. Both were read completely.
- PSH, same directory, `projected_singular_velocity_hyperplane_20261027a.md`,
  `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, read completely.
- The complete archive FRF, FMCa, FSD, FRTC, ZNB and RSF in that directory
  were read before reopening fast resets. They already retain the actual
  original stable motion and explain the weak/observed-to-Borel-trace gap.
  FSD's stronger mesoscopic observed comparison is not replaced by a claim
  that ARH's weak limit is a new strong estimate.

Next executable action: audit ARH9--23, especially the source-averaged
renewal conditioning, all large-mark drifts, and the envelope passage to a
bounded effective drift. Then test an actual strong occupation bridge;
repeating weak convergence or the determinant identity cannot close it.

Revision provenance: the first frozen version is retained at
`../versions/accelerated_reset_renewal_and_bounded_drift_diffusion_limit_v1.md`,
blob `7bec153ba4b90486935f29b469329a288b45a8ff`. Root's review identified the
specific varying-decoder issue caused by ARH3. The present revision corrects
only the sufficient native-interface language in Section 9 and records it
explicitly; no renewal or diffusion formula has changed.
