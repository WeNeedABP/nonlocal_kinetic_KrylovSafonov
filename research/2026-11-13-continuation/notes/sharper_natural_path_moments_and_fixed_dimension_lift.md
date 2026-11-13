# Sharper natural path moments and an exact fixed-dimension lift

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **NML**, version 2.
Status: **proved auxiliary statements; independent audit requested**.

This note improves GSR's natural velocity moment range from the endpoint
supremum estimate \(p\le d+\sigma\) to the sharp range
\(p<d+2\sigma\), including the supremum over the complete path. It also
records an exact lift of the original target into any fixed larger
dimension. Consequently any prescribed finite number of natural velocity
moments may be arranged before running the dimension-general native
argument. The dimension must remain fixed along the contradiction
sequence. Neither statement supplies a spatial communication estimate or
a sign for HSF's remaining common flux.

## 1. Same original and natural path laws

Use the actual, full, globally extended original family from GSR/NLA,
with increment-even multiplier
\[
 0<\ell\le q(t,x,v,w)\le L<\infty,\qquad
 \nu_d(dw)=|w|^{-d-\sigma}dw,\quad 0<\sigma<2.
 \tag{NML1}
\]
The globally extended family is required here; the raw target only imposes
its coefficient bounds on its prescribed source cylinder. The extension
and the law used by NLA satisfy NML1.

Fix a finite horizon \(H\). Start at a genuine product birth, at its actual
birth time \(s\), with original receiver
\[
 r(v)=c_{d,\sigma}\langle v\rangle^{-m},\qquad
 m=d+\sigma,\qquad g(v)=\varepsilon r(v),\qquad
 a=\int r(v)g(v)\,dv.
 \tag{NML2}
\]
The spatial starting measure, the immutable bit, and the observed birth
time can be arbitrary finite measures, normalized to total mass one for
the displayed probability estimates. All constants below are uniform
in those starting coordinates and measures. The full future is retained,
including the original exit records.

Write \(P\) for this original law and \(P^g\) for the GSR ground-state law
started with the tilted receiver
\[
 \eta(v)=\frac{r(v)g(v)}a
        =c'_{d,\sigma}\langle v\rangle^{-2m}.
 \tag{NML3}
\]
GSR1--3 and GSR10 give, at every elapsed time \(t\le H\),
\[
 Z_t=\frac{dP^g}{dP}\bigg|_{\mathcal F_{s+t}}
     =\frac{g(V_{s+t})}{a}
       \exp\left[-\int_0^t {\cal V}(s+u,Z_{s+u})\,du\right],
 \quad {\cal V}=\frac{L_qg}{g},\quad |{\cal V}|\le C.
 \tag{NML4}
\]
Here \(Z_t\) in the first position denotes the density process; the
\(Z_{s+u}\) inside \({\cal V}\) denotes the kinetic phase, as in GSR.
The density process is a true bounded martingale on this finite
horizon. The cancellation of the initial \(g(V_s)\) is essential.
We do not replace NML3 by an arbitrary incoming velocity distribution.

The natural marked product reset has constant rate \(a\) and receiver
\(\eta\). For the fixed ELAPSED horizon used here, its final count \(N_H\) has
the Poisson marginal with mean \(aH\). If instead the endpoint is a
fixed absolute time, as in NLA, the conditional mean given the birth
\(s\) is \(a(H-s)\), and the required count moments are bounded by
those of a Poisson variable with mean \(aH\). Its dependence on the
rest of the trajectory is retained.

## 2. Original stable maximal estimate

There is a structural \(C_H\) such that, for \(R\ge1\),
\[
 P\left(\sup_{0\le t\le H}|V_{s+t}|\ge R\right)
 \le C_H R^{-\sigma}.
 \tag{NML5}
\]
This statement uses only the upper bound, original increment evenness,
and the receiver tail in NML2. No phase regularity is used.

Here is a direct proof. The initial receiver satisfies
\(P(|V_s|\ge R/2)\le C R^{-\sigma}\). Split the physical jump measure at
\(|w|=R/4\). Its count of larger marks has expectation
\[
 E N^{>R/4}_H
 \le LH\int_{|w|>R/4}\nu_d(dw)\le C H R^{-\sigma}.
 \tag{NML6}
\]
The sum of the remaining marks, with the canonical compensation,
is a square-integrable vector martingale \(M^{(R)}\) with
\[
 E|M^{(R)}_H|^2
 =E\int_0^H\int_{|w|\le R/4}|w|^2q\,\nu_d(dw)\,dt
 \le C H R^{2-\sigma}.
 \tag{NML7}
\]
The drift correction when the truncation radius passes one is zero:
for every symmetric annulus, the integral of \(wq(t,z,w)\) vanishes
by increment evenness. Thus, on the event of no larger physical jump,
the actual velocity equals \(V_s+M^{(R)}\) throughout the prefix.
Doob's \(L^2\) maximal inequality yields
\[
 P\left(\sup_{t\le H}|M^{(R)}_t|\ge R/2\right)
 \le C H R^{-\sigma}.
 \tag{NML8}
\]
Combining the initial tail, NML6, and NML8 proves NML5.
The argument is valid for all \(0<\sigma<2\), including the cases
where the uncompensated small-jump sum has infinite variation.

## 3. Sharp natural path-supremum moment range

Define the actual stopping time
\[
 T_R=\inf\{t\ge0:|V_{s+t}|\ge R\}.
\]
On \(\{T_R\le H\}\), the actual exit receiver, including any overshoot,
satisfies \(g(V_{s+T_R})\le C R^{-m}\). Optional change of measure at
\(T_R\wedge H\), using the bounded density in NML4, gives
\[
 \begin{aligned}
 P^g(T_R\le H)
 &=E_P[Z_{T_R}\,1_{\{T_R\le H\}}]\\
 &\le C_H R^{-m}P(T_R\le H)
 \le C_H R^{-(d+2\sigma)}.
 \end{aligned}
 \tag{NML9}
\]
This is a same-path stopping-time estimate. For a càdlàg path an exact
supremum level need not be attained; use
\(\{\sup_{t\le H}|V_{s+t}|>R\}\subset\{T_R\le H\}\), or let the radius
increase to its desired value. This yields the tail bound needed below.
In particular this is not an application of a density estimate for the
natural transition law.

Integrating the tail gives, for every \(0<p<d+2\sigma\),
\[
 \boxed{\quad
 E^g\left[\sup_{0\le t\le H}|V_{s+t}|^p\right]\le C_{p,H}.
 \quad}
 \tag{NML10}
\]
The exponent threshold is sharp for this fixed product receiver:
NML3 implies
\[
 P^g(|V_s|\ge R)\asymp R^{-(d+2\sigma)}.
 \tag{NML11}
\]
Therefore \(E^g|V_s|^p=\infty\), and hence the path-supremum moment is
infinite, for every \(p\ge d+2\sigma\). No endpoint improvement is
claimed.

For comparison, an endpoint-only proof follows immediately from NML4:
\[
 E^g|V_{s+t}|^p
 \le C E_P\big[|V_{s+t}|^p g(V_{s+t})\big].
 \tag{NML12}
\]
For \(p\le m\) the integrand is bounded, reproducing GSR14. For
\(m<p<m+\sigma\), the original moment of order \(p-m<\sigma\),
which follows from NML5, gives the improvement. The stopped proof
above is stronger because it controls the actual supremum.

The same range permits arbitrary fixed polynomial or exponential
weights of the genuine source count. Precisely, for \(p<d+2\sigma\),
\(k\ge0\), and fixed \(\gamma\ge1\),
\[
 E^g\left[(1+N_H)^k\gamma^{N_H}
          \sup_{t\le H}|V_{s+t}|^p\right]\le C_{p,k,\gamma,H}.
 \tag{NML13}
\]
Choose \(q>1\) such that \(pq<d+2\sigma\), apply Hölder, and use
NML10 together with the finite exponential moments of the Poisson
marginal \(N_H\). This does not assume that \(N_H\) is independent
of the velocity path. All these estimates scale by the total mass
when the initial birth measure is not normalized.

## 4. Exact lift of the target into a fixed larger dimension

Let the original target dimension be \(d\), and choose any fixed
integer \(D>d\), with \(k=D-d\). Decompose full phase variables as
\[
 X=(x,x')\in\mathbb R^d\times\mathbb R^k,\quad
 V=(v,v'),\quad W=(w,w').
\]
Define the positive finite constant
\[
 c_{D,d,\sigma}
 :=\int_{\mathbb R^k}(1+|u|^2)^{-(D+\sigma)/2}\,du.
 \tag{NML14}
\]
Scaling in the \(w'\) integral gives, for every \(w\ne0\),
\[
 \int_{\mathbb R^k}|(w,w')|^{-D-\sigma}\,dw'
 =c_{D,d,\sigma}|w|^{-d-\sigma}.
 \tag{NML15}
\]

Write the original kernel on its source cylinder as
\(q_d(t,x,v,w)|w|^{-d-\sigma}\), with
\(\lambda\le q_d\le\Lambda\) and \(q_d(w)=q_d(-w)\).
Set
\[
 \begin{split}
 f_D(t,X,V)&=f_d(t,x,v),\\
 h_D(t,X,V)&=h_d(t,x,v),\\
 q_D(t,X,V,W)&=
 c_{D,d,\sigma}^{-1}q_d(t,x,v,w),\qquad w\ne0 .
 \end{split}
 \tag{NML16}
\]
On the null slice \(w=0,\ W\ne0\), define \(q_D\) to equal
\(\lambda/c_{D,d,\sigma}\). This makes the multiplier defined at
every nonzero full mark and preserves full-increment evenness.

The \(D\)-dimensional unit source balls project into the corresponding
\(d\)-dimensional unit balls. Thus all required original source
hypotheses apply. On the lifted cylinder,
\[
 \lambda_D:=\lambda/c_{D,d,\sigma}
 \le q_D\le
 \Lambda_D:=\Lambda/c_{D,d,\sigma},\qquad
 q_D(W)=q_D(-W).
 \tag{NML17}
\]
Moreover, \(V\cdot\nabla_X f_D=v\cdot\nabla_x f_d\).
Using the paired form of the principal value operator,
\[
 \begin{aligned}
 L_{q_D}f_D(t,X,V)
 &=\frac12\int_{\mathbb R^D}
      \delta_W^2 f_D(t,X,V)\,q_D(t,X,V,W)\,
      |W|^{-D-\sigma}\,dW\\
 &=\frac12\int_{\mathbb R^d}
      \delta_w^2 f_d(t,x,v)\,q_d(t,x,v,w)\,
      |w|^{-d-\sigma}\,dw\\
 &=L_{q_d}f_d(t,x,v).
 \end{aligned}
 \tag{NML18}
\]
If the classical convention includes local \(C_v^2\), Fubini for the
full paired integrand is immediate from its \(O(|W|^2)\) local bound
and boundedness at large marks. The target does not specify this
regularity convention, so the following argument proves the same
identity using only existence of its stated paired principal value.

At a full cutoff \(|W|>\epsilon\), the integral is absolutely
convergent. Integrating \(w'\) gives the original paired integrand
multiplied by a radial weight \(\chi_\epsilon(|w|)\), where
\[
 \chi_\epsilon(r)=
 \begin{cases}
 1,&r\ge\epsilon,\\
 c_{D,d,\sigma}^{-1}
 \displaystyle\int_{|u|>\sqrt{(\epsilon/r)^2-1}}
       (1+|u|^2)^{-(D+\sigma)/2}\,du,&0<r<\epsilon .
 \end{cases}
 \tag{NML18a}
\]
This weight increases from zero to one. If \(A(r)\) denotes the
convergent original paired integral over \(0<|w|\le r\), interpreted
as an annular limit, then existence of the original principal value
gives \(A(r)\to0\) as \(r\downarrow0\). The extra inner term is
\[
 \int_{(0,\epsilon)}\chi_\epsilon(r)\,dA(r)
 =A(\epsilon)-\int_{(0,\epsilon)}A(r)\,d\chi_\epsilon(r),
 \qquad
 \left|\int_{(0,\epsilon)}\chi_\epsilon\,dA\right|
 \le2\sup_{0<r\le\epsilon}|A(r)|\longrightarrow0.
 \tag{NML18b}
\]
The identity first holds away from zero by ordinary integration by
parts and then passes to zero because \(A(r)\to0\) and
\(0\le\chi_\epsilon\le1\). The weighted integral is also absolutely
convergent for each fixed \(\epsilon\), by the already finite
full-cutoff integral. The part \(|w|>\epsilon\) tends to the original
principal value. This proves NML18 without adding a velocity
regularity convention and without interchanging unpaired principal
values.

Consequently \(f_D\) is a bounded classical solution of the exact
\(D\)-dimensional target equation with forcing \(h_D\) and the fixed
parameters \((D,\sigma,\lambda_D,\Lambda_D)\). Its relevant supremum
norms equal those of \(f_d,h_d\), and restriction to \(x'=v'=0\)
recovers the original solution on the original interior cylinder.
The embedding is isometric for the Euclidean distance used in the
requested Hölder norm.

Therefore any target estimate established in this fixed dimension
\(D\) yields the original \(d\)-dimensional estimate, with constants
allowed to depend on \(D,d,\sigma,\lambda,\Lambda\).
If \(D\) has been chosen as a fixed function of the original structural
parameters and a prescribed fixed exponent \(p\), this dependence is
structural. Equivalently, any original counterexample sequence lifts
to a counterexample sequence in the fixed larger dimension.

## 5. What this permits in the native program

Run the dimension-general normalization, global row extension,
GSM/NLA construction, and natural product source afresh for the lifted
equation. Applying NML10 in dimension \(D\) gives natural path moments
of every order \(p<D+2\sigma\). For any prescribed finite \(p_0\),
choose a fixed \(D>d\) with
\[
 D+2\sigma>p_0.
 \tag{NML19}
\]
Then all moments up to \(p_0\), including the counted versions in
NML13, are available uniformly along the original contradiction
sequence after this exact lift.

This does not change the natural Student exponent to a faster decay
inside a fixed dimension. In dimension \(D\), the same natural choice
\(g_D\asymp\langle V\rangle^{-D-\sigma}\) still has bounded
ground-state potential, uniformly bounded full large-mark rate,
stable-comparable small marks, and the actual constant product reset
from GSR. Those are the dimension-general GSR statements, with their
ordinary fixed-dimensional constants.

Three restrictions are essential.

1. The dimension is fixed before taking the small-defect limit.
   No dimension depending on \(\alpha\), or uniformity as \(D\to\infty\),
   is asserted.
2. The native law is reconstructed in the full lifted phase space.
   Projecting that transformed law onto the original coordinates
   need not produce a Markov law with the original natural row.
   No such projection or posterior identification is used.
3. The lift alone does not preserve an already chosen low-dimensional
   cohort or its posterior. One runs the established native
   construction for the lifted target. Product-birth and copy
   arguments are then interpreted in the full fixed dimension.

In particular, a genuinely useful argument requiring a second,
fourth, or any other fixed finite natural velocity moment need no
longer exclude \(d=1\) or small \(\sigma\). Such moments do not by
themselves furnish conditional covariance coercivity, occupation
density, control of derivatives of the common spatial velocity, or
the missing sign of HSF's common transport current. That mathematical
obligation remains unchanged.

## Exact dependencies and scope

- GSR: natural potential, exact product-birth likelihood, and constant
  reset; blob 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  especially GSR1--10 and GSR14.
- NLA v2: same smooth natural law with the explicit first receiver
  \(r_0=r\); blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- HSF: exact remaining common-flux reduction; blob
  b8ba41dbaba041e45205784d955c6bd6b9aab4ea.
- The exact target is docs/research/TARGET.md, preserved from the
  original launch statement. NML16--18 are a direct calculation from
  that target, not a citation to a stronger regularity theorem.

Version 2 incorporates the independent reviewer's count-horizon and
càdlàg-level clarifications and their cutoff-weight proof NML18a--b,
so the lift does not add an unstated classical regularity convention.

The maximal estimate, stopping-time gain, and dimension lift are
proved in full above. The original Hölder target remains unresolved.
