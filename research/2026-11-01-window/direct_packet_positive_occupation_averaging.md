# Positive Fourier occupation averaging and an autonomous spatial power

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved using the actual positive majorant and velocity projection
Frostman estimate; independent audit requested. This does not prove a
spatial L2 occupation bound or the arbitrary-row Holder target.

Sources: PPM/SRG for the positive Duhamel representation; the inherited
velocity projection Frostman estimate for actual lower-active stable rows.
This sharpens the qualitative autonomous observation in ACL1 and requires
no critical or subcritical mark calibration.

## POA1. Statement and the precise extra structure

Let `0<sigma<2`, `p=1+sigma`, and work in dimension `d>=1`. Let
`mu_(s,w)(dn,dm)` be the nonnegative Fourier variation measures of a
packet, with total mass at most `epsilon<a0`. Suppose its positive
majorant is realized by an actual kinetic law from the phase origin.
Its characteristic `F(s,xi,eta)` is nonnegative at every frequency,
bounded by one, and obeys the positive Fourier Duhamel equation.

Fix `0<a<T`. Choose any exponent `0<beta<1` supplied by the actual-law
velocity projection Frostman estimate on the buffered source interval
`[a/2,T]`. In particular, uniformly over unit vectors `e`, centers `z`,
and those source times,

    P(|e.V_s-z|<=r)<=C r^beta,              r>0.       (POA1)

For `r>=1`, enlarge the constant to include the trivial probability
bound. No velocity density or spatial density is being assumed.

Then, uniformly for `R=|xi|>=1`,

    integral_a^T F(t,xi,0)dt <= C R^(-beta/p),         (POA2)
    integral_a^T |f(t,xi,0)|dt <= C R^(-beta/p),
    integral_a^T |f(t,xi,0)|^2dt <= C R^(-beta/p)      (POA3)

for every actual characteristic `f` dominated by this majorant, including
every initial phase probability for the original packet.

If the packet is autonomous, its majorant frequency process is autonomous
and `F(t,xi,0)` is nonincreasing in `t`. Consequently, for every `a>0`,

    sup_(t>=a) |f(t,xi,0)| <= C_a (1+|xi|)^(-beta/p). (POA4)

The range of times is restricted to the coefficient's actual interval
of definition. The constants are uniform over the packet amplitudes
within their fixed structural budgets and over the original initial law.

## POA2. A one-dimensional Fourier kernel estimate

Put `alpha=a0 c_(d,sigma)/p` and define

    g(y)=1_{y>=0} exp(-alpha y^p),
    phi_kappa(y)=g(y)(1-cos(kappa y)).

Use the transform `hat phi(v)=integral exp(i v y)phi(y)dy`; its sign
does not affect any bound below. The half-line function `g` has finite
variation and integrable derivative away from zero. Integration by parts
therefore gives

    |hat g(v)|<=C/(1+|v|).                           (POA5)

For `|kappa|>=1`, the identity

    hat phi_kappa(v)
       =hat g(v)-[hat g(v+kappa)+hat g(v-kappa)]/2

bounds its modulus by the corresponding three reciprocal-distance
kernels in POA5. For `|kappa|<=1`, one has

    ||phi_kappa||_1+||phi_kappa''||_1<=C kappa^2,
    phi_kappa(0)=phi_kappa'(0)=0.

Indeed, use `1-cos(kappa y)<=kappa^2 y^2/2`,
`|kappa sin(kappa y)|<=kappa^2 |y|`, and exponential decay at infinity.
The possible small-y singularity of `g''` is harmless after multiplication
by `y^2`. Two integrations by parts yield

    |hat phi_kappa(v)|<=C kappa^2/(1+v^2),
                                                |kappa|<=1. (POA6)

If a real random variable `U` satisfies the uniform-center estimate
POA1 and `Z>=1`, then for every `ell>beta`,

    E(1+|Z U-z_0|)^(-ell)<=C_ell Z^(-beta),          (POA7)

uniformly over `z_0`. This follows by partitioning `|ZU-z_0|` into
dyadic annuli and summing `2^(-k ell) C(2^k/Z)^beta`.
Applying POA7 with `ell=1` to POA5 and with `ell=2` to POA6 proves

    E |hat phi_kappa(Z U)|
       <=C Z^(-beta) min(kappa^2,1).                 (POA8)

The uniformity in the center is what permits the shifted transforms
`hat g(ZU+kappa)` and `hat g(ZU-kappa)`. The strict choice `beta<1`
is used only for the `ell=1` dyadic sum.

## POA3. The positive first-event identity

For the phase-origin majorant, the spatial trace satisfies

    F(t,xi,0)=exp(-alpha R^sigma t^p)
      +integral_0^t exp(-alpha R^sigma h^p)
        integral nu(dw) integral mu_(t-h,w)(dn,dm)
          (1-cos(h xi.w)) F(t-h,xi+n,h xi+m) dh.      (POA9)

All integrands are nonnegative. Integrate terminal time `t` over `[a,T]`
and change variables to source time `s=t-h`. Tonelli is legitimate,
including for arbitrary dense Fourier measures and arbitrary Borel
dependence on `s,w`.

For sources `s<a/2`, the original domain has `h>=a/2`. Use `F<=1`, the
per-mark mass bound, and the stable symbol identity. The contribution is
at most

    C epsilon R^sigma integral_(a/2)^infinity
                h^sigma exp(-alpha R^sigma h^p)dh
       <=C exp(-c R^sigma).                         (POA10)

The integral over these source times is absorbed into the constant.
The free term in POA9 satisfies the same exponential bound.

For `s in [a/2,T]`, positivity permits extending the remaining h-domain
to all of `[0,infinity)`, for each fixed source time, mark, and write.
This extension uses only the already defined characteristic at time `s`;
no coefficient at a future time beyond `T` is introduced.

Set `e=xi/R`, `Z=R^(1/p)`, and `y=hR/Z`. The extended h-integral for
one fixed `(s,w,n,m)` becomes

    (Z/R) integral_0^infinity exp(-alpha y^p)
       (1-cos(kappa y)) F(s,xi+n,m+Z y e)dy,
    kappa=Z e.w.                                   (POA11)

Because `F` is the characteristic of the same actual source law, the
y-integral equals

    E[exp(i(xi+n).X_s+i m.V_s)
                         hat phi_kappa(Z e.V_s)].

Fubini follows from integrability of `phi_kappa` and boundedness of the
characteristic integrand. Taking its modulus and applying POA8 gives
the uniform bound

    C (Z/R) Z^(-beta) min((Z e.w)^2,1).             (POA12)

This bound is uniform in both Fourier writes `n,m`. Therefore it may
be integrated against the same `mu_(s,w)`, of mass at most `epsilon`.
Finally the stable radial integral gives

    integral min((Z e.w)^2,1)nu(dw)=C_(d,sigma) Z^sigma.

Combining this with POA12 produces

    C epsilon Z^(1+sigma-beta)/R = C epsilon R^(-beta/p)

per unit source time. Integrating `s in [a/2,T]` and adding POA10 proves
POA2. The proof never differentiates a rough row, interchanges a
supremum with its Fourier measure, or assumes independence of position
and velocity at source time.

## POA4. From positive occupation to the autonomous bound

By domination, `|f|<=F<=1`, so both `|f|` and `|f|^2` are at most
`F`; this proves POA3.
For an autonomous packet,

    F(t,xi,eta)=P_(xi,eta)(survive t)

is nonincreasing in `t`. Apply POA2 on `[a/2,a]` and use

    (a/2) F(t,xi,0)
       <=integral_(a/2)^a F(s,xi,0)ds,        t>=a.

This proves POA4. The survival comparison is made for the actual positive
majorant from phase origin; the original arbitrary initial law enters
only through the already established domination.

## POA5. Limitation for the critical occupation question

In one dimension, POA3 alone gives a dyadic spatial-frequency-shell
bound of order `R^(1-beta/p)`, which still grows with the shell radius.
Thus it does not establish spatial L2 occupation. POA4 by itself implies
fixed-time spatial L2 only if `2 beta/p>d`; that inequality is not
provided by the inherited velocity Frostman estimate.

The gain is a concrete positive Fourier power for every autonomous
packet, and a positive time-averaged trace power for time-dependent
positive majorants. Critical calibrated compatibility could still be
needed to turn this into a decaying shell estimate. The focal and
autonomous ladder lower models remain consistent with these bounds.
