# Inverse-power native weights absorb a matched small-drop channel

18 November 2026. IPC29 v2. This is an exact local marked comparison on the original population. It gives a second way to handle true small native changes without any threshold receipt. A full coarse-to-fine parameter comparison remains open.

Let \(u\in[0,1]\) be the genuine stopped SBR normalized hinge for one color and one block, so \(du=dM+dK\) and \(K\) is continuous increasing. For \(B>0,p>0\) take
\[
 V(u)=[1+B(1-u)/p]^{-p},\quad
 L(u)=V'(u)/V(u)={B\over1+B(1-u)/p}.
\]
Then \(0<L\le B\) and \(VV''/(V')^2=1+1/p\). Its floor is \(v_{\min}=(1+B/p)^{-p}\). With \(p=B\), for instance, \(v_{\min}=2^{-B}\), while Jensen gives the true own-anchor mean \(E_i V(u)\ge\exp[-B E_i(1-u)]\). The latter follows already from \(\log(1+y)\le y\).

At a physical sender write \(u'=u+\Delta u\) for the real marked receiver, \(a=m/q\in[0,1)\) for the fraction of the true physical even rate subtracted by a deterministic uncounted reference channel, and \(g=G_\mathrm{rec}/G_\mathrm{send}>0\). Suppose
\[
 (p+1)a \le \min\{1,V(u')/V(u)\}.                                   \tag{1}
\]
On the segment between \(u\) and \(u'\), \(V(v)\ge (p+1)a V(u)\) by monotonicity. The function \(\log[V(v)-aV(u)]\) is convex there, since
\[
 [V(v)-aV(u)]V''(v)-V'(v)^2
 = {V'(v)^2\over p}\,[1-(p+1)aV(u)/V(v)]\ge0 .
\]
Its tangent at \(u\) gives the exact lower
\[
 \log{V(u')/V(u)-a\over1-a}
       \ \ge\ {L(u)\Delta u\over1-a}.                              \tag{2}
\]
The compensated physical product of \(G V\) has directed integrand \(qG V(u)[gV(u')/V(u)-1-L(u)\Delta u]\) and favorable drift \(G V'(u)dK\). Subtracting the ordinary matched observer term \(mG V(u)(g-1)\), then applying \(x-1\ge\log x\) and (2), proves
\[
 q[gV(u')/V(u)-1-L(u)\Delta u]-m(g-1)
                 \ge (q-m)\log g.                                 \tag{3}
\]
Every receiving value is its original value, including a jump across the true box. Directional compensations are symmetrically paired as in SNC29. For an original soft cardinality \(C+D V(u)\) with \(C,D\ge0\) the same bound multiplies the whole sender weight, because the \(C\)-part has \((q-m)(g-1)\ge(q-m)\log g\). It applies equally under other nonnegative latent conditioning or before the actual Euler weighting.

A convenient sufficient interface is \(|B\Delta u|\le b\), \(m/q\le e^{-b}/(p+1)\), since \(\log V\) is \(B\)-Lipschitz. At arbitrary receiver increments the sufficient global criterion is \(m/q\le v_{\min}/(p+1)\). In particular the small-drop criterion costs order \(1/B\) when \(p=B\) and \(b\) is fixed, although its global price in this example is \(2^{-B}/(B+1)\). This scalar gain uses the strict logarithmic curvature of \(V\); a mere exponential weight has zero such reserve.

Here is its fixed-cap scale interpretation under an available one-block velocity increment modulus \(|\Delta u|\le C_r |w|^\alpha+\varepsilon_j\) on the required original states and marks, with \(\varepsilon_j\to0\). This is explicitly a modulus hypothesis on the actual stopped feature at the specific source; the smoothness of a single approximation alone does not make \(C_r\) uniform. For \(B\varepsilon_j\le b/2\), radii \(r_B=(b/(2BC_r))^{1/\alpha}\) suffice. On a fixed positive cap \(r=R\alpha\), a local raw same-time Hölder modulus and the corresponding deterministic barrier/cutoff modulus imply this bound on their common covered box. Exterior or previously stopped sources have their declared actual feature and need a separate check if the uniform modulus is asserted globally. At any fixed \(\alpha,r\), \(\log(1/r_B)=O_{\alpha,r}(\log(2+B))\).

For example, to ensure global permission in (1) for every \(|w|>r_B\) from a matched multiplier proportional to \(\exp[-D\log^2(2+|w|/h^{1/\sigma})]\), writing its prefactor as \(m_0>0\), a sufficient uniform criterion is \(D\log^2(2+r_B h^{-1/\sigma})\ge\log[m_0(p+1)/(q_{\rm lo}v_{\min})]\). The factor \(p+1\) matters when \(p\) varies independently of \(B\). With \(p=B\) this requires logarithmic age beyond \(\log(1/r_B)\) by order \(\sqrt B\). The same macroscopic channel can supply the initial fixed-width overlap. Its quantitative coarse lower may then already cost order \(B\), so the coefficient and any unrestricted exterior contribution cannot be discarded. No general endpoint comparison, nor a uniform global stopped modulus on an unspecified extension, follows from (1)–(3).

Inputs: SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306 for the physical stopped submartingale, XDE29 v2 4234bb2df5996d237dbf5afa39ab79056f989475 and review 71df9e8fed2a6d18daea7f15ddf7ca266c6b4d94 for the compensated marked product, and SNC29 v1 2e5129acf719076be7fdfc176b08223a96e9a9eb and review 6024ac0020063ddd195a7fc608b66f30b15c3809 for the soft cardinality experiment. The inverse-power tangent and comparison are derived above.
