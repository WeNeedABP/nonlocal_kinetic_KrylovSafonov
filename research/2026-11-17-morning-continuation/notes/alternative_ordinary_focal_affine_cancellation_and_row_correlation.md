# Ordinary focal affine cancellation and the exact row correlation

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **OFA27**, version 1.
Status: complete auxiliary current calculation; independent audit requested.
This proves a uniform ordinary focal clock when the ORIGINAL small-mark
row is independent of the physical state. For a general row it isolates
the exact two conditional row-moment correlations. They are not paid by
the calculation or by averaging the focal horizon alone.

## 1. Same prior, full features, and the complete physical collision

At one physical time fix the actual law of `(X,V,I)`, with immutable
`I in {0,1}`, `V in R^D`, and `E|V|^2<infinity`. Assume its unconditional
full affine Gram is positive definite. Observe

    Y=PX+tau PV+epsilon Z,       epsilon>0, tau>=0,
    PP^T=Id_m,

with the same independent Student observation noise as the native
construction. Let

    F(y,v)=a(y)+b(y).v,
    e=I-F(Y,V),       R=E e^2,

be the zero-ridge conditional affine predictor using the FULL V.
No posterior, feature, color, or physical prior is changed below.

Use the complete natural row

    Q(X,v,dw)=q(X,v,w) r_w(v) nu_D(dw),
    r_w(v)=g(v+w)/g(v),
    g(v)=c <v>^(-D-sigma),
    nu_D(dw)=|w|^(-D-sigma)dw,
    lambda<=q<=Lambda,       q(X,v,w)=q(X,v,-w).          (OFA1)

Physical time and any original birth record can be retained as parameters.
The joint physical mark changes `(Y,V)` to `(Y+tau Pw,V+w)`. Write

    Delta_w F=F(Y+tau Pw,V+w)-F(Y,V),
    J=E integral q r_w (Delta_w F)^2 nu_D(dw),

    C=2E[e L_Q^tau F]-J.                               (OFA2)

The generator is interpreted in its original-even paired form, including
the canonical natural drift and the entire large receiving tail.

## 2. Exact cancellation before any coefficient estimate

For EACH fixed mark w, the function Delta_w F is affine in V at the
UNCHANGED observed output Y. Indeed, with `z=tau Pw`,

    Delta_w F=A_w(Y)+B_w(Y).V,

    A_w(y)=a(y+z)-a(y)+b(y+z).w,
    B_w(y)=b(y+z)-b(y).                                 (OFA3)

Therefore the conditional affine normal equations give exactly

    E[e Delta_w F |Y]=0.                               (OFA4)

The shift of the coefficient evaluation to y+z does not spoil this:
for fixed y,w its coefficients are still constants with respect to V.
In particular, ANY bounded observation-measurable reference
`bar q(Y,w)` can be subtracted from the coefficient in the cross term.
It need not be an actual physical row. It is only an algebraic centering
inside the same expectation.

For later pairing take bar q even in w. On `|w|<=1` the exact cross
term becomes

    2E[e q r_w Delta_w F]
       =2E[e q(r_w-1)Delta_w F]
          +2E[e(q-bar q(Y,w))Delta_w F].                (OFA5)

The erased reference part is zero by OFA4. This is an ordinary-prior
orthogonality identity, not a product-source comparison.

## 3. Ground correction and all large marks have a structural clock

For `|w|<=1`, the fixed ground obeys

    c0<=r_w<=C0,       |r_w-1|<=C0|w|.

The inequality `2uv<=u^2+v^2`, with half of the genuine q r_w square,
gives

    2e q(r_w-1)Delta_w F
       <=(1/2)q r_w(Delta_w F)^2
                         +2 e^2 q(r_w-1)^2/r_w.

After expectation and integration, the last term is at most CR because
`integral_(|w|<=1)|w|^2 nu_D(dw)<infinity`. The canonical drift has
not been separated or discarded: it is part of this exact ground
correction inside the full paired natural operator.

On the WHOLE large-mark region, use directly

    2e Delta_w F-(Delta_w F)^2
                         <=2e^2-(1/2)(Delta_w F)^2.

The complete natural large receiving row has uniformly bounded mass,

    sup_(X,v) integral_(|w|>1) q(X,v,w)r_w(v)nu_D(dw)<=C,

by the full ground tail split recorded in GHC/SFM/PSF. Thus its
contribution to C is at most `CR-J_large/2`, even when its coefficient
has arbitrary physical-state and mark dependence.

Combining these two estimates gives the precise general-row bound

    BOX:
    C <= C0 R -(1/2)J + Cor,

    Cor=2 integral_(|w|<=1)
                  E[e(q-bar q(Y,w))Delta_w F]nu_D(dw).   (OFA6)

C0 depends on the structural row bounds and the fixed ground shape.
It is independent of epsilon, tau, the source distribution, the color
masses, and every coefficient derivative.

If q is independent of `(X,V)` on `|w|<=1`, choose
`bar q(Y,w)=q(w)` there. It may still depend measurably on physical
time and w, with arbitrary even angular and radial dependence. Then
Cor is exactly zero, and the SAME ordinary focal observation obeys

    BOX:
    C <= C0 R -(1/2)J.                                 (OFA7)

The entire large row may remain state dependent. This is an auxiliary
current result for a proper class, not a new claim of the unrestricted
target or of automatic product/parent transfer.

## 4. The exact two conditional correlations for a general row

Let m(dy) denote the observed output law and define, at fixed y,w,

    k0(y,w)=E[e q(X,V,w)|Y=y],
    k1(y,w)=E[e V q(X,V,w)|Y=y].                         (OFA8)

The zeroth and first normal equations imply that these are unchanged
if q is replaced by `q-bar q(y,w)`. They vanish for a state-independent
row. For a general physical row, OFA3 gives exactly

    Cor=2 integral_(|w|<=1) integral
                    [A_w(y)k0(y,w)+B_w(y).k1(y,w)]m(dy)nu_D(dw).
                                                               (OFA9)

Original increment evenness makes both k0 and k1 even in w. Pairing
w and -w therefore rewrites this as

    Cor=integral_(|w|<=1) integral {
       [a(y+z)+a(y-z)-2a(y)
                       +(b(y+z)-b(y-z)).w] k0(y,w)
          +[b(y+z)+b(y-z)-2b(y)].k1(y,w)
                                  }m(dy)nu_D(dw),       (OFA10)
    z=tau Pw.

Both the second output differences and the mixed output/velocity
affine term are retained. The row is still evaluated at the actual
physical sender `(X,V)`. Replacing it by a receiver-symmetric row,
a scalar posterior mean, or a different original-color process would
remove precisely the correlation that remains to be paid.

The exact affine identity OFA4 is valid for every mark and every tau.
It does not make OFA8 zero for a general q. Integrating OFA9 or OFA10
over a fixed horizon band keeps the same correlated quantities under
that same physical prior. It creates no sign or estimate by itself.
At the genuine product source FPJ instead controls the translated
predictor by changing its velocity weight; that different argument
does not transfer the product-source norm to this ordinary prior.

## 5. Legality, localization, and homogeneous original records

The identities first hold on every finite symmetric mark annulus and
after multiplication by a nonnegative smooth output cutoff chi_M(Y)
with compact support. The Student kernel is positive; the unconditional
full affine Gram assumption makes every posterior Gram positive.
Its moment densities are smooth locally in y, since the kernel and
its derivatives are bounded and `E|V|^2<infinity`. Hence the predictor
coefficients and their first two derivatives are bounded on each
fixed output compact. All finite-annulus normal-equation cancellations
are then absolutely integrable. The cutoff does not alter them,
because it is measurable in the unchanged Y.

At a fixed output cutoff, the paired small-mark limit is legitimate
by Taylor expansion of the joint affine function: the centered
increment is bounded by `C_M |w|^2(1+|V|)`, and its square difference
by `C_M |w|^2(1+|V|^2)`. The natural ground correction has the same
integrable order. This justifies the original canonical drift convention.

The large-mark combined integrand
`q r_w[2e Delta_w F-(Delta_w F)^2]` has its positive part bounded
by `q r_w e^2`; it is therefore well-defined with an allowed value
minus infinity after integration. The sector estimates hold uniformly
in the large cutoff and output cutoff. When the full classical current
and energy are finite, the limits give OFA6--7 exactly as written.
For the state-independent small-row case, OFA7 also holds as an
upper-limit inequality along those cutoffs, retaining the full
nonnegative square J. For a general row, keep the corresponding
cutoff Cor in OFA6 until its joint limit has been justified; this
note does not claim its independent absolute convergence. No
unproved global derivative or receiving integrability is being
inserted merely to declare the current finite.

The calculation is homogeneous in the underlying finite measure.
Original birth parameters may be fixed and the resulting direct
integral then uses their original masses. If S is mixed out before
observation, recompute F for that same mixture; OFA4--10 still hold,
and OFA7 requires one common state-independent q(w), not an
unobserved S-dependent reference. The calculation introduces no
reset, descendant, artificial
timestamp, or additional normalization. For a nonimmutable target
field, OFA4 still applies to its conditional affine residual, but its
COMPLETE physical risk ledger has its own target-jump terms. OFA7
alone does not erase those terms.

## Provenance and next obligation

- FPJ27, `alternative_focal_product_affine_joint_collision_bound.md`,
  blob `b9630431778c020f42ee5431834aa3d320eb7bf6`: the product-only
  translated projection mechanism and its full tail estimate.
- PHE27 v2, `alternative_product_focal_horizon_extension_and_direct_integral.md`,
  blob `d2c00644fa2785ecb6699be08b630053ccec6c9e`: the exact ordinary
  direct integral with its unchanged source and receiving refit.
- GHC27, `alternative_uniform_short_time_ground_hellinger_comparison.md`,
  blob `8c9abb0ca55891f7939345b1d1786cb199bdbc34`: complete ground
  small-mark score and uniform full large receiving mass.
- The inherited PRC unrestricted-posterior calculation identifies a
  related zeroth conditional row covariance. OFA keeps full affine
  features, and therefore both k0 and k1 and their exact joint-mark
  coefficients. No closure of the inherited PRC obligation is claimed.

For the unrestricted row, the next required action is to estimate the
actual integrated OFA9/10 together with the negative square and the
literal source refit. BFM's near-positive complete Fourier sum is a
possible common-output input; it does not supply modewise cancellation
or a bound on these two conditional correlations.
