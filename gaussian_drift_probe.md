# Gaussian Fisher deficit: a collision constraint near deterministic posterior fibers

Version GDP2, 2026-10-24. New auxiliary candidate, self-checked; separate whole-note
reconstruction pending. This note does not establish projected occupation or
the target Holder estimate. It retains the Gaussian observation structure and
does not invoke a stability statement for arbitrary small spatial drifts.

The full target, procedure and motivating actual-law potential interface are in
`checkpoint.md`, `mathematical_research_goal.md` and
`gaussian_label_potential.md`. The latter gives, in one dimension and
`beta=2-sigma in (0,1)`, the exact Gaussian-observed equation. The new
calculation below instead uses the original positive, even jump collision
directly; it does not depend on that potential candidate. It works for
`0<sigma<2`. Its velocity jumps are truncated at size one. Larger increments,
spatial transport, and killing remain separate obligations.

## GDP1 — A nonnegative first variation of the Gaussian Fisher deficit

Let `mu` be a nonzero finite positive velocity measure, of mass `M`, supported
on `[-R,R]`, and let `m>0`. Write `G_m` for the Gaussian density of variance
`m`, and set

    p=G_m*mu,
    B(y)=y+m partial_y log p(y),
    D_m(mu)=M/m-integral |p_y|^2/p.

If `V` has law `mu/M` and `Z` is independent `N(0,m)`, then

    B(y)=E[V | V+Z=y],
    D_m(mu)=(M/m^2) E Var(V | V+Z) >= 0.             (GDP1.1)

Thus `|B|<=R`. For a compactly supported signed perturbation `nu`, the
first variation wherever the positive-measure variation is admissible is

    delta D_m(mu)[nu]=integral d_mu(v) nu(dv),

    d_mu(v)=(1/m^2) integral G_m(z) [B(v+z)-v]^2 dz
           >=0.                                    (GDP1.2)

In particular, by homogeneity,

    integral d_mu dmu=D_m(mu).                      (GDP1.3)

Here is the calculation, including the mass term. Put `ell=log p`.
The first variation of `I(p)=integral p_y^2/p` is
`-2 ell_yy-ell_y^2`. Consequently the first variation of `D_m` at an
added point mass at `v` is

    1/m+integral G_m(y-v)[2 ell_yy(y)+ell_y(y)^2]dy.

Gaussian integration by parts converts the middle term to
`2 integral G_m(y-v)(y-v)ell_y(y)/m`. Since
`integral G_m(y-v)(y-v)^2/m^2=1/m`, completion of the square gives
GDP1.2. For compactly supported perturbations, Gaussian tail bounds and
the bounded posterior mean justify differentiation and integration by parts.
Formula GDP1.3 also follows directly from conditional expectation.

The functional `D_m` is homogeneous and concave, because Fisher information
is convex. The nonnegative formula GDP1.2 is stronger than that observation:
it identifies the pointwise first variation as an estimation error.

## GDP2 — Small posterior variance forces a nearly constant compact prior

For every probability measure `mu` supported on `[-R,R]`,

    (exp(-R^2/m)/sqrt(2)) Var(mu)
       <=m^2 D_m(mu)<=Var(mu).                      (GDP2.1)

The upper bound is the error bound of the constant estimator. For the lower
bound, the conditional-variance two-copy identity gives

    m^2 D_m(mu)
      =(1/2) integral integral (u-v)^2 mu(du)mu(dv)
          integral G_m(y-u)G_m(y-v)/p(y)dy.          (GDP2.2)

Because `p(y)<=(2 pi m)^(-1/2)`, the inner integral is at least

    sqrt(2 pi m) integral G_m(y-u)G_m(y-v)dy
       =2^(-1/2) exp(-(u-v)^2/(4m))
       >=2^(-1/2)exp(-R^2/m).

The remaining half-pair second moment is `Var(mu)`, proving GDP2.1.
For a finite measure, apply this to `mu/M`; the deficit is homogeneous,
so the normalized quantity is `D_m(mu)/M`.

Compact support is essential to the uniform constant in this argument.
Separated velocity modes may have small posterior variance despite large
prior variance if their separation is allowed to become arbitrarily large.
The displayed constant is already exponentially small when `R^2/m` is large.

## GDP3 — Uniform convexity of the collision first variation

For every `R>=0` and `m>0` there is `delta_*=delta_*(R,m)>0` such that

    D_m(mu)<=delta_* M
       ==> d_mu''(u)>=1/m^2 for all |u|<=R+1.        (GDP3.1)

This fact depends only on the Gaussian observation and compact support,
not on any collision kernel.

Normalize `M=1` and suppose the assertion fails. There are priors `mu_n`
on `[-R,R]` with `D_m(mu_n)->0` and points `u_n in [-R-1,R+1]` where
`d_(mu_n)''(u_n)<1/m^2`. By GDP2 their variances tend to zero. Passing to
a subsequence, their means tend to some `a in [-R,R]` and `mu_n` converge
weakly to `delta_a`.

For every fixed `y`, numerator and denominator in

    B_n(y)=integral vG_m(y-v)mu_n(dv)
                 /integral G_m(y-v)mu_n(dv)

converge to those for `delta_a`; the limiting denominator is positive.
Hence `B_n(y)->a`, and `|B_n(y)|<=R`. Formula GDP1.2 gives

    m^2 d_mu(u)=(G_m*B^2)(u)-2u(G_m*B)(u)+u^2,

    m^2 d_mu''(u)
      =(G_m''*B^2)(u)-2u(G_m''*B)(u)
                          -4(G_m'*B)(u)+2.          (GDP3.2)

Dominated convergence in the Gaussian derivative convolutions is uniform
on the compact `u` interval. For example, derivatives of the Gaussian
uniformly over `|u|<=R+1` have an integrable Gaussian-tail envelope.
Pointwise convergence follows by dominated convergence; the next Gaussian
derivative bounds these convolutions' derivatives uniformly and supplies
equicontinuity, so convergence is uniform on the compact interval.
Thus `d_(mu_n)''` converges uniformly there to `2/m^2`: at `delta_a`,
`d(u)=(u-a)^2/m^2`. This contradicts the selected points and proves GDP3.1.

No explicit numerical value for `delta_*` is claimed, and there is no
claim of uniformity when `m=kappa(2-sigma)` tends to zero.

## GDP4 — Positive original collision contribution

Let `K(v,w)` be measurable and even in `w`, and for `0<|w|<1` satisfy

    lambda |w|^(-1-sigma)<=K(v,w)<=Lambda |w|^(-1-sigma),
    0<sigma<2,  0<lambda<=Lambda.

Define its collision first variation by the absolutely convergent integral

    C_K(mu)=integral mu(dv) integral_0^1
         [d_mu(v+w)+d_mu(v-w)-2d_mu(v)]K(v,w)dw.
                                                        (GDP4.1)

Then the new coercivity statement is

    D_m(mu)<=delta_*(R,m)M
       ==> C_K(mu)>=lambda M/[(2-sigma)m^2].         (GDP4.2)

Indeed, GDP3.1 and the integral form of the centered Taylor difference give,
for `|v|<=R` and `0<w<1`,

    d_mu(v+w)+d_mu(v-w)-2d_mu(v)>=w^2/m^2.

Integrate against the lower kernel bound. The upper bound `Lambda` ensures
absolute convergence of GDP4.1 but is absent from the positive lower bound
and from `delta_*`.

The first-variation interpretation requires no infinite-rate chain rule.
For each `epsilon>0`, freeze the kernel and set

    nu_epsilon=L_(epsilon<|w|<1)^*mu.

This finite signed measure is supported on `[-R-1,R+1]`. Its negative part
is bounded by `r_epsilon(v)mu(dv)`, where the total outgoing rate
`sup_v r_epsilon(v)` is finite. Thus `mu+theta nu_epsilon` is a positive
measure for sufficiently small nonnegative `theta`. GDP1 applies to this
actual positive variation and gives

    d/dtheta D_m(mu+theta nu_epsilon)|_(theta=0+)
      =integral mu(dv) integral_epsilon^1
               [d_mu(v+w)+d_mu(v-w)-2d_mu(v)]K(v,w)dw.
                                                        (GDP4.3)

The `C^2` bound of `d_mu` on the expanded compact support dominates the
centered difference by `Cw^2`. Dominated convergence sends `epsilon` to
zero in GDP4.3 and gives exactly GDP4.1. Before passage to the limit the
positive lower bound is

    lambda M(1-epsilon^(2-sigma))/[(2-sigma)m^2].     (GDP4.4)

This is a frozen collision-direction statement, not a chain-rule assertion
for an arbitrary limiting kinetic measure or its spatial disintegration.

## GDP5 — What remains when spatial transport is restored

For a sufficiently smooth rapidly decaying kinetic density, write
`p=G_m*mu`, `ell=log p`, `U=-m ell_v`, and

    V_post=m+m^2 ell_vv=m partial_v B>=0.

Under pure original transport `T mu=0`, Gaussian observation gives

    T p=-m partial_xv p.

Direct Fisher differentiation then yields

    (d/dt) D_m(mu_t)
       =(2/m^2) integral p V_post partial_x U.       (GDP5.1)

Here the definition of `D_m` includes integration in `x`, and the mass
is conserved. For example,

    (d/dt) I_v(p)
       =-2 integral p ell_x ell_v
          +2m integral p ell_xv ell_vv,

which is GDP5.1 after integration by parts and
`V_post=m(1+m ell_vv)`.

Thus GDP4 gives actual collision opposition to a nearly deterministic
posterior, while GDP5 retains the signed variance-weighted compression.
This is the same kind of weighted transport term appearing in the existing
latent Bessel information budget. Its size or sign is not controlled here.
The bound `V_post` small does not justify discarding its product with
`partial_x U`; that derivative can be large. Moreover GDP4 was a frozen
velocity-fiber first variation, and a rough-law spacetime chain rule and
the finite-source/killing terms require their own justification.

The restriction to jumps below one in GDP4 is deliberate. For a compact
prior, `|B|<=R` implies that `d_mu(v)` grows quadratically at infinity.
Its pairing with the full stable tail may therefore give an infinite
positive collision first variation, although `D_m` itself is bounded by
`M/m`. A finite total tail rate does not bound this unbounded
first-variation test. A stopped law adds exit losses requiring separate
evaluation and chain-rule arguments. GDP4 does not assert that the law
stays inside the compact prior interval after a collision.

Consequently no low-posterior-variance occupation estimate, one-threshold
projected occupation bound, or Holder conclusion follows from this note.
The substantive new result is GDP4.2 with its compact-prior Gaussian proof;
the remaining transport and rough chain-rule interfaces are displayed rather
than assumed.
