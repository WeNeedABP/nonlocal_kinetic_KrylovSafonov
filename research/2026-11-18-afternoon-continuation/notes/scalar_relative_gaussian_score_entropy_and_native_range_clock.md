# RCG30 — Relative Gaussian-score entropy, fixed-core overlap, and the range-controlled native clock

**18 November 2026, version 1.** Exact auxiliary estimates for the actual exponential experiment. On an age interval bounded away from zero, a color-mass/core argument makes the Gaussian-copy coefficient independent of the fixed height scale \(c\), while the native negative coefficient grows sublinearly in \(1/c\). The last section records why these facts do not, by themselves, close the argument: the age at which the own-height fine estimate is effective depends on \(c\).

Sources: GHT30 v2 `a2fe314a692fe2958f16d5e988589b23226fb020`; RHC30 `5542ec3c38c7dcca88b003870e9fe1609bdf55b1`; OHE30 `22396f724ac817ea087d852d3bdc975b38d33e93`; OAC30 `0cc83971bd68d383e4a5af2fba6ef5ba9265dc20`; HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`. Root proposed the fixed-core comparison and requested a logarithmic, rather than reciprocal, overlap dependence in the score bound. The estimates and the critical parameter dependence are verified below.

## 1. Actual Gaussian score entropy, with the real seed retained

At a fixed age let
\[
 Q_i(y)=\int G_\Gamma(y-Lz-s)\,\nu_i(dz)\rho(ds),\qquad
 V_i=\nu_i(1),\quad
 {\cal V}=V_0^{1-p}V_1^p,
\]
\[
 F=Q_0^{1-p}Q_1^p,\qquad E=\int F,\qquad
 \omega_0=1-p,\quad\omega_1=p,\qquad 0<p<1.
\]
The same actual independent seed \(\rho\) is included as an augmented
latent input. Let \(\pi_i\) be its actual posterior and
\(\xi_i=\Gamma^{-1/2}(y-Lz_i-s_i)\). Both \(E\) and \({\cal V}\)
are positive when both input masses are positive, and \(E\le{\cal V}\).

The Gaussian identity
\[
 e^{\omega_i|\xi|^2/4}G_\Gamma
 =2^{n\omega_i/2}
       G_\Gamma^{1-\omega_i}G_{2\Gamma}^{\omega_i}
\]
and two applications of Hölder give
\[
 \boxed{\quad
 \int F(y)\mathbb E_{\pi_i}
             e^{\omega_i|\xi_i|^2/4}\,dy
 \le2^{n\omega_i/2}{\cal V}.
 \quad}
 \tag{1}
\]
The enlarged Gaussian keeps the SAME seed. Its mass is \(V_i\).
There is no seed or latent phase moment hypothesis.

Jensen under the probability \(F(y)dy\,\pi_i(dz,ds|y)/E\) gives
\[
 \int F\,\mathbb E_{\pi_i}|\xi_i|^2
 \le E\left[{4\over\omega_i}\log{{\cal V}\over E}
                                      +2n\log2\right].
 \tag{2}
\]
For any deterministic matrix \(B\), conditional Jensen and
\(|\xi_0-\xi_1|^2\le2|\xi_0|^2+2|\xi_1|^2\) yield
\[
\boxed{\quad
 p(1-p)\int F
      |B^{\mathsf T}\mathbb E(\xi_0-\xi_1)|^2
 \le \|B\|_{\rm op}^2E
          \left[8\log{{\cal V}\over E}+2n\log2\right].
 \quad}
 \tag{3}
\]
The last constant used \(p(1-p)\le1/4\); the logarithmic coefficient
uses \(p(1-p)(1/p+1/(1-p))=1\).

For the compatible kinetic Gaussian covariance,
\(B=\Gamma_r^{-1/2}D_r\) and
\(\|B\|_{\rm op}^2\le C_\sigma/(\theta r^{2/\sigma})\).
Thus the actual Gaussian-copy debit satisfies the uniform estimate
\[
 \boxed{\quad
 {\cal D}_{G,r}
 \le{C_{d,\sigma}\over r}\,
              E_r\left[1+\log{{\cal V}\over E_r}\right].
 \quad}
 \tag{4}
\]
This holds for the actual seeded observation and is uniform in \(p\)
and \(\theta\). It controls the Gaussian covariance part only; the
fresh and accumulated seed currents retain their separate RSD bounds.

## 2. A fixed physical core independent of the height scale

Suppose \(0<c\le1\), and on a fixed physical strip the actual OHE
weights and masses obey
\[
 \Phi_i(t,z)\le
       \exp(C_T/c)\exp[-dR_t(z)^\beta/c],\qquad
 \mu_i(1)\le1,\qquad
 V_i(t)\ge m_0e^{-C_{\rm init}/c},
 \tag{5}
\]
where \(d,m_0,C_{\rm init}>0\) and \(C_T\) are independent of \(c\).
The exact TLB/OHE inequalities give this form after the prescribed
fixed-alpha classical limit, or at sufficiently large classical
stages with their errors included in \(C_T\).

Choose \(R_{\rm core}\) by
\[
 dR_{\rm core}^{\beta}
 \ge C_T+C_{\rm init}+\log(2/m_0).
 \tag{6}
\]
Then, for every \(0<c\le1\),
\[
 \nu_i\{R_t>R_{\rm core}\}
 \le e^{(C_T-dR_{\rm core}^\beta)/c}
 \le {m_0\over2}e^{-C_{\rm init}/c}
 \le V_i/2.
 \tag{7}
\]
The core radius is independent of \(c\). On the fixed physical strip
it is contained in a fixed ordinary phase ball.

Fix an age interval \(r\in[r_0,r_1]\), \(r_0>0\), and a fixed positive
Gaussian amplitude \(\theta\). In the actual normalized RSD seed,
restrict to \(|S_\zeta|\le1\); for all sufficiently small structural
\(\zeta\) this event has probability at least \(1/2\). On a fixed
output ball, the Gaussian kernel at every phase in the fixed core
and every such seed translation has a positive minimum uniform in
this age interval. Therefore
\[
 \boxed{\qquad
 E_r\ge\epsilon_{\rm geo}{\cal V},
 \qquad r_0\le r\le r_1,
 \qquad \epsilon_{\rm geo}>0.
 \qquad}
 \tag{8}
\]
The constant depends on the fixed core, age interval, covariance,
and structural kernel; it is independent of \(c,p,\zeta\) in the
declared ranges. Equation (4) consequently has the relative bound
\[
 {\cal D}_{G,r}\le
 {C_{d,\sigma}[1+\log(1/\epsilon_{\rm geo})]\over r}\,E_r.
 \tag{9}
\]
This uses the LOGARITHM of the geometric overlap floor, not its
reciprocal.

For \(0<r_0\le1\), bounded \(r_1,T_*\), the direct Gaussian lower
bound gives, with a fixed geometric constant,
\[
 \log(1/\epsilon_{\rm geo})
 \le C_{\rm geo}\left[
   1+|\log\theta|+|\log r_0|
              +\theta^{-1}r_0^{-2-2/\sigma}\right].
 \tag{10}
\]
This displayed dependence matters if \(r_0\) or \(\theta\) is later
allowed to vary with \(c\).

## 3. Full native negative part from the actual receiving range

Allow separate actual positive weights
\[
 g_i=g_{*,i}e^{-U_i},\qquad U_i\ge0,\qquad \nu_i=g_i\mu_i,
 \qquad M_i=\mu_i(1).
\]
The true receiving logarithmic increment is bounded above:
\(u_i(z,\pm w)\le U_i(z)\).
Let \(C_i(z)=\int K_r(y-M_rz)b_i(y)dy\) be the actual fixed-age dual,
\(b_i=F/Q_i\).

The positive Gaussian mixture gives physical-velocity log-semiconvexity
\[
 \delta_w^2\log C_i(z)\ge-b_r|w|^2,\qquad
 b_r\le C_\sigma/(\theta r^{2/\sigma}).
 \tag{11}
\]
Write \(a_\pm=\log(C_i(z_{\pm w})/C_i(z))\). The actual paired native
factor, divided by \(C_i(z)\), is
\[
 J_i={q_i(z,w)\over2}
       [e^{u_++a_+}+e^{u_-+a_-}-2-u_+-u_-].
\]
The exact logarithmic minimum gives \(J_i\ge q_i(a_++a_-)/2\).
The actual upper bound on \(u_\pm\), without any minimization, gives
\(J_i\ge-q_i(1+U_i)\). Combining these two bounds,
\[
 J_i\ge-q_i\min\{b_r|w|^2/2,\,1+U_i\}.
\]
Integrating EVERY stable mark,
\[
 \int_0^\infty\min\{b s^2,A\}s^{-1-\sigma}ds
 =b^{\sigma/2}A^{1-\sigma/2}
          \left({1\over2-\sigma}+{1\over\sigma}\right).
\]
Consequently, with \(\eta=1-\sigma/2\in(0,1)\), the complete actual
native jump current, plus any retained favorable clock, satisfies
\[
 \boxed{\quad
 {\cal N}_r\ge
 -{C_{d,\sigma,\Lambda}\theta^{-\sigma/2}\over r}
       \sum_i\omega_i\int\nu_i(dz)C_i(z)(1+U_i(z))^\eta.
 \quad}
 \tag{12}
\]
There is no dependence on the rare seed through a global likelihood
ratio. The paired original row is kept; it is not restricted to
surviving marks. No physical receiving height is replaced.

## 4. Relative first-variation height entropy

The exact first-variation identity is \(\int\nu_i C_i=E\) for each
color. RHC/GHT at the endpoint exponent \(\omega_i\) gives
\[
 \int\nu_i C_i e^{\omega_iU_i}
       \le(g_{*,i}M_i)^{\omega_i}V_{1-i}^{\omega_{1-i}} .
\]
Hence, under its normalized actual first-variation probability,
\[
 \langle U_i\rangle_i
 \le\log{g_{*,i}M_i\over V_i}
      +{1\over\omega_i}\log{{\cal V}\over E}.
\]
Concavity of \(x^\eta\), first in each color and then over the color
weights, yields the particularly useful uniform-p bound
\[
\boxed{\quad
 \sum_i\omega_i\int\nu_i C_i(1+U_i)^\eta
 \le E\left[
  1+\sum_i\omega_i\log{g_{*,i}M_i\over V_i}
          +2\log{{\cal V}\over E}\right]^\eta .
 \quad}
 \tag{13}
\]
Every logarithm \( \log(g_{*,i}M_i/V_i)\) is nonnegative. The factor
2 comes from the two color entropy terms; no hidden \(1/p\) constant
remains.

Combining (12)--(13) proves a general actual-law native lower bound.
For the common OHE scale \(c\), (5) and (8) imply, on the fixed
coarse age interval,
\[
 {\cal N}_r\ge
 -{C\theta^{-\sigma/2}\over r}E_r
       [\,1+C_T'/c+2\log(1/\epsilon_{\rm geo})\,]^\eta.
 \tag{14}
\]
Thus, with \(r_0,\theta,T_*\) all fixed independently of \(c\), its
adverse coefficient grows like \(O(c^{-\eta})\), strictly slower than
\(1/c\). Equations (9) and (14) are rigorous useful coarse bounds.

## 5. The critical cutoff dependence; no closure claimed

The preceding qualifier “fixed independently of \(c\)” is essential.
OAC chooses \(K_{\rm n}\ge1/(4\sigma c)\) to make the Gaussian
bad-noise error decay as a power of age with exponent comparable to
\(1/c\). Its sharp exclusion then requires
\[
 \log(C\sqrt{K_{\rm n}L})\le {L\over2\sigma},
 \qquad L=\log(1/r).
 \tag{15}
\]
At fixed \(r\), (15) eventually fails as \(c\downarrow0\).
For the stated conservative OAC cutoff it forces
\(L\ge\sigma\log(1/c)+\sigma\log L+O(1)\).
Sharper fixed margins can improve this numerical factor, but still
force the cutoff age to decrease with \(c\).

Keeping \(\theta\) fixed and choosing \(r_0=r_0(c)\) accordingly
means that (9)--(10) no longer have a coefficient independent of
\(c\). The geometric Gaussian overlap can deteriorate rapidly as
the age decreases. Treating \(\epsilon_{\rm geo}\) as a fixed
constant in that schedule would be invalid.

Alternatively, taking \(\theta\) proportional to \(c\) keeps the
Gaussian radius \(\sqrt{\theta}\sqrt{L/c}\) bounded at a fixed age.
But then the native coefficient in (14) scales as
\[
 \theta^{-\sigma/2}c^{-(1-\sigma/2)}
              \asymp c^{-1},
\]
so the proposed sublinear-in-\(1/c\) separation is lost. The copy
constant also retains its actual covariance dependence.

These observations do not prove that every refined schedule or
every use of the actual native reserves must fail. They identify
the exact dependence missing from the optimistic fixed-core
Gronwall shortcut. They leave both the genuine substantial-section
native comparison and the unrestricted target open.
