# A cooperative lower envelope with physical velocity averaging

Version NLE1, 2026-10-25. **Complete auxiliary candidate, author checked.**
The target Holder estimate is unresolved. This envelope gives a family of
one-sided inequalities, not an actual modified transport equation or an
occupation estimate for arbitrary cone fields.

## NLE1 — Statement and normalization

Let d>=1, sigma in(0,2), and 0<lambda<=Lambda. On a time-position region
O and all velocities let 0<=u<=1 almost everywhere, with u classical in
O times B_1. Suppose

    T u=L_Ku+h,     T=partial_t+v dot grad_x,
    ||h||_infinity<=H,

with the target increment-even ellipticity assumptions. It is enough that
the equation and the h bound hold almost everywhere. Interior classical
continuity supplies the pointwise interior bounds; outside B_1 only the
almost-everywhere bounds and measurability are needed.

Fix 0<epsilon<=1, 0<r<1/4, and put U=u+epsilon. For |c|<1-r define

\[
 F(t,x,c)=\inf_{|v-c|<r}
       {U(t,x,v)\over \phi_c(v)},\qquad
 \phi_c(v)=1-{|v-c|^2\over r^2}.                  \tag{NLE1.1}
\]

The infimum is attained in the open ball, F is continuous, and

\[
 \epsilon\le F(t,x,c)\le U(t,x,c)\le1+\epsilon.   \tag{NLE1.2}
\]

Write theta=epsilon/(1+epsilon), and define

\[
 b_r=\lambda(2r)^{-d-\sigma}.
\]

There is C=C(d,sigma) such that, for each fixed c with |c|<1-r, F is a
viscosity supersolution in(t,x) of

\[
 F_t+c\cdot\nabla_xF+r|\nabla_xF|
       +C\Lambda\theta^{-\sigma}r^{-\sigma}F
 \ge b_r\int_{B_r(c)}U(t,x,y)\,dy-\theta^{-1}H.
                                                        \tag{NLE1.3}
\]

For |c|<1-2r the actual physical receiver average can, if desired, be
replaced by the cooperative center average:

\[
 F_t+c\cdot\nabla_xF+r|\nabla_xF|
       +C\Lambda\theta^{-\sigma}r^{-\sigma}F
 \ge b_r\int_{B_r(c)}F(t,x,d')\,dd'-\theta^{-1}H.
                                                        \tag{NLE1.4}
\]

NLE1.3 is the stronger form. In particular it retains the full physical
receiving-velocity average rather than an all-center minimum.

The sharper local-value form is

\[
 F_t+c\cdot\nabla_xF+r|\nabla_xF|
 +C\Lambda r^{-\sigma}\epsilon^{-\sigma}F^{1+\sigma}
 \ge b_r\int_{B_r(c)}U(t,x,y)\,dy
                         -(H/\epsilon)F.          \tag{NLE1.5}
\]

Its reaction and source losses remain of order epsilon when F is of
order epsilon and H is of order epsilon r^(-sigma). Constants here are
independent of all derivatives of u and of all kernel moduli.

## NLE2 — Interior minimizers and their quadratic contact

Since U>=epsilon and phi_c tends to zero at the ball boundary, the
quotient tends uniformly to infinity there. Its value at v=c is at most
1+epsilon, so every minimizer v_* satisfies

\[
 \phi_*:=\phi_c(v_*)={U(v_*)\over F}
       \ge {\epsilon\over F}\ge\theta.           \tag{NLE2.1}
\]

Consequently all minimizers lie in the compact ball
|v-c|<=r sqrt(1-theta), locally uniformly in(t,x,c). Minimization over
that compact ball gives continuity of F. The inequalities NLE1.2 follow
directly from phi_c<=1 and the competitor v=c.

The distance from v_* to the boundary of B_r(c) is

\[
 r-|v_*-c|=r(1-\sqrt{1-\phi_*})\ge r\phi_*/2.
                                                        \tag{NLE2.2}
\]

Take m=r phi_*/4. For |w|<m both v_*+w and v_*-w lie inside B_r(c).
The defining comparison U(y)>=F phi_c(y), with equality at v_*, gives

\[
 \delta_w^2U(v_*)\ge-2F|w|^2/r^2.                \tag{NLE2.3}
\]

This is a lower quadratic contact with height proportional to F itself.
There is no imposed high-region threshold and no additive height error.

## NLE3 — Extract a finite positive receiver kernel before estimating

At any interior base velocity v in B_r(c), subtract from the original
kernel the finite, even kernel

    b_r 1_{|w|<=2r}.

It is dominated by K because b_r<=lambda |w|^(-d-sigma) for |w|<=2r.
The remainder is still nonnegative and even, and is bounded above by the
original stable upper bound. Since B_r(c) is contained in B_(2r)(v)
and U>=0, the extracted part is at least

\[
 b_r\int_{B_r(c)}U(y)\,dy
                       -b_r|B_{2r}|U(v).          \tag{NLE3.1}
\]

This extraction is finite and symmetric. It does not subtract an
uncompensated singular drift or replace physical receiving velocities
by contact centers.

For the remainder at v_*, use NLE2.3 on |w|<m and the lower bound
U(v_*+w)-U(v_*)>=-U(v_*) on the complement. The symmetric form for the
small increments and direct form for the finite tail give

\[
 \begin{split}
 L_KU(v_*)\ge{}&b_r\int_{B_r(c)}U(y)\,dy
        -b_r|B_{2r}|U(v_*)\\
 &-{\Lambda|S^{d-1}|\over2-\sigma}
                     Fm^{2-\sigma}/r^2
  -{\Lambda|S^{d-1}|\over\sigma}U(v_*)m^{-\sigma}.
 \end{split}                                          \tag{NLE3.2}
\]

The negative small-increment estimate uses only the upper bound on the
remainder; its lower ellipticity is not needed. Since U(v_*)=F phi_*
and m=r phi_*/4, division by phi_* yields

\[
 {L_KU(v_*)\over\phi_*}
 \ge {b_r\over\phi_*}\int_{B_r(c)}U(y)\,dy
                  -C\Lambda r^{-\sigma}\phi_*^{-\sigma}F.
                                                        \tag{NLE3.3}
\]

Indeed the small term has the power phi_*^(1-sigma), which is bounded
by phi_*^(-sigma) because 0<phi_*<=1. The extracted finite loss is
b_r|B_(2r)|F=lambda |B_1|(2r)^(-sigma)F and has the same bound.

## NLE4 — Viscosity and essential-norm interfaces

First suppose the PDE and source bound hold pointwise. Let a smooth test
psi touch F(t,x,c) from below at an interior(t_0,x_0), and choose any
minimizing v_* there. Holding v_* and c fixed, one has locally

    U(t,x,v_*)>=F(t,x,c)phi_*>=psi(t,x)phi_*,

with equality at(t_0,x_0). Thus the classical t,x derivatives obey

    T U(t_0,x_0,v_*)=phi_*[psi_t+v_* dot grad_x psi].

Using the PDE, NLE3.3, and h>=-H gives

\[
 \psi_t+v_*\cdot\nabla_x\psi
 \ge {b_r\over\phi_*}\int_{B_r(c)}U(y)\,dy
      -C\Lambda r^{-\sigma}\phi_*^{-\sigma}F-H/\phi_*.
                                                        \tag{NLE4.1}
\]

Because |v_*-c|<r, the left side is at most
psi_t+c dot grad_x psi+r|grad_x psi|. Replacing phi_*^(-1) by its
lower bound1 in the nonnegative receiver term and by theta^(-1) in the
losses proves NLE1.3. Instead use phi_*>=epsilon/F to prove NLE1.5.
NLE1.4 follows from F(t,x,d')<=U(t,x,d') on B_r(c), with each receiving
center envelope defined because |c|<1-2r.

Here is the repair when source and exterior bounds hold only almost
everywhere. For fixed c and fixed m>0, on a small neighborhood of the
chosen base where B_m(v) remains in B_1, the same finite-kernel extraction
gives, almost everywhere,

\[
 \begin{split}
 T U\ge{}&b_r\int_{B_r(c)}U(y)\,dy
 -\left(b_r|B_{2r}|+{\Lambda|S^{d-1}|\over\sigma}m^{-\sigma}\right)U(v)\\
 &-{\Lambda\over2}\int_{|w|<m}(\delta_w^2U(v))_-
                                      |w|^{-d-\sigma}dw-H.
 \end{split}                                          \tag{NLE4.2}
\]

The base neighborhood can be chosen inside B_r(c), ensuring the inclusion
B_r(c) subset B_(2r)(v). Every quantity in NLE4.2 is continuous there:
the physical receiver ball is interior, and the local negative-part
integral is continuous by compact C2 control and domination by
C|w|^(2-d-sigma). T U is continuous as well. Hence an almost-everywhere
inequality NLE4.2 extends to every point in that neighborhood. At the
contact take the fixed number m=r phi_*/4 and apply NLE2.3. This proves
NLE4.1 with the essential source norm, without continuity of K, h, or
the exterior velocity values. Constant addition U=u+epsilon leaves L_K
unchanged and has no exterior-tail error.

## NLE5 — A local receiver-to-center switching bound

For any d' whose window B_r(d') is interior, comparison on B_(r/2)(d')
uses phi_(d')>=3/4. Therefore

\[
 F(t,x,d')\le {4\over3|B_{r/2}|}
                       \int_{B_{r/2}(d')}U(t,x,y)\,dy.
                                                        \tag{NLE5.1}
\]

Indeed some point in that ball has U no larger than its average, and
the infimum defining F can use that point. Thus a small physical
receiving integral controls every center whose half-window lies in
that receiver region, with a multiplicative factor only. The additive
constant epsilon is already part of U and of the measured receiver
integral; no extra penalty height is introduced at a switch.

## NLE6 — Scope and remaining mathematical obligation

The drift allowance r|grad_xF| cannot be replaced by the exact kinetic
transport c dot grad_xF without proof. The formula yields a viscosity
supersolution family and an actual-contact interpretation, not an
arbitrary measurable cone field with a constructed stochastic law.

The cooperative integral in NLE1.3/4 is additional structure relative to
a generic perturbed transport equation. Whether it suffices for a
uniform weak Harnack or oscillation estimate has not been proved here.
In particular a finite-rate velocity-reset process alone retains
unrefreshed trajectories, and a claim of smoothing from that description
would need its own quantitative proof. The constants in NLE1.3 worsen
like epsilon^(-sigma) and H/epsilon; these losses cannot be silently
discarded in an epsilon-to-zero limit. The sharper NLE1.5 only improves
the loss while F itself remains small. No conclusion for the full target
is asserted.
