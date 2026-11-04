# A full-tail entropy deficit from the entire latent-source posterior

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: FHB. The exact target remains unresolved.

FRA's finite factorization can be replaced by the posterior of the ENTIRE latent source for one weaker purpose. A Hilbert-valued Hellinger comparison removes the diagonal mark-label count. Its cost is a Shannon information quantity that grows logarithmically with observation resolution. The resulting entropy coefficient is strictly smaller than the maximal concentration coefficient, but it is not a uniform entropy bound or an absolute-continuity theorem. This distinction is essential: RLO already supplies singular actual velocity occupations for the unrestricted full kernel class.

## FHB1. Actual law and the two-oblique observation

Fix `d`, `0<sigma<2`, and `0<lambda<=Lambda`. Use FRA's isotropic normalization of `nu_sigma`, whose stable symbol is `-|eta|^sigma`. Let an EXISTING conservative actual kinetic law have exact `X'=V`, no continuous velocity martingale part, zero symmetric-truncation drift, and predictable increment-even multiplier

\[
 \lambda\le k_t(\omega,w)\le\Lambda.
                                                               \tag{FHB1}
\]

The multiplier may depend on the entire past. Assume a bounded initial moment of some `0<beta<min(1,sigma)`. All constants below may depend on that moment and the fixed physical horizon `T`.

Choose `0<b_1<1/2`, later fixed structurally, and set `b_2=1`, `a_i=lambda b_i/4`. FRA's convolution observation `P_h`, `0<h<=1`, has symbol

\[
 \widehat P_h(\xi,\eta)=e^{-Q_h(\xi,\eta)},\qquad
 Q_h=\sum_{i=1}^2a_i\int_0^h|\eta-b_i r\xi|^\sigma dr.
                                                               \tag{FHB2}
\]

Write its positive density as `K_h`, put `D_i(h)w=(-b_i h w,w)` and `D_0w=(0,w)`, and define

\[
 p_h(t,z)=E K_h(z-Z_t),\qquad Z_t=(X_t,V_t).
\]

The homogeneous phase-volume exponent is

\[
 Q=d(1+2/\sigma),\qquad
 E(K_h):=\int K_h\log K_h=E(K_1)-Q\log h.                \tag{FHB3}
\]

The equality follows by the exact kinetic dilation of FHB2. It is not an assumption about the regularity of the original law.

## FHB2. One posterior Hilbert vector controls EVERY physical mark

For each fixed physical time `t`, work on its original probability space and define the vector in `L^2(dP)`

\[
 \psi_{h,z}(\omega)=\sqrt{K_h(z-Z_t(\omega))/p_h(t,z)}.
                                                               \tag{FHB4}
\]

It has norm one. It is the square-root density of the latent-source posterior relative to the original latent law. This formulation does not require that the actual control be a function of the current phase or that a finite list of coefficient labels exist.

The effective observed row is

\[
 B_h(t,z,w)=E[k_t(w)\psi_{h,z}^2],\qquad
                   \lambda\le B_h\le\Lambda.
\]

Subtract the midpoint `(lambda+Lambda)/2` inside the expectation. Cauchy--Schwarz and `||psi_z+psi_z'||<=2` give

\[
 \boxed{\quad
 |B_h(t,z',w)-B_h(t,z,w)|^2
 \le(\Lambda-\lambda)^2
           \|\psi_{h,z'}-\psi_{h,z}\|_{L^2(dP)}^2.
 \quad}                                                     \tag{FHB5}
\]

This is simultaneous in all marks. The vector on the right does not depend on the physical mark. Thus it removes the particular diagonal-label obstruction in FRA5.1, at the price of retaining the information of the entire latent source.

For a phase direction `D`, use FRA's density entropy dissipation

\[
 D_D(p)={1\over2}\iint(p'-p)(\log p'-\log p)\nu_\sigma(dw)dz,
\]

and its Hilbert-vector analogue

\[
 Q_D(p,\psi)={1\over2}\iint(p+p')\|\psi'-\psi\|_2^2
                                             \nu_\sigma(dw)dz.
                                                               \tag{FHB6}
\]

Primes denote the shift by `Dw`. The norm-one constraint is uniform and replaces any count of coefficient labels.

## FHB3. The physical entropy inequality and the vector small leg

Convolving the full actual forward law gives the SAME exact commutator as FRA3.4,

\[
 T p_h=L_{B_h-\lambda/2}^*p_h
             +{\lambda\over4}(L_{D_1(h)}+L_{D_2(h)})p_h.
                                                               \tag{FHB7}
\]

No factorization is needed for this identity: convolve each full mark numerator `E[k_t(w)delta_(Z_t)]` and use the two-oblique Fourier commutator on the observation kernel.

FRA2.2's pointwise product inequality, applied to `B_h-lambda/2>=lambda/2`, and FHB5 yield

\[
 \partial_tE(p_h)+c_\lambda
       [D_{D_0}(p_h)+D_{D_1}(p_h)+D_{D_2}(p_h)]
       \le C_\lambda(\Lambda-\lambda)^2Q_{D_0}(p_h,\psi_h).
                                                               \tag{FHB8}
\]

The constants are structural. The physical transport contribution integrates to zero, with the same kinetic cutoff convention as FRA6.

Set `epsilon_b=b_1/(1-b_1)` and `A_b=1/(1-b_1)`. Since
`D_0=A_bD_1-epsilon_bD_2`, apply FRA4's small-leg-first calculation to the Hilbert vector. Its proof uses only the triangle/Cauchy inequality and the uniform bound `||psi'||=||psi||=1`, so it gives

\[
 Q_{D_0}(p,\psi)
 \le4A_b^\sigma Q_{D_1}(p,\psi)
       +2\varepsilon_b^\sigma Q_{D_2}(p,\psi)
       +C\varepsilon_b^\sigma H_{D_2}(p).                  \tag{FHB9}
\]

Here `H_D` is FRA's square-root density energy and `D_D>=4H_D`. Choose `b_1` sufficiently small in terms of the stable interval so the last term, after multiplication by the coefficient in FHB8, is absorbed by the positive `D_2` dissipation. For `lambda=Lambda` the coefficient error is zero and any one fixed small `b_1` is enough.

Writing

\[
 \mathcal D_h(p)=\sum_i a_iD_{D_i(h)}(p),\qquad
 \mathcal Q_h(p,\psi)=\sum_i a_iQ_{D_i(h)}(p,\psi),
\]

the resulting inequality has constants `c_1>0`, `C_1>=0`, independent of `h`, the law, and the number or complexity of mark labels:

\[
 \partial_tE(p_h)+c_1\mathcal D_h(p_h)
                         \le C_1\mathcal Q_h(p_h,\psi_h).
                                                               \tag{FHB10}
\]

One may take `C_1=0` when `lambda=Lambda`.

## FHB4. Exact UNWEIGHTED Shannon payment and its unavoidable size

At fixed physical time define

\[
 \mathcal I_h(t)=E\int K_h(z-Z_t)
                  \log{K_h(z-Z_t)\over p_h(t,z)}\,dz.
                                                               \tag{FHB11}
\]

This is the mutual information between the entire latent source and its independent observation. The observation depends on the latent history only through `Z_t`, so it equals the information between `Z_t` and `Z_t+K_h` even for a path-dependent control. Direct integration gives the exact identity

\[
 \mathcal I_h(t)=E(K_h)-E(p_h(t)).                           \tag{FHB12}
\]

All terms are finite for fixed `h>0`: kernel bounds control the positive entropies and the fixed sub-stable moment controls their negative parts.

Let `Pi_z` be the posterior represented by `psi_z`. For the common auxiliary jump flow, the two-solution Shannon chain rule gives

\[
 -\partial_h\mathcal I_h
 =\sum_i{a_i\over2}\iint
    \{p'\operatorname{KL}(\Pi_{z'}\Vert\Pi_z)
       +p\operatorname{KL}(\Pi_z\Vert\Pi_{z'})\}
                                               \nu_\sigma(dw)dz.
                                                               \tag{FHB13}
\]

The identity can be checked first for a finite latent partition, then by refining partitions and using the monotone relative-entropy limit. Equivalently apply the joint-density entropy chain rule to `K_h(z-Z_t)dP`, whose latent coordinate has no dynamics under the auxiliary flow. Both arguments retain the SAME physical-time latent law while `h` varies.

The elementary inequality `KL(P||Q)>=||sqrt(dP)-sqrt(dQ)||_2^2` implies

\[
 \mathcal Q_h(p_h,\psi_h)\le-\partial_h\mathcal I_h.
                                                               \tag{FHB14}
\]

On the other hand, `-partial_h E(p_h)=D_h(p_h)`. Differentiating FHB12 and using FHB3 gives the exact full-source identity

\[
 \boxed{\quad
 -\partial_h\mathcal I_h(t)={Q\over h}-\mathcal D_h(p_h(t)).
 \quad}                                                     \tag{FHB15}
\]

This is the essential accounting point. The source information is not bounded by a binary entropy or a uniform factorization budget. Its total loss down to resolution `h` can be of order `log(1/h)`.

For comparison, unweighted information loss across any fixed multiplicative pair of noise ages is bounded by the noise entropy increment, hence by `Q log(c)` between `h` and `c h`. This does not make its sum over all scales finite. It also does not imply an `L^p`-WEIGHTED coefficient information estimate. Such a weighted quantity differentiates the changing density weight as well; its extra terms have not been canceled here.

## FHB5. A strict entropy coefficient gain

Integrate FHB10 over the physical interval `[0,T]` and use FHB14--15. Then

\[
 (c_1+C_1)\int_0^T\mathcal D_h(p_h(t))dt
 \le C_1{QT\over h}+[E(p_h(0))-E(p_h(T))]_+.
                                                               \tag{FHB16}
\]

Put

\[
 \theta={C_1\over c_1+C_1}<1.
\]

The incoming kernel bound gives `E(p_h(0))<=C+Q log(1/h)`, including singular initial measures. Stable upper bounds and the initial moment give a uniform lower bound on `E(p_h(t))` for `0<h<=1`, exactly as in FRA6. Thus the last term in FHB16 is integrable in `h` down to zero. Integrating `h` from `h_0` to one, and using the bounded entropy of `p_1`, proves

\[
 \boxed{\quad
 \int_0^T\int p_{h_0}(t,z)\log_+p_{h_0}(t,z)\,dzdt
       \le\theta QT\log(1/h_0)+C_T,
       \qquad0<h_0\le1.
 \quad}                                                     \tag{FHB17}
\]

The same bound with `theta=0` is recovered when `lambda=Lambda`. For a fixed small-leg geometry, the coefficient error tends to zero with `Lambda-lambda`, so the concentration coefficient can also be chosen to tend to zero in the small-contrast regime. No claim of uniform integrability for a positive contrast follows from this statement.

All smooth calculations above extend to the actual law by the same fixed-positive-age kernel bounds and low-density regularization used in FRA6. In this application no factorization sum is needed for the operator bounds: `|k_t(w)|<=Lambda` directly bounds the full mark integral applied to each smoothed test. Work first on `h_0<=h<=1`, truncate logarithms and jump integrals, add a positive smooth reference density, and use the combined kinetic transport commutator rather than an unproved first velocity moment at `sigma<=1`. The positive Dirichlet/KL terms pass by monotone truncation or Fatou. The finite moment and fixed-age kernel bounds pay the actual physical time edges and allow removal of the spatial cutoffs. Finally remove the positive reference and then `h_0`. These operations preserve the full receiving tails and the conservative actual law.

## FHB6. What the estimate does and does not supply

The maximal entropy growth of a point mass under this observation is `Q log(1/h)`. FHB17 improves its coefficient strictly and structurally. It retains the full stable row and does not use a deletion likelihood, a small largest jump, or a finite mark factorization.

It nevertheless allows entropy to diverge as `h -> 0`; even an `o(log(1/h))` divergence can accompany a singular measure. Thus FHB17 does NOT imply an actual phase density, uniform integrability, positive overlap, a common decoder error bound, or the saved Hölder target.

This limitation is consistent with RLO, `../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`, frozen `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`: that source gives actual stable-comparable increment-even laws with singular velocity occupation, even from compact density initial data. Taking their kinetic integral already prevents a generic full-phase absolute-continuity theorem. RLO's stronger outgoing-projection construction does not itself settle the actual spatial-occupation question.

The exact remaining opportunity is a spatial or genuinely binary native cancellation that removes information carried solely by microscopic velocity/source labels while retaining the physical transport contribution. Merely replacing FHB11 by a bounded binary information quantity inside FHB14 is invalid: the physical effective row depends on the entire source posterior, and the missing within-label/cross-current terms must be derived and paid.

## Source provenance

- FRA, `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`, frozen `2f510031b18ab0f23d485fe1b806a6c45185c454`, read completely: product inequality, exact two-oblique flow, small-leg order, and fixed-age entropy justifications.
- WSC, as included and reconstructed in FRA4: the vector extension uses the same proof with Hilbert norms.
- RLO, exact frozen source above, read completely to exclude an overclaim of general phase uniform integrability.

The new result is FHB5--17, in particular the full-source Hilbert comparison and its strictly submaximal UNWEIGHTED Shannon entropy coefficient. Independent audit is requested for these identities and for the weak-law passage.
