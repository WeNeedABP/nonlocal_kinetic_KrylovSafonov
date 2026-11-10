# A fixed logarithmic-tail prior and the genuine tempered ballistic copy

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **LTD**.
Status: fixed-prior fine-data diagnostic; independent audit requested.
No physical kinetic law, signed-current derivative estimate, or target
counterexample is claimed.

This strengthens the scalar reciprocal-clock probe by retaining one
common latent prior, the genuine TBC copy, the normalized spatial modulus,
and linear spatial/live-field fidelity. It deliberately does not supply
the actual positive-age/source/PDE premises. In particular its spatial
prior fails the power concentration premise PTC.

## 1. One fixed prior and normalized near-bit decoders

Work in d=1 and stable order sigma=1. Fix kappa>1 and y_0>=1.
Let I be a fair bit, independent of Y, with
\[
 P(Y>y)=(y_0/y)^\kappa\quad(y\ge y_0),\qquad
 X=(2I-1)e^{-Y},\qquad V=0 .
 \tag{LTD1}
\]
The entire latent law is independent of alpha and of the copy scale.
Its spatial support is compact and
\[
 E Y=\kappa y_0/(\kappa-1)<\infty .
\]
The degenerate velocity delta_0 is NOT the positive product birth
velocity density required by the native research route.

For \(0<\alpha\le1\), put \(a=\alpha/2=\alpha/(1+\sigma)\) and
\[
 \theta_\alpha(x)
 ={1+\operatorname{sgn}(x)\min(|x|^a,1)\over2},
 \qquad \theta_\alpha(0)=1/2,\qquad F_\alpha=\theta_\alpha(X).
 \tag{LTD2}
\]
The spatial modulus is
\[
 |\theta_\alpha(x)-\theta_\alpha(x')|\le |x-x'|^a .
 \tag{LTD3}
\]
For points with the same sign this follows from concavity of r^a.
For opposite signs, use
\((r^a+s^a)/2\le2^{-a}(r+s)^a\); saturation outside [-1,1]
does not increase the bound.

On the fixed prior,
\[
 |F_\alpha-I|
 =|\theta_\alpha(X)-I|
 ={1-e^{-aY}\over2}\le{\alpha Y\over4}.
\]
Consequently
\[
 E|F_\alpha-I|+E|\theta_\alpha(X)-I|\le C\alpha .
 \tag{LTD4}
\]
These are the same normalized exponent and linear fidelity used by the
fine-face argument. If only a classical decoder is desired, ordinary
positive mollification preserves LTD3 and converges uniformly for each
fixed alpha. This does not impose the original kinetic equation.

## 2. The stable Cauchy copy has logarithmic-tail risk

First use an independent centered Cauchy variable C_b of width b:
\[
 k_b(u)={b\over\pi(b^2+u^2)}.
\]
Let \(O_b=X+C_b\), let p_i be the two colored output densities, and let
\[
 B_C(b)=\int {p_0p_1\over p_0+p_1}.
\]
Write L=log(1/b), with L>=2y_0. Then
\[
 c L^{-\kappa}\le B_C(b)\le C L^{-\kappa}.
 \tag{LTD5}
\]

For the lower bound retain the subpopulation Y>=L, of mass
beta=(y_0/L)^kappa. Its centers satisfy |X|<=b. For every such center x,
\[
 b^2+(u-x)^2\le3(b^2+u^2),
 \qquad k_b(u-x)\ge\tfrac13 k_b(u).
\]
Each color therefore has density at least \(\beta k_b/6\).
Since \(rs/(r+s)\ge\tfrac12\min(r,s)\),
\[
 B_C(b)\ge\beta/12 .
\]

For the upper bound use the sign classifier. Its conditional error is
\[
 P(C_b>e^{-Y})\le C\min(1,be^Y).
\]
On Y<=L/2 the latter is at most Ce^(-L/2); the remaining probability
is at most P(Y>L/2)<=CL^(-kappa). Bayes Brier risk is bounded by the
risk of this binary classifier. This proves the upper bound in LTD5.
All receiving tails are included.

## 3. Comparison with the actual TBC tempered copy

Use the genuine TBC independent velocity noise S with fixed symmetric
Levy measure
\[
 \nu_{\rm temp}(dw)=A_0\langle w\rangle^{-2}\nu_1(dw),
 \qquad \nu_1(dw)=c_1|w|^{-2}dw ,
\]
and its ballistic copy
\[
 W_\tau^{copy}=\int_0^\tau r\,dS_r .
 \tag{LTD6}
\]
The fixed structural constants are those of the TBC floor; their precise
normalization changes only constants below.

The difference between the stable measure \(A_0\nu_1\) and
\(\nu_{\rm temp}\) is a NONNEGATIVE finite measure:
\[
 \rho=\int A_0(1-\langle w\rangle^{-2})\,\nu_1(dw)<\infty .
\]
Near zero the multiplier is O(w^2), and the stable tail is integrable.
Couple the full stable driver to S by adding the independent compound
Poisson driver of that difference. The corresponding ballistic copies
coincide whenever that added driver has no jump before tau. Thus
\[
 \|\mathcal L(W_\tau^{copy})
            -\mathcal L(C_{b_\tau})\|_1\le2\rho\tau,
 \qquad b_\tau=c_*\tau^2,\quad c_*>0 .
 \tag{LTD7}
\]
The stable width follows from
\(\int_0^\tau r\,dr=\tau^2/2\). This is a comparison of complete copy
laws; no jump of the genuine tempered copy is deleted or conditioned away.

Apply the same independent copy channel to the fixed tagged prior.
Its colored output laws have the same total-variation bound.
The Bayes Brier value is the infimum over losses
\((I-\varphi(O))^2\), \(0\le\varphi\le1\), each bounded by one.
It is therefore Lipschitz in this total-variation norm. For the ACTUAL
tempered-copy risk
\[
 B^I(\tau)=
 E\{\operatorname{Var}(I\mid X+W_\tau^{copy})\}
\]
we obtain
\[
 |B^I(\tau)-B_C(c_*\tau^2)|\le C\tau .
 \tag{LTD8}
\]
Since \(\log(1/b_\tau)=2\log(1/\tau)-\log c_*\), LTD5--8 give,
for all sufficiently small tau,
\[
 \boxed{\quad
 c[\log(1/\tau)]^{-\kappa}\le B^I(\tau)
        \le C[\log(1/\tau)]^{-\kappa}.\quad}
 \tag{LTD9}
\]
The exponentially small O(tau) error is absorbed in either bound.
This comparison also follows from CRD's complete tempered/stable copy
comparison; the direct positive compound-Poisson coupling above is enough.

## 4. Native-range integrated fine budgets and a positive coarse face

Choose a fixed sufficiently large z_0 so LTD9 holds at
tau_0=e^(-z_0). Then B^I(tau_0)>0 and
\[
 \int_{z_0}^\infty B^I(e^{-z})\,dz<\infty
 \qquad(\kappa>1).
 \tag{LTD10}
\]
No prior has been changed while varying z.

Let \(u_\alpha=E[F_\alpha\mid X+W_\tau^{copy}]\) and use the same
live-field functional as LFB,
\[
 B^F_\alpha(\tau)=E[u_\alpha(1-u_\alpha)].
\]
Conditional expectation and the 1-Lipschitz property of u(1-u) on [0,1]
give
\[
 |B^F_\alpha(\tau)-B^I(\tau)|\le E|F_\alpha-I|\le C\alpha .
 \tag{LTD11}
\]
Therefore, for every fixed 0<c^*<1+sigma=2,
\[
 \int_{z_0}^{c^*/\alpha} B^F_\alpha(e^{-z})\,dz\le C,
 \qquad
 \liminf_{\alpha\downarrow0}B^F_\alpha(\tau_0)>0 .
 \tag{LTD12}
\]
On this native range one also has the usual pointwise C/z upper bound:
\(z^{-\kappa}+\alpha\le C/z\). At the finest native floor,
the immutable risk is of order alpha^kappa, while the live-field
difference remains O(alpha).

LTD9 is a two-sided risk comparison, NOT a derivative asymptotic.
It does not prove that this genuine-copy experiment obeys
\(dB/d\tau=\kappa B/[\tau\log(1/\tau)]\), nor even the corresponding
one-sided differential inequality. The exact scalar-clock model in GAC
and the genuine-copy diagnostic here must not be conflated.

## 5. Exact scope and failed native premises

The retained information is one fixed latent prior and bit; an independent
genuine TBC copy with every mark; a normalized spatial Holder modulus;
linear spatial and phase fidelity; a finite integrated logarithmic risk
budget; and a strictly positive fixed coarse-copy risk.

There is NO constructed physical process with the full stable base
generator, no genuine positive product velocity birth, no renewal source
history, and no original pointwise kinetic equation with a fixed future
buffer. In particular a static spatial decoder does not satisfy the
original comparison off the latent velocity v=0 merely because its
velocity curvature vanishes.

The prior also violates the native positive-age power-concentration
premise. At the origin,
\[
 P(|X|\le r)
   =\left({y_0\over\log(1/r)}\right)^\kappa
\]
for small r. This is larger than C r^beta for every fixed beta>0 and
every fixed C as r tends to zero. The replicated RFA construction
addresses that different frozen obstruction; no replication is imported
here.

Thus LTD shows what the fine-face data and genuine copy alone permit.
It does not refute the missing actual signed-current estimate or the
authoritative Holder theorem. Any closure still has to use additional
actual transport/source/PDE compatibility.

Exact evidence:
TBC `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc` and its joint audit
`245d8b425bf4f42ea64665345e26e7a88f7c1b00`;
CRD `36c0e1aa2777178d787ba37574583f1f8332a8d8`, audited at
`7c347b92ea58fe498afccdb174c9accefe501430`;
LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`, audited at
`b069a51a5a4a321e86142537291e45ab49590912`.

Written through the functioning GitHub connector. No local computation,
physical-process realization, or target resolution is claimed.
