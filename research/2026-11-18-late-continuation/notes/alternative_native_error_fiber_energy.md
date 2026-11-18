# Native bit and receiving errors are small in the actual mixed-fiber norm

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **NFE31**, version 1.
Status: proved actual-law error estimate, conditional only on the
already stated native budgets. It does not estimate the surviving
spatial covariance in NPR31/NVD31.

Inputs read at this use point are OTF31 v1,
`alternative_ordinary_time_fibers_and_mixed_energy.md`, blob
`d7e33fc1a00bcf907c78071eaec998b9e0753311`, with independent audit
`72f148de59c3b308c189ec8788ffa9c8232fde56`, and NVD31 v1,
`native_velocity_receiving_spatial_covariance.md`, blob
`de5cf1d6db48b46dd2d807d38bf1e5f4b926fad6`. The latter uses NPR31 v2's
same original common law and its feature `0<h<=1`.

## 1. Small mass improves the fiber energy

Use OTF31's actual warmed scalar positive-speed-band occupation

    mu(dt,dx,dv)=dx eta_x(dt,dv),
    nu_x(dt)=eta_x(dt,R).

The inherited constants satisfy

    nu_x([t_*,H])<=A_*,
    nu_x(I)<=C |I|^kappa_t,

and, for small positive `h,r`,

    integral dx (eta_x tensor eta_x)
       {|t-s|<=h, |v-u|<=r}
      <=C h^kappa_t min{1,(r/h^(1/sigma))^kappa_v}.        (NFE1)

Let `mu_e` be any positive actual suboccupation with

    0<=mu_e<=mu,          m=mu_e(total)<=1.

Its kernels satisfy `0<=eta_x^e<=eta_x`. The exact time-potential
bound in OTF11 therefore gives, for every `0<delta<kappa_t`,

    integral dx integral integral |t-s|^(-delta)
                         nu_x^e(dt)nu_x^e(ds)<=C_delta m.     (NFE2)

Indeed the potential of the unweighted `nu_x` is uniformly bounded
in the time center and in a.e. `x`; replace one factor by that potential
and integrate the other against the total mass `m`.

For the mixed energy, the total same-spatial-level pair mass is also
small:

    integral (eta_x^e(total))^2 dx<=A_* m.                 (NFE3)

Combine (NFE1) and (NFE3). If `0<a`, `0<b<kappa_v`, and
`a+b/sigma<kappa_t`, choose any

    max{(a+b/sigma)/kappa_t, b/kappa_v}<theta<1.           (NFE4)

The inequality `min(A,B)<=A^(1-theta)B^theta` bounds the weighted
pair rectangle by

    C m^(1-theta) h^(theta kappa_t)
                 min{1,(r/h^(1/sigma))^(theta kappa_v)}.

The same product layer-cake integration as OTF17 now yields

    integral dx integral integral |t-s|^(-a)|v-u|^(-b)
                   eta_x^e(dt,dv)eta_x^e(ds,du)
                              <=C_(a,b,theta) m^(1-theta).
                                                               (NFE5)

The strict inequalities in (NFE4) are precisely those needed for the
two small-distance integrals. The large-distance terms are bounded by
the corresponding one-variable bounds and (NFE3). For `m>1`, enlarge
the constant using the fixed total occupation mass; the small-mass
form is the relevant one here.

If a signed or complex source measure `zeta` satisfies
`|zeta|<=L mu_e`, both energy bounds hold with the factor `L^2`.
Consequently every bounded original row weight at any one fixed mark
may be retained. No derivative or temporal regularity of that weight
is being assumed.

## 2. The actual native errors have the required small mass

Let `I in {0,1}` be the immutable native color, `f=clip_[0,1] W`, and
let `h=(1+kF)^(-m_0)` be NPR31's feature (the reservoir exponent is
written `m_0` here to distinguish it from the error mass). Work on the
same original true-box-live law as NVD31, on the fixed strip and band
used above. Its stated native budgets give

    sum_i integral h|I-f(t,z)| dmu_i(t,z)<=C alpha+o_j(1),
    integral_0^H a_f(t)dt<=C alpha+o_j(1),

    a_f(t)=sum_i integral dmu_i(t,z) integral
           q(t,z,w)|f(t,x,v+w)-f(t,x,v)|^2 nu(dw).        (NFE6)

The first inequality is pointwise in time as in NVD3. The prelimit
classical index is sent to infinity first with all observer parameters
fixed. The unweighted original occupations remain available to apply
OTF, and the true exit and `h` are simply bounded weights on them.

The direct bit-error suboccupation has weight

                     e_0(t,I,z)=h(t,z)|I-f(t,z)|^2<=1.

Its total mass on the fixed strip is `O(alpha)+o_j(1)` by (NFE6).

More generally let `0<r(t)<=H_0` be any deterministic measurable age
schedule with a fixed upper bound. Define the genuine receiving error

    e_rec(t,I,z)=h(t,z) integral G_(r(t))(y-Xi_(r(t))z)
                          |I-f(t,x,y_v)|^2dy.             (NFE7)

It lies between zero and one. The receiver uses the unchanged global
native field at the same physical `(t,x)` and the actual output velocity
`y_v`; it is not a new physical descendant or a changed prior.
NVD4--5, which dominate TKH's velocity marginal by the genuine mark tail,
give

    sum_i integral e_rec dmu_i
       <=2 sum_i integral h|I-f(t,z)|^2dmu_i
                                +C r(t) a_f(t).           (NFE8)

After time integration, both terms are `O(alpha)+o_j(1)`, uniformly
over the indicated age schedules. All receiving velocities are included.
Restriction to a fixed original speed band only lowers this positive
mass. Thus either (NFE7) or the direct error may serve as `mu_e` in
(NFE2)--(NFE5).

## 3. Exact Fourier/test consequence and its limit

For the scalar case the Riesz Fourier identity and spatial Plancherel
turn (NFE5) into

    integral |zeta_hat(omega,xi,eta)|^2
         |omega|^(a-1)|eta|^(b-1) domega dxi deta
                       <=C L^2 alpha^(1-theta)+o_j(1).   (NFE9)

The time-only projected error has the stronger bound with right side
`C L^2 alpha` and weight `|omega|^(delta-1)`, by (NFE2). These are
spatial-frequency-summed estimates on the original source, not separate
per-frequency estimates. Positive regularization justifies the Fourier
identities before passing to the measure limit, as in OTF31.

For example a smooth compact test `phi(t,x,v)` can be paired with the
error measure at cost

    |integral phi dzeta|
      <=C L alpha^((1-theta)/2)
          [integral |phi_hat(omega,xi,eta)|^2
                  |omega|^(1-a)|eta|^(1-b)
                        domega dxi deta]^(1/2)+o_j(1).    (NFE10)

This permits a rough bounded original coefficient to stay in `zeta`
while differentiability is paid only by the smooth observer test. If
that displayed test norm grows by a fixed power of a shrinking observer
floor, an appropriately small polynomial floor exponent can absorb it.
This statement concerns the error terms alone; it supplies no bound
for an unweighted main source merely because the error is small.

In particular, the nonnegative material-derivative density or native
Dirichlet density in (NFE6) is generally unbounded as a path weight.
Its small L1 mass alone does not make it a dominated suboccupation,
so (NFE2)--(NFE5) have not been applied to it. The unresolved spatial
covariance in NVD8 is not a native error of size `O(alpha)` and is
not estimated here. A future transport/current identity must identify
which exact terms fall under (NFE7) before using this norm.
