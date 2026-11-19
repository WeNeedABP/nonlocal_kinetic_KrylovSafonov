# Full-mark native receiving currents and a single spatial decoder

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **DPR31**, version 1.
Status: proved refinements of the actual covariance replacement.
No sign or upper payment of the remaining spatial covariance is proved.

NVD31's small-mark truncation is unnecessary if its receiving-field
current is defined by symmetric pairing of the directed formula. At a
fixed output, the receiving field is independent of the physical mark.
Pairing therefore differentiates only the smooth posterior. This first
refinement retains all marks and costs only `alpha log+sqrt(alpha log)`.

A second refinement uses one fixed compact velocity average of the
native field. It removes the output velocity as well as the latent
velocity from the decoder. Its full-mark error vanishes at a sufficiently
small polynomial observation floor, which is allowed by NPR31 and
EMB31/FSO31. The original coefficient remains at its actual sender.

## 1. Exact sources and the unchanged experiment

The following complete sources were read at this use point.

- NVD31 v1, `native_velocity_receiving_spatial_covariance.md`,
  blob `de5cf1d6db48b46dd2d807d38bf1e5f4b926fad6`.
- NPR31 v2, `native_power_reservoir_shared_brier_current.md`,
  blob `6701e4b48e0e6bda299adf99c30bd9d35faebad4`.
- EMB31 v1, `root_exponential_mass_padded_shared_current.md`,
  blob `fccaa59496b2f27bb6c799f25835a34772820041`.
- FSO31 v3, `root_full_stable_observer_mass_padded_current.md`,
  blob `886f185b8dce8a461e410146edb7e2fae466f03c`, especially Section 5.
- NVA29 v2, `research/2026-11-18-morning-continuation/notes/reviewer_native_raw_velocity_average_variation_and_receiving_work.md`,
  blob `87ff2a7f737055a22553488382ec5edd71332432`.

NVA already supplies the compact raw velocity-average idea and its
ordinary-time squared color approximation on its own BSH/SBR laws.
Here the needed approximation is derived directly from NVD's same-law
CPB budgets. No estimate is transferred from those other laws.

Let `mu_(i,t)` be the unchanged original true-box-live tagged measures,
with immutable `I=i`, and let `0<h<=1` be either the NPR or EMB feature.
Write `f=clip_[0,1] W`. The required original budgets are

    sum_i integral h|I-f|dmu_i<=C alpha+o_j(1),
    integral_0^H a_f(t)dt<=C alpha+o_j(1),

    a_f(t)=sum_i integral dmu_i(t,z) integral
             q(t,z,w)|f(t,x,v+w)-f(t,x,v)|^2 nu(dw),
    q_0<=q(t,z,w)=q(t,z,-w)<=q_1.                         (DPR1)

All initial velocities lie in the fixed original compact. Every
classical limit below is taken first at fixed `alpha` and all displayed
observation/cutoff parameters, exactly as in the parent current.

Let `K_r` be either the genuine TKH observer or the genuine full stable
observer of FSO31. Use its true free chart `Xi_r(x,v)=(x+rv,v)` and
physical output shift `D_r w=(rw,w)`. Define

    P_i(y)=integral K_r(y-Xi_r z)h(z)dmu_i(z),
    P=P_0+P_1,   u=P_1/P,

and let `Pi_y` be the posterior of `(I,Z)` under this exact weighted
experiment. The two observer facts used here are

    |delta_w^2 u(y)|<=C min(1,|w|^2 r^(-2/sigma)),
    g_r(w)<=C r |w|^(-d-sigma),  w!=0,                    (DPR2)

where `delta_w^2u=u(y+D_rw)+u(y-D_rw)-2u(y)` and `g_r` is the velocity
noise marginal. TKH supplies these facts by its relative derivatives
and exponential tail. FSO31 Section 5 proves them for the full stable
observer by the exact positive TKH convolution factorization and the
stable velocity marginal bound. These are properties of the independent
observer, not regularity assertions about the actual physical law.

## 2. Symmetric pairing only differentiates the posterior

The original coefficient covariance current has the equivalent form

    X_I=-integral integral
        P(y) Cov_(Pi_y)(I,q_w) delta_w^2 u(y)dy nu(dw).    (DPR3)

It equals the original absolutely convergent paired-product current
`integral delta W_I^w delta u` by output translation. It also equals
the symmetrically integrated directed expression
`-2 integral P Cov(I,q_w)delta_wu`. The direction and conventions in
this identity are exactly those of NVD1--2.

More generally let `F_y(I,z)` be any bounded measurable field which
may depend on `y` but is independent of the mark `w`. Define its
receiving current by

    X[F]=-integral integral
        P(y) Cov_(Pi_y)(F_y,q_w) delta_w^2u(y)dy nu(dw).
                                                               (DPR4)

This is an absolutely convergent integral. Indeed the covariance is
bounded by `2q_1 E_(Pi_y)|F_y|`, and (DPR2) integrates in the full mark
measure to `C/r`. In particular,

    |X[F]-X[J]|<=C/r integral P(y)
                         E_(Pi_y)|F_y-J_y|dy.             (DPR5)

At every fixed `y`, `Cov(F_y,q_w)` is even in `w`, because the original
row is increment-even and the field has no mark dependence. On each
symmetric finite mark annulus, its directed formula therefore equals
(DPR4): pairing changes `delta_wu` into one half of `delta_w^2u` while
leaving the field at exactly the same output. The full paired limit
follows by the absolute estimate just given.

No derivative or translation of `F_y` is taken in this argument.
When `F_y` depends on the output velocity, an unpaired directed integral
or the product `delta W_F delta u` need not be separately absolutely
integrable under the available uniform bounds. Neither is asserted.
Equation (DPR4) is the exact convention for that case.

## 3. All receiving velocities, without the shrinking mark cutoff

Take first `F_y=f(t,X,y_v)`. The original same-time full receiving
estimate NVD5, valid for either observer by (DPR2), is

    integral P(y) E_(Pi_y)
          |f(t,X,V)-f(t,X,y_v)|^2dy<=C r a_f(t).          (DPR6)

It includes all receiving velocities and the original sender row.
Together with the original bit fidelity and Cauchy under the same
observation law, (DPR5) yields

    |X_I-X[f(t,X,y_v)]|
       <=C alpha/r+C sqrt(a_f(t)/r)+o_j(1)/r.            (DPR7)

The square-root term is its fixed-parameter version before the
classical limit. For `r=T-t`, any fixed compact positive horizon
interval, and any positive fine floor `r_f`, let
`L_f=1+log(H_0/r_f)` with a fixed `H_0` dominating those horizons.
Cauchy in physical time gives

    |integral_0^(T-r_f)(X_I-X[f(t,X,y_v)])dt|
          <=C[alpha L_f+sqrt(alpha L_f)]+o_j(1).          (DPR8)

The same bound holds after averaging over the prescribed finite
horizon interval. It tends to zero at every polynomial floor
`r_f=alpha^(sigma K)`, `K>0`.

Thus NVD's spatial receiving-field reduction is available on the entire
physical mark set. Its original truncated result remains correct; the
truncation and its small-mark error are unnecessary for the paired
directed convention (DPR4). The same retained physical square, native
source, output surpluses, true exits, and coarse/fine faces remain.

## 4. A fixed, smooth scalar spatial decoder

Fix once and for all a nonnegative smooth compactly supported probability
density `chi` in receiving velocity. Fix a smooth nondecreasing function
`psi:R->[0,1]`, equal to zero on `(-infinity,1/4]` and to one on
`[3/4,infinity)`. Then `psi(W)=psi(f)`, and

    |I-psi(W)|<=C|I-f|,
    |psi(W')-psi(W)|<=C|f'-f|.

Define one common field

    g(t,x)=integral chi(c)psi(W(t,x,c))dc.                (DPR9)

It lies in `[0,1]`, is independent of both latent and observed velocity,
and has the ordinary classical derivatives in `(t,x)` at each finite
native stage on the relevant interior. No derivative estimate for it
is claimed. The same `g` is used for both colors and every mark,
output, and observation horizon.

For `M>=1` and `|v|<=M`, compactness of the fixed receiving support
and the lower physical row bound imply

    chi(c)<=C(1+M)^(d+sigma) q(t,x,v,c-v)|c-v|^(-d-sigma)

at every nonzero displacement. Jensen then gives

    |psi(W(t,x,v))-g(t,x)|^2
       <=C(1+M)^(d+sigma) integral q(t,z,w)
                         |f(t,x,v+w)-f(t,x,v)|^2nu(dw).
                                                               (DPR10)

The actual stable upper bound and compact initial velocities give,
for every fixed `0<beta<sigma`,

    sup_(t<=H) sum_i mu_(i,t){|V|>M}<=C_beta M^(-beta).
                                                               (DPR11)

For example split marks at a fixed fraction of a large threshold,
use the outer rate and the compensated inner quadratic variation,
then integrate the resulting maximal tail to obtain the beta moment.
This uses the original law, includes all large jumps, and is uniform
in the classical stage. Stopping at the true box only lowers the
displayed source probability.

Combining (DPR1), (DPR10), Cauchy on the compact sender part, and
(DPR11) on its complement yields the explicit error

    sum_i integral h|I-g(t,X)|dmu_i
      <=C[alpha+(1+M)^((d+sigma)/2)sqrt(a_f(t))
                              +M^(-beta)]+o_j(1).        (DPR12)

All constants may depend on the fixed `chi,psi` but not on `M`.
The full jump current has not been truncated; `M` only separates the
sender estimate into an actual compact part and a paid tail.

## 5. The complete covariance of that single spatial field

Use `F_y=g(t,X)` in (DPR4), and denote its current by `X_g`.
The coefficient remains `q(t,Z,w)`, evaluated at the original physical
sender. Since this field is independent of `y`, its observed numerator
is an ordinary convolution of the bounded source weight `g h mu`.
The observer relative derivatives justify also the usual absolutely
convergent product representation

    W_g^w(y)=P(y)Cov_(Pi_y)(g(t,X),q_w),
    X_g=integral integral delta W_g^w delta u dy nu(dw).
                                                               (DPR13)

This additional representation is not needed to prove (DPR5).
Integrate (DPR5) with the bound (DPR12), and use
`integral_0^(T-r_f) r^(-2)dt<=1/r_f`. It gives

    |integral_0^(T-r_f)(X_I-X_g)dt|
       <=C[alpha L_f+(1+M)^((d+sigma)/2)sqrt(alpha/r_f)
                                +M^(-beta)L_f]+o_j(1).   (DPR14)

The bound is uniform on the fixed horizon interval and may be averaged
there without changing the original time domain or physical faces.

Choose `M=alpha^(-epsilon)`, `r_f=alpha^(sigma K)`, with

            epsilon>0, K>0,
            epsilon(d+sigma)+sigma K<1.                 (DPR15)

Every term on the right tends to zero. For instance
`K=1/(4sigma)` and `epsilon=1/[4(d+sigma)]` work for every fixed
structural tuple. NPR31 and EMB31/FSO31 allow any fixed `K>0`, so this
restriction is compatible with all their proved fine faces.

The same estimates also give a native ordinary-time squared decoder
error `O(alpha(1+M)^(d+sigma)+M^(-beta))+o_j(1)`. This consequence
is obtained on the unchanged CPB law; it is not an import from NVA's
different hinge populations.

## 6. Exact remaining source obligation

Either original signed gate may therefore replace `X_I` by `X_g`,
at the small polynomial floor (DPR15), while retaining every favorable
term of that same current. Its unresolved nature is especially clear
from the tower identity

    Cov_(Pi_y)(g(t,X),q_w)
      =Cov_(X|Y=y)(g(t,X), E[q_w|X,Y=y]).                 (DPR16)

Here the spatial decoder is a single smooth prelimit function, common
to both colors, outputs, and horizons. The coefficient conditional
mean is only bounded; it has not become spatially regular. No bound
on `(partial_t+V.grad_x)g` along the original law follows from the
receiving approximation. NVA already explains why such a derivative
is a substantive additional obligation, even for a raw velocity average.

The new reductions supply exact full-mark conventions and a simpler
native spatial field. They do not prove a common spatial occupation,
a sign for (DPR16), or the unrestricted Hölder theorem.
