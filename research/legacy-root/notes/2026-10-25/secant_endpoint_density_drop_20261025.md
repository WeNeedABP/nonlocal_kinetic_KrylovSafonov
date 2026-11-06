# Uniform secant endpoints and an exact relative-density normalization

Author: `/root/kinetic_abp`, 2026-10-25.

Status: author-checked positive endpoint improvement and exact algebraic
normalization of SBN. The endpoint argument was independently checked by
`/root/compactness_rigidity`, who also observed that the same improvement
removes the coarse-flux constant's blowup as q decreases to one. No stopped
density-drop covering or signed collision closure is asserted.

Reference: `secant_density_bony_20261025.md`, frozen
`ca851d4ec1113bdca884d75ad2d0ab932bb31d99`.

## SED1. A localized mean secant length has a uniform mass bound

Let mu be a probability measure on the line and X(a), 0<a<1, its monotone
quantile, with F its distribution function. For a<c write
`ell=X(c)-X(a)` and `s=c-a`. For h>0,

\[
 I_1(h):=\int_{a<c,\,\ell<h}{\ell\over s}\,da\,dc
               \le2h\log2.
 \tag{SED1.1}
\]

Proof. Use the exact length identity

\[
 {\ell\over s}={1\over c-a}
                  \int_{X(a)}^{X(c)}dx
\]

and Tonelli. For a fixed intermediate spatial point x, the restrictions
`X(a)<x<X(c)` and `ell<h` force, up to immaterial endpoint conventions,

\[
 F(x-h)\le a\le F(x),\qquad
 F(x)\le c\le F(x+h).
\]

Set `A=F(x)-F(x-h)` and `B=F(x+h)-F(x)`. The inner mass-label integral
is at most

\[
 \int_0^A\int_0^B{d\alpha d\beta\over\alpha+\beta}
 =(A+B)\log(A+B)-A\log A-B\log B
 \le(A+B)\log2.
\]

Finally `integral [F(x+h)-F(x-h)]dx=2h` by Tonelli. This proves
SED1.1 without a spatial moment hypothesis. Atoms or gaps cause no
problem because the proof uses spatial lengths rather than derivatives
of the quantile. The convention `0 log0=0` is used.

For `0<=gamma<=1`, Holder on the restricted mass triangle gives

\[
 I_\gamma(h):=\int_{a<c,\,\ell<h}(\ell/s)^\gamma da\,dc
 \le(2h\log2)^\gamma(1/2)^{1-\gamma}.
 \tag{SED1.2}
\]

Thus for the SBN reciprocal test, with `gamma=2-q`,

\[
 |\mathcal B_{h,r,q}|\le C h^{2-q}/r,
                   \qquad1\le q\le2,
 \tag{SED1.3}
\]

with a constant uniform as q decreases to one. In particular the
q=1 endpoint is `C h/r`; at `h=Lr^(1+sigma)` it is `C L r^sigma`,
summable over small geometric scales. This improves the earlier
crude integral of `s^(-gamma)` and removes its artificial
`1/(q-1)` blowup. It does not change the kinetic exponent at q>1.

## SED2. The coarse outer-flux constant is also uniform

The same proof inside a spatial block of mass M gives
`I_1(block)<=2h(log2)M`. Its mass triangle has area at most M^2/2.
Consequently

\[
 I_\gamma(\text{block})\le C h^\gamma M^{2-\gamma},
                     \qquad0\le\gamma\le1,
\]

with a uniform constant. Apply this to the enlarged h-cells K_k in
SBN3, with masses M_k. Since the cutoff derivative is O(1/h),

\[
 \mathcal O_{h,r,q}\le C h^{1-q}\sum_kM_k^q,
                     \qquad1\le q\le2,
 \tag{SED2.1}
\]

where C is uniform near q=1. In particular `O_(h,r,1)<=C` because
the enlarged cells have bounded overlap. The outer flux is still
nonnegative and material: uniform constants do not change its
cancellation of the fine diagonal source on locally constant laws.

## SED3. Exact level-normalized Bony difference

Use the smooth conservative setting of SBN for the differential
identities, and fix a positive density level H. The same transport
calculation applies at q=1, retaining the combined secant brace; its
endpoint is now justified by SED1. Define

\[
 \mathcal B_{q,H}=\mathcal B_{h,r,q}
                         -H^{q-1}\mathcal B_{h,r,1}.
\]

Its exact pair weight is

\[
 W_{q,H}(\bar m)=\bar m^{-1}
                   [\bar m^{q-1}-H^{q-1}],\qquad
 \bar m={c-a\over X(c)-X(a)}.
 \tag{SED3.1}
\]

By linearity of the two SBN identities,

\[
 \begin{split}
 \partial_t\mathcal B_{q,H}={}&
 -\int[m^q-H^{q-1}m]E_{\pi_x\otimes\pi_x}\chi((V-W)/r)dx\\
 &+(\mathcal O_q-H^{q-1}\mathcal O_1)
  +(\mathcal R_q-H^{q-1}\mathcal R_1)
  +(\mathcal C_q-H^{q-1}\mathcal C_1).
 \end{split}
 \tag{SED3.2}
\]

H is fixed on this identity; a time-dependent or reselected H would
produce further derivative or reset terms.

Write epsilon=q-1 and fix `K>1`. On the secant-density slab
`K^(-1)<=bar m/H<=K`,

\[
 |W_{q,H}(\bar m)|+
 |\bar m\,W_{q,H}'(\bar m)|
 \le C_K\epsilon H^\epsilon\bar m^{-1}
 \quad(0<\epsilon\le1).
 \tag{SED3.3}
\]

Indeed `W=H^epsilon bar m^(-1)[(bar m/H)^epsilon-1]` and

\[
 \bar m W' =H^\epsilon\bar m^{-1}
       [(\epsilon-1)(\bar m/H)^\epsilon+1].
\]

The mean value theorem on the fixed ratio slab gives SED3.3.
Since `D_(v,w) log bar m` is the negative of the combined brace
in SBN2.5, this also bounds the relative-normalization coefficient
of the interior transport term. Collisions differentiate only the
reciprocal velocity test, so their scalar pair weight has the same
small epsilon factor on that slab.

The formal limit after division by q-1 is the secant entropy weight

\[
 \bar m^{-1}\log(\bar m/H),
\]

and the diagonal source becomes `m log(m/H) Echi`. This observation
does not justify discarding the sign-changing bulk or collision
terms, or exchanging limits with singular velocity integrals.

## SED4. The exact density-drop scale tension

For the positive source smoothing used in NDP/SBN,
`|m_x|<=C m/delta_s`. Therefore a pointwise density decrease from
m(x) to at most theta m(x), with `0<theta<1`, requires

\[
 |x-y|\ge {\delta_s\over C}\log(1/\theta).
 \tag{SED4.1}
\]

Consequently a localization interval containing such a drop cannot
simultaneously make the SBN source-comparison factor
`|x-y|/delta_s` arbitrarily small. A strong coarse-density reduction
and a small absolute collision-comparison error are not independent
parameter choices. For instance forcing a power reduction
`theta^(q-1)` bounded strictly below one requires
`log(1/theta)` of order at least `1/(q-1)` when q is close to one.

SED3 suggests a relative-density functional on fixed ratio slabs,
where both weights have a controlled q-1 factor. However cutting to
such a slab, moving its spatial endpoints, or stopping at a density
drop produces additional flux or stopping terms. No actual covering
argument bounding their multiplicity is supplied here. Also the
critical inverse-velocity collision cost in SBN4 still cannot be
estimated absolutely by an unavailable moment of order one.

Thus the new proved improvement is a uniform endpoint/coarse-flux
bound, together with the exact relative-density identity. The
remaining load-bearing task is signed transport/collision control
with a paid density-level stopping or covering construction.
