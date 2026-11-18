# Independent review of sharp coarse copy clocks

Reviewed on 18 November 2026. The source is SCC29 v1, Git blob
**a437bbd89bfd1b950b2842114a84ee84b8bbbb11**. Verdict
**NO_GAP_FOUND** for the instantaneous lower examples in (1), for each
fixed \(0<b<1/2\) and strict scalar contrast \(\lambda<\Lambda\).
Together with OPS29 these examples determine the copy dependence of
the general coarse Shannon current, including its critical logarithm.
[Frozen candidate](../notes/native_sharp_coarse_copy_clocks.md)

## Kernel bound and receiving tubes

I checked the zero-order upper bound in Hou–Zhang Theorem 1.1 against
the symbol of each of FRA's independent auxiliary noise factors. At
unit time the fixed positive \(b_j\) amounts to reflection and constant
scaling of \(x\). The angular factor in the published profile is at
most one for \(d+\sigma>1\), so each density satisfies
\(\sup_x K_j(x,v)\le C_b(1+|v|)^{-d-\sigma-1}\).
This use of the first-family estimate permits dependence on the fixed
small leg. [Primary theorem, (1.12) and (1.14)](https://arxiv.org/html/2410.18614v2)

Write the observed variable as the sum of these two factors and the
extra independent stable increments of times \(r,c_b t\). A large
velocity in either extra increment costs \(CtR^{-\sigma}\) by the
large-jump count and the truncated martingale second moment. If both
extra velocities have size at most \(R/4\), reaching the tube forces
one original factor to have velocity above \(R/4\). Condition on the
other three summands. The translated tube has phase volume
\(C_A R^d\) and the specified factor has density at most
\(C_bR^{-d-\sigma-1}\) on its large-velocity portion. Taking the
union proves the first bound in (2) across all dyadic tubes.

For the vertical generator, the paired small marks contribute at least
\(-Cp_{r,t}\) by relative second derivatives. The large-mark outgoing
term has the same lower bound. Every source in
\(\{|x|,|v|<A/2\}\) reaches \(E_R\) with, for example, all
\(5R/4<|w|<7R/4\) once \(R>2A\). This gives a genuine incoming
mass at least \(cR^{-\sigma}\), uniformly at small times by positive
central mass. The errors cost at most
\(C(R^{-1}+t)R^{-\sigma}\). Selecting \(R_0\) and then the positive
time ceiling proves the generator bound. The conditional receiver
estimate allows any \(\sigma\in(0,2)\).

At the unit floor \(K\in W^{2,1}\). The paired core and the finite
outer rate bound the \(L^1\) norm of \(L_D f\) by
\(C(\|\nabla^2 f\|_1+\|f\|_1)\) for either fixed injection used here.
Approximation in this norm justifies the stable semigroup derivative in
\(r\), including at zero from the right. Integrating it between
\((a_0-\lambda/2)t\) and \((a_1-\lambda/2)t\) gives (3).

## Separation at the three copy scales

Writing \(m_{i,R}=p_i(t)(E_R)\), the Hellinger square on every tube
is bounded below by
\((m_{1,R}-m_{0,R})^2/(\sqrt{m_{1,R}}+\sqrt{m_{0,R}})^2\).
When \(R\le t^{-1}\) its denominator is at most
\(CR^{-1-\sigma}\) and its numerator is at least
\(c t^2R^{-2\sigma}\). The tubes are disjoint apart from boundaries
of zero output mass. The dyadic sum of \(t^2R^{1-\sigma}\) is
bounded below by \(ct^{1+\sigma}\) for \(\sigma<1\), by
\(ct^2\log(1/t)\) for \(\sigma=1\), and by \(ct^2\) for
\(\sigma>1\). In particular, at the critical
\(t_k=(k\log k)^{-1/2}\), \(k t_k^2\log(1/t_k)\ge1/2\).

The affinity under the two conditional product laws is \(F(t)^k\).
Consequently the product total variation, measured as half the
\(L^1\) difference, is bounded below at \(t_k\) by a positive
constant in all three cases. Pinsker's inequality against the equal
mixture then gives mutual information at least one half this squared
distance. The entropy starts at \(\log2\). Its drop by a fixed amount
gives a point before its first half-drop with derivative at most
\(-c/t_k\) and with entropy still at least a fixed positive constant.
For the required absolute continuity, apply the bounded-gradient
homogeneous Shannon approximations to \(\pi_i\prod p_i(t)\).
Their derivatives are dominated by a constant plus the corresponding
posterior loss. OPS29 gives a score moment of order \(p>1\) uniformly
in the auxiliary parameter, and the loss has exponential moment two.
This proves the integrated variation formula on each fixed-\(k\)
interval. The derivative there is the sum of the actual constant-row
vertical contribution and the common \(c_bL_{D_b}\) contribution.

## Realization by one physical row

For fixed \(k\) and the resulting parameter \(\tau_k\), approximate
the two latent source laws weakly by probabilities on disjoint finite
sets. Arbitrarily small perturbations of the finitely many locations
preserve weak convergence. A smooth function equal to \(a_0\) off a
compact set and equal to \(a_1\) at each color-one atom is obtained
using disjoint smooth bumps around those atoms avoiding the color-zero
atoms. Its range is \([a_0,a_1]\). Thus \(q_n\nu_i^n=a_i\nu_i^n\)
at the initial time for the one physical row. The OPS generator
difference has the required two terms with their exact signs at those
initial measures.

For the passage of this **full** current, the kernels
\(K,L_{D_0}K,L_{D_b}K\) are bounded and uniformly continuous. The
stable generator bounds for derivatives follow by splitting small and
large marks using the bounded third derivatives of \(K\). Convolving
against the approximating probabilities gives locally uniform
convergence of densities and both score numerators. On a compact
product set positivity of the limiting densities bounds the posterior
logs and the normalized scores. To remove the compact, use
\[
 \mathbb E\!\left[\ell\,\left|\sum_j r_I(Y_j)\right|1_E\right]
 \le \|\ell\|_q\left\|\sum_jr_I(Y_j)\right\|_p
          \mathbb P(E)^{1-1/p-1/q}.
\]
Take \(1<p<\min(2,1+\sigma)\) and \(q>p/(p-1)\).
The two norms are bounded uniformly in \(n\) at this fixed \(k\) by
the loss exponential moment and OPS29. The output probabilities are
tight. The same estimate with just \(\ell\) proves entropy convergence.
One finite \(n(k)\) therefore preserves strict margins for both the
coarse face and the adverse derivative. The support and derivatives of
the chosen scalar coefficient may vary with \(k\).

For this single smooth row let the velocity equation have noise
coefficient \(q_n^{1/\sigma}\) and integrate its velocity in position.
The coefficient is bounded and globally Lipschitz for the selected
\(n\). The compensated small-jump equation has the usual Lipschitz
\(L^2\) construction, and finitely many large jumps can be interlaced
on each finite interval. Stable scaling transforms the Lévy measure
to \(q_n(z)\nu(dw)\). The annular truncation correction vanishes by
symmetry. Both conditional laws use this same dynamics from their
respective true initial supports.

Finally the marginals and their \(q_n\)-weighted versions are weakly
continuous at the initial time by stochastic continuity and bounded
continuity of \(q_n\). Along \(h=1-s\) the scaled kernels obey
\[
 L_{D_c(h)}K_h(y)=h^{-1}(\det S_h)^{-1}
                    (L_{D_c(1)}K)(S_h^{-1}y).
\]
The density and generator convolutions therefore converge locally
uniformly as \((s,h)\to(0,1)\). The same compact-tail argument above
gives continuity of the integrated current in this neighborhood. The
positive-floor distributional identity can be integrated on parallel
characteristics, then continued to the particular line through \((0,1)\).
Its endpoint right derivative equals the computed initial current.

The result uses fixed contrast, a fixed small leg, a balanced original
bit and a snapshot for each \(k\). The positive-duration native
near-bit history and the unrestricted Hölder estimate remain open.

## Source checks

| Input | Source blob | Matching review blob |
| --- | --- | --- |
| OPS29 v1 | 53242a36cc8cf336b341b725b19e46f8c4b34c29 | 8b87ed01450ebd1e74f601ba000b6eea0d987735 |
| BRC28 v1 | ea7e5c9007b96aa5216c747a94e20e286222abe1 | 91800df81c7a70cc0e01a22c98bc671728cacfcf |
| SKR28 v2 | d6d1362764f835a282ded962c6af64925e17fe31 | 56258fd69c709bc7d1b853f78785479807c8a7a4 |
| FRA3.1–3.4 and fixed-floor chain rule | 2f510031b18ab0f23d485fe1b806a6c45185c454 | Use points checked above |
