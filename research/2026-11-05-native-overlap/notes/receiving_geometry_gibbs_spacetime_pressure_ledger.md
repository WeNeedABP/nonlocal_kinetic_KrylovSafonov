# The Gibbs spacetime ledger retains covariance, third flux and original rows

Date: 2026-11-05. Author: `/root/receiving_pressure`.
Abbreviation: GSP.

Claim status: **WRITTEN EXACT-IDENTITY PROOF; independent audit requested.**
The identities below expose a possible signed cancellation of Gibbs
expansion. They do not bound its remaining collision/flux terms and do
not prove endpoint coverage.

## 1. Relation to existing identities and exact setup

SSI, `../../2026-11-04-window/core_soft_minimum_transport_jacobian.md`,
blob `29b5127ee3b9df25b56830d5b89b03ddf6d14a24`, already proves the
soft-height/Jacobian identity. MPE,
`../../2026-10-29-window/root_matrix_pressure_entropy.md`, blob
`2cfd792ddee298a6fb368978e95f2f5f427ad6a4`, already derives the
covariance/third-moment determinant identity for an actual martingale
law. The present calculation specializes the same elementary moment
algebra to the **actual Gibbs weight of the native classical field**.
Its reaction is not the positive quadratic production of an actual
martingale. That distinction is kept below.

Work on a fixed classical spacetime region. Fix a smooth nonnegative
compactly supported velocity density `chi`, positive on an open set
not contained in an affine hyperplane, and parameters `b,theta>0`
and a center `c`. All these parameters are fixed. Let `h(t,x,v)` be
smooth on this velocity support, with its original full nonlocal
operator defined, and retain the exact function

\[
 g(t,x,v)=T h(t,x,v)+L_{k(t,x,v,\cdot)}h(t,x,v).
                                                               \tag{GSP1}
\]

No derivative of the row is used. Define the unnormalized Gibbs weight,
its spatial mass and conditional moments by

\[
 q=\chi(v)e^{-[h+b|v-c|^2]/\theta},\quad
 \rho=\int q\,dv,\quad H=-\theta\log\rho,\quad
 \beta=\rho^{-1}\int vq\,dv,
\]
\[
 \xi=v-\beta,\qquad
 \Sigma_{ab}=E[\xi_a\xi_b],\qquad
 C_{abk}=E[\xi_a\xi_b\xi_k].                           \tag{GSP2}
\]

Expectations use `q/rho` at the same source `(t,x,c)`. For each fixed
smooth field, `rho>0` and `Sigma` is positive definite, because the
Gibbs density is positive on the admitted open velocity set. A uniform
lower eigenvalue bound is not assumed. Work first on compact regions
where all derivatives and integrations below are legitimate.

The velocity cutoff only weights the sources in (GSP2). It does not
delete any receiving tail from `L_k h` in (GSP1). In particular the
operator in the following formulas remains the literal original-row
operator at each velocity.

## 2. Gibbs reaction and the complete conditional covariance equation

Since the prior and quadratic penalty do not depend on `(t,x)`,

\[
 Tq=rq,\qquad
 r=-\frac{Th}{\theta}=\frac{L_kh-g}{\theta}.           \tag{GSP3}
\]

This is an exact transport-reaction equation for a weight. It is not
a Fokker--Planck equation for the original kinetic law. Put
`D_beta=partial_t+beta dot grad_x`. Its zeroth and first moments give

\[
 \partial_t\rho+\operatorname{div}_x(\rho\beta)=\rho E[r],
\]
\[
 D_\beta\beta+\rho^{-1}\operatorname{div}_x(\rho\Sigma)
        =E[\xi r].                                    \tag{GSP4}
\]

The exact covariance equation is

\[
 D_\beta\Sigma_{ab}
  +\Sigma_{ak}\partial_k\beta_b
  +\Sigma_{bk}\partial_k\beta_a
  +\rho^{-1}\partial_k(\rho C_{abk})
    =E[(\xi_a\xi_b-\Sigma_{ab})r].                    \tag{GSP5}
\]

For a direct check, multiply `Tq=rq` by `xi_a xi_b`, integrate, and
also differentiate those central factors. Their material derivative
contains `-D_beta beta-xi_k partial_k beta`; the two terms involving
`D_beta beta` disappear because `E[xi]=0`. Subtract the zeroth-moment
reaction from the derivative of `rho Sigma`. This gives exactly
(GSP5), including the centered reaction and full third flux.

Set the Mahalanobis square

\[
 Q(v)=\xi^T\Sigma^{-1}\xi,\qquad E[Q]=d.
\]

Contracting (GSP5) with `Sigma^(-1)` yields

\[
 D_\beta\log\det\Sigma+2\operatorname{div}_x\beta
    +\rho^{-1}(\Sigma^{-1})_{ab}\partial_k(\rho C_{abk})
  =-\theta^{-1}E[(Q-d)Th].                            \tag{GSP6}
\]

The inverse covariance and the third moment are not omitted. This
is the Gibbs-reaction counterpart of MPE2; replacing its right side
by a positive elliptic production matrix would be unjustified.

## 3. The signed expansion cancels in a height--covariance quantity

SSI gives

\[
 D_\beta H=E[Th]+\theta\operatorname{div}_x\beta.
\]

Introduce

\[
 F=H+\frac\theta2\log\det\Sigma,\qquad
 \omega(v)=1+\frac d2-\frac{Q(v)}2.
\]

Combining the two exact equations cancels the explicit expansion rate:

\[
 D_\beta F
   =E[\omega Th]
      -\frac{\theta}{2\rho}(\Sigma^{-1})_{ab}
                                      \partial_k(\rho C_{abk})
\]
\[
 \phantom{D_\beta F}
   =E[\omega g]-E[\omega L_kh]
      -\frac{\theta}{2\rho}(\Sigma^{-1})_{ab}
                                      \partial_k(\rho C_{abk}).
                                                               \tag{GSP7}
\]

This is a signed identity. The weight `omega` need not be nonnegative,
but its exact mean and absolute mean satisfy

\[
 E[\omega]=1,\qquad E[|\omega|]\le d+1.                \tag{GSP8}
\]

The second inequality follows from `Q>=0` and `E[Q]=d`. In particular
an **absolute** original source cap `|g|<=a` implies
`|E[omega g]|<=(d+1)a`, with no lower covariance eigenvalue in this
bound at the points where that cap is valid. An essential cap gives
this statement for almost every `(t,x)`, by Fubini. It does not by
itself give a trace on one prescribed Gibbs trajectory. A pointwise
cap does; an essential cap also suffices for almost every trajectory
of a fixed smooth Gibbs flow started with an absolutely continuous
spatial distribution. The latter statement follows by its classical
nonvanishing spatial Jacobian and Fubini. It is not asserted for a
prescribed native minimum location.

A merely one-sided source inequality cannot be substituted
inside this signed weight; its slack must be retained if the exact
source (GSP1) is not used.

Along a fixed smooth Gibbs flow `X'=beta(t,X,c)`, integrate (GSP7)
with both endpoint values of `F`. Equivalently (GSP6) gives

\[
\begin{split}
 \theta\log J_{t_0,t_1}
  +\frac\theta2[\log\det\Sigma]_{(t_0,X_{t_0})}^{(t_1,X_{t_1})}
 ={}&-\frac12\int_{t_0}^{t_1}E[(Q-d)Th](t,X_t)dt\\
    &-\frac\theta2\int_{t_0}^{t_1}
        \rho^{-1}(\Sigma^{-1})_{ab}
                      \partial_k(\rho C_{abk})(t,X_t)dt.
\end{split}                                                   \tag{GSP9}
\]

Thus narrowing of the conditional velocity covariance can accompany
spatial expansion. In dimensions greater than one the determinant,
not a scalar variance substituted without proof, is the exact object.

## 4. Relative minima introduce exactly one scalar time term

Suppose `h=e+m(t)`, where the actual finite-index minimum is locally
Lipschitz. Using `e` instead of `h` multiplies `q` and `rho` by
`exp(m/theta)`. It leaves `beta`, `Sigma`, `C`, `Q` and `omega`
unchanged, and replaces `F` by `F-m`. Consequently

\[
 D_\beta(F-m)
  =E[\omega g]-m'(t)-E[\omega L_kh]
     -\frac\theta{2\rho}(\Sigma^{-1})_{ab}
                                      \partial_k(\rho C_{abk}).
                                                               \tag{GSP10}
\]

The spatial flux in (GSP10) is unchanged by the scalar factor. The
coefficient of `m'` is exactly one, by (GSP8). Its integral is the
actual endpoint increment of the minimum; no quadrature of a rough
limiting derivative is needed. On a GBR good block, the full scalar
variation is bounded by the source integral plus the nonnegative
minimum-defect mass. On passing to native limits, any singular minimum
loss still belongs to that measure and must be retained.

The CML common compact makes all fixed-velocity Gibbs flows remain
in one natural-scale source compact on the unit rescaled time block:
their speed is bounded by the fixed velocity support. The underlying
exact SPC barrier formula supplies an absolute compact source bound
for the barrier contribution there before the native limit. The
normalized original forcing has its stated essential or pointwise
cap. Thus the source part is paid in the full spacetime formula below,
or along the source-admissible flows specified after (GSP8). No
unproved source trace at a prescribed minimum-started Gibbs flow is
inserted. Even with a pointwise cap, these observations supply no
bound for the other two integrals in (GSP10).

## 5. Full spacetime form, including mass reaction and time faces

Let `eta(t,x)` be a smooth compact spatial cutoff, and integrate from
`t_0` to `t_1`. All expectations and moments below use the same Gibbs
weight. The exact weak form is

\[
\begin{split}
 &\left[\int \eta\rho F\,dx\right]_{t_0}^{t_1}
   -\int_{t_0}^{t_1}\!\!\int
       \rho F(\partial_t\eta+\beta\cdot\nabla_x\eta)\,dxdt\\
 &\quad=\int_{t_0}^{t_1}\!\!\int
       \eta\rho\left(E[\omega Th]-\frac F\theta E[Th]\right)dxdt
    +\frac\theta2\int_{t_0}^{t_1}\!\!\int
       \rho C_{abk}\partial_k\bigl(\eta(\Sigma^{-1})_{ab}\bigr)dxdt.
\end{split}                                                   \tag{GSP11}
\]

Indeed the continuity equation in (GSP4) has reaction
`rho E[r]=-rho E[Th]/theta`. Multiplying the material equation for
`F` by `rho` therefore produces the extra term
`-rho F E[Th]/theta`; it is absent only for a separately justified
conservative weight. Spatial integration by parts produces the last
term in (GSP11) with the displayed **positive** sign. All time faces
are explicit. No spatial cutoff can be removed without its own
integrability argument.

Substitution of `Th=g-L_kh` in (GSP11) retains the true original
source, receiving means, and source-row dependence. Simply integrating
the third-flux divergence to zero would miss the derivative of the
inverse covariance and cutoff. Simply declaring the Gibbs weight a
law would miss its mass reaction.

## 6. A useful bound that does not by itself control height

When `h>=0` and `chi<=M`, the unnormalized Gibbs weight satisfies
`q<=M`. The normalized density is therefore at most `M/rho`.
Its differential entropy and the Gaussian maximum-entropy inequality
give the elementary determinant bound

\[
 \det\Sigma\ge(2\pi e)^{-d}(\rho/M)^2.                \tag{GSP12}
\]

For completeness, `int pi log pi<=log(M/rho)` for `pi=q/rho`.
Nonnegativity of its relative entropy to the Gaussian with the same
mean and covariance gives
`int pi log pi>=-d log(2pi e)/2-log(det Sigma)/2`.
Combining them proves (GSP12). This argument uses no regularity or
source equation and is valid for the present compact smooth density.

Consequently

\[
 F\ge-\theta\log M-\frac{d\theta}{2}\log(2\pi e),
\]
\[
 \rho^p(\det\Sigma)^{-(p-1)/2}
   \le(2\pi e)^{d(p-1)/2}M^{p-1}\rho
       \quad(p>1).                                    \tag{GSP13}
\]

This bounds the Gibbs compression-canceling entropy by its own mass
on bounded spatial regions. It does **not** bound `H` from above:
`H` may grow while `log det Sigma` decreases, leaving `F` bounded.
That is precisely the velocity-concentration alternative exposed by
(GSP9). It must be excluded or paid using additional native structure.

## 7. Remaining quantitative terms

The source mean and the exact minimum increments have controlled
budgets on the CML/GBR block in the source conventions just specified.
The full weak formula additionally retains its mass reaction. Even
under a pointwise source cap, the two unpaid quantities in the flow
identity are

\[
 \int E[\omega L_{k(t,X_t,v,\cdot)}h]dt,
 \qquad
 \int\rho^{-1}(\Sigma^{-1})_{ab}
                            \partial_k(\rho C_{abk})dt,
\]

together with the endpoint covariance when converting back from `F`
to `H`. The first uses off-contact sources drawn from a changing Gibbs
weight. A hard-contact curvature budget cannot be assigned to it.
The second is signed and contains inverse covariance. It is not paid
by a uniform bound on the velocity support alone.

FGR's actual free-transport calibration has `Th=0`. In that case the
right side of (GSP9) contains only the full third flux and covariance
endpoints, and SSI directly bounds the integrated logarithmic Jacobian
by the small height oscillation. Dropping these signed terms would
lose the mechanism seen in that example.

The next test is a native bound for the **combined** two unpaid terms
and the covariance face, with their signs preserved. Separately bounding
instantaneous expansion by receiving transport is refuted by FGR.
The present identities identify the exact spacetime obligation rather
than discharge it.
