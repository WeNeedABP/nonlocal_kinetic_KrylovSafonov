# Actual full-tail laws can violate the scale-matrix logarithmic telescope

Date: 2026-11-05. Author: /root/repository_setup.
Claim ID: KJN. Status: complete auxiliary candidate, author's self-reconstruction;
independent audit pending. This is a method obstruction, not a counterexample
to the Hölder target.

## KJN0. What is new and what is not

The earlier SMT note
[scale-dependent matrix obstruction](../../2026-10-30-second-window/root_scale_dependent_matrix_telescope_obstruction.md),
base blob a98afafafa1f59fd6a70da92a939130e3b78ace5, uses a static monokinetic prior. It explicitly leaves
open a repair using actual physical evolution. The construction below shows
that actual evolution alone does not repair the **natural fine Gaussian
observation** version: every member of the constructed sequence has exactly
the same smooth actual kinetic density.

There is an important difference of scope. SMT also included a fixed coarse
velocity observation. KJN does not include that additional observation. The
velocity oscillations used here are at the fine radius, and a fixed coarse
velocity convolution can erase them. No assertion about that stronger
observation is made.

The mechanism is distinct from PIR/PFR's backward-profile nullspace: a
commuting-operator identity below annihilates the perturbation on the **entire
prescribed forward density**, not just on selected backward Fourier tests.

## KJN1. Exact statement

Fix any \(0<\sigma<2\), any \(1<p<2\), and \(0<\theta_0<\theta_1\).
Set \(\nu(dw)=|w|^{-1-\sigma}\,dw\). There are fixed constants
\(0<\lambda<\Lambda<\infty\), \(c,C,h_*>0\), and, for every integer \(N\ge1\),

* a deterministic Borel multiplier \(k_N(t,x,v,w)\), even in \(w\), with
  \(\lambda\le k_N\le\Lambda\) everywhere;
* an explicitly constructible conservative kinetic pure-jump law
  \(dX_t=V_t\,dt\), with zero symmetric-truncation drift and compensator
  \(k_N(t,X_t,V_{t-},w)\nu(dw)\,dt\), on \(0\le t\le1\);
* the same smooth strictly positive one-time density \(\mu_t(x,v)\) for
  \((X_t,V_t)\), independent of \(N\);
* a decreasing sequence \(\rho_j\downarrow0\), fixed once before \(N\),
  and \(h_N=\rho_N^\sigma\);

with the following properties.

Define the genuine normalized truncated covariance of the actual row by
\[
 B_{N,R}(t,x,v)
 =\frac12 R^{\sigma-2}\int_{|w|\le R}w^2 k_N(t,x,v,w)\nu(dw).
 \tag{KJN1}
\]
Put \(q=2/\sigma-1>0\) and
\[
 \Sigma_h=\int_0^h r^q(-r,1)^{\mathsf T}(-r,1)\,dr
 =\begin{pmatrix}
 h^{q+3}/(q+3)&-h^{q+2}/(q+2)\\
 -h^{q+2}/(q+2)&h^{q+1}/(q+1)
 \end{pmatrix}.
 \tag{KJN2}
\]
Here \(g_{\theta\Sigma_h}\) has covariance \(2\theta\Sigma_h\). Define
\[
 \begin{split}
 P_{t,h}^{\theta}&=\mu_t*g_{\theta\Sigma_h},\\
 Q_{N,t,h}^{\theta}
   &=(B_{N,h^{1/\sigma}}(t,\cdot)\mu_t)*g_{\theta\Sigma_h},\\
 H_t(h,\theta)&=\int_{\mathbb R^2}(P_{t,h}^{\theta})^p,\\
 {\cal V}_{N,t}(h,\theta)
   &=\int_{\mathbb R^2}
       |Q_{N,t,h}^{\theta}|^2(P_{t,h}^{\theta})^{p-2}.
 \end{split}                                                   \tag{KJN3}
\]
All phase integrations in this note are over \(\mathbb R^2\), not a torus.
Then
\[
 \sup_{N,t,\,0<h\le h_*,\,\theta\in[\theta_0,\theta_1]}
       \bigl(H_t(h,\theta)+{\cal V}_{N,t}(h,\theta)\bigr)\le C,
 \tag{KJN4}
\]
but
\[
 \int_0^1\int_{h_N}^{h_*}
 \frac{{\cal V}_{N,t}(h,\theta_0)-{\cal V}_{N,t}(h,\theta_1)}
      {h}\,dh\,dt
 \ \ge cN.                                                    \tag{KJN5}
\]
The integrand is nonnegative. Thus no structural bound of this logarithmic
amplitude-loss integral by a single uniformly bounded fine entropy or
coefficient-potential edge can hold, even for the actual laws specified here.

The constants are fixed before \(N\). The statement needs neither an
infinite-\(N\) feedback construction nor a limiting singular law.

## KJN2. A fixed smooth actual density

Choose \(a_0=1\) and a smooth probability
\[
                 \mu_0(x,v)=c_m(1+x^2+v^2)^{-m},
 \qquad m>3.
\]
Let \(S_t\) be the symmetric Lévy process with measure \(a_0\nu\), built by
the compensated Poisson construction on small marks and the finite Poisson
construction on large marks. Let \((X_0,V_0)\) have density \(\mu_0\),
independently of \(S\), and set
\[
 V_t=V_0+S_t,\qquad
 X_t=X_0+tV_0+\int_0^t S_r\,dr.                              \tag{KJN6}
\]
Its phase density is explicitly the probability mixture
\[
 \mu_t(x,v)=
 E\,\mu_0\!\left(x-tv+tS_t-\int_0^t S_r\,dr,\ v-S_t\right).
 \tag{KJN7}
\]
Consequently it is smooth in \((x,v)\); every fixed finite number of phase
derivatives is bounded uniformly on \(0\le t\le1\).
The deterministic shear in KJN7 has determinant one, so Jensen gives
\[
       \|\mu_t\|_p\le\|\mu_0\|_p,\qquad
       \|\mu_t\|_\infty\le\|\mu_0\|_\infty.                  \tag{KJN8}
\]
The sample supremum of a càdlàg Lévy process on a compact time interval is
finite almost surely. Choose a fixed \(M\) with
\(P(\sup_{0\le t\le1}|S_t|\le M)>0\).
Restricting the expectation in KJN7 to this event yields
\[
             \mu_t(z)\ge c(1+|z|^2)^{-m}
             \quad(0\le t\le1,\ z\in\mathbb R^2).           \tag{KJN9}
\]
In particular all compact phase sets have a common positive density lower
bound. No stable heat-kernel regularity theorem is being imported here:
the initial smooth density supplies every property just used.

Write \({\cal L}_0=v\partial_x+L_{a_0}\) for the kinetic baseline generator.

## KJN3. Two annular operators and a nonzero covariance mode

Let
\[
 A(u)=1_{\{1/2<|u|<5/8\}},\qquad
 B(u)=1_{\{7/8<|u|<1\}}.
\]
Both are even. For \(F=A,B\), put
\[
 \begin{split}
 L_{F,\rho}g(v)
   &=\int [g(v+w)-g(v)]F(w/\rho)\nu(dw),\\
 M_F&=\int u^2F(u)\nu(du),\\
 \psi_F(\kappa)&=\int[1-\cos(\kappa u)]F(u)\nu(du).
 \end{split}                                               \tag{KJN10}
\]
These are bounded finite-measure translation operators, so
\(L_{A,\rho}L_{B,\rho}=L_{B,\rho}L_{A,\rho}\) on bounded functions.

Fix \(\kappa=1\). The function
\[
                         r\longmapsto\frac{1-\cos r}{r^2}
\]
is strictly decreasing on \(0<r<\pi\). Indeed its derivative has the sign of
\(r\sin r-2(1-\cos r)\), which is negative because
\(\tan(r/2)>r/2\). Every radius in \(A\) is smaller than every radius in \(B\).
Their positive weighted averages therefore give
\[
 \frac{\psi_A(1)}{M_A}>\frac{\psi_B(1)}{M_B},\qquad
 d_*:=\frac12(M_B\psi_A(1)-M_A\psi_B(1))>0.                  \tag{KJN11}
\]

Choose smooth nonnegative cutoffs \(\chi_x,\chi_v\), supported in \([-2,2]\)
and equal to one on \([-1,1]\). Set
\[
 g_\rho(v)=\chi_v(v)\cos(v/\rho),\qquad
 D_\rho(v)=\frac{\rho^\sigma}{2}
             (M_A L_{B,\rho}-M_B L_{A,\rho})g_\rho(v).
 \tag{KJN12}
\]
Changing variables \(w=\rho u\), and using the Lipschitz bound for \(\chi_v\),
proves, uniformly in \(v\) and \(0<\rho\le1\),
\[
  D_\rho(v)=d_*\chi_v(v)\cos(v/\rho)+O(\rho),\qquad
  \operatorname{supp}D_\rho\subset[-3,3].                  \tag{KJN13}
\]
The error is uniformly bounded by \(C\rho\,1_{[-3,3]}\).
For example
\[
 \rho^\sigma L_{F,\rho}g_\rho
   =-\psi_F(1)\chi_v\cos(v/\rho)+O(\rho),
\]
because the terms with \(\chi_v(v+\rho u)-\chi_v(v)\) have absolute value
at most \(C\rho|u|\), and the annular \(u\)-measure is finite.
This is a finite-annulus calculation with a fixed sign-definite \(d_*\).

## KJN4. A perturbation with exactly zero forward action

Choose small radii \(\rho_j\), to be fixed in KJN7, with
\(\rho_{j+1}\le\delta\rho_j\) for a fixed \(\delta<1/4\).
Put \(n_j=\rho_j^{-(1+\sigma)}\).
For a constant \(C_*>0\), define
\[
 H_j(t,x,v,w)=
 \frac{\chi_x(x)\cos(n_jx)}{C_*\mu_t(x,v)}
 \rho_j^\sigma
 \left[
 A(w/\rho_j)L_{B,\rho_j}g_{\rho_j}(v)
 -
 B(w/\rho_j)L_{A,\rho_j}g_{\rho_j}(v)
 \right].                                                 \tag{KJN14}
\]
The numerator is supported in the fixed phase rectangle
\([-2,2]\times[-3,3]\), and
\(\rho^\sigma\|L_{F,\rho}g_\rho\|_\infty\le 2\int F\,d\nu\).
KJN9 thus permits one fixed \(C_*\) with \(|H_j|\le1\) for every \(j,t,z,w\).
Every \(H_j\) is even in \(w\). Their mark supports are disjoint.

Fix, for example, \(\varepsilon=1/4\), and let
\[
                   k_N=a_0+\varepsilon\sum_{j=1}^N H_j.
 \tag{KJN15}
\]
It satisfies the fixed bounds \(3/4\le k_N\le5/4\).

At every \(t,x\), the forward perturbation on \(\mu_t\) is identically zero:
\[
 \begin{split}
 (L_{\varepsilon H_j})^*\mu_t
 &=\frac{\varepsilon\chi_x(x)\cos(n_jx)\rho_j^\sigma}{C_*}
   (L_{A,\rho_j}L_{B,\rho_j}
      -L_{B,\rho_j}L_{A,\rho_j})g_{\rho_j}\\
 &=0.                                                       \tag{KJN16}
 \end{split}
\]
This formula uses the literal forward term
\(\int[H_j(t,x,v-w,w)\mu_t(x,v-w)-H_j(t,x,v,w)\mu_t(x,v)]\nu(dw)\).
The symmetric-truncation linear term vanishes because the finite annular
row is even. Commutation is legitimate because both annular measures
are finite. In particular KJN16 is a pointwise identity, not a cancellation
after integration in \(t,x\), and it retains the entire velocity tail.

## KJN5. The prescribed density is the density of an actual law

For each fixed finite \(N\), let
\(E_N=\bigcup_{j\le N}\operatorname{supp}(A(\cdot/\rho_j)+B(\cdot/\rho_j))\).
Use the additive baseline coefficient \(a_0-\varepsilon1_{E_N}\).
Independently propose finite-rate marked jumps with measure
\(2\varepsilon\,dt\,1_{E_N}(w)\nu(dw)\), and accept a proposed mark in the
\(j\)-th annulus with probability \((1+H_j(t,X_t,V_{t-},w))/2\).
Interlace the accepted jumps with the additive baseline path and integrate
\(X'=V\). There are finitely many proposals on each bounded time interval,
so this constructs an actual conservative law recursively, even for
Borel acceptance rules. Its compensator is exactly KJN15. Each row is
increment-even; no continuous martingale or velocity drift has been added.

For completeness, equality of its density with KJN7 follows from uniqueness
of the forward equation under a bounded finite-rate perturbation of the
baseline kinetic semigroup. Here
\({\cal L}_N={\cal L}_0+P_{N,t}\), with
\(\sup_t\|P_{N,t}\|_{\infty\to\infty}<\infty\) for this fixed \(N\).
Variation of constants gives
\[
 \nu_t=U_t^*\nu_0+\int_0^t U_{t-r}^*P_{N,r}^*\nu_r\,dr,       \tag{KJN17}
\]
where \(U_t\) is the explicit baseline semigroup. To verify the identity for
the constructed process, take a smooth compact terminal test \(\varphi\)
and apply the jump formula to \(U_{t-r}\varphi(X_r,V_r)\), first stopped on
compact phase sets. The baseline backward equation cancels the baseline
generator, leaving only \(P_{N,r}U_{t-r}\varphi\), uniformly bounded by
\(\|P_{N,r}\|\|\varphi\|_\infty\). Conservativity, boundedness of the test,
and dominated convergence remove the stopping. This proves KJN17 against
smooth compact tests, hence as a finite-measure identity. The prescribed
baseline curve satisfies the same identity directly by KJN16.
If two finite-measure curves satisfy KJN17 with the same initial measure,
total variation contraction of \(U_t^*\) and Gronwall make them equal.
KJN16 shows that the curve \(\mu_t\) itself satisfies KJN17 with its integral
term zero. Hence every constructed law has exactly density \(\mu_t\).

The bound on \(P_{N,t}\) may grow with \(N\). It is used only for existence
and identification separately for each finite \(N\), never as a uniform
estimate in KJN4 or KJN5.

## KJN6. The genuine small-mark coefficient on a selected scale band

Fix a small constant \(\gamma>0\), say \(\gamma=1/10\), and set
\[
                         I_j=[\rho_j^\sigma,(1+\gamma)\rho_j^\sigma].
\]
Choose \(\delta\) so that these bands are disjoint and, for \(h\in I_j\),
\(R=h^{1/\sigma}\) includes the \(j\)-th annulus but excludes every earlier
larger annulus. This is ensured by
\(\delta(1+\gamma)^{1/\sigma}<1/2\).

Writing \(b_0=a_0/(2-\sigma)\), direct integration of KJN14 gives
\[
 B_{N,R}\mu_t
 =b_0\mu_t+
   \frac{\varepsilon}{C_*}
   \sum_{k=j}^N
       (\rho_k/R)^{2-\sigma}
       \chi_x(x)\cos(n_kx)D_{\rho_k}(v),
 \qquad h\in I_j.                                         \tag{KJN18}
\]
No hypothetical covariance has replaced the actual row covariance.

The terms with \(k>j\) obey
\[
 |q_{\rm tail}(t,z)|
 \le C\varepsilon
       \frac{\delta^{2-\sigma}}{1-\delta^{2-\sigma}}
       1_{[-2,2]\times[-3,3]}(z)
 \le C'\varepsilon\delta^{2-\sigma}\mu_t(z),                \tag{KJN19}
\]
after reducing \(\delta\), using KJN9 on the support.
Convolution preserves this domination. The coefficient quotient for the
baseline plus the \(j\)-th term is uniformly bounded as well. Consequently,
for either fixed amplitude \(\theta_i\), removing \(q_{\rm tail}\) changes
the potential by at most
\[
                         C\varepsilon\delta^{2-\sigma},
 \tag{KJN20}
\]
uniformly in \(j,N,t,h\in I_j\). This follows by expanding the difference
of the two squares and using KJN8. The factor \(\delta\) will be selected
after the fixed \(\varepsilon\), but before \(N\).

## KJN7. Uniform positive loss on every selected band

Write \(h=u\rho_j^\sigma\), \(1\le u\le1+\gamma\), and put
\(\chi(x,v)=\chi_x(x)\chi_v(v)\).
The main perturbation in KJN18, before observation, is
\[
 \frac{\varepsilon d_*}{C_*}
       u^{-(2-\sigma)/\sigma}
       \chi(x,v)\cos(n_jx)\cos(v/\rho_j)
       +O(\varepsilon\rho_j)\,1_{\rm compact}.             \tag{KJN21}
\]
Let \(\xi_\pm=(n_j,\pm\rho_j^{-1})\). Their exact Gaussian exponents are
\[
 \begin{split}
 E_\pm(u)
 &=\xi_\pm^{\mathsf T}\Sigma_h\xi_\pm\\
 &=\frac{u^{q+3}}{q+3}
    \mp\frac{2u^{q+2}}{q+2}
    +\frac{u^{q+1}}{q+1}
  =\int_0^u r^q(r\mp1)^2\,dr.                            \tag{KJN22}
 \end{split}
\]
They are bounded above and strictly bounded away from zero on the
specified compact \(u\)-interval.

The Gaussian convolution of \(\chi e^{i\xi\cdot z}\) differs from
\(\chi e^{-\theta\xi^{\mathsf T}\Sigma_h\xi}e^{i\xi\cdot z}\) by
\(O(\rho_j)\) in the weighted norm
\[
                 \|F\|_{t,h,\theta}^2
                 =\int |F|^2(P_{t,h}^{\theta})^{p-2}.
 \tag{KJN23}
\]
Here and below the constants are uniform in \(t,u,\theta\) in their fixed
compact ranges. To verify this without an unproved density-ratio estimate,
subtract \(\chi(z)\) inside the convolution. The Lipschitz bound and
\(E|G_{\theta\Sigma_h}|\le C\rho_j\) bound it on a fixed large compact set.
Outside that set, compact support of \(\chi\) gives Gaussian tails at
scale \(C\rho_j\). KJN9, restricted to the unit Gaussian ball, yields the
uniform polynomial lower bound
\(P_{t,h}^{\theta}(z)\ge c(1+|z|^2)^{-m}\).
The Gaussian tails are integrable against its inverse polynomial power.
The \(O(\rho_j)\) compact error in KJN21 has the same weighted estimate.

Moreover \(P_{t,h}^{\theta}\to\mu_t\) uniformly on compact sets, with error
\(O(\rho_j)\), by the uniform first derivative bound from KJN7.
Expanding the square and integrating oscillatory cross terms therefore gives
the following uniform asymptotic for the main perturbation \(q_{\rm main}\):
\[
 \begin{split}
 \int |q_{\rm main}*g_{\theta\Sigma_h}|^2
       (P_{t,h}^{\theta})^{p-2}
 &=
 \frac{\varepsilon^2d_*^2}{8C_*^2}
      u^{-2(2-\sigma)/\sigma}W_t
       [e^{-2\theta E_+(u)}+e^{-2\theta E_-(u)}]+o(1),\\
 W_t&=\int\chi(z)^2\mu_t(z)^{p-2}\,dz.                    \tag{KJN24}
 \end{split}
\]
The error tends to zero as \(\rho_j\to0\), uniformly in the stated parameters.
For explicit control of the oscillatory averaging, integrate by parts on
the compact support of \(\chi\): cross frequencies include \(2n_j\),
\(2/\rho_j\), and \(2\xi_\pm\); the weights and their first derivatives
are uniformly bounded by the compact lower bound on \(\mu_t\).
The nonoscillatory factors in KJN24 remain between fixed positive bounds.

The cross term with the baseline coefficient is
\(2b_0\int(P_{t,h}^{\theta})^{p-1}
                  (q_{\rm main}*g_{\theta\Sigma_h})\).
The same approximation and integration by parts show that it tends to
zero uniformly as \(\rho_j\to0\).
The pure baseline contribution to the amplitude difference is
\[
 b_0^2[H_t(h,\theta_0)-H_t(h,\theta_1)]\ge0,                \tag{KJN25}
\]
by Jensen for the additional Gaussian convolution.

Since \(\theta_1>\theta_0\), KJN22 implies that the difference between the
two expressions in KJN24 is at least \(c_0\varepsilon^2>0\), uniformly in
\(t,u\). Choose the first radius \(\rho_1\) sufficiently small to make all
the asymptotic errors at every later radius at most
\(c_0\varepsilon^2/4\). Then choose the fixed lacunarity \(\delta\)
sufficiently small that the two tail errors KJN20 total at most
\(c_0\varepsilon^2/4\), as well as meeting the band separation requirement.
For example take a geometric sequence with this sufficiently small ratio;
no infinite-frequency limit is required for any \(N\).

We obtain
\[
 {\cal V}_{N,t}(h,\theta_0)-{\cal V}_{N,t}(h,\theta_1)
                  \ge\frac12c_0\varepsilon^2
 \quad(t\in[0,1],\ h\in I_j,\ j\le N).                    \tag{KJN26}
\]
Each \(I_j\) has logarithmic length \(\log(1+\gamma)\).
Take \(h_*=(1+\gamma)\rho_1^\sigma\).
Integrating KJN26 proves KJN5 with
\(c=c_0\varepsilon^2\log(1+\gamma)/2\).

For arbitrary \(h\), the nonnegativity of the amplitude difference follows
from convexity of \((r,z)\mapsto z^2r^{p-2}\), \(1<p<2\), and the common
Gaussian convolution of numerator and denominator at a fixed \(R\).
The uniform bounds KJN4 follow from KJN8 and
\[
       \frac{\lambda}{2-\sigma}\le B_{N,R}
                         \le\frac{\Lambda}{2-\sigma}.
\]
Thus both sides of the failed telescope comparison are fully controlled.

## KJN8. Consequence and scope for the research program

The local Hao–Zhang rectangle uses one fixed latent covariance numerator
while its observation covariance varies. A natural nonlocal replacement
uses a truncated covariance \(B_R\) whose latent label changes with \(R\).
KJN shows that an actual smooth kinetic forward evolution does not, by
itself, restore the lost logarithmic telescope for the natural fine
Gaussian observation.

The example has arbitrary measurable mark dependence, fixed ellipticity,
the full stable tail, genuine transport, no drift, and actual law identity.
It does not have separated persistent labels or the normalized two-anchor
profile data used in the target contradiction. It therefore says nothing
negative about the target Hölder estimate or a profile-sensitive propagation
argument. Indeed all its one-time densities are the same smooth baseline
densities.

Possible ways around this particular obstruction must use something beyond
the forward equation and uniform ellipticity: for example an exact
profile-sensitive cancellation, a different potential, a paid coarse
observation, or a retained signed scale-current term. Merely asserting that
the static prior in SMT cannot persist under diffusion is insufficient for
the natural-observation telescope.

## Evidence and review

The proof above is self-contained apart from standard construction of a
symmetric Lévy process and its bounded finite-rate interlacing. It does not
apply any external Krylov estimate. Primary-source comparison:
Hao–Zhang, arXiv:2609.15534v1, Section 2.1, equations (2.14)–(2.24),
read on 2026-11-05 at https://arxiv.org/html/2609.15534v1.
The exact matching source/review chain is recorded in the accompanying
source-check note. An independent audit of KJN1–KJN7 remains requested.

