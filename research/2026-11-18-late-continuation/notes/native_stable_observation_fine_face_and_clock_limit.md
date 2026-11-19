# Heavy-tail observations after the bounded-label repair

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NTF31**, version 1.
Status: auxiliary fine-face theorem and a precise limitation of its
power-clock use. It is not a coercive current or a target resolution.

CFR31's bounded common labels make true stable observation laws legal.
The sharp fine face can be proved without exponential moments of the
observation. Its polynomial tail has a real cost: the elementary split
below cannot beat an age clock of exponent at least one. This identifies
what an exact semigroup cancellation would still need to improve.

## 1. A distributional fine-face lemma

Fix a physical time and the original common CPB color source measures,
stopped only at the true box. Use CFR31's common label \(0<h\le1\).
After the fixed-alpha classical limit, native clipped-tag fidelity gives
bad color mass at most \(C\alpha/g\), where \(0<g<1/4\). On the remaining
own-good sources \(Y_i=i+(1-2i)W<g\), the label is
\(h=\exp[-(\theta/\alpha)(Y_i+B)]\).

Let \(K\) be any probability density on the standardized future-chart
phase space \(\mathbb R^{2d}\). Suppose only

\[
 \mathbb P_K(|U|>R)\le C_K R^{-b},\qquad R\ge1,\quad b>0.
 \tag{NTF1}
\]

Set \(G_r(Y)=\det(S_r)^{-1}K(S_r^{-1}Y)\), with
\(S_r=\operatorname{diag}(r^{1+1/\sigma},r^{1/\sigma})\) and
\(\Xi_r(z)=(x+rv,v)\). Fixed invertible changes of standardized
coordinates or a fixed noise amplitude only alter constants below.
Let \(P_i=G_r*(h\mu_i)\) in that chart and
\(E=\int Q(P_0,P_1)\), \(Q(P)=P_0P_1/(P_0+P_1)\).

First remove the bad source populations for this static upper estimate.
Since \(Q_i\le1\), this costs at most \(C\alpha/g\). Next remove the
parts of each observation population whose standardized noise exceeds
\(R\). The total removed \(h\) mass is at most
\(\mathbb P_K(|U|>R)\sum_i\mu_i(\mathbb R^{2d})\), because \(h\le1\).
This second finite-removal secant costs at most \(C_KR^{-b}\).

For two opposite good sources that both contribute centrally to the
same output, the sharp same-time kinetic distance is at most
\(C r^{1/\sigma}R\). Indeed their velocity difference is
\(r^{1/\sigma}(u_v-u'_v)\), and their position difference is
\(r^{1+1/\sigma}(u_x-u'_x-u_v+u'_v)\). The kinetic position root is
also bounded by \(C r^{1/\sigma}R\) when \(R\ge1\). The exact
opposite-label product and sharp modulus therefore give

\[
 h(z)h(z')\le
 \exp\left\{\frac{\theta}{\alpha}
       [(C r^{1/\sigma}R)^\alpha-1]\right\}=:\varepsilon^2.
 \tag{NTF2}
\]

If \(A_i\) denotes the corresponding central population with its label
replaced by one, integrating the pair inequality gives pointwise
\(P_0^cP_1^c\le\varepsilon^2 A_0A_1\).
Since \(\int A_i\le\pi_i\), output Cauchy--Schwarz and
\(Q\le\sqrt{P_0P_1}/2\) imply

\[
 \boxed{\quad
 E(t,r)\le C\alpha/g+C_KR^{-b}
 +\frac{\sqrt{\pi_0\pi_1}}2
  \exp\left\{\frac{\theta}{2\alpha}
          [(C r^{1/\sigma}R)^\alpha-1]\right\}.
 \quad}                                                     \tag{NTF3}
\]

The static deletions introduce no new law or receiving convention.
Every classical/box error is first removed at fixed alpha. This proof
uses neither a pointwise kernel tail formula nor a raw exponential
moment.

## 2. Exact power parameter condition

Take

\[
 g=\alpha^\eta,\quad r_f=\alpha^{\sigma K},\quad
 R=\alpha^{-M},\qquad 0<\eta<1,\quad 0<M<K.
\]

The fixed constant inside the sharp modulus contributes a bounded
factor depending on theta. Expanding at fixed \(K,M,\theta\) gives

\[
 E(t,r_f)\le C\alpha^{1-\eta}
       +C_K\alpha^{Mb}
       +C_\theta\alpha^{\theta(K-M)/2+o(1)}.
 \tag{NTF4}
\]

Thus, **if a separate complete current has age weight
\(r^{-\gamma}\)**, this face is paid provided

\[
 \sigma K\gamma<1-\eta,\qquad
 Mb>\sigma K\gamma,\qquad
 \frac{\theta(K-M)}2>\sigma K\gamma.
 \tag{NTF5}
\]

Writing \(m=M/K\), the last two inequalities can hold exactly when

\[
 \boxed{\qquad
 \frac{\sigma\gamma}{b}+\frac{2\sigma\gamma}{\theta}<1.
 \qquad}                                                   \tag{NTF6}
\]

After those are fixed, \(K>0\) can be reduced to meet the first
condition and the original relative-source condition. Equivalently,
optimizing the tail split for fixed theta yields the best power
in \(r_f\) given by this argument:

\[
 \kappa_{\rm split}=\frac{\theta b}{\sigma(\theta+2b)}.
 \tag{NTF7}
\]

No claim is made that NTF7 is an optimal theorem for every kernel.
It is the exact limitation of the present bounded-label central/tail
split, and must not be replaced by an arbitrary fine exponent.

## 3. The true kinetic stable observation is within this lemma

Let \(L_s\) be the additive symmetric isotropic sigma-stable velocity
process of rate \(a>0\), and let the observer in the future chart have
the law of

\[
 \left(\int_0^r s\,dL_s,\ L_r\right).
 \tag{NTF8}
\]

Its Fourier transform is

\[
 \widehat G_r(\xi_x,\xi_v)
  =\exp\left[-a c_{d,\sigma}
       \int_0^r|\xi_v+s\xi_x|^\sigma ds\right].
 \tag{NTF9}
\]

The exponent at \(r=1\) is bounded below by
\(c_a(|\xi_x|^2+|\xi_v|^2)^{\sigma/2}\): minimize its continuous
positive homogeneous restriction on the unit sphere, observing that
the integral can vanish only when both vectors are zero. Thus Fourier
inversion gives a smooth density. The construction is a probability
law and supplies its nonnegativity; the fine-face estimate needs no
strict pointwise lower bound.

The standardized law has the genuine tail bound NTF1 with \(b=\sigma\).
One elementary proof splits its Poisson marks at amplitude \(R\).
The probability of any larger mark is \(O_a(R^{-\sigma})\).
The compensated smaller-mark martingale has quadratic variation at
most \(C_aR^{2-\sigma}\) in each phase coordinate; the coefficients
\(s\in[0,1]\) are bounded. The vector Chebyshev/Doob estimate therefore
gives the same \(O_a(R^{-\sigma})\) bound. Annular means vanish by
symmetry. This is a tail probability bound, not the false assertion
of a finite sigma-th absolute moment.

At positive \(r\), direct differentiation of NTF9 gives the exact
shape evolution

\[
 \partial_r^{\rm shape}G_r=L_{a,D_r}G_r,\qquad
 L_{a,D_r}\varphi(Y)=
 \int[\varphi(Y+D_rw)-\varphi(Y)
       -1_{|w|\le1}D_rw\cdot\nabla\varphi(Y)]a\nu(dw).
 \tag{NTF10}
\]

Here \(D_r=(rI,I)^T\). The compensating drift is zero by symmetry.
This is an identity for the additive auxiliary observer, not a
generator identification for the original state-dependent law.

For this true stable observer, NTF6 becomes

\[
 \gamma+\frac{2\sigma\gamma}{\theta}<1.                    \tag{NTF11}
\]

Consequently the simple fine-face proof cannot support a clock
\(\gamma\ge1\), regardless of how large theta is chosen. The old
fast-kernel face had no corresponding polynomial-tail restriction.

## 4. Why the semigroup identity does not itself close the current

At one physical sender write \(s=h'/h\), \(R=G'/G\), and use the
original actual row \(q\). The native product mark, after accounting
for the original \(h\)-tangent, is \(h[q(Rs-1-\log s)]\).
Subtracting the exact auxiliary generator in NTF10 leaves

\[
 h\{q[R s-1-\log s]-a(R-1)\}.                              \tag{NTF12}
\]

Even when \(0<a\le q\), the baseline portion is

\[
 a h\{R(s-1)-\log s\}.
 \tag{NTF13}
\]

Its unconstrained infimum over a single receiver ratio is
\(-a h[R-1-\log R]\), reached at \(s=1/R\). The receiver cap
\(h'\le1\) restricts that optimization exactly as in NBL25, and the
one actual receiver is shared by every output and horizon as in JFR.
Those restrictions must be retained, but positivity of \(q-a\)
alone does not give NTF12 a sign. Dropping NTF13 would erase the
native label/observation cross-current.

The light-tailed intrinsic-age observer in TKH29 v2 already supplies
a deterministic subkernel semigroup with all physical marks and fast
fine tails. It is the more promising exact-generator candidate if
one can control this cross-current. It should not be rediscovered
as though its existence resolved that remaining estimate.

## Sources read

- CFR31 v1, root_common_fold_bounded_exponential_current.md,
  blob f90baeb3bc9fbc4d07eb387a0014198c73a03b51; actual bounded common
  labels, clipped-tag fidelity and sharp opposite-pair identity.
- NBL31 v1, native_nonnegative_barrier_exponential_ledger.md,
  blob 44420c59906d769e7c42df891bcd838bf6ba6009.
- JFR31 v1, root_shared_receiver_fenchel_jensen_decomposition.md,
  blob d5296d9044b43a88d21bf6321aec3f7378963195.
- TKH29 **v2**, research/2026-11-18-morning-continuation/notes/native_tempered_kinetic_horizon.md,
  blob 5ed5d24c8d0f77d25510feb963c16cd8cf63296e, read completely.
  Its complete auxiliary construction and current limitation are
  explicitly preserved here.

The additive observer formulas and the tail split above are derived
directly; no regularity theorem for the original coefficient class
is being invoked.

