# A triangular-kernel sector bound and a midpoint stable copy

**Identifier:** TIS26. **Version:** 1, frozen for independent audit.
**Date:** 2026-11-17. **Status:** auxiliary full-tail relative-information
estimate for an existing original common-row law; no target closure.

## 1. Statement and relation to ISC

Use the original-law, bounded-birth-label setting of ISC26 v2,
`fourier_increment_weighted_common_information_sector_and_reverse_age_source.md`,
blob `ab9184e622f2b62cfdedd174beec4cf1219866db`. Thus the existing kinetic
law has `X'=V`, its original row is increment-even and lies in
`[lambda,Lambda]`, and `0 <= F <= L` is measurable at birth, or the
same row martingale problem is explicitly assumed in the filtration
enlarged by F. The observation is only

\[
 O=X_t+\tau V_t+W_\tau,\qquad
 m=\mathbb E K,\quad n=\mathbb E(FK),\quad u=n/m,
\]
\[
 P_\gamma=\int m u^\gamma,
 \qquad G_\gamma=\mathbb E F^\gamma-P_\gamma,
 \qquad 1<\gamma\le2.                                  \tag{TIS1}
\]

Let

\[
 a_0=\frac{\lambda+\Lambda}{2},\quad
 R=\Lambda-\lambda,\quad
 \theta=\frac{a_0}{2}=\frac{\lambda+\Lambda}{4}.
                                                               \tag{TIS2}
\]

Take an independent stable copy with Lévy measure `theta nu` and
`W_tau = integral_0^tau r dS_r`. Its density is

\[
 k_\tau=p_{a(\tau)},\qquad
 a(\tau)=\frac{\theta\tau^{1+\sigma}}{1+\sigma}.
                                                               \tag{TIS3}
\]

Then, on positive-age strips in the integrated weak sense,

\[
 \boxed{\quad
 (\partial_t-\partial_\tau)P_\gamma
 \le -\frac{\lambda+\Lambda}{8}\mathcal D_\gamma
 +C_{d,\sigma}
       \left(\frac{\Lambda-\lambda}{\Lambda+\lambda}\right)^2
                    \frac{G_\gamma}{\tau},\quad}        \tag{TIS4}
\]

where

\[
 \mathcal D_\gamma
 =\int m(y)D_\gamma(u(y),u(y+\tau w)),dy\,\nu(dw).
\]

The same constant works for all `1 < gamma <= 2` and all bounded birth
labels. The copy intensity can exceed lambda. Consequently `q-theta`
can be signed: it is only a separated term in the exact scalar
derivative, and is **not** declared to be a Markov row.

Compared with ISC7, this avoids the small/large-mark loss involving
`(lambda-theta)^(-1)` and keeps the contrast dependence bounded by a
constant times `((Lambda-lambda)/(Lambda+lambda))^2`. The dimensional
kernel constant in TIS4 is not asserted to be one or sharp. Its
critical `G_gamma/tau` clock remains. In particular the formula is not
the sharp dimension-deficit theorem of LMS26, nor a new target regime.

This note concerns the original bounded even row. It does **not**
replace the separate natural-ground proof in ISC Section 7: that row
is neither bounded nor even, and its actual tempered copy has different
receiving tails.

## 2. A full stable triangular-energy kernel bound

Let `p_a` be the normalized isotropic stable density with generator
symbol `-|xi|^sigma`. For every `a,tau > 0`,

\[
 \boxed{\quad
 \int
 \frac{|p_a(z+\tau w)-p_a(z)|^2}
      {p_a(z+\tau w)+p_a(z)}\,\nu(dw)
 \le C_{d,\sigma}\frac{\tau^\sigma}{a}\,p_a(z).
 \quad}                                                        \tag{TIS5}
\]

This keeps all incoming as well as outgoing tails. By stable scaling
it suffices to set `a=tau=1`. The stable estimates proved in SVS give

\[
 c\langle z\rangle^{-d-\sigma}
       \le p_1(z)\le C\langle z\rangle^{-d-\sigma},
 \qquad |\nabla p_1|\le Cp_1.                           \tag{TIS6}
\]

For `|w| <= 1`, integrate the logarithmic derivative to get
`|p_1(z+w)-p_1(z)| <= C|w|p_1(z)` and comparability of the two
densities. The small-mark contribution in TIS5 is at most `Cp_1(z)`.

For `|w| > 1`, the triangular quotient is bounded by
`p_1(z+w)+p_1(z)`. The second term integrates to `Cp_1(z)`. For the
first, the convolution estimate

\[
 \int_{|w|>1}p_1(z+w)|w|^{-d-\sigma}dw\le Cp_1(z)       \tag{TIS7}
\]

follows directly from the Student bounds in TIS6. For large `|z|`,
split at `|w|=|z|/2`: below it `p_1(z+w)<=Cp_1(z)`, while above it
`|w|^{-d-sigma}<=C|z|^{-d-sigma}` and the integral of `p_1` is one.
Bounded `z` is immediate. This proves TIS5 without a heat-kernel
comparison for variable coefficients.

For TIS3, the factor in TIS5 is exactly

\[
 \frac{\tau^\sigma}{a(\tau)}
        =\frac{1+\sigma}{\theta\tau}.                  \tag{TIS8}
\]

## 3. The exact posterior pair sector

First use a symmetric finite physical-mark annulus. At one output edge
write

\[
 K=K_y,\quad K'=K_{y+\tau w},\quad
 u=u(y),\quad u'=u(y+\tau w),\quad d=u'-u,
\]
\[
 e=F-u,\quad e'=F-u',\quad e_{\rm av}=F-(u+u')/2,
 \qquad M=(m+m')/2.
\]

The exact forward physical square current is

\[
 \mathcal C_q
 =\mathbb E\int q_w K[e^2-(e')^2],dy\,\nu(dw)
 =-\int d\,\mathbb E[q_w(K'-K)e_{\rm av}],dy\,\nu(dw).
                                                               \tag{TIS9}
\]

The second identity follows by averaging under
`(y,w) -> (y+tau w,-w)`. It uses the original increment evenness
and keeps the same latent prior and the same label at both endpoints.

The two conditional-centering identities `E[Ke]=E[K'e']=0` imply

\[
 \mathbb E[(K'-K)e_{\rm av}]=M d.                       \tag{TIS10}
\]

Define

\[
 J(y,w)=\mathbb E\!left[
 \frac{(K'-K)^2}{2(K+K')}e_{\rm av}^2\right]\ge0,
 \qquad \mathcal J=\int J(y,w),dy\,\nu(dw).
                                                               \tag{TIS11}
\]

Since `|q_w-a0|<=R/2`, weighted Cauchy--Schwarz gives

\[
 \left|\mathbb E[(q_w-a_0)(K'-K)e_{\rm av}]\right|
 \le R\sqrt{M J(y,w)}.
\]

Also `integral M d^2 = integral m d^2 = D_2`, by the same edge
involution. Hence TIS9--10 give the exact sector comparison

\[
 \mathcal C_q\le-a_0\mathcal D_2
                    +R\sqrt{\mathcal D_2\mathcal J}.
                                                               \tag{TIS12}
\]

This step uses the arithmetic pair weight and a triangular kernel
distance. It is related to the midpoint sector idea of LMS26, but its
object is a conditional-variance current, not the density entropy
current and logarithmic mean in that theorem.

## 4. Paying the latent pair by the actual common-information gap

The elementary inequality
`e_av^2 <= (e^2+(e')^2)/2`, followed by the edge involution, yields

\[
 \mathcal J\le\frac12\int\mathbb E\!\left[
 (F-u(y))^2
 \int\frac{(K'-K)^2}{K+K'}\,\nu(dw)\right]dy.
\]

Apply TIS5 separately at each latent center `X+tau V`. Positivity
and Tonelli then give

\[
 \mathcal J
 \le C_{d,\sigma}\frac{\tau^\sigma}{a(\tau)}
       \int\mathbb E[(F-u(y))^2K_y]dy
 =C_{d,\sigma}\frac{G_2}{\theta\tau}.                  \tag{TIS13}
\]

This is a full latent residual under the same kernel. It is not
replaced by a binary color entropy, an unrelated conditional law,
or an adjacent-copy gap. The triangular denominator is essential:
an outgoing-only quotient with denominator `K` would not have the
receiving-tail bound TIS5.

The exact reverse-copy derivative contributes `+theta D_2` to
`(partial_t-partial_tau)P_2`. With `a0=2theta`, TIS12 becomes

\[
 (\partial_t-\partial_\tau)P_2
 \le-\theta\mathcal D_2+R\sqrt{\mathcal D_2\mathcal J}
 \le-\frac\theta2\mathcal D_2+
                         \frac{R^2}{2\theta}\mathcal J.
                                                               \tag{TIS14}
\]

Substitute TIS13 and `theta=(lambda+Lambda)/4` to obtain TIS4 for
the square. The scalar estimate is legitimate even where the separated
effective row is negative; both the physical law and the independent
copy remain their genuine positive processes.

## 5. Relative powers, source, and weak-chain scope

Apply TIS14 to the base `(F+s)dmu`, label `F/(F+s)`, and the same
kernel and row. The constant is independent of s and of total base
mass. The positive representation

\[
 x^\gamma=\frac{\sin(\pi(\gamma-1))}{\pi}
        \int_0^\infty\frac{x^2}{x+s}s^{\gamma-2}ds
\]

and the exact Bregman identity ISC16 give TIS4 for every
`1<gamma<2`. The positive-denominator and positive-label limiting
argument is exactly ISC Section 5. It also gives the Shannon limit
after division by `gamma-1`, without an additional small factor in
front of the information clock.

Full-tail integrability is now explicit in TIS5 and TIS13. The
positive-age L1 diagonal chain, transport cancellation without a
velocity first-moment assumption, and symmetric-cutoff convention
are those proved in ISC Section 6. The argument starts with symmetric
finite annuli in the generator of the same actual law; it does not
replace that law by a truncation.

Along `t=T-tau`, the conservative reverse-age gap derivative equals
the current in TIS4. If actual populations have the common reset/source
equations of ISC19, its exact additional reverse-age term remains

\[
 h^{-1}\left[G_\gamma(\mu)-G_\gamma(B)
                   -\int bD_\gamma(v,u)\right].         \tag{TIS15}
\]

No source/refit term, initial face, or exit measure is removed by the
midpoint choice of the copy.

## 6. Provenance and remaining limitation

* ISC26 v2, blob `ab9184e622f2b62cfdedd174beec4cf1219866db`, supplies
  the common-law hypothesis, exact source and all-power reduction.
* SVS,
  `research/2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`,
  blob `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, proves the constant
  stable kernel estimates used in TIS6.
* LMS26,
  `root_logarithmic_mean_sector_bound_and_sharp_entropy_deficit.md`,
  blob `ff8d8aeeb3a213ad867723ceca5bd76efe4135ec`, is the current-window
  predecessor for midpoint/signed-row sector comparisons. TIS does
  not claim its sharp logarithmic-mean constant or a new dimension
  theorem.
* AIG26 v1, blob `97051c776f2f73044f86725dcb18ff5b3b0f0a2a`, with
  independent audit `7fe78d5c6d2f594b523356bdb00e1c39693cb72e`, shows
  that the full gap cannot generically be replaced by an adjacent-copy
  gap even for an actual common row and a spatial focal observation.

The scoped addition is the posterior pair sector TIS12 and the full
receiving-tail kernel payment TIS5/TIS13. The resulting normalized
contrast dependence remains bounded at arbitrarily large contrast.
It still multiplies a critical `1/tau` clock, with a dimensional
constant not known to be below any useful threshold. There is no
claim of an actual spatial density, native overlap, or target Hölder
regularity. Native chronology and the literal source remain necessary
for any such conclusion.
