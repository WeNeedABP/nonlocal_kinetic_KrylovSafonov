# Spatial Legendre contacts retain a nonnegative receiver loss

Author: `/root/kinetic_abp`, 2026-10-25.

Status: author-checked exact contact algebra and finite-jump convexity
identity. The suggested absorption of a kinetic cofactor/rotation cost
is open. No general obstacle existence, nonsmooth normal-image formula,
projected occupation estimate, or Holder estimate is claimed.

## SLR1. Exact identity at a genuine interior spatial contact

Let Omega be a bounded convex spatial domain. Let U(t,x,v) be bounded,
continuous up to its spatial boundary, and smooth enough locally for the
derivatives below. Define

\[
 F(t,p,v)=\sup_{x\in\overline\Omega}[U(t,x,v)-p\cdot x].
 \tag{SLR1.1}
\]

Thus F is convex in p and has bounded p-slopes. At the point under
consideration assume the maximizing x_*=x_*(t,p,v) is unique, interior,
and nondegenerate with `D_xx U` strictly negative definite. The local
smooth envelope identities are

\[
 F_p=-x_*,\quad F_t=U_t(t,x_*,v),\quad F_v=U_v(t,x_*,v),
 \quad U_x(t,x_*,v)=p.
 \tag{SLR1.2}
\]

Freeze only the *actual base state* `(t,x_*,v)` of an admissible
increment-even kernel. Its action on F in the receiver velocity is

\[
 \mathscr L^{p}_k F
 =\operatorname{PV}\int[F(t,p,v+w)-F(t,p,v)]
        k(t,x_*,v,w)|w|^{-d-\sigma}dw.
\]

For every receiver define

\[
 W(t,p,v;w)=F(t,p,v+w)-U(t,x_*,v+w)+p\cdot x_*\ge0,
 \qquad N=\int W\,k(t,x_*,v,w)|w|^{-d-\sigma}dw.
 \tag{SLR1.3}
\]

At w=0, W and its first receiver derivative vanish. The smooth local
contact makes `W=O(|w|^2)` nearby; boundedness gives the tail bound.
Hence N is finite for every sigma<2 in this stated smooth setting.
If `r=TU-L_kU` at the physical contact, the exact identity is

\[
 \boxed{\quad F_t+v\cdot p-\mathscr L^{p}_kF=r-N.\quad}
 \tag{SLR1.4}
\]

Indeed `L_k^pF-L_kU=N`, directly from equality at the base. In
particular the entire receiver mismatch is a nonnegative loss, with
`N>=lambda integral W |w|^(-d-sigma)dw`. No coefficient derivative
or comparison at different base states is used.

For a sufficiently smooth actual supercaloric obstacle solution U,
one may take r to be its reaction. If the obstacle equation has been
proved with `r>=0` supported on genuine obstacle contacts, that is
additional useful information. It is not a theorem about existence
or complementarity of the all-controlled-laws value merely from
writing down SLR1.1. For a smooth Pucci obstacle equation, choose
the admissible extremizing kernel at the physical base to realize
`M^+U`; the same identity then applies.

## SLR2. The loss contains an exact finite-jump Bregman cost

Let the spatial concave majorant be

\[
 \overline U(t,x,v)=\inf_q[F(t,q,v)+q\cdot x]\ge U(t,x,v).
\]

Fix a receiver v'=v+w. Since x_* is interior, choose any supporting
q at that point for the finite concave majorant, so

\[
 \overline U(t,x_*,v')=F(t,q,v')+q\cdot x_*,
 \qquad -x_*\in\partial_pF(t,q,v').
\]

There is the exact decomposition

\[
 \begin{split}
 W(t,p,v;w)={}&F(t,p,v')-F(t,q,v')
                       +x_*\cdot(p-q)\\
 &+\overline U(t,x_*,v')-U(t,x_*,v').
 \end{split}
 \tag{SLR2.1}
\]

Both terms are nonnegative. The first is the convex Bregman remainder
of the receiving function F with its supporting subgradient -x_*.
This statement does not require U to be spatially concave at every
receiver. It explicitly retains the majorant gap in the second line.

If F is twice differentiable along the p-segment, the first term is

\[
 \int_0^1(1-\theta)(p-q)^T
 F_{pp}(t,q+\theta(p-q),v')(p-q)d\theta.
 \tag{SLR2.2}
\]

Under the *additional* global convex H-smoothness condition
`0<=F_pp(t,.,v')<=H I`, it also dominates

\[
 {1\over2H}|F_p(t,p,v')+x_*|^2.
 \tag{SLR2.3}
\]

This follows by applying the descent bound to the convex function
`F(.,v')+x_* dot(.)`, whose minimum occurs at q. No uniform H bound
is supplied by the original hypotheses, so SLR2.3 is conditional.

## SLR3. The smooth local form is a positive mixed Hessian

On a smooth strict-contact patch, differentiating spatial stationarity
gives

\[
 F_{pp}=-(U_{xx})^{-1},\qquad
 F_{vv}-U_{vv}=F_{vp}(F_{pp})^{-1}F_{pv}\succeq0.
 \tag{SLR3.1}
\]

Here all derivatives of U are evaluated at the physical maximizing
point; those of F use the dual variables. Thus, putting
`S=F_vp(F_pp)^(-1)F_pv`,

\[
 W(t,p,v;w)=\tfrac12 w^T S w+o(|w|^2).
 \tag{SLR3.2}
\]

For the small-increment part of N this implies

\[
 {\lambda|S^{d-1}|\over2d(2-\sigma)}\operatorname{tr}S
 \le\liminf_{\rho\downarrow0}{N_{<\rho}\over\rho^{2-\sigma}}
 \le\limsup_{\rho\downarrow0}{N_{<\rho}\over\rho^{2-\sigma}}
 \le {\Lambda|S^{d-1}|\over2d(2-\sigma)}\operatorname{tr}S.
 \tag{SLR3.3}
\]

No radial limit of k is assumed. The two bounds follow by ellipticity,
angular integration of the positive quadratic form, and the uniform
little-o remainder from smoothness. This identifies a nonlocal
version of mixed contact-map energy. It does not by itself control
the finite-scale Hessian or a source Jacobian.

## SLR4. Two limitations of a proposed cofactor absorption

First, small Bregman loss does not automatically make contact positions
close without a curvature bound. The local nonsmooth model

\[
 F(p,v)=\max\{0,p-v\}
\]

has a unit change of its p-slope when v crosses zero at p=0, but
the one-sided supporting Bregman cost from the zero-slope branch to
the receiver v=-h is only h. Its stable integral near h=0 is finite
when sigma<1. This is a contact-map diagnostic, not a classical
solution or a counterexample to the target. It explains why an
unsupported contact-position Lipschitz estimate would fail.

Second, even on a smooth normal-map patch where `x=-F_p` is a
legitimate change of variables, the coefficient in SLR1.4 is
`k(t,x_*(p,v),v,w)` and therefore depends on p. A source integral
weighted by `det F_pp` can map a projected g(t,x_*) to spatial
Lebesgue measure, but the same integration does not remove the
coefficient from the collision term. In fact the exact cancellation
under that normal map is

\[
 \int(\mathscr L_k^pF-N)\det F_{pp}\,dp
       =\int L_kU(t,x,v)\,dx
 \tag{SLR4.1}
\]

on the corresponding genuine-contact image, with the appropriate
restrictions on both sides. The right side has no available sign
for arbitrary base-dependent non-divergence kernels. Ordinary
unweighted Monge--Ampere concavity cannot simply be inserted after
multiplication by k(p,v,w).

The possible new use of N is more specific: a nonnegative cofactor
source weight might retain its finite-jump Bregman dissipation and
pay a kinetic rotation or normal-map variation cost. No such
absorption has been proved here. Also, positive-gradient shocks or
other singular normal images cannot be identified with genuine
obstacle contacts without a separate argument. These are the exact
remaining interfaces, rather than consequences of SLR1.4 alone.
