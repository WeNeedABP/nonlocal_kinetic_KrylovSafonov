# Bessel positive potential with an exact linear commutator

**Status: new self-checked positive reduction, 2026-10-24; no entropy absorption or Holder theorem.** Proposed by the root worker and computed here. The scope is d=1, `1<sigma<2`, `beta=2-sigma in (0,1)`. The original radial kernel remains arbitrary. This is a variant of the compact-potential route with a particularly simple exact flux.

## BP1 — Positive reference kernel and its stable comparison

Let J_beta be the probability Bessel convolution with Fourier multiplier

\[
 m_\beta(\eta)=(1+\eta^2)^{-\beta/2},
 \qquad b=\beta/2,
 \qquad c_b=\sin(\pi b)/\pi.
\]

The elementary Stieltjes integral for `(1+eta^2)^(-b)` gives its density

\[
 j_\beta(y)=c_b\int_1^\infty
       (q^2-1)^{-b}e^{-q|y|}\,dq.
 \tag{BP1.1}
\]

Indeed `(1+eta^2)^(-b)=c_b int_0^infinity t^(-b)/(1+t+eta^2)dt`; the inverse Fourier kernel of `(q^2+eta^2)^(-1)` is `e^(-q|y|)/(2q)`, and `t=q^2-1` cancels that factor. The density is positive, even and has unit mass, by its multiplier at zero.

Define the reference Levy density away from zero by

\[
 K_\beta(w)=\frac1\beta j_\beta''(w)
 =\frac{c_b}{\beta}\int_1^\infty
      q^2(q^2-1)^{-b}e^{-q|w|}\,dq>0.
 \tag{BP1.2}
\]

It has finite `int min(1,w^2)K_beta(w)dw`. Direct integration of `1-cos(eta w)` against (BP1.2) gives its exponent

\[
 \psi_\beta(\eta)
 =\frac1\beta\eta^2(1+\eta^2)^{-\beta/2}.
 \tag{BP1.3}
\]

Thus the symmetric Markov generator A_beta has exactly the distributional form

\[
 A_\beta=\frac1\beta\partial_v^2J_\beta.
\]

There are numerical constants `0<c0<C0<infinity`, uniform over `0<beta<1`, such that

\[
 c_0|w|^{-1-\sigma}\leq K_\beta(w)
 \leq C_0|w|^{-1-\sigma}\quad(0<|w|\leq1),
 \qquad \int_{|w|>1}K_\beta(w)dw\leq C_0.
 \tag{BP1.4}
\]

Here is a direct uniform check. The factor `c_b/beta` is bounded above and below on `0<beta<1`. On substituting `z=q|w|`, the remaining factor is `|w|^(beta-3)` times

\[
 \int_{|w|}^\infty z^2(z^2-w^2)^{-\beta/2}e^{-z}\,dz.
\]

The integral over z in [2,3] gives a uniform positive lower bound. For the upper bound, on `z>=2|w|` it is bounded by a constant times `z^(2-beta)e^(-z)`. On `|w|<z<2|w|`, use `z^2-w^2>=(|w|)(z-|w|)`; the integral is at most `C |w|^(3-beta)<=C`, since beta/2<1/2. The exterior rate equals

\[
 \frac{2c_b}{\beta}\int_1^\infty
        q(q^2-1)^{-\beta/2}e^{-q}\,dq,
\]

which is uniformly finite by the integrable square-root endpoint bound and exponential tail.

The positive triangular potential of K_beta is exactly j_beta/beta. For a>0,

\[
 \int_a^\infty(r-a)K_\beta(r)dr
 =\frac1\beta j_\beta(a),
 \tag{BP1.5}
\]

by two integrations by parts and exponential decay at infinity. The singular value at zero is interpreted by local integrability, as in PC1.

## BP2 — Compression of the original radial coefficient

Given the original admissible kernel K, change only its increments `|w|>=1`, setting that part equal to `lambda K_beta(w)`. Call the resulting full kernel K_tilde. By BP1.4,

\[
 c_1\lambda K_\beta\leq\widetilde K
 \leq C_1\Lambda K_\beta,
 \tag{BP2.1}
\]

with uniform numerical c1,C1. Its positive collision potential N therefore satisfies

\[
 N=\frac1\beta a g,
 \qquad g=J_\beta\mu,
 \qquad c_1\lambda\leq a\leq C_1\Lambda.
 \tag{BP2.2}
\]

This is a Radon–Nikodym statement for any finite positive law mu, including singular spatial projections and atomic velocity priors. It uses the full triangular comparison, not only a strip lower bound.

For an actual killed cutoff law use precisely the repaired PP3 convention: start strictly inside the comparison box, take tau=min(first exit,T)>0 almost surely, set mu_t=E[1_(t<tau) delta_(Z_t)] and extend it by zero for t>=T. The stopping-state measure includes velocity overshoots and the atom at T from surviving paths; the distributional equation is on t>0 with the initial trace separate. Write its forward equation as

\[
 T\mu=L_{\widetilde K}^*\mu+\mathcal R.
\]

The signed measure R includes the changed large increments and the exit-state measure. For a horizon T and mass at most one,

\[
 \|\mathcal R\|_{\rm TV}
 \leq1+2T\left(\frac{2\Lambda}{\sigma}
              +\lambda\int_{|w|>1}K_\beta(w)dw\right).
 \tag{BP2.3}
\]

The estimate is independent of microscopic cutoff and radial complexity. It follows directly from gain-plus-loss total variation; the exit measure has mass at most one.

## BP3 — An exact linear posterior flux

Let `R=(1-partial_vv)^(-1)` be convolution by the positive probability density `e^(-|v|)/2`. The Bessel multiplier satisfies

\[
 \frac{m_\beta'(\eta)}{m_\beta(\eta)}
 =-\frac{\beta\eta}{1+\eta^2}.
\]

Consequently the velocity-noise flux is exactly

\[
 F=(y j_\beta)*\mu=-\beta\partial_v Rg,
 \qquad H=\beta Rg\geq0,
 \qquad F=-\partial_vH.
 \tag{BP3.1}
\]

Using the same transport commutator as NP3 and BP2.2 gives the exact equation

\[
 \boxed{\quad
 Tg=A_\beta(ag)-\beta\partial_x\partial_v Rg
                  +J_\beta\mathcal R.
 \quad}
 \tag{BP3.2}
\]

Thus the extra term is an explicit **linear** operator on g; it is not an arbitrary unknown spatial drift. Its Fourier symbol is `beta xi eta/(1+eta^2)`, with the sign convention of PC2. The actual physical flux remains a posterior noise mean, so

\[
 \int\frac{|SF|^2}{Sg}\leq\mathbb E Y^2=\beta
 \tag{BP3.3}
\]

for every probability smoothing S. The variance follows from `m_beta(eta)=1-beta eta^2/2+O(eta^4)`.

The Bessel noise is not compactly supported, but for any fixed R0>0 its probability `p0=P(|Y|<=R0)` is positive. Hence for every bounded original velocity interval U and projected set B,

\[
 p_0\,\mu(B\times U)
 \leq g\bigl(B\times(U+[-R_0,R_0])\bigr).
 \tag{BP3.4}
\]

Uniform joint integrability of g on enlarged finite velocity strips would therefore imply the original projected occupation modulus. Bessel smoothing still removes velocity concentrations while retaining exactly the original spatial marginal; it does not ask for the false full joint integrability of mu.

## Remaining obligation

The linearity in BP3.2 may be preferable to the compact-potential posterior form. However its small coefficient beta is not an established absorption estimate. For the triangularly smoothed density p_h, the signed entropy contribution is

\[
 \beta\int_0^T\int_\varepsilon^1\int
       \partial_v(Rp_h)\,\partial_x\log(1+p_h)
       \,dx\,dv\,dh\,dt.
\]

A cutoff-uniform bound or a genuine absorption for this actual-law integral is still needed. BP1–BP3 do not provide it and do not prove a near-local Holder theorem. The scalar collision interface can be matched explicitly to the existing separated-profile entropy proof: add the pure stable generator restricted to |w|>1 to A_beta, and subtract its action on ag as another finite signed measure source. The resulting fixed reference Levy kernel is comparable to the full stable kernel. For |w|>=1, BP1.2 gives K_beta(w)<=C exp(-|w|/2), uniformly in beta, by retaining half the exponential for the q integral; thus its normalized profile is bounded above as well as below. The coefficient is one scalar base field times this fixed increment profile, the one-term case of RF2. The finite source cost is handled as in PP5. This disposes of the reference-kernel interface only, and does not remove the displayed mixed term.
