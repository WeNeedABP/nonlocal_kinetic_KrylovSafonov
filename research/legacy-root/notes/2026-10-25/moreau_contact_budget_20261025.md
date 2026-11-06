# A logarithmic collision budget at kinetic Moreau contacts

Version MCB1, 2026-10-25. **Complete auxiliary candidate, self-checked
only; whole review needed.** The estimate is uniform over the full rough
kernel class. It concerns contact points selected by a nonlinear
regularization, not the original occupation measures and not yet a Holder
estimate. The final missing geometric transfer is stated explicitly.

Throughout write sigma=2s in (0,2), z=(x,v), and

\[
 B=\begin{pmatrix}0&I\\0&0\end{pmatrix},\qquad
 T=\partial_t+Bz\cdot\nabla_z.
\]

Normalize |f|<=1. On the compact equation region under discussion,
f has the explicit local C1(t,x)/C2(v) classical regularity, with
compact-continuous indicated derivatives, and its source has
essential norm at most H. Exterior velocity values need only be
bounded and measurable.

## MCB1 — A kinetic matrix family with an exact contact identity

Put

\[
 \beta=1+\sigma/2,\quad \gamma=1+\sigma,\quad
 c=\frac{\beta^2+2\beta}{2\gamma},\qquad
 A_\kappa=
 \begin{pmatrix}
 c\kappa^\gamma I&\kappa^\beta I\\
 \kappa^\beta I&\kappa I
 \end{pmatrix}.                                  \tag{MCB1.1}
\]

Both A_kappa and A'_kappa are positive definite. Indeed c>1 and

\[
 c\gamma-\beta^2=\frac{1-\sigma^2/4}{2}>0.
\]

The scaling of the two blocks also gives constants depending only on
sigma such that

\[
 A_\kappa\le C_\sigma\kappa A'_\kappa,
 \qquad (A_\kappa^{-1})_{vv}
                  =\frac c{c-1}\kappa^{-1}I.     \tag{MCB1.2}
\]

Choose a fixed b>0 sufficiently small for the chosen compact center
region. Define A_h=(h/b)A_b for h>=b; the resulting family is
continuous and increasing in the matrix order, and its inverse
velocity block is bounded by C_sigma h^(-1)I for every h>0.

Extend f boundedly outside the available spatial strip, solely to
define the following envelope. For centers in the compact region and
0<kappa<=b, every maximizer remains inside the original equation
region if b is small enough. This follows from the displacement
bound below, so no equation is used in the extension.

\[
 U_\kappa(t,z)=\sup_y
 \left[f(t,y)-\tfrac12(y-z)^T A_\kappa^{-1}(y-z)\right].
                                                               \tag{MCB1.3}
\]

At any maximizing point y, the quadratic cost is at most 2 because
|f|<=1 and U_kappa>=f(t,z)>=-1. Thus

\[
 |y_x-x|\le2\sqrt c\,\kappa^{\gamma/2},\qquad
 |y_v-v|\le2\sqrt\kappa.                         \tag{MCB1.4}
\]

For each positive lower cutoff a, U is locally Lipschitz in
(t,z,kappa) on a<=kappa<=b. At almost every differentiability point,
the maximizer is unique, and with p=grad_z U one has

\[
 y=z+A_\kappa p,\qquad
 \partial_\kappa U=\tfrac12p^T A'_\kappa p,
 \qquad
 Tf(t,y)=TU_\kappa(t,z)+p^TBA_\kappa p.           \tag{MCB1.5}
\]

The first identity follows by differentiating the quadratic penalty;
different maximizers would give different spatial gradients. The
time derivative is f_t(t,y), and the last identity is then the exact
difference between B y and B z. This is not a coefficient-freezing
approximation.

One optional algebraic feature of this family is worth recording.
With a_kappa=kappa^(1-sigma/2)/beta and S_kappa=Sym(B A_kappa),

\[
 S_\kappa-\tfrac{a_\kappa}{2}A'_\kappa
 =\begin{pmatrix}
 \frac{2-\sigma}{8}\kappa^\beta I&0\\
 0&-\frac1{2\beta}\kappa^{1-\sigma/2}I
 \end{pmatrix}.                                  \tag{MCB1.6}
\]

This isolates the favorable spatial-gradient term and the remaining
velocity-gradient term. No absorption claim is made from MCB1.6.

## MCB2 — Positive collision is controlled by envelope increments

At a contact y=y_kappa(t,z), set

\[
 P_\kappa(t,z)=\int_{\mathbb R^d}
        (\delta_w^2 f(t,y))_+|w|^{-d-\sigma}\,dw.
\]

There is C depending only on d,sigma such that

\[
 P_\kappa(t,z)\le C\int_{4\kappa}^{\infty}
    [U_h(t,z)-U_\kappa(t,z)]^{1-\sigma/2}
                            h^{-1-\sigma/2}\,dh.\tag{MCB2.1}
\]

Changing the fixed lower factor 4 only changes C; the proof below
chooses the inverse-block constant large enough to obtain that
factor exactly. The inequality holds for every contact selection.

### Proof

Write Q_h(d)=d^T A_h^(-1)d/2 and d=y-z. The contact inequality gives

\[
 \delta_w^2 f(t,y)
 \le w^T(A_\kappa^{-1})_{vv}w
 \le C_0|w|^2/\kappa,\qquad C_0=c/(c-1).         \tag{MCB2.2}
\]

For any h>=kappa, the two competitors y+(0,w) and y-(0,w) give,
after averaging their lower bounds for U_h,

\[
 U_h-U_\kappa
 \ge\tfrac12\delta_w^2f(t,y)+Q_\kappa(d)-Q_h(d)
                    -\tfrac12w^T(A_h^{-1})_{vv}w
 \ge\tfrac12\delta_w^2f(t,y)-\frac{C_0|w|^2}{2h}.
                                                               \tag{MCB2.3}
\]

The favorable difference of quadratic costs is nonnegative by
matrix monotonicity; in particular no uncontrolled linear tilt term
is discarded.

If delta_w^2 f>r>0, choose h=4C_0|w|^2/r. Then MCB2.2 ensures
h>4kappa, and MCB2.3 gives U_h-U_kappa>3r/8. Hence the layer-cake
formula and polar coordinates give

\[
 \begin{aligned}
 P_\kappa
 &\le C\int_0^4\int_0^\infty
  1_{\{4C_0\rho^2/r>4\kappa\}}
  1_{\{U_{4C_0\rho^2/r}-U_\kappa>r/4\}}
                         \rho^{-1-\sigma}\,d\rho\,dr\\
 &\le C\int_{4\kappa}^\infty h^{-1-\sigma/2}
             \int_0^{\min(4,4[U_h-U_\kappa])}
                         r^{-\sigma/2}\,dr\,dh.
 \end{aligned}
\]

The inner integral is bounded by C[U_h-U_kappa]^(1-sigma/2), since
sigma<2. This proves MCB2.1. All terms are nonnegative, so the
Tonelli exchanges need no extra integrability premise. The
right-hand side is finite for every positive kappa.

## MCB3 — Sublinear growth over logarithmically many scales

Let 0<a<b and L=log(b/a)>=1. Uniformly at every fixed center (t,z),

\[
 \int_a^b\kappa^{\sigma/2}P_\kappa(t,z)
                                      \frac{d\kappa}{\kappa}
 \le C L^{\sigma/2}.                            \tag{MCB3.1}
\]

Here and below the inequality can be applied at the almost-everywhere
unique contacts; MCB2.1 supplies a measurable majorant independent
of a contact choice.

For the proof write V(l)=U_(exp l)(t,z). It is nondecreasing and has
oscillation at most 2. With q=1-sigma/2 in (0,1), MCB2.1 and h=e^r
kappa reduce the left side to at most

\[
 C\int_{\log4}^{\infty}e^{-\sigma r/2}
   \int_{\log a}^{\log b}[V(l+r)-V(l)]^q\,dl\,dr.
\]

The elementary telescoping integral satisfies

\[
 \int_{\log a}^{\log b}[V(l+r)-V(l)]\,dl\le2r.
\]

Jensen's inequality for the concave power q therefore bounds the
inner integral by L^(1-q)(2r)^q. The remaining exponentially
weighted r integral is finite, yielding MCB3.1. In particular the
average normalized positive collision over these logarithmic scales
is at most C L^(-(1-sigma/2)), independently of the regularity of f.

## MCB4 — The full equation controls negative collision as well

Let psi>=0 be C1 and compactly supported in a fixed interior
time-phase region. Choose b as in MCB1 so every contact from
supp psi, 0<kappa<=b, remains in a slightly larger fixed compact
equation region. Define

\[
 N_\kappa(t,z)=\int_{\mathbb R^d}
          (\delta_w^2 f(t,y_\kappa))_-|w|^{-d-\sigma}\,dw.
\]

Then

\[
 \begin{aligned}
 &\int\psi(t,z)\int_a^b\kappa^{\sigma/2}
                  [P_\kappa+N_\kappa+|Tf(t,y_\kappa)|]
                      \frac{d\kappa}{\kappa}\,dt\,dz\\
 &\quad\le C\|\psi\|_{L^1}L^{\sigma/2}
       +C\|\psi\|_{L^1}
       +C b^{\sigma/2}
          [(1+H)\|\psi\|_{L^1}+\|T\psi\|_{L^1}].
 \end{aligned}                                  \tag{MCB4.1}
\]

C depends only on structural parameters and the fixed interior
geometry; it has no dependence on a, derivatives of f, or coefficient
oscillation. Lebesgue measure dt dz is measure of the **envelope
centers**, not of the original contact points.

### Essential-source inequality at every possible contact

Choose a fixed receiving radius r_0 so the corresponding velocity
neighborhoods of all contacts stay in the classical domain. The
truncated extremals are continuous on that compact region, by local
Hessian domination and compact annular continuity. The essential
source and exterior bound therefore yield at every such point,
after extending the almost-everywhere continuous inequalities,

\[
 N(y)\le C P(y)+C(1+H)-\frac2\lambda Tf(y),
 \qquad |Tf(y)|\le C[P(y)+N(y)]+H+C.              \tag{MCB4.2}
\]

To see the first formula directly, use
Tf<=(Lambda/2)P_(<r0)-(lambda/2)N_(<r0)+H+C for the truncated
operator. Both omitted tails are bounded by a fixed constant, giving
the full P,N version. The lower extremal gives the second formula.
No exceptional original base point is silently evaluated through a
possibly singular contact map.

### Integration of the transport and quadratic terms

The positive term is MCB3. At almost every center and scale, MCB1.5
gives Tf(y)=TU_kappa+p^TBA_kappa p. By the block scaling and
positive definiteness,

\[
 |\kappa^{\sigma/2}p^TBA_\kappa p|
 \le C p^TA_\kappa p
 \le C\kappa p^TA'_\kappa p.
\]

At fixed (t,z), integrating in kappa and using MCB1.5 gives

\[
 \int_a^b |\kappa^{\sigma/2}p^TBA_\kappa p|
                                      \frac{d\kappa}{\kappa}
 \le C[U_b-U_a]\le C.                            \tag{MCB4.3}
\]

Define

\[
 \Theta(t,z)=\int_a^b\kappa^{\sigma/2}U_\kappa(t,z)
                                      \frac{d\kappa}{\kappa}.
\]

Since |U_kappa|<=1, |Theta|<=2b^(sigma/2)/sigma. The vector field
Bz has zero divergence. Compact support of psi and integration by
parts therefore show

\[
 \left|\int\psi\int_a^b\kappa^{\sigma/2}TU_\kappa
                   \frac{d\kappa}{\kappa}\right|
 =\left|\int\Theta T\psi\right|
 \le\frac2\sigma b^{\sigma/2}\|T\psi\|_{L^1}.    \tag{MCB4.4}
\]

For a>0 the local Lipschitz bounds justify these weak derivatives and
Fubini; all final constants are independent of a. Integrate the
first inequality of MCB4.2 and use MCB3, MCB4.3 and MCB4.4. This
bounds N. The second inequality of MCB4.2 then bounds the absolute
transport value and proves MCB4.1.

## What this does and does not establish

MCB4.1 is a uniform full-kernel estimate on the singular collision
gap at nonlinear contacts, averaged in logarithmic regularization
scale and compactly in center spacetime. It retains radial kernel
complexity instead of assigning a separate coefficient entropy to
every jump shell. A lower-envelope counterpart follows by applying
the same construction to -f.

The contact map y_kappa=z+A_kappa grad U_kappa can compress center
measure. No uniform inverse-Jacobian bound, projected-source
occupation bound, or oscillation estimate has been deduced. In
particular MCB4.1 is not an integral ABP theorem for arbitrary phase
sources; those stronger statements have separate obstructions in
this repository. Ordinary joint affine-contact measure arguments
are also insufficient, as KABP5 shows.

The concrete next obligation is to use the two upper/lower contact
budgets together with the kinetic transport identity to control
spatial compression or obtain a common positive-duration comparison
set. Qualitative contact-map monotonicity alone does not provide that
control. Until such a transfer is proved, the unrestricted Holder
estimate remains unresolved.
