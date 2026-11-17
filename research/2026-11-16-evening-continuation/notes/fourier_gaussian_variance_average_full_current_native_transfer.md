# Full velocity currents through a Gaussian variance average

**Identifier:** GVT26. **Version:** 1, frozen for independent audit.
**Date:** 2026-11-17. **Status:** quantitative same-law current continuity
and native live-to-immutable transfer. The sign of VSA's residual current
remains open.

The Gaussian variance average in VSA includes `b=0` as a limit. This
note proves that the **complete** velocity collision current is integrable
over that average for every `sigma<2`, and that immutable-label fidelity
transfers it from the same live harmonic field with an explicit logarithmic
error. No positive velocity-noise floor, velocity density, or fresh
product trace of `Gamma U` is needed. All receiving tails are kept.

## 1. Same-prior observation and current

At a fixed physical time take a positive phase measure mu of mass at most
one. Observe raw position through any fixed independent probability
kernel `k_X`, and raw velocity through a Gaussian of covariance `b I_d`:

\[
 K_{y,z}(X,V)=k_X(y-X)\gamma_b(z-V),\qquad b>0.
\]

VSA's Student position kernel is one allowed choice. Constants below do
not depend on its scale. For a bounded latent label `0<=F<=1`, set

\[
 m_b=\mathbb E K,\qquad
 p_F=\frac{\mathbb E(FK)}{m_b},\qquad
 \mathcal R_b(F)=\mathbb E F^2-\int m_b p_F^2.
\]

Let `L_Q^v` be the complete specified velocity generator acting on the
latent velocity center of K. Define its **frozen-label** current

\[
 \mathcal C_b^Q(F)
 =-\int\mathbb E\left[(F-p_F(y,z))^2
                    L_Q^v K_{y,z}(X,V)\right]dy\,dz.  \tag{GVT1}
\]

For an immutable birth label this is the forward observed-square
current, equivalently the reverse physical Brier current. For a live
field U, GVT1 is only the frozen-label part; Section 6 adds its exact
physical increments. In particular `U mu` is not silently declared
to be an immutable common-row population.

We consider either:

1. the original even row `lambda<=q<=Lambda` on the complete stable
   mark space; or
2. the actual natural row `Q=q g(v+w)/g(v)`,
   `g(v)=c_g< v >^(-m0)`, `m0=d+sigma`, with its canonical symmetric-PV
   convention and `0<sigma<2`.

For the natural case assume the actual moment

\[
 \mathbb E\langle V\rangle^p\le M_p<\infty,
 \qquad p>0,\qquad r=\min\{p,\sigma\}.                \tag{GVT2}
\]

The ordinary native natural populations have a uniform first velocity
moment, so `p=1` is available there. No conditional velocity density is
assumed.

For two labels F,G on this SAME prior let

\[
 e=\mathbb E|F-G|,\qquad
 \omega_r(e)=\big[\log(e_0/e)\big]^{-r/2},
 \quad e_0=\mathrm e,quad 0<e\le1,
 \qquad\omega_r(0)=0.                                \tag{GVT3}
\]

Here `e_0` is Euler's number, not the label error. Then for `0<b<=1`,

\[
 |\mathcal C_b^q(F)-\mathcal C_b^q(G)|
       \le C b^{-\sigma/2}\omega_\sigma(e),             \tag{GVT4}
\]
\[
 |\mathcal C_b^Q(F)-\mathcal C_b^Q(G)|
       \le C(1+M_p)b^{-\sigma/2}\omega_r(e).            \tag{GVT5}
\]

Constants are structural in the respective settings. The bound is
absolute; it supplies no favorable sign to either current.

## 2. Gaussian posterior comparison under a changed noise law

Let `d_p=p_F-p_G`. Conditional Jensen gives

\[
 |d_p|\le1,
 \qquad\int m_b|d_p|\le e.                            \tag{GVT6}
\]

The following two comparisons are uniform over the entire latent prior,
including all of its X--V--label correlations. If `m_{2b}` denotes the
same prior observed with velocity covariance `2b I_d`, then

\[
 \int m_{2b}|d_p|\le C_d e^{1/3}.                     \tag{GVT7}
\]

If `m_b^w(y,z)=m_b(y,z+w)`, then

\[
 \int m_b^w|d_p|
 \le \exp\!\left(\frac{|w|^2}{2b}\right)e^{1/2}.      \tag{GVT8}
\]

To prove these, work first on the joint latent/noise probability space.
The likelihood ratio for covariance `2b` versus `b` has a uniformly
bounded `L^(3/2)` norm under `gamma_b`. The likelihood ratio for a
Gaussian mean shift w has `L^2` norm `exp(|w|^2/(2b))`. Conditional
expectation onto the observed output cannot increase these norms.
Hölder and GVT6 give GVT7--8. For a subprobability prior the same proof
only decreases the relevant norm factors.

These are comparisons of the same posterior difference against changed
noise laws. They do not replace the actual prior or assert an outgoing
Gaussian pointwise relative-score bound for full stable tails.

## 3. Original even full row

For `q` even, the kernel generator in GVT1 is

\[
 L_q^vK=\frac12 k_X(y-X)
       \int q(w)\delta_w^2\gamma_b(z-V)\nu(dw).
\]

The elementary Gaussian estimates are

\[
 \|\delta_w^2\gamma_b\|_1
       \le C\min\{1,|w|^2/b\},
\]
\[
 |\delta_w^2\gamma_b(z)|
       \le C\frac{|w|^2}{b}\gamma_{2b}(z)
       \quad\hbox{if }|w|\le\sqrt b.                  \tag{GVT9}
\]

The second follows by integrating the Hessian along the segment and
absorbing its polynomial factor and a shift of size at most `sqrt b`
into the broader Gaussian. Thus

\[
 \sup_{X,V}\int|L_q^vK_{y,z}(X,V)|dy\,dz
                           \le Cb^{-\sigma/2}.        \tag{GVT10}
\]

The difference of the two envelope losses is at most
`2|F-G|+2|d_p|`. Its first part therefore costs
`C b^(-sigma/2)e`. For its posterior part choose `L>=1` and split marks
into the following three regions.

* `|w|<=sqrt b`: GVT9 and GVT7 give
  `C b^(-sigma/2)e^(1/3)`.
* `sqrt b<|w|<=L sqrt b`: bound the second difference by the two
  translated Gaussians and twice the original Gaussian. GVT8 and
  the mark rate give
  `C b^(-sigma/2) exp(L^2/2)e^(1/2)`.
* `|w|>L sqrt b`: retain the complete receiving kernels and use
  `|d_p|<=1`. Their full integral is at most
  `C b^(-sigma/2)L^(-sigma)`.

For small label error take `L^2=(1/2)log(e_0/e)`, and absorb the
remaining fixed range of errors into the constant. Powers of e are
smaller than the displayed logarithmic modulus. This proves GVT4.

The last region is why an incoming-tail argument is necessary: a full
stable generator divided pointwise by a Gaussian has no uniform bound.
No such bound was used.

## 4. Natural ground row and its actual tail moment

The canonical natural generator is the original even q generator plus
the small signed correction

\[
 \int_{|w|\le1}d(v,w)[f(v+w)-f(v)]\nu(dw),
 \qquad
 d=q(g(v+w)/g(v)-1),\quad |d|\le C|w|,                \tag{GVT11}
\]

and the corresponding full large-mark correction. This convention
includes the natural drift; separating an arbitrary extra drift and
then discarding it would be incorrect.

Peetre's inequality gives the global markwise upper bound

\[
 Q(v,w)\le C\langle w\rangle^{m_0}.                   \tag{GVT12}
\]

Also the actual tail rate satisfies

\[
 \mathbb E\int_{|w|>R}Q(V,w)\nu(dw)
 \le
 \begin{cases}
 C R^{-\sigma},&0<R\le1,\\
 C(R^{-\sigma}+M_pR^{-p}),&R\ge1.
 \end{cases}                                         \tag{GVT13}
\]

For the second line split the actual sender law at `|V|=R/2`.
On the bounded-sender part, `|V+w|>=|w|/2` and integration of
`<V>^(m0)|w|^(-2m0)` gives `C R^(-sigma)`. On the complementary
part use the uniform total rate for `|w|>1` and the actual p-moment.
The first line uses the bounded small-mark row and that same finite
large rate. The uniform large rate is proved directly in ISC25.

The first-difference counterpart of GVT9 is

\[
 |\Delta_w\gamma_b(z)|
        \le C\frac{|w|}{\sqrt b}\gamma_{2b}(z),
        \qquad |w|\le\sqrt b.
\]

With GVT11 this bounds the small signed correction by
`C b^((1-sigma)/2)` times the broader Gaussian; this is no larger
than `C b^(-sigma/2)` for `b<=1`. The remaining correction between
`sqrt b` and 1 is treated by translated Gaussians. Its full kernel
L1 norm, including all larger marks, is also at most
`C b^(-sigma/2)`. Thus the first, label-error part still costs
`C b^(-sigma/2)e`.

For posterior errors in `|w|<=L sqrt b`, GVT12 introduces at most
the polynomial factor `C L^(m0)` in the intermediate-shift estimate.
It is absorbed by the same choice of L. For the untouched tail put
`R=L sqrt b` in GVT13. In both cases `R<=1` and `R>=1`,

\[
 \mathbb E\int_{|w|>L\sqrt b}Q(V,w)\nu(dw)
        \le C(1+M_p)b^{-\sigma/2}L^{-r},
        \qquad r=\min\{p,\sigma\}.                   \tag{GVT14}
\]

Indeed `b<=1`, `L>=1`, and `r<=sigma`. This proves GVT5 without
introducing a lower b cutoff. In particular a moment of the actual
sender law, not a hypothetical conditional velocity density, pays the
large jumps returning from far velocities.

The same result holds after subtracting the genuine marked constant-rate
Student reset from the full generator, using its exact residual drift.
To see this, subtract its full finite-channel kernel current. That
channel has bounded total rate, a polynomial bound on bounded physical
marks, and tail rate at most
`C(R^(-p)+E[<V>^p]R^(-p))` for any common finite p-moment of the actual
sender and the fixed Student receiver. For the standard receiver
`eta(v) proportional to <v>^(-2(d+sigma))`, this requires
`p<d+2sigma`; in particular the native choice p=1 is admissible. The
same shifted-Gaussian proof applies. No lower bound or increment evenness is asserted for the
residual row itself.

## 5. Zero-variance integration and same-law time averaging

The same L1 estimates prove

\[
 |\mathcal C_b^Q(F)|\le Cb^{-\sigma/2},\qquad 0<b\le1.
                                                               \tag{GVT15}
\]

Since `sigma<2`, the revealed uniform average is absolutely integrable
down to zero. For `0<B<=1`, GVT4--5 give

\[
 \boxed{\quad
 \left|\frac1B\int_0^B
       [\mathcal C_b^Q(F)-\mathcal C_b^Q(G)]db\right|
 \le C(1+M_p)B^{-\sigma/2}\omega_r(e).
 \quad}                                                        \tag{GVT16}
\]

For the original row use `r=sigma` and omit the moment factor. The
constant includes the finite factor `(1-sigma/2)^(-1)`.

If the same actual birth/time average has total length bounded by H,
uniform p-moment, and `integral e(t)dt <= delta`, then its integrated
current error is at most

\[
 C_H(1+M_p)B^{-\sigma/2}\omega_r(\delta).              \tag{GVT17}
\]

One direct proof splits at `e(t)<=sqrt(delta)`: the complementary
time/birth mass is at most `sqrt(delta)`, and the logarithmic modulus
on the other part is comparable to `omega_r(delta)`. This avoids a
change of the native reference law or of its original birth weights.

## 6. Adding the same live harmonic increments

For the actual bounded harmonic field U, the exact live current is
the frozen current plus

\[
 2\mathcal A_{Q,b}-\mathcal W_Q,
 \quad
 \mathcal A_{Q,b}=\int\mathbb E[QK\Delta U]\Delta p_U,
 \quad
 \mathcal W_Q=\mathbb E\int Q|\Delta U|^2\nu(dw).
                                                               \tag{GVT18}
\]

This is LCS4/CMH's exact scalar harmonic identity. Its compensating
field drift is allocated with the full generator; U is not separately
assumed harmonic for an extracted residual row.

The posterior increment energy has a uniform mass bound

\[
 \mathcal D_{Q,b}=\int\mathbb E[QK]|\Delta p_U|^2
                          \le Cb^{-\sigma/2}.          \tag{GVT19}
\]

For the unweighted full stable row, the immutable square identity says
`D_0=-C_b^1(U)`, so GVT10 and the bounded loss prove this immediately.
For the natural row, compare its bounded small-mark part with `D_0`
and use the uniform actual outgoing rate above one for all large marks.
The same upper bound holds for a genuine nonnegative residual subrow.

Cauchy--Schwarz in the same actual law gives
`|A_{Q,b}|<=sqrt(W_Q D_{Q,b})`. Therefore, if the ordinary native
work budget is `integral W_Q dt <= C delta`, the complete revealed
variance-averaged live correction obeys

\[
 \int\left|\frac1B\int_0^B2\mathcal A_{Q,b}db\right|dt
        +\int\mathcal W_Qdt
 \le C_H B^{-\sigma/4}\sqrt\delta+C\delta.            \tag{GVT20}
\]

Combining GVT17 and GVT20 transfers the complete physical velocity
current between the same live U and immutable I with error

\[
 \boxed{\quad
 C_H(1+M_p)B^{-\sigma/2}\omega_r(\delta)
       +C_HB^{-\sigma/4}\sqrt\delta+C\delta.
 \quad}                                                        \tag{GVT21}
\]

This is a genuine ordinary-native input: the work is under the ordinary
actual law, and its bound follows from the bounded martingale error.
For a recent population whose paid work is instead `C delta/h`, retain
that larger work explicitly in GVT20. No instantaneous fresh-receiver
energy trace is inferred.

VSA separates the true self-reset from the residual generator. One
may apply the transfer to the full velocity current, or subtract that
same marked reset and its same live correction on both sides. The
reset must not be added for a second time. The immutable self-reset
current, its refit, and the original product birth remain exactly
those in VSA.

For example a logarithmic joint choice
`B=(log(e/delta))^(-beta)` makes the first error in GVT21 vanish when
`0<beta<r/sigma`; its work term also vanishes. This only schedules the
current transfer. It does not pay VSA's moving-scale derivatives or
provide a positive birth face at an arbitrarily small raw-X noise scale.

## 7. What this settles and what it leaves open

This proves full-tail current legality and a zero-variance native transfer
for the revealed Gaussian average. The rate is logarithmic because a
physical jump can visit outputs in a Gaussian receiving tail; replacing
that tail by an outgoing Gaussian score would be false.

It does not show that the residual live physical current is favorable.
The combined harmonic forcing in LCS6, or an appropriate signed
variance-scale potential, is still required. In particular the generic
fast-write calibration is compatible with GVT: its error label is not
a vanishing-fidelity native fixed-future field, and GVT does not bound
the current itself by a uniform clock times the observed risk.

Exact sources and provenance:

* VSA26 v1, `challenge_velocity_noise_average_and_actual_self_reset_transport_bound.md`,
  blob `00dcd96b05902b1d29efdff39286fe677b237974`: ordinary self-source,
  revealed variance convention, and transport/reset bound.
* LCS26 v1, `fourier_live_harmonic_centered_current_and_native_source_obligation.md`,
  blob `16ced0ed377166d7c6a8707fc8c2854ab0641e17`: exact live correction
  and source/work chronology, crediting CMH/NLA.
* ISC26 v2, blob `ab9184e622f2b62cfdedd174beec4cf1219866db`: canonical
  ground decomposition and complete natural large-rate proof.
* The same-law Gaussian likelihood-ratio estimates, tail moment split,
  and revealed zero-variance integration are proved above. No external
  regularity theorem or conditional density premise is imported.
