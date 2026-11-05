# Quantitative concentration consequences of the full-source entropy deficit

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: auxiliary corollaries; independent audit requested.
Abbreviation: FQC. The exact classical Hölder target remains unresolved.

Input: FHB, `regularization_full_latent_entropy_deficit.md`, frozen
`d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0`, and its independent
`core_audit_full_latent_entropy_deficit.md`, frozen
`7d81efd69e931aa71e4e11e5af39d04ba1f07938`, NO_GAP_FOUND.
The actual full stable law, two-oblique observation kernel, initial moment,
and physical time horizon are exactly those of FHB. There is no cutoff
change of law and no new density assertion for the original occupation.

## FQC1. A contrast-only bound on the concentration coefficient

Write

\[
 r={\Lambda-\lambda\over\lambda},\qquad
 Q=d(1+2/\sigma),\qquad
 F(r)=r^2\max\{1,r^{2/\sigma}\}.
\]

There are positive constants `c,C`, depending only on `(d,sigma)`, such
that the two-oblique slopes in FHB can be chosen so that its entropy
coefficient satisfies

\[
 0\le\theta\le {C F(r)\over c+C F(r)}<1.
                                                               \tag{FQC1}
\]

At `r=0`, the right side and the actual coefficient are zero. In particular,
`theta=O(r^2)` as `r` tends to zero, while

\[
 1-\theta\ge {c'\over1+r^{2+2/\sigma}}.
                                                               \tag{FQC2}
\]

Here the notation means one MAY use these larger upper coefficients in
the estimate. It does not identify the optimal concentration coefficient.

To check the constants, the physical entropy product inequality in
FHB8 has positive density coefficient at least `c_0 lambda` and adverse
coefficient at most `C_0 (Lambda-lambda)^2/lambda`. The Hilbert small-leg
comparison adds a density error at most

\[
 C { (\Lambda-\lambda)^2\over\lambda}
       \left({b_1\over1-b_1}\right)^\sigma D_{D_2}(p).
\]

Choose

\[
 b_2=1,\qquad
 b_1=c_*\min\{1,r^{-2/\sigma}\},
                                                               \tag{FQC3}
\]

where `c_* in (0,1/4]` is sufficiently small in terms of `(d,sigma)`;
when `r=0`, take `b_1=c_*`. This absorbs at most half the available
`D_2` term. Since `a_i=lambda b_i/4`, rewriting the remaining inequality
with `D_aux=sum a_i D_i` and `Q_aux=sum a_i Q_i` gives

\[
 \partial_t E(p_h)+c_1D_{\rm aux}
                         \le C_1Q_{\rm aux},\qquad
 c_1\ge c,\quad C_1\le C r^2/b_1\le C'F(r).
                                                               \tag{FQC4}
\]

The exact full-source Shannon payment then gives FHB's
`theta=C_1/(c_1+C_1)`, proving FQC1--2. Initial moments and the physical
horizon enter the entropy edge constant, not this contrast calculation.

## FQC2. A uniform small-volume exclusion at the observation scale

For `0<h<1/2`, let `p_h(t,z)` be the same observed probability density,
and let `A_h` be ANY Lebesgue measurable subset of
`[0,T] x R^(2d)`. Write

\[
 M_h(A_h)=\int_{A_h}p_h(t,z)\,dt\,dz.
\]

FHB gives

\[
 \int_0^T\!\int p_h\log_+p_h
                 \le\theta Q T\log(1/h)+C_T.
                                                               \tag{FQC5}
\]

If `|A_h|<=C_A h^a`, where `a>0` and `C_A<infinity` are fixed, then

\[
 \limsup_{h\downarrow0}{M_h(A_h)\over T}
                          \le\min\{1,\theta Q/a\}.
                                                               \tag{FQC6}
\]

Indeed Jensen's inequality on `A_h` gives, for `M=M_h(A_h)>0`,

\[
 M\log\frac{M}{|A_h|}
       \le\int_{A_h}p_h\log p_h
       \le\int p_h\log_+p_h.
\]

Use `M<=T`, the bounded negative part of `M log M`, and FQC5 to obtain

\[
 M\,a\log(1/h)
       \le\theta QT\log(1/h)+C_{T,C_A}.
\]

The zero-volume and zero-mass cases follow directly from the observed
density. This proves FQC6 uniformly for sets that depend on the actual
law and on `h`. No regularity or fixed limiting shape of `A_h` is needed.

For example, if `theta Q<a<Q`, every set of volume `O(h^a)` misses at
least the fixed fraction `1-theta Q/a+o(1)` of the observed occupation.
The reference point-mass concentration volume is `h^Q`; thus this is a
genuine strict improvement over the trivial point-mass scale.

## FQC3. A positive component below a smaller density threshold

At every `a>theta Q`, define the unnormalized observed component

\[
 p_h^{\rm good}=p_h\,1_{\{p_h\le h^{-a}\}}.
\]

Then

\[
 \int p_h^{\rm good}
       \ge T(1-\theta Q/a)-{C_T\over a\log(1/h)},
 \qquad 0\le p_h^{\rm good}\le h^{-a}.
                                                               \tag{FQC7}
\]

The first estimate follows directly by integrating
`p_h log_+p_h >=a log(1/h) p_h` on the discarded superlevel set.
For every fixed `q>1`, the same component consequently satisfies

\[
 \int (p_h^{\rm good})^q\le T h^{-a(q-1)}.
                                                               \tag{FQC8}
\]

The components depend on the observation scale. They need not be nested,
need not be preserved by the actual dynamics, and do not have an unpaid
forward equation. In particular FQC7 is NOT a replacement for TJK's
adapted post-birth regular population.

## FQC4. Exact limits of these consequences

FQC5--8 do not establish uniform integrability as `h` decreases to zero:
their retained density thresholds still diverge. For instance, abstract
probability measures can be singular and have full information dimension,
so even a sublogarithmic entropy divergence cannot certify absolute
continuity. RLO supplies an actual singular-velocity obstruction in the
full kernel class; none of these corollaries contradicts it.

Nor do the positive retained masses in FQC7 force overlap of two tags:
they may occupy disjoint spatial regions or different fine sets. The
native problem would still need a same-law spatial communication or
paid source-current mechanism. There is no valid passage from FQC7 to
an actual unobserved spatial decoder lower bound in this note.

The point of FQC is quantitative: it records how much concentration the
audited full-source entropy calculation excludes, uniformly over every
measurable row and without the finite-factorization premise. It also
states the exact defect that a further geometric or kinetic argument
would have to use.
