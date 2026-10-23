# Angularly homogeneous kernels: entropy through cross-scale posterior variance

Post-audit note, 2026-10-23: the independent written review in
`angular_audit.md` found **NO_GAP_FOUND** for AE4–AE5 at frozen source
hash `59115040b6999732677bdb9c48ba2053f3b7d46f`. Its audit version is
`c4560d6a4d86244798ea656d32cccffdffa9fd01`. The proof below is preserved
unchanged; its earlier candidate-status wording records the pre-audit
state. This verdict concerns the radius-independent angular subclass
and the integrated posterior lemma, not the full target.

Version AE2, 2026-10-23. Written and self-checked by `proof_route`. Put
\(\sigma=2s\in(0,2)\). AE1–AE3 passed the independent review recorded in
`angular_audit.md` at its frozen version. AE4–AE5 are a new candidate
proof of uniform spacetime entropy for arbitrary measurable angular
dependence that is independent of jump radius; their audit is pending.
The full target remains unresolved. The unrestricted instantaneous
per-direction comparison fails, but an integrated posterior comparison
uses dissipation across different smoothing scales.

## AE1 — Finite angular partitions

Let \(E_1,\ldots,E_N\) be a measurable, antipodally symmetric partition of
\(\mathbb S^{d-1}\), up to surface measure zero. Suppose
\[
 K(t,x,v,v+w)=a_j(t,x,v)|w|^{-d-\sigma}
 \quad\text{when }w/|w|\in E_j,
 \qquad \lambda\leq a_j\leq\Lambda.
\]
Every **existing** narrowly continuous weak probability solution of the
corresponding forward kinetic equation on all of phase space has a
spacetime density \(\rho\), with
\[
 \int_0^T\!\int(1+\rho)\log(1+\rho)
 \leq C(d,\sigma,\lambda,\Lambda)\,[1+(1+N)T]. \tag{AE1.1}
\]
The initial probability is arbitrary. This is an a-priori theorem, not an
existence statement and not a Hölder estimate. Its constant is not uniform
as the number of angular pieces increases.

### Proof from the audited scalar mechanism

Write \(\nu(dw)=|w|^{-d-\sigma}dw\), and let \(A_j\) be the symmetric
vertical jump generator with Lévy measure
\(1_{E_j}(w/|w|)\nu(dw)\). Thus \(\sum_jA_j=A_0\), where \(A_0\) is the
isotropic generator of `scalar_entropy.md`. Use exactly that note's
triangular smoothing \(S_h\), with \(c=\lambda/2\), and its positive
generators \(M_h,B_h\). Set
\[
 p_h=S_h\mu_t,\qquad
 Q_{j,h}=S_h[(a_j-c)\mu_t],\qquad b_{j,h}=Q_{j,h}/p_h.
\]
Each \(b_{j,h}\) lies in \([m,M]\), where \(m=\lambda/2\) and
\(M=\Lambda-\lambda/2\). The same commutator gives exactly
\[
 (\partial_t+v\cdot\nabla_x)p_h
 =\sum_{j=1}^NA_j(Q_{j,h})+M_hp_h. \tag{AE1.2}
\]
All weak-test, characteristic chain-rule, and integrability justifications
in Sections 2–3 of `scalar_entropy.md` apply term by term. Finiteness of
\(N\) is used here; the measures of the individual angular sets need not
be bounded below.

Use the same \(\mathscr H,E_J,F_J\) as that note, and put
\[
 N_j(p,b)=\iint\min(p(z),p(z+L_0w))
       |b(z+L_0w)-b(z)|^2\,1_{E_j}(w/|w|)\nu(dw)\,dz.
\]
The scalar pair inequality, applied separately to the \(N\) generators,
yields
\[
 \partial_t\mathscr H(p_h)+\frac m2E_{A_0}(p_h)+E_{M_h}(p_h)
 \leq\frac1{4m}\sum_{j=1}^NN_j(p_h,b_{j,h}). \tag{AE1.3}
\]
Since each restricted Lévy measure is at most \(\nu\), the audited
minimum-weight path inequality gives
\[
 N_j(p_h,b_{j,h})\leq N_0(p_h,b_{j,h})
 \leq\frac{2^{\sigma+5}}cF_{B_h}(p_h,b_{j,h}). \tag{AE1.4}
\]
For each \(j\), both \(Q_{j,h}\) and \(p_h\) evolve by the same auxiliary
generator \(B_h\). Consequently the regularized variance proof gives
\[
 \int_\epsilon^1F_{B_h}(p_h,b_{j,h})\,dh
 \leq\int p_\epsilon b_{j,\epsilon}^2-\int p_1b_{j,1}^2
 \leq M^2-m^2. \tag{AE1.5}
\]
Also \(-\partial_h\mathscr H(p_h)=E_{B_h}(p_h)\leq E_{M_h}(p_h)\).
Integrating (AE1.3) over the same \((t,h)\) rectangle as in SE1, then
using (AE1.4)–(AE1.5), proves
\[
 \int_0^T\mathscr H(p_\epsilon(t))dt
 \leq\int_\epsilon^1\mathscr H(p_h(0))dh
       +\int_0^T\mathscr H(p_1(t))dt
       +\frac{2^{\sigma+5}}{4mc}N(M^2-m^2)T.
\]
The first two terms have the same universal bounds as in SE1, because
\(\|g_h\|_\infty\leq C h^{-d(1+2/\sigma)}\). The same approximate-identity
and convex lower-semicontinuity argument proves (AE1.1).

The proof actually works for any finite symmetric measurable partition
of increment space, since it only uses \(0\leq\nu_j\leq\nu\) and
\(\sum_j\nu_j=\nu\). Thus it also covers finitely many radial shells,
with a bound proportional to their number. This is consistent with the
linear-growth entropy obstruction from many shells.

## AE2 — A valid directional-to-isotropic vertical comparison

Fix \(\theta\in\mathbb S^{d-1}\), and define the one-sided radial energy
\[
 N_\theta(p,b)=\int_0^\infty\!\int
 \min(p(z),p(z+L_0(r\theta)))
 |b(z+L_0(r\theta))-b(z)|^2\,dz\,\frac{dr}{r^{1+\sigma}}.
\]
For arbitrary nonnegative \(p\) and measurable \(b\),
\[
 N_\theta(p,b)\leq C(d,\sigma)F_{A_0}(p,b), \tag{AE2.1}
\]
with extended nonnegative integrals allowed and a constant independent
of \(\theta\).

Indeed, average the two-edge path
\(r\theta=q+(r\theta-q)\) over
\(q\in B(r\theta/2,r/8)\), using normalized Lebesgue measure. The
endpoint-minimum inequality gives
\[
 \min(p_0,p_2)|b_2-b_0|^2
 \leq2p_0|b_1-b_0|^2+2p_2|b_2-b_1|^2.
\]
After integration in \(z\), translate the second endpoint to the origin
of its edge. Each resulting increment has length between \(3r/8\) and
\(5r/8\). Its density after integration in \(r\) is at most
\[
 C\int_{8|q|/5}^{8|q|/3}r^{-d-1-\sigma}dr
 \leq C|q|^{-d-\sigma}.
\]
Tonelli proves (AE2.1). No comparison of shifted densities is used.

However (AE2.1) produces the **ordinary** weighted energy \(F_{A_0}\).
The scalar shear-path estimate controls the **minimum-weight** energy
\(N_0\) by \(F_{B_h}\). These statements cannot be composed by replacing
\(F_{A_0}\) with \(N_0\).

## AE3 — Why a uniform per-direction shear comparison fails

For \(d\geq2\), fixed \(h,c>0\), and any \(\theta\), there is no finite
constant \(C\) such that
\[
 N_\theta(p,b)\leq C F_{B_h}(p,b) \tag{AE3.1}
\]
holds for every smooth positive probability density \(p\) and smooth
\(0\leq b\leq1\). This claim concerns arbitrary \(p,b\); it does not
assert failure when \(p,b\) are the special posterior family in SE1.

### The one-jump image separates two initial labels

Rotate so \(\theta=e_1\). Let \(I_0,I_1\) be disjoint compact intervals
of the first velocity coordinate, separated by a positive distance.
Let \(\mu_i\) be smooth probability densities along the phase-space
segments
\[
 S_i=\{(x,v):x=0,\ v=a e_1,\ a\in I_i\}.
\]
A jump of \(B_h\) from \((0,a e_1)\), with shear time \(r\in(0,h)\)
and increment \(w\), lands at
\[
 (x,v)=(-rw,a e_1+w). \tag{AE3.2}
\]
Write transverse components with a subscript \(\perp\). Outside the
Lebesgue-null increment set \(w_\perp=0\), the landing point determines
the shear time and initial label exactly:
\[
 r=-\frac{x_\perp\cdot v_\perp}{|v_\perp|^2},
 \qquad a=v_1+x_1/r. \tag{AE3.3}
\]
Consequently the landing measures from \(\mu_0\) and \(\mu_1\) are
mutually singular. Their restrictions away from neighborhoods of their
own initial segments are finite Radon measures: a landing distance at
least \(\delta\) requires
\(|w|\geq\delta/\sqrt{1+h^2}\). The landing measure from \(S_i\)
assigns mass zero to \(S_{1-i}\). Its mass in the \(\delta\)-neighborhood
of that opposite segment therefore tends to zero as \(\delta\downarrow0\);
the initial segment separation makes this a finite-measure assertion.

It follows that for every \(\eta>0\) there exists a smooth function
\(0\leq b\leq1\), equal to \(i\) on a neighborhood of \(S_i\), such that
\[
 \int\mu_i(dz)\int|b(z+\ell)-i|^2\nu_{B_h}(d\ell)<\eta
 \quad(i=0,1). \tag{AE3.4}
\]
For clarity, this approximation can be made with compact sets. First
choose disjoint segment neighborhoods whose cross-landing masses are
less than \(\eta\). Jumps too short to leave the corresponding smaller
neighborhood have zero cost when the function is fixed to its initial
label there. The remaining landing measures are finite. Mutual
singularity and inner regularity give two disjoint compact sets carrying
all but \(\eta\) of their respective remaining masses, after discarding
the opposite prescribed neighborhood. A smooth separator is fixed to
the correct labels on those compact sets and the initial smaller
neighborhoods. Boundedness of the separator gives (AE3.4), with an
inessential fixed multiple of \(\eta\). Relabel \(\eta\) to absorb it.

### Smooth densities preserve a positive directional cost

Choose \(I_1=I_0+a_*\), and take longitudinal densities
\(\chi_1(u)=\chi_0(u-a_*)\), each positive on a smaller interval. Let
\(\zeta_\delta\) be a smooth probability density supported in a
\(\delta\)-neighborhood of zero in the variables \((x,v_\perp)\), and put
\[
 p_\delta(x,u,v_\perp)
 =\tfrac12[\chi_0(u)+\chi_1(u)]\zeta_\delta(x,v_\perp).
\]
For the fixed separator \(b\) in (AE3.4), and sufficiently small
\(\delta\), it has exactly the two prescribed values on the support
components of \(p_\delta\). Integrating \(u\) in fixed smaller intervals
and radial displacements in a fixed interval around \(a_*\) gives
\[
 N_{e_1}(p_\delta,b)\geq c_*>0, \tag{AE3.5}
\]
where \(c_*\) is independent of \(\eta,\delta\). The common transverse
factor integrates to one, and both longitudinal factors have a fixed
positive lower bound on the chosen subintervals.

For each fixed smooth bounded separator with bounded derivatives, the
function
\(z\mapsto\int|b(z+\ell)-b(z)|^2\nu_{B_h}(d\ell)\)
is bounded and continuous, by domination with \(C\min(|w|^2,1)\).
Therefore
\[
 F_{B_h}(p_\delta,b)\longrightarrow
 F_{B_h}((\mu_0+\mu_1)/2,b)<\eta. \tag{AE3.6}
\]
Adding an arbitrarily small smooth strictly positive probability density
to \(p_\delta\), and renormalizing, preserves (AE3.5) with a fixed
smaller lower bound and changes (AE3.6) arbitrarily little. Since
\(\eta\) is arbitrary, (AE3.1) fails.

The elementary algebra reflects the same issue: two sheared increments
adding to \((0,r\theta)\) necessarily have parallel velocity components.
Three sheared edges can randomize direction, but the endpoint-minimum
inequality no longer pays for an interior edge where both endpoint
densities may be small. The construction above makes this defect
quantitative without relying solely on dimension counting.

## AE4 — Integrated directional posterior energy

Let \(\mu\) be any probability measure on phase space, let \(0\leq m\leq a\leq M\),
and for every \(h>0\) set
\[
 p_h=S_h\mu,\qquad Q_h=S_h(a\mu),\qquad b_h=Q_h/p_h,
 \qquad R_h=\int p_hb_h^2.
\]
The auxiliary smoothing is defined for every positive \(h\), including
\(h>1\). Its variance is nonincreasing and satisfies
\(m^2\leq R_h\leq M^2\). Then, uniformly over \(\theta\),
\[
 \int_0^1N_\theta(p_h,b_h)\,dh
 \leq C(d,\sigma,c)(M^2-m^2). \tag{AE4.1}
\]
The proof uses the range assumption only through the variance bounds.

### Short jumps: local density ratios restore the weighted comparison

The triangular smoother has the global ratio estimate
\[
 g_h(z+(0,u))\leq \exp(C|u|h^{-1/\sigma})g_h(z). \tag{AE4.2}
\]
This follows from the constant-reference logarithmic gradient theorem
of Hou–Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
[Theorem 1.1 and Remark 1.3](https://arxiv.org/html/2410.18614v2), as
checked in `source_checks.md`, N13. Precisely, the triangular Lévy
exponent contains
\((c/2)\int_0^{h/2}\psi_r\,dr\); the remaining exponent is nonnegative.
The extracted constant kinetic density has
\(|\nabla_v k_h|\leq Ch^{-1/\sigma}k_h\), and convolution with the
remaining probability preserves that inequality. Integrating along a
vertical segment proves (AE4.2). Convolution with \(\mu\) gives the same
ratio for \(p_h\). Only a constant reference kernel is used from this
source; no variable-coefficient heat-kernel assertion is invoked.

Apply the proof of AE2 with the radial integral restricted to
\(0<r\leq h^{1/\sigma}\). Its random intermediate increments have length
at most \(5h^{1/\sigma}/8\). Thus
\[
 N_\theta^{\rm short}(p_h,b_h)
 \leq C\int_{|w|\leq h^{1/\sigma}}\!\int
       p_h(z)|b_h(z+L_0w)-b_h(z)|^2\,dz\,\nu(dw).
\]
On these increments, (AE4.2) implies
\(p_h(z)\leq C\min(p_h(z),p_h(z+L_0w))\). Therefore the scalar shear-path
comparison SE11 gives
\[
 N_\theta^{\rm short}(p_h,b_h)\leq C N_0(p_h,b_h)
 \leq C F_{B_h}(p_h,b_h). \tag{AE4.3}
\]
Its integral over \(0<h<1\) is at most \(C(M^2-m^2)\), by the audited
variance-dissipation identity.

### A common-observation variance inequality

Suppose \(q\) is any probability density, \(\widetilde p=q*p\),
\(\widetilde Q=q*(pb)\), and \(\widetilde b=\widetilde Q/\widetilde p\).
For a displacement \(u\), put
\[
 \alpha_q(u)=\int\min(q(w),q(w-u))dw,
 \qquad
 D_u(p,b)=\int\min(p(z),p(z+u))|b(z+u)-b(z)|^2dz.
\]
Then
\[
 \alpha_q(u)D_u(p,b)
 \leq4\left[\int pb^2-\int\widetilde p\widetilde b^2\right].
 \tag{AE4.4}
\]
Indeed, insert \(\widetilde b(z+w)\) between \(b(z)\) and \(b(z+u)\),
bound the square by twice the two squares, and integrate against
\(\min(p(z),p(z+u))\min(q(w),q(w-u))\,dz\,dw\).
The first term is at most twice
\[
 \iint p(z)q(w)|b(z)-\widetilde b(z+w)|^2\,dz\,dw
 =\int pb^2-\int\widetilde p\widetilde b^2.
\]
For the second term change variables \(z'=z+u,w'=w-u\); the same
bound applies. This proves (AE4.4) directly for bounded labels by
Tonelli and the elementary conditional-variance identity.

### Uniform overlap for a sufficiently larger smoothing scale

If \(\ell>h\), then \(S_\ell=S_h*Q_{h,\ell}\) for a probability
convolution kernel. Indeed \(\Phi_\ell-\Phi_h\) is a Lévy exponent:
its shear-time weight on \([0,h]\) is
\(cr(1/h-1/\ell)\), and on \((h,\ell]\) it is \(c(1-r/\ell)\).
For \(\ell\geq4h\), this exponent contains
\[
 \frac c2\int_{\ell/4}^{\ell/2}\psi_r\,dr. \tag{AE4.5}
\]
That component has a strictly positive continuous density \(k_\ell\):
it is a sheared constant kinetic stable law. After the kinetic dilation
\((x,v)\mapsto(\ell^{-1-1/\sigma}x,\ell^{-1/\sigma}v)\), its density is
one fixed strictly positive continuous probability density \(k_*\).
The remaining Lévy exponent contributes a probability convolution, so
\(Q_{h,\ell}\) has a density \(q_{h,\ell}=k_\ell*\pi_{h,\ell}\).

For each fixed \(D<\infty\), positivity and continuity on a fixed ball
give
\[
 \inf_{|u|\leq D\ell^{1/\sigma}}
 \int\min(k_\ell(w),k_\ell(w-(0,u)))dw>0, \tag{AE4.6}
\]
with a constant independent of \(h,\ell\). Convolution can only increase
this overlap: pointwise concavity of the minimum, followed by integration,
shows \(\alpha_{k*\pi}(u)\geq\alpha_k(u)\). Thus (AE4.6) holds for
\(q_{h,\ell}\) too. No comparison of the unbounded tails of two shifted
densities is needed for this step.

### Long jumps: dyadic scales and logarithmic telescoping

For \(k=0,1,\ldots\), consider
\[
 2^kh^{1/\sigma}\leq r<2^{k+1}h^{1/\sigma},
 \qquad \ell_k=4\,2^{k\sigma}h.
\]
Then \(\ell_k\geq4h\), and
\(r\leq2\,4^{-1/\sigma}\ell_k^{1/\sigma}\). Hence (AE4.6) gives one
positive overlap constant for every such \(h,k,r,\theta\). Applying
(AE4.4) to the auxiliary transition from \(h\) to \(\ell_k\) yields
\[
 N_\theta^{\rm long}(p_h,b_h)
 \leq\frac C h\sum_{k=0}^\infty2^{-k\sigma}
          (R_h-R_{4\,2^{k\sigma}h}). \tag{AE4.7}
\]
All summands are nonnegative. For every \(A\geq1\) and \(\epsilon>0\),
changing variables in the second integral gives
\[
 \int_\epsilon^1(R_h-R_{Ah})\frac{dh}{h}
 =\int_\epsilon^{A\epsilon}R_h\frac{dh}{h}
       -\int_1^A R_h\frac{dh}{h}
 \leq(M^2-m^2)\log A. \tag{AE4.8}
\]
This identity remains valid when the two endpoint intervals overlap.
Letting \(\epsilon\downarrow0\), then using Tonelli in (AE4.7), bounds
the long-jump contribution by
\[
 C(M^2-m^2)\sum_{k=0}^\infty
 2^{-k\sigma}(\log4+k\sigma\log2)<\infty.
\]
Together with (AE4.3), this proves (AE4.1). The argument does not claim an
instantaneous bound of the long-jump energy by \(F_{B_h}\), so it is
compatible with AE3.

## AE5 — Entropy for arbitrary angular dependence independent of radius

Let
\[
 K(t,x,v,v+w)=a(t,x,v,w/|w|)|w|^{-d-\sigma},
 \quad a(t,x,v,\theta)=a(t,x,v,-\theta),
 \quad \lambda\leq a\leq\Lambda,
\]
where \(a\) is measurable with no regularity in its base or angular
variables. Every **existing** narrowly continuous weak forward
probability solution on all of phase space has a spacetime density
\(\rho\) satisfying
\[
 \int_0^T\!\int(1+\rho)\log(1+\rho)
 \leq C(d,\sigma,\lambda,\Lambda)(1+T). \tag{AE5.1}
\]
The initial probability measure is arbitrary. This is a candidate
auxiliary a-priori theorem; its written proof is subject to independent
audit. It is not a theorem for the full target kernel class.

To prove it, define the directional generator
\[
 A_\theta\varphi=\frac12\int_0^\infty
 [\varphi(z+L_0(r\theta))+\varphi(z-L_0(r\theta))-2\varphi(z)]
 \frac{dr}{r^{1+\sigma}}.
\]
Then \(A_0=\int_{\mathbb S^{d-1}}A_\theta\,d\theta\). At each physical
time use \(p_h=S_h\mu_t\) and
\[
 Q_{\theta,h}=S_h[(a(\cdot,\theta)-c)\mu_t],\qquad
 b_{\theta,h}=Q_{\theta,h}/p_h\in[m,M].
\]
Joint measurability follows from the measurable convolution formulas.
The same isotropic commutator now reads
\[
 (\partial_t+v\cdot\nabla_x)p_h
 =\int_{\mathbb S^{d-1}}A_\theta Q_{\theta,h}\,d\theta+M_hp_h.
\]
For fixed \(h>0\), the \(L^1\) norm of \(A_\theta Q_{\theta,h}\) is
bounded uniformly in \(\theta\): split radial increments at one, and
use the \(L^1\) second velocity derivatives and the \(L^1\) norm of
\(Q_{\theta,h}\), bounded by the corresponding norms of \(g_h\) times
\(M\). The sphere has finite measure. Thus the weak commutator extension,
characteristics chain rule, and all entropy integrations from SE1 remain
valid, with Fubini justified by these bounds.

The scalar pair inequality, integrated in \(\theta\), gives
\[
 \partial_t\mathscr H(p_h)+\frac m2E_{A_0}(p_h)+E_{M_h}(p_h)
 \leq\frac1{4m}\int_{\mathbb S^{d-1}}
             N_\theta(p_h,b_{\theta,h})\,d\theta. \tag{AE5.2}
\]
The normalization agrees with AE2: the symmetric directional Lévy
measure assigns half weight to each sign, and the two integrated
minimum-weight costs agree by translation.

For each fixed physical time and each \(\theta\), AE4 applies to the
single bounded label \(a(\cdot,\theta)-c\). It follows that the integral
of the right side of (AE5.2) over \(0<h<1\) is bounded by a universal
constant, independently of the physical law and the angular coefficient.
Integrating also over \(0<t<T\) gives a bound \(CT\). Combine this with
\(-\partial_h\mathscr H(p_h)=E_{B_h}(p_h)\leq E_{M_h}(p_h)\), and repeat
the SE1 rectangle integration. The initial smoothed entropy is integrable
in \(h\), the \(h=1\) entropy is uniformly bounded, and the terminal
entropy is nonnegative. Hence
\(\int_0^T\mathscr H(p_\epsilon(t))dt\leq C(1+T)\) uniformly in
\(\epsilon\). The same approximate-identity and lower-semicontinuity
argument proves (AE5.1).

The radius-independent hypothesis is used exactly when one bounded
posterior label \(b_{\theta,h}\), and hence one monotone variance
\(R_{\theta,h}\), serves all radial increments in the dyadic sum.
The full target allows a different label at every radius. The previously
proved radial-shell obstruction prevents replacing that family by the
single variance used here.
