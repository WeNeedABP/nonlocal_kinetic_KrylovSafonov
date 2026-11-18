# GMI30 — Actual-label second moments in the Gaussian remainder estimate

**18 November 2026, version 2. Status: proved actual-law auxiliary estimate and
scoped calibration; independent audit requested.** This combines two
SEPARATE bounds for the posterior displacement: GHR's bounded-label
Hellinger estimate and an unconditional second-moment estimate.
It does not replace the envelope by a second moment inside the
Hellinger calculation.

Sources: GHR30 \`7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2\`,
reviews \`bc702823a18d206d81d823c4f9ee13245952876d\` and
\`5bd0cdcae8e4eb8da65f05c268c6202b0534c68b\`;
HBP30 v2 \`57031d3a3b7f1aea83aec39792d3c71b42963e1f\`;
HAO30 v2 \`1ea2739e3064b519b0eebe5ff54d780806b3b267\`.
The exact age cap was independently obtained by /root/repository_identity.
The one-mode calibration below was proposed by /root.

A sharper rare-label logarithmic estimate is being developed separately
by /root. The present power interpolation remains a valid explicit
bound and is not claimed optimal.

## 1. Two legitimate posterior bounds

Use GHR's Gaussian observation \(G_Q(y-m(z))\), with covariance \(2Q\),
an arbitrary probability prior, and a real label \(f\) with
\[
 |f|\le E_0,\qquad M=\mathbb E f^2.
\]
Write \(p,A\) for the output density and conditional label mean,
and \(p_\delta,A_\delta\) for their translated versions.

GHR proves
\[
 \int\min(p,p_\delta)|A-A_\delta|^2
       \le C E_0^2\min(1,\delta^\mathsf TQ^{-1}\delta).
\]
Independently, conditional Jensen gives
\[
 \begin{split}
 \int\min(p,p_\delta)|A-A_\delta|^2
 &\le2\int p A^2+2\int p_\delta A_\delta^2\\
 &\le4M .
 \end{split}
\]
Since \(M\le E_0^2\), their combination is
\[
 \boxed{\quad
 \int\min(p,p_\delta)|A-A_\delta|^2
 \le C\min\{M,E_0^2\delta^\mathsf TQ^{-1}\delta\}.
 \quad}                                                       \tag{1}
\]
For gamma greater than one, multiply the right side by
\(\|p\|_\infty^{\gamma-1}\) to obtain the same estimate with
\(\min(p,p_\delta)^\gamma\).

The quantity \(M\) is an ACTUAL original-prior moment. No
independence of label and observation center is required. One may
also first subtract the deterministic label mean, move that mean
into the deterministic coefficient baseline, and use its variance;
the resulting uniform label envelope is at most \(2E_0\).

## 2. Exact age integration

Let \(a=2/\sigma\), \(0<\kappa\le1/2\), and
\[
 s=\frac{1-\kappa}{a}=\frac{\sigma(1-\kappa)}2\in(0,1).
\]
For \(0<T\le1\), \(0<\theta\le1\), \(M\ge0\), and a mark \(w\),
\[
 \boxed{\quad
 \int_0^T r^{-\kappa}
       \min\left\{M,\frac{E_0^2|w|^2}{\theta r^a}\right\}dr
 \le C\min\left\{
       T^{1-\kappa}M,\
       \theta^{-s}E_0^{2s}M^{1-s}|w|^{2s}\right\}.
 \quad}                                                       \tag{2}
\]
For \(M=0\) this is immediate. Otherwise divide by \(M\) and split
the integral at
\[
 r_w=\left(\frac{E_0^2|w|^2}{\theta M}\right)^{1/a}.
\]
The two elementary integrals are controlled by
\(1/(1-\kappa)\) and \(1/(a+\kappa-1)\), respectively.
These constants are uniform for the stated kappa range at fixed
sigma less than two.

A useful cutoff-independent consequence is
\[
 \begin{split}
 \text{left side of (2)}
 &\le C\theta^{-s}
       \min\{M,E_0^{2s}M^{1-s}|w|^{2s}\}\\
 &\le C\theta^{-s}E_0^{2s}M^{1-s}
                                      \min(1,|w|^{2s}).
 \end{split}                                                   \tag{3}
\]
The last inequality uses \(M\le E_0^2\) on large marks.
The full cap (2) is retained when a sharper time-dependent estimate
is needed.

## 3. An actual-law occupation theorem

Assume the actual coefficient decomposition and Hilbert feature bounds
of GHR, but replace its deterministic radial error envelope by
\[
 |e_t(w)|\le E_0,\qquad
 M_t(w)=\mathbb E|e_t(w)|^2.
\]
The expectation is taken under the SAME actual law at physical time
\(t\), before observation. Let
\[
 D=d(1+2/\sigma),\qquad \kappa=D(\gamma-1),\qquad
 s=\sigma(1-\kappa)/2.
\]
For every gamma sufficiently close to one in terms of the structural
ellipticity and Hilbert budget, with \(0<\kappa\le1/2\), define
\[
 {\mathfrak Q}_\kappa(T)=
 \int_0^T\!\int_{\mathbb R^d}
   \min\{M_t(w),E_0^{2s}M_t(w)^{1-s}|w|^{2s}\}
                         |w|^{-d-\sigma}dw\,dt .
 \tag{4}
\]
If this ACTUAL-LAW norm is finite, then the phase occupation has a
density and
\[
 \boxed{\quad
 \int_0^T\!\int\rho_t^\gamma
 \le C T^{1-\kappa}
                  +C(\gamma-1){\mathfrak Q}_\kappa(T),
 \qquad0<T\le1.
 \quad}                                                       \tag{5}
\]
The structural constant is uniform for gamma in a sufficiently small
fixed interval above one. Its dependence on the error size is already
displayed inside (4). If \(E_0=0\), the remainder vanishes.

To verify (5), apply the original full-row entropy inequality first.
Its remainder debit is estimated by (1), with the actual mark-specific
label \(e_t(w)\). The Gaussian maximum contributes
\(\theta^{-d(\gamma-1)}r^{-\kappa}\). Formula (3) then bounds its whole
age integral by
\[
 C\theta^{-d(\gamma-1)-s}
 \int\min\{M_t(w),E_0^{2s}M_t(w)^{1-s}|w|^{2s}\}\nu(dw).
\]
The HAO amplitude weights sum this factor absolutely. The Hilbert
feature debit is absorbed into the identical fine face as in HBP.
Integration over actual physical time gives exactly (4).
The initial face and the moment-free weak-chain/density limit are
unchanged. The endpoint row inequality supplies the retained
\(\gamma-1\) in (5).

The CAPPED norm (4) is nondecreasing in kappa. Indeed its integrand is
\[
 M\min\{1,(E_0^2|w|^2/M)^s\}.
\]
When the ratio is at least one the expression is \(M\); when it is
less than one it increases as \(s\) decreases. Since \(s\) decreases
with kappa, the claim follows. Thus a finite input
\(\mathfrak Q_{\kappa_0}(T)\) permits choosing the structural gamma
with \(0<\kappa\le\min(\kappa_0,1/2)\), and (5) is then bounded by
the same right side with \(\mathfrak Q_{\kappa_0}\).
This monotonicity uses the full cap; it is not inferred from the
two changing powers in the uncapped larger expression.

For example, a uniform actual moment decay
\(M_t(w)\le C|w|^\beta\) on small marks makes the simpler last
bound in (3) integrable whenever
\[
 \beta(1-s)>\sigma\kappa.
 \tag{6}
\]
For every fixed positive beta this holds for sufficiently small
positive kappa. This is an actual moment hypothesis, not a claim
that ellipticity supplies such decay.

## 4. Why the native absolute-curvature budget does not directly pay it

For the original smooth selector with relaxation
\(\alpha^2r_0(w)\), one has only estimates of the form
\[
 |q-m_0|^2
 \le C\,\frac{|\delta_w^2H|}{\alpha^2r_0(w)}
\]
in addition to boundedness. Suppose one tried to insert this bound,
after expectation, into the second term of (3), using only
\(\int\mathbb E|\delta_w^2H|\nu(dw)\).

For a power regularizer \(r_0(w)\asymp |w|^\beta\), the usual finite
relaxation-source condition requires \(\beta>\sigma\).
Hölder against the absolute-curvature measure would require
\[
 \frac{\sigma(1-\kappa)-\beta(1-s)}{s}>\sigma
\]
for the remaining radial integral to converge at zero.
This is equivalent to
\[
 -\sigma\kappa+(\sigma-\beta)(1-s)>0,
\]
which is impossible when \(\kappa>0\) and \(\beta>\sigma\).
At the formal endpoint \(\kappa=0,\beta=\sigma\) it is exactly
critical. For the integrable borderline regularizer
\(r_0(r)=r^\sigma/\log(e/r)^2\), the remaining Hölder integral at
kappa zero is
\[
 \int_0 \frac{dr}{r}\,
        [\log(e/r)]^{\,2(1-s)/s}=\infty,\qquad s=\sigma/2.
\]
Positive kappa adds an adverse small-radius power. Thus this
logarithmic reduction does not supply the missing margin.

This calculation diagnoses the failure of that PARTICULAR Hölder
payment from absolute curvature alone. It does not establish that
every actual source-selected row lacks some better feature
decomposition or another dynamic payment.

## 5. A concrete canonical-reference calibration

Fix the legal smooth selector \(\psi(s)=\tanh s\), and in one velocity
dimension take
\[
 H_N(v)=\alpha^2N^{-2}[1+\cos(Nv)],\qquad N\ge2.
 \tag{7}
\]
For \(r_0(w)=\min(w^2,1)\), put
\[
 q_N(v,w)=m_0-\frac{\Lambda}{2}
       \psi\!\left(\frac{\delta_w^2H_N(v)}
                              {\alpha^2r_0(w)}\right).
\]
Here \(m_0=(\Lambda+\lambda)/2\); the row has the exact OHE
ellipticity bounds \([\lambda/2,\Lambda+\lambda/2]\). The occupation
theorem is applied with that fixed pair in this calibration.
Alternatively replace the selector amplitude \(\Lambda/2\) by any
fixed \(a_*\in(0,(\Lambda-\lambda)/2]\) to retain exactly the original
interval \([\lambda,\Lambda]\); every estimate below has the same
form with its fixed amplitude.

Its small-radius angular limit is
\[
 a_N(v)=m_0-\frac{\Lambda}{2}\psi(-\cos(Nv)).
 \tag{8}
\]
The absolute native curvature is exactly
\[
 A_{H_N}(v)=\alpha^2N^{\sigma-2}A_{\cos}(Nv)
             \le C_\sigma\alpha^2N^{\sigma-2}\longrightarrow0.
 \tag{9}
\]
The height itself and its normalized exponential oscillation are
smaller still. The original extremal comparison time jet can be
chosen as in ZHS; its material work and exact nonnegative selected
clock have the same small order as (9). This is only an instantaneous
classical calibration.

For \(|w|\le1\), the selector argument is
\[
 -\,2\cos(Nv)\frac{1-\cos(Nw)}{N^2w^2}.
\]
It tends to \(-\cos(Nv)\) at zero, but its absolute value is at most
\(4/(N^2w^2)\). Fix a large constant \(C_0\). On
\[
 C_0/N\le |w|\le1/2,\qquad |\cos(Nv)|\ge3/4,
\]
the actual row differs from its canonical angular limit by a fixed
positive amount, uniformly in N, once \(C_0\) is sufficiently large.

Therefore every deterministic envelope for \(q_N-a_N\) has
\[
 \int \varepsilon_N(w)^2
         \min(1,|w|^{\sigma(1-\kappa)})\,\nu(dw)
                   \ge c_\kappa N^{\sigma\kappa}-C_\kappa
 \quad(\kappa>0).
 \tag{10}
\]
Under the uniform periodic sending prior, its actual error moment
\(M_N(w)\) is also bounded below by a fixed positive number on that
mark interval. The fixed-time version of (4) has the same lower
growth. Thus neither this canonical angular-reference envelope nor
its fixed-time moment norm is controlled by the small work (9).

This is deliberately a statement about the PARTICULAR canonical
reference (8), not about optimal Hilbert factorization.
Indeed the whole example can have a uniform feature representation:
the normalized radial multiplier in the selector is bounded by one,
and \(\tanh\) has an absolutely convergent power series on
\([-1,1]\). Its monomials separate the bounded phase factor
\(\cos(Nv)\) from the deterministic radial factor, with a summable
coefficient budget independent of N. Thus HFC/HBP can pay a
different reference structure even while (10) diverges.

No claim is made that the uniform periodic prior remains uniform
under the selected dynamics, or that this snapshot extends to the
required full future field. The calibration does not disprove (5)
and does not refute the repository target.

## 6. Remaining actual-time obligation

Formula (5) is a valid way to use a quantitatively controlled actual
second-moment remainder. It does not supply the needed norm for the
unrestricted selected law. The native absolute-curvature budget,
the instantaneous sharp field, and the canonical small-radius
angular limit do not by themselves prove that hypothesis.

A genuinely dynamic feature or remainder estimate, or another
actual-time geometric argument, remains necessary.

## Version record

Version 1 is \`ab459387ae7b75c36040c1fc48d20f4454f44bb6\`.
Version 2 adds /root/repository_identity's exact capped-norm
monotonicity, states the calibration's fixed ellipticity pair, and
writes the borderline logarithmic regularizer integral explicitly.
The main posterior and age estimates are unchanged.
