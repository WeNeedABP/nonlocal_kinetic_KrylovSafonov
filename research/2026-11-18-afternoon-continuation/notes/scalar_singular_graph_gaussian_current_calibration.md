# Singular graph calibration for finite moment currents and noisy observations

**SGC30 v2, 18 November 2026.** This is a structural obstruction calibration.
For every \(\gamma\in(1/2,1)\), it constructs bounded random \(C^2\) position
paths \(X\), with \(V=X'\), such that:

1. their \((t,x)\)-occupation is purely singular;
2. conditional velocity given the same \((t,x)\) is a single point;
3. every bounded smooth velocity-test current has finite divergence, with
   a bounded density relative to the projected occupation; and
4. for an independent Gaussian position observation and every measurable
   center \(c\), a uniform positive-power anti-concentration estimate holds
   at the scale \(\varepsilon^\gamma\).

The estimate in item 4 has the same *scale and arbitrary-center form* as
NGB when \(\gamma=1/(1+\sigma)\), hence \(0<\sigma<1\).
The example is **not a stable-noise law**: its acceleration is a bounded
ordinary drift and its jump compensator is zero. It therefore does not
disprove the original theorem or the genuine jump-to-occupation rigidity
statement. It proves that finite moment-current divergence together with
a vanishing-scale noisy-observation bound cannot, by themselves, exclude
singular monokinetic occupation.

Status: proof checked by the author; independent root audit pending.

## 1. Exact inherited interfaces being tested

PSH, frozen blob \(\mathtt{cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07}\),
proves that singular projected occupation has affine conditional velocity
support, using the positive Gaussian-weighted moment matrix and the
De Philippis--Rindler theorem.

PWI, frozen blob \(\mathtt{1d762b3b0f152ea96e8d4ef8a0125599f144223c}\),
adds the determinant-weighted compensated-integrability estimate. Its
unweighted conclusion requires a quantitative conditional nondegeneracy
premise which is not established.

NGB is
[scalar_noisy_position_arbitrary_hyperplane_bound.md](../../2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md),
frozen blob \(\mathtt{4c9f15064d9f5327c4c54b5ef6d42d48163d9508}\).
It proves for genuine stable laws
\[
 \mathbb P\{|V_t-c(X_t+\varepsilon G)|\le r\}
 \le C\min\{1,(r/\varepsilon^{1/(1+\sigma)})^\zeta\}
\]
in dimension one, uniformly over all Borel centers, with some structural
\(\zeta>0\). The Gaussian is only a static observation. Its scale tends to
zero and its covariance floor also tends to zero.

The present example satisfies a bound of precisely this displayed form
with \(\gamma=1/(1+\sigma)>1/2\) and some positive \(\zeta\).
It does not claim to reproduce a preassigned numerical value of NGB's
structural exponent or the full actual generator identities.

## 2. Construction

Fix \(\gamma\in(1/2,1)\), put \(B=512\), and define
\[
 r_n=B^{-n},\qquad \omega_n=r_n^{\gamma-1},\qquad n\ge1.
\]
Let \((\xi_n,\eta_n)_{n\ge1}\) be independent pairs of independent symmetric
Rademacher variables. For \(t\) in any fixed compact interval \(I\), set
\[
 X_t=\sum_{n\ge1}r_n\big[
       (8+\cos(\omega_nt))\xi_n
       +(4+\sin(\omega_nt))\eta_n\big],                         \tag{SGC2.1}
\]
\[
 V_t=\sum_{n\ge1}r_n^\gamma\big[
       -\sin(\omega_nt)\xi_n+\cos(\omega_nt)\eta_n\big].         \tag{SGC2.2}
\]
The first two derivatives of \(X\) converge uniformly, because
\[
 |X\text{-summand}|\le14r_n,\qquad
 |V\text{-summand}|\le2r_n^\gamma,
\]
and
\[
 A_t:=V'_t
 =-\sum_{n\ge1}r_n^{2\gamma-1}
       [\cos(\omega_nt)\xi_n+\sin(\omega_nt)\eta_n]
\]
has a uniformly summable majorant. The last assertion uses
\(2\gamma-1>0\). Thus \(X\) is \(C^2\), \(V=X'\), and \(X,V,A\) are
uniformly bounded, with constants depending only on \(\gamma,B\).

## 3. Singular positions and a unique conditional velocity

At any fixed time, write
\[
 a_n=8+\cos(\omega_nt),\qquad b_n=4+\sin(\omega_nt).
\]
The four possible digit values \(a_n\xi_n+b_n\eta_n\) are distinct.
Their adjacent gaps, in increasing order, are \(2b_n\),
\(2(a_n-b_n)\), and \(2b_n\), each at least \(4\).
If two digit sequences first differ at level \(k\), their level-\(k\)
position separation is consequently at least \(4r_k\). The entire
difference of all later position tails is at most
\[
 28\sum_{n>k}r_n=\frac{28}{B-1}r_k<r_k.
\]
Therefore their final positions differ by at least \(3r_k\).
In particular the digit coding is injective at every \(t\), uniformly
in \(t\).

After the first \(n\) pairs are specified, all remaining positions lie
in an interval of length at most
\[
 28r_{n+1}/(1-B^{-1}).
\]
There are \(4^n\) prefixes. Hence the support \(E_t\) of \(X_t\) has
Lebesgue measure zero, since its total covering length tends to zero
like \((4/B)^n\). Its upper box dimension is at most
\(\log4/\log B<1\).

Let \(\Omega=\{-1,1\}^{2\mathbb N}\), with its compact product topology.
The map
\[
 (t,\omega)\longmapsto(t,X_t(\omega))
\]
is continuous and injective on \(I\times\Omega\). Its image \(E\) is
compact and its inverse on \(E\) is continuous. The corresponding
\(V_t(\omega)\) is continuous, by uniform convergence. Thus there is
a continuous function \(b:E\to\mathbb R\) with
\[
 V_t=b(t,X_t).
\]
It can be extended to a Borel function off \(E\).

By Fubini, \(E\) has zero two-dimensional Lebesgue measure.
Consequently
\[
 \rho(dt,dx)=dt\,\operatorname{Law}(X_t)(dx)
\]
is purely singular with respect to \(dt\,dx\), whereas the phase
occupation is exactly
\[
 \mu(dt,dx,dv)=\rho(dt,dx)\,\delta_{b(t,x)}(dv).                 \tag{SGC3.1}
\]
There is no failure of measurable disintegration or an exceptional-time
substitution in this statement.

## 4. All bounded velocity-test currents have finite divergence

For a \(C^1\) function \(\psi\) with bounded derivative on the fixed
velocity range, define the spacetime current
\[
 J_\psi(dt,dx)
 =\mathbb E[\psi(V_t)(1,V_t)\delta_{X_t}(dx)]dt.
\]
For compactly supported smooth \(\varphi\) in the interior of \(I\times
\mathbb R\), the ordinary chain rule gives
\[
 \operatorname{Div}J_\psi
 =\mathbb E[A_t\psi'(V_t)\delta_{X_t}]dt.                       \tag{SGC4.1}
\]
The sign follows by moving the transport derivative of \(\varphi\)
to the left in the product rule for \(\psi(V_t)\varphi(t,X_t)\).
The source is a finite measure, and
\[
 |\operatorname{Div}J_\psi|
 \le\|A\|_\infty\|\psi'\|_\infty\,\rho.
\]
If the currents are extended by zero outside \(I\), the two true endpoint
measures are added and are finite.

In particular, with \(\chi(v)=e^{-v^2}\),
\[
 M=\int\chi(v)(1,v)\otimes(1,v)\,\mu(dv)
\]
is a finite positive symmetric matrix measure with finite row divergence.
Its conditional matrix has rank one at every occupied point, consistently
with PSH and PWI. The determinant-weighted estimate gives zero on this
singular component and does not remove it.

## 5. Uniform tail-velocity anti-concentration

Let \({\cal P}_{n-1}\) denote the first \(n-1\) digit pairs and write
\(V_t=V_{<n,t}+V_{\ge n,t}\). There are constants \(C_0,\theta>0\),
independent of \(t,n\) and the prefix, such that
\[
 \sup_{a\in\mathbb R}
 \mathbb P\{|V_{\ge n,t}-a|\le r\mid{\cal P}_{n-1}\}
 \le C_0\min\{1,(r/r_n^\gamma)^\theta\},\qquad
 \theta=\frac{\log2}{\gamma\log B}.                           \tag{SGC5.1}
\]

Here is a proof that handles zeros of either trigonometric coefficient.
At each level \(j\), retain the digit multiplying the larger of
\(|\sin(\omega_jt)|\) and \(|\cos(\omega_jt)|\), and reveal the other
digit. This choice depends only on \(t,j\). Conditional on all the
revealed digits, the retained digits remain independent Rademacher
variables and their coefficients \(c_j\) satisfy
\[
 r_j^\gamma/\sqrt2\le |c_j|\le r_j^\gamma .
\]
If two retained sequences first differ at level \(k\), their velocity
difference has size at least
\[
 \sqrt2r_k^\gamma-2\sum_{j>k}r_j^\gamma
 =r_k^\gamma\left(\sqrt2-\frac{2B^{-\gamma}}{1-B^{-\gamma}}\right)
 >r_k^\gamma,
\]
since \(B^{-\gamma}<1/16\).

Thus an interval of length less than \(r_k^\gamma\) meets at most one
retained prefix through level \(k\). Its conditional probability is at
most \(2^{-(k-n+1)}\). Choose \(k\) at the geometric scale of \(r\);
the relation \(B^{-\gamma\theta}=1/2\) yields (SGC5.1), with a fixed
constant covering the neighboring scales and the coarse case.
Finally average over the other digits. Possible collisions caused by
the two trigonometric coefficients at the same level do not affect the
argument, because one of those digits was conditioned on.

## 6. Gaussian observation and arbitrary measurable centers

Let \(G\) be an independent standard Gaussian, \(0<\varepsilon\le1\),
and set \(Y=X_t+\varepsilon G\). Let \(c:\mathbb R\to\mathbb R\) be any
Borel function; it may depend on \(t,\varepsilon\).

For an index \(n\), set
\[
 Y_0=X_{<n,t}+\varepsilon G.
\]
The tail position satisfies \(|X_{\ge n,t}|\le15r_n\). Conditional on
all digits, only the mean of a Gaussian is translated when \(Y\) is
replaced by \(Y_0\), while the velocity is left exactly unchanged.
The Gaussian total-variation translation estimate therefore gives
\[
 \operatorname{TV}\big(\operatorname{Law}(V_t,Y),
                       \operatorname{Law}(V_t,Y_0)\big)
 \le C r_n/\varepsilon.                                      \tag{SGC6.1}
\]
This step does not assume independence between \(V_t\) and the position
tail, or between \(V_t\) and \(Y\).

Under the second joint law, conditional on the coarse prefix,
\(Y_0\) is independent of the velocity tail. Apply (SGC5.1) for each
observed value of \(Y_0\), and integrate it. This yields
\[
 \mathbb P\{|V_t-c(Y)|\le r\}
 \le C(r/r_n^\gamma)^\theta+C r_n/\varepsilon,                 \tag{SGC6.2}
\]
with the first term truncated at one when necessary.

For \(0<r\le\varepsilon^\gamma\), write
\(\rho_*=r/\varepsilon^\gamma\) and put
\[
 \zeta=\frac{\theta}{1+\gamma\theta}>0,\qquad
 a=\rho_*^\zeta .
\]
Choose \(n\ge1\) so that
\[
 r_n\le\varepsilon a\le B r_n.
\]
Such an \(n\) exists because \(\varepsilon a\le1\). Substituting in
(SGC6.2), the second term is at most \(Ca\), and the first is at most
\[
 C B^{\gamma\theta}\rho_*^\theta a^{-\gamma\theta}
 =C'\rho_*^\zeta .
\]
Consequently, uniformly in \(t,\varepsilon,c\),
\[
 \boxed{\quad
 \mathbb P\{|V_t-c(X_t+\varepsilon G)|\le r\}
 \le C\min\{1,(r/\varepsilon^\gamma)^\zeta\}.
 \quad}                                                       \tag{SGC6.3}
\]
For \(r>\varepsilon^\gamma\), increase the constant and use probability
at most one. This completes the quantitative observation proof.

## 7. The conditional graph has exactly the critical roughness

For two points on \(E_t\) whose first differing digit is \(k\), the
position lower separation from Section 3 and the velocity tail bound give
\[
 |b(t,x)-b(t,y)|\le C r_k^\gamma
                 \le C'|x-y|^\gamma.                         \tag{SGC7.1}
\]
Thus the graph is uniformly \(\gamma\)-Hölder on each support \(E_t\).

At every level, flip only a digit with the larger trigonometric
coefficient and leave all other digits unchanged. Its velocity change is
at least \(\sqrt2r_k^\gamma\), while its position change is at most
\(18r_k\). Such pairs exist at arbitrarily fine scales in every cylinder
of digit sequences. Hence no uniformly finite spatial Hölder seminorm
with exponent greater than \(\gamma\) is possible on the support.

The noisy-observation estimate therefore coexists with a continuous
monokinetic graph whose roughness is precisely at the vanishing
observation scale. Lusin continuity alone supplies no faster modulus.

## 8. What this proves and what it leaves available

The example rigorously prevents the following inference:

> Finite weighted moment-current divergence, singular-rank structure,
> and a positive-power noisy-hyperplane estimate at a vanishing
> \(\varepsilon^\gamma\) scale imply projected absolute continuity.

All three premises hold here and the projected occupation is singular.

The example does not satisfy the actual stable lower-noise hypothesis.
For the constructed paths, the velocity-test source in (SGC4.1) is
\(A_t\psi'(V_t)\). In the original problem it is the nonlocal source
\(L_{q_t}\psi(V_t)\), with a positive diffuse contribution to every
separated receiving-velocity region. This generator information is
strictly stronger than the finite-divergence bound retained by PSH/PWI.
A successful rigidity proof must exploit that source structure or
another genuinely dynamical consequence of the original noise.

The restriction \(\gamma>1/2\) is also explicit. This construction uses
bounded classical acceleration to verify all current divergences.
At \(\gamma\le1/2\) its displayed acceleration series is not absolutely
summable; no finite-divergence claim is made there. Since the NGB form
with \(\gamma=1/(1+\sigma)\) falls in this range exactly for
\(0<\sigma<1\), this is a barrier to the proposed structural inference
already in that range, not a result about the outstanding all-order
Hölder problem.
