# Independent audit of the transport-compatible shear score barrier

Date: 2026-11-09 UTC. Auditor: `/root/paired_trace`.
Candidate: `../notes/transport_compatible_shear_and_velocity_score_barrier.md`,
blob `fd2f0be8d07c8838e725963d479cd1e592a0636c` (SSB).
The full candidate and the relevant SCS source were read.
Verdict: **NO_GAP_FOUND at the stated commutation and derivative-obstruction
scope.** No tagged-current lower bound or target resolution is inferred.

## 1. Directed signs and the direction actually smoothed

For

    S_tau p(x,v)=int chi_H(w)p(x+tau w,v-w)dw,
    T=partial_t-partial_tau+v.grad_x,

the directed tau derivative contributes `-w.grad_x p`. The remaining
transport coefficient is therefore the incoming `v-w`, exactly giving
`T S_tau p=S_tau T p`. In free-flight coordinates `y=x-t v`, the
observation increment is `(-(t+tau)W,W)`, constant on a directed
diagonal. These two independent reconstructions agree on the sign.

Differentiation in w of the integrand is
`tau grad_x p-grad_v p=-(grad_v-tau grad_x)p`. Integration by parts
therefore puts `grad_v-tau grad_x` derivatives on chi_H, with the
displayed first and second relative bounds. It does not put the
physical fixed-x derivative on chi_H alone.

The distributional commutation is read with the usual existence of
the convolutions, or by the stated truncated-kernel limits. In the
candidate's actual positive-copy application these operations are
legitimate. For the point-prior diagnostic, the smooth stable copy
supplies the derivative integrability needed below. No finite first
moment of the stable source is silently required at sigma<=1.

## 2. The invariant marginal and its exact scale

The added observation `(-tau W,W)` leaves `Y=X+tau V` invariant. With
the reflected copy convention fixed in SSB1,

    Y=-int_0^tau L_r dr+tau L_tau=int_0^tau r dL_r.

Its characteristic exponent is thus
`A |xi|^sigma int_0^tau r^sigma dr`, exactly
`A tau^(sigma+1)|xi|^sigma/(sigma+1)`. This verifies both the scale
`ell_tau=(A/(sigma+1))^(1/sigma)tau^(1+1/sigma)` and the independence
from H and chi. It uses neither the physical row nor a variable-state
heat kernel.

The unit isotropic stable density is positive, smooth and integrable.
For a fixed unit direction, neither its first derivative nor its second
derivative can vanish identically: otherwise it is constant or affine
on every line in that direction, incompatible with positivity and
integrability. Choosing a point, or a small open neighborhood of such
a point, gives a strictly positive derivative-to-density ratio. No
global tail lower bound is used in this step.

## 3. Integrating the physical derivative along the correct fibers

Put `Ptilde(y,v)=P(y-tau v,v)`. The exact differential relation is

    partial_v at fixed x=partial_v at fixed y+tau partial_y.

After integration in v, the pure-v derivative and the mixed term
vanish. The first derivative therefore gives `tau partial_y m_tau`;
the second gives `tau^2 partial_y^2 m_tau`. Compact fiber cutoffs and
the global L1 derivative bounds of the positive-time stable copy
justify these identities distributionally and hence on almost every
fiber. Convolution with the probability chi_H preserves those L1
bounds. The chosen nonzero-derivative neighborhoods supply an admissible
fiber if an exceptional null set is present.

If `|partial_(v,e)P|<=B_1 P`, then

    tau |partial_(y,e)m_tau|<=B_1 m_tau.

Scaling the invariant marginal gives `B_1>=c tau/ell_tau`, which is
`c tau^(-1/sigma)`. The identical argument for the second derivative
gives `B_2>=c tau^2/ell_tau^2=c tau^(-2/sigma)`. These constants can
be fixed independently of the broad smoothing width H and its law.

In particular the proposed improvement `C/(H tau^(1/sigma))` for the
second score also fails as `tau/H^sigma` tends to zero. Its ratio to
the forced lower bound tends to zero. The usual positive-copy vertical
score bounds give the matching order, so the obstruction identifies
the actual fine vertical scale rather than merely a nonuniform bound.

## 4. Scope that must remain attached

This is an auxiliary observation convolution, not an actual velocity
source at positive tau. Its good oblique derivative and its physical
vertical derivative are different. Its exact zero-copy vertical limit
does not by itself establish a native fine face or a current comparison.

The diagnostic has one incoming point. With identical or absent tags,
its binary information current can be zero. Consequently the derivative
lower bounds must not be turned into a positive-current lower bound.
SSB explicitly retains that distinction. A signed temporal cancellation
or a different correlated-observation estimate is not ruled out.

The candidate's frozen bytes have not been changed.
