# Uniform escape from strongly concentrated joint velocity cores

Author: `/root/kinetic_abp`, 2026-10-25.

Status: author-checked positive auxiliary theorem, awaiting whole review.
The complementary bump, rather than only the compact core mass, gives a
positive deficit derivative. A backward center characteristic then excludes
strong cores after an intrinsic initial layer. No projected occupation or
Holder theorem is asserted.

The stationary product score and joint weights are from JWP/JOC. The
deterministic-characteristic consequence of the positive derivative was
pointed out by `/root/fresh_projected_mechanism` while this calculation was
being developed. The proof below includes the continuation and arbitrary-
center steps, rather than assuming future persistence of a local core.

## JCE1. Exact setting and statement

Let mu_t be finite positive nonzero actual forward kinetic laws on the
whole space, with an even velocity increment coefficient between lambda
and Lambda, and exponent `0<sigma<2`. The weak kinetic equation is assumed
for the bounded smooth tests used below, with their common-time,
continuous-parameter versions as in JWP/JOC. Optional nonnegative killing
at bounded rate `q<=Q` is permitted. No first or second velocity moment is
assumed. A reference law killed at a spatial or velocity boundary is not
covered: its additional boundary loss measure has no sign usable here.

Symmetric small-increment cutoffs are permitted provided that the fixed
annulus `4r<|w|<5r` remains in the retained kernel. The argument also covers
first-large-jump killing if `5r<R_*`, with the actual retained operator and
its bounded killing rate. These qualifications concern the reference law,
not only a receiving path.

Fix `d/2<p<(d+sigma)/2`, the radial bump psi used in JOC, and

\[
 W(z,U)=c_p\delta^{-d}
 (1+|z|^2/\delta^2+|U|^2/r^2)^{-p},\quad
 H=\psi(U/r)W,\quad P=(1-\psi(U/r))W.
\]

The normalization is `integral W(z,0)dz=1`. Let

\[
 M=\int W(x-y,v-b)d\mu_t,\quad
 Z=\int H(x-y,v-b)d\mu_t,\quad A=M-Z=\int P\,d\mu_t,
 \qquad D=A/M.
\]

Let `F=r^2 grad_b Z` be the exact product score. Fix `r<=r_0` and
`delta>=L r^(1+sigma)`, with L positive and fixed. There is a constant
c>0 depending only on d,sigma,lambda,Lambda,p,psi,L and `Qr_0^sigma`
such that, for every `t>0`, every x and every center b,

\[
 \boxed{\quad
 D(t,x,b)\ge c\min\{1,t/r^\sigma\}.\quad}
 \tag{JCE1.1}
\]

For Q=0 this is a full-class structural bound. No spatial continuity or
radial regularity of the coefficients is imposed. The statement does
not say that the original unsmoothed conditional velocity law has a
uniform variance: both the spatial and velocity localization scales
remain present in M and D.

## JCE2. The complementary profile has strictly positive core collision

The elementary bounds `|LW|<=C Lambda r^(-sigma)W` and
`|LH|<=C Lambda r^(-sigma)W` give

\[
 |L P(z,U)|\le C\Lambda r^{-\sigma}W(z,U)
 \quad\text{at every base }U.
 \tag{JCE2.1}
\]

There are fixed gamma>0 and c_1>0 such that

\[
 L P(z,U)\ge c_1\lambda r^{-\sigma}W(z,U)
 \quad\text{if }|U|\le\gamma r.
 \tag{JCE2.2}
\]

To prove this, scale r to one and put
`B=1+|z|^2/delta^2>=1`, `W_0=c_p delta^(-d)B^(-p)`.
Near zero,

\[
 P(z,U)=c_\psi |U|^2W_0+O(|U|^4W_0),
\]

with uniform derivative remainders in B. Thus P is uniformly convex
on a fixed small ball, with Hessian bounded below by `c W_0 I`.
Small centered increments at a sufficiently small base U have
nonnegative second difference. At larger increments the negative part
is bounded by `2P(z,U)<=C gamma^2 W_0`, whose integrated cost outside
the fixed small increment ball is at most `C Lambda gamma^2 W_0`.
On `4<|w|<5`, both receivers are outside the support of psi and their
W values are bounded below by a fixed multiple of W_0. Subtracting the
small base values leaves a positive fixed annular contribution. Choose
gamma small enough in terms of lambda/Lambda to absorb the negative
cost. Since W and W_0 are comparable in the core, this proves JCE2.2.

The same proof applies to symmetric small cutoffs, since the removed
small increments were nonnegative. For retained large-jump operators
the fixed positive annulus must remain present. An independent bounded
killing term contributes `-qP`, which is retained below rather than
discarded as favorable.

The bump satisfies `1-psi(a)>=c min(|a|^2,1)`. Consequently, if
`D<=tau_col` for a sufficiently small fixed threshold, its W-posterior
has sufficiently little mass outside B_(gamma r). Integrating
JCE2.1--2 against the actual law gives

\[
 \int L_{k(t,y,v)}P(x-y,v-b)d\mu_t
 \ge c_2\lambda r^{-\sigma}M.
 \tag{JCE2.3}
\]

Each operator uses its own actual base coefficient. No comparison of
coefficients between different base velocities or positions occurs.

## JCE3. Refined root motion and the signed deficit derivative

On a root with D below a fixed nondegeneracy threshold, the root matrix
`integral D_U Xi dmu` is bounded below by c M I. The profile formulas and
oddness at zero give the following refinements of JOC:

\[
 \begin{split}
 |\nabla_x b|&\le C(r/\delta)\sqrt D,\\
 |(\partial_t+b\cdot\nabla_x)b|
 &\le C\left[D{r^2\over\delta}
          +(\Lambda r^{1-\sigma}+Qr)\sqrt D\right],\\
 |\nabla_bM|&\le C M\sqrt D/r.
 \end{split}
 \tag{JCE3.1}
\]

For clarity, the transport score integrand obeys
`|U dot grad_z Xi|<=C(r^2/delta)W min(|U|^2/r^2,1)`.
The odd-score collision obeys
`|L Xi|<=C Lambda r^(1-sigma)W min(|U|/r,1)`.
The latter follows by translating the test's centered difference at
the same base kernel in the core, and by the relative global JOC bound
outside. Their posterior integrals are bounded by C D and C sqrt(D),
respectively. Killing and the spatial score derivative have the same
square-root bound. These facts prove JCE3.1 without any velocity moment.

Follow a deterministic local center characteristic,

\[
 \dot x(t)=b(t,x(t)),\qquad b_t=b(t,x(t)).
\]

For P the exact test identity is

\[
 \dot A=\int[-U\cdot\nabla_zP+L P-qP]d\mu_t
             +\dot b_t\cdot\nabla_b A.
 \tag{JCE3.2}
\]

At the stationary product root, `grad_b Z=0`, so
`grad_b A=grad_b M`. Moreover

\[
 |U\cdot\nabla_zP|\le C(r/\delta)P,
 \qquad 0\le\int qP d\mu_t\le QA.
\]

The relative transport bound uses the *joint* weight: multiplying
`|U| |grad_z W|<=C(r/delta)W` by `1-psi` preserves that same factor.
By JCE3.1 the center term in JCE3.2 is bounded in absolute value by

\[
 C M D\left[\sqrt D\,r/\delta+\Lambda r^{-\sigma}+Q\right].
\]

Combining with JCE2.3 yields, while D is small,

\[
 \dot A\ge c_2\lambda r^{-\sigma}M
       -C M D\,[r/\delta+\Lambda r^{-\sigma}+Q].
 \tag{JCE3.3}
\]

The same exact identity for M, the relative W generator bound, and
JCE3.1 give

\[
 |\dot{\log M}|\le C[r/\delta+\Lambda r^{-\sigma}+Q].
\]

Thus differentiation of `D=A/M` gives the signed bound

\[
 \dot D\ge c_2\lambda r^{-\sigma}
       -C D[r/\delta+\Lambda r^{-\sigma}+Q].
 \tag{JCE3.4}
\]

Choose a fixed tau>0 so that **2 tau** lies below all preceding
thresholds and is small enough relative to
`Lambda+L^(-1)+Qr_0^sigma`. There is a fixed kappa>0 such that

\[
 \boxed{\quad \dot D\ge\kappa r^{-\sigma}
       \quad\text{on every root characteristic with }D<2\tau.\quad}
 \tag{JCE3.5}
\]

This is a positive derivative of the complementary fraction, stronger
than the absolute fraction clock or decay of Z alone.

## JCE4. Backward continuation excludes strong roots after the initial layer

Suppose a root at `(t_0,x_0,b_0)` has deficit `D_0<=tau`. Continue the
same root characteristic backward inside the open regime `D<2tau`.
The strict buffer covers even a starting point with D_0 exactly tau.
One may equivalently solve the
coupled Caratheodory system for `(x,b)` given by `xdot=b` and the
implicit-root material derivative in JCE3.1. The exact chain rule
keeps F=0. Its coefficient fields are continuous in the parameters
outside one common null set of times, and locally bounded with the
parameter regularity supplied by the smoothed weak equation.

While this backward continuation exists, JCE3.5 implies

\[
 D(t,x_t,b_t)\le D_0-\kappa(t_0-t)r^{-\sigma}.
 \tag{JCE4.1}
\]

In particular the deficit cannot leave through the upper threshold
when followed backward. The root matrix remains nondegenerate.
JCE3.1 bounds the material velocity of b, so b and then x remain
bounded on every finite interval. The logarithmic M bound keeps M
strictly positive on such an interval. At any putative finite
continuation endpoint before time zero, the parameters have limits,
the field is continuous in the common-time version, and its limiting
root is nondegenerate. The local implicit/ODE continuation therefore
extends past that endpoint. No spatial boundary can be invoked in
this whole-space reference-law argument.

Consequently a root with deficit D_0 can exist only if

\[
 D_0\ge\kappa t_0 r^{-\sigma}.
 \tag{JCE4.2}
\]

Otherwise continuation would give a negative value of the nonnegative
fraction D before reaching time zero. In particular, no root with
`D<=tau` exists after time `tau r^sigma/kappa`.

## JCE5. An arbitrary sufficiently strong center produces a nearby root

It remains to pass from roots to all centers in JCE1.1. At any center
b_0 with small deficit d_0, the score bound gives
`|F(b_0)|<=C r M(b_0)sqrt(d_0)`. The local root Hessian stays uniformly
positive on a fixed small center ball, because the posterior is
concentrated and the weights are relatively comparable there. The
strict local concavity argument therefore gives a root b_* with

\[
 |b_*-b_0|\le C r\sqrt{d_0}.
\]

Its deficit is at most C d_0. To see the correct power, use the
elementary profile inequality

\[
 1-\psi(a-e)\le C[(1-\psi(a))+|e|^2]
 \quad\text{for bounded small }e,
\]

and the relative comparability of W under a center shift of size
`C r sqrt(d_0)`. Integrating shows `A(b_*)<=C M(b_0)d_0`, while
`M(b_*)` is comparable to `M(b_0)`. No loss to sqrt(d_0) is incurred.

If d_0 is below a fixed threshold, JCE4.2 applied to b_* yields
`d_0>=c t/r^sigma`. If it is above that threshold, it already has a
fixed positive lower bound. Decreasing c once combines the two cases
into JCE1.1.

## JCE6. Scope of the positive conclusion

For times `t>=C r^sigma`, JCE1.1 says that a fixed fraction of every
joint weighted posterior lies outside a sufficiently small fixed
velocity core. Indeed choose gamma so that
`sup_(|a|<=gamma)(1-psi(a))` is below half the fixed deficit lower bound.
The outside-core posterior mass is then bounded below by a fixed
positive number.

This can obstruct an extremely small spatially smoothed velocity
variance at the matching kinetic scale, but the allowed lower scale
is still r. It is not a uniform positive variance for the unsmoothed
conditional law. Iterating scale comparisons gives at most additional
local mass-growth information without a separate argument. Arbitrary
projected receiving sets and their possible singular geometry remain
uncontrolled here. The original Holder target remains unresolved.
