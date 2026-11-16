# Old product sources with finite feedback activity: an actual conditional moment bound

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **FAM**, version 1.
Status: quantitative proper-class corollary/reconstruction; author checked;
independent audit requested. The finite/additive communication mechanism is
inherited from AIC and earlier no-outer-jump arguments. The explicit
source-aware endpoint denominator and CAO moment constant are recorded here.

This result keeps arbitrary position and velocity feedback in a finite
residual proposal channel and the full infinite additive stable base. It
needs NO spatial density, plateau or Frostman premise at the genuine product
birth. It therefore removes FIM14's spatial-source restriction in this
proper class. Its constant depends exponentially on the residual activity;
it does not survive arbitrary infinite microscopic feedback.

## FAM1. Same original law and the extra finite-envelope premise

Fix d>=1, 0<sigma<2, lambda>0 and 0<a<=b<infinity. At a genuine birth,
let X_* have an arbitrary probability law supported in |x|<=R_x and let
the fresh velocity have density r, independent of that retained birth
past and position. Assume

    ||r||_infinity<infinity,
    r_*(R):=ess inf_(|v|<=R) r(v)>0 for every finite R.     (FAM1)

The native Student receiver satisfies these conditions, with full tails.
An immutable birth tag and a finite mixture of actual birth times are
allowed. Every age observed below belongs to [a,b].

Use the EXISTING conservative original kinetic law X'=V with no
continuous velocity martingale, zero symmetric-truncation drift, and
even physical compensator q_t(w)|w|^(-d-sigma)dw dt. Retain the full
actual history and suppose, in addition to its stable bounds, that

    q_t(w)=lambda+b_t(w),
    0<=b_t(w)<=B(w),
    B(w)=B(-w),
    K:=integral B(w)|w|^(-d-sigma)dw<infinity.             (FAM2)

The fixed deterministic envelope B is an EXTRA hypothesis. The actual
b_t may depend arbitrarily on current position, current velocity and
the full retained past; no coefficient regularity is used. All original
receiving marks and tails remain in the process. A bound on
integral(1 wedge |w|^2)B(w)nu(dw) alone is not FAM2.

There is no killing at a later exit, and the displayed law assumptions
must hold over the actual continuation used. For a target application,
the ordinary classical/source and true-exit interfaces must still be
supplied; this theorem does not extend a locally known row by fiat.

## FAM2. The legitimate independent driving extension

Thin the actual physical jumps into a base of compensator lambda nu(dw)dt
and an actual remainder of compensator b_t(w)nu(dw)dt. Complete the latter
to a finite potential measure with deterministic compensator B(w)nu(dw)dt.
This uses auxiliary independent marking and completion, without changing
any original path or accepted jump.

As in AIC2, the joint labeled base and potential measures have a
deterministic compensator and no common jumps. Poisson characterization
on finite mark regions and exhaustion of the base measure imply that
they are independent Poisson drivers, with future increments independent
of the genuine birth sigma field. The actual accepted remainder is a
SUBSET of the potential points; it is not an independent Poisson process.

Let L be the additive symmetric lambda-stable base and let the potential
points on (0,T] be (t_j,w_j), j=1,...,N. Then N has Poisson law of mean KT,
independently of L and the birth variables. There are actual acceptance
bits e_j in {0,1}, retaining all their state/history dependence, such that

    V_T=V_*+L_T+sum_j e_j w_j,
    X_T=X_*+T V_*+Z_T+sum_j e_j(T-t_j)w_j,
    Z_T=integral_0^T L_s ds.                              (FAM3)

The remainder is finite activity, and its symmetric small-mark drift
compensation is zero. Thus FAM3 is the literal path identity, also when
large marks have no first absolute moment.

## FAM3. Exact upper bound for the ACTUAL spatial denominator

For every Borel spatial set E, a pathwise union over all potential
acceptance words gives

    1_(X_T in E)
      <=sum_(e in {0,1}^N)
          1_(X_*+T V_*+Z_T+sum_j e_j(T-t_j)w_j in E).      (FAM4)

This does not assert that alternative words have their original
acceptance probabilities. They are only a finite upper cover of the
one actual endpoint. No derivative or monotonicity of acceptance is
required. It also avoids conditioning on an actual accepted history.

Condition on X_*, the entire additive base path and the potential
proposal data. The genuine receiver still has its original density r.
For every fixed word the affine map from V_* to position has Jacobian
T^d. Consequently

    P(X_T in E | X_*,L,potential data)
                       <=2^N T^(-d)||r||_infinity |E|.

Average N and use E[2^N]=exp(KT). The ACTUAL spatial marginal has a
density p_T satisfying

    BOX:    p_T(x)<=exp(KT) T^(-d)||r||_infinity
                             for Lebesgue-a.e. x.        (FAM5)

This is a deterministic-time bound, uniform over the spatial birth
measure and all the original feedback. It uses no spatial source
Frostman exponent. The additive base is conditioned as an exogenous
DRIVER; the entire actual future increment path is not conditioned.
FIM8 explains why confusing those two observations would be invalid.

## FAM4. A compact phase lower component from the same population

On the event of NO potential residual proposal before T, whose
probability is exp(-KT), the actual path equals its additive base
continuation. This event is independent of the base and genuine birth.
It follows as a measure inequality, without changing the law, that

    Law(X_T,V_T)>=exp(-KT) Law(X_T^base,V_T^base).           (FAM6)

Here is a direct lower bound for the additive right side that uses the
fresh receiver as the first continuous input and ONE actual base mark
as the second. It does not import a general heat-kernel theorem.

Fix compact targets |x|<=R_y and |v|<=1. In the additive base select
the deterministic time window H=[a/4,a/2], contained in every (0,T)
with T>=a. Split off a finite symmetric channel

    j_0 1_(w in B_Rm) dw dt,             t in H,           (FAM7)

where R_m and j_0 are fixed below. Its rest W is independent, additive,
even and dominated by the original lambda-stable row. The full-row
maximal estimate supplies a fixed R_L such that

    P(sup_(t<=b)|W_t|<=R_L)>=1/2,                         (FAM8)

uniformly over this subtraction. For example choose R_L from the
stable upper bound before selecting R_m. Set Z=integral_0^T W_s ds.
On FAM8, |Z|<=b R_L.

If FAM7 has exactly one point (tau,w), then

    x=X_*+T v_*+Z+(T-tau)w,
    v=v_*+W_T+w.                                         (FAM9)

For fixed X_*,W,tau, the affine map (v_*,w)->(x,v) has absolute
Jacobian tau^d. Its inverse is

    w=[T(v-W_T)-(x-X_*-Z)]/tau,
    v_*=v-W_T-w.                                         (FAM10)

Because tau is between a/4 and a/2, all inverse values for the fixed
target compact, |X_*|<=R_x, T in [a,b], and event FAM8 lie in two
fixed compact velocity balls. Choose R_m larger than the required
mark bound, and let R_v bound the inverse v_*. Choose
j_0=lambda R_m^(-d-sigma)/2. Then FAM7 is dominated by the base
Levy density, and its rest remains even. The previous upper maximal
bound for W remains valid.

Let ell_0=j_0|B_Rm|. The exactly-one-point joint factor is
exp(-ell_0|H|)j_0 d tau dw. The genuine receiver factor is
r(v_*)dv_*, with r(v_*)>=r_*(R_v) on the required inverse set.
Changing variables using FAM10, retaining FAM8, and integrating tau
and the actual compact spatial birth law proves

    Law(X_T^base,V_T^base)
                >=c_0 1_(|x|<=R_y,|v|<=1) dx dv,         (FAM11)

where one possible positive lower constant is

    c_0=(1/2)exp(-ell_0|H|)j_0 |H| (a/2)^(-d)r_*(R_v).

Its dependence is only on d,sigma,lambda,a,b,R_x,R_y and the indicated
receiver bounds. In particular it has NO dependence on the residual
activity K, residual feedback, a spatial source density or a modulus
of that density. Every original tail has been retained in the same
actual law; FAM8 merely retains a positive original base event.

Combining FAM6 and FAM11 gives the same-population phase lower component

    Law(X_T,V_T)>=e^(-KT)c_0
                         1_(|x|<=R_y,|v|<=1) dx dv.       (FAM12)

## FAM5. Quantitative actual conditional matrix on the old strip

Let z(v)=(1,v) in R^(d+1) and use the exact CAO Gaussian moment matrix

    A_T(x)=E[e^(-|V_T|^2)z(V_T) tensor z(V_T) | X_T=x].

The fixed Gram matrix

    G_d=integral_(|v|<=1)e^(-|v|^2)z(v) tensor z(v)dv

has minimum eigenvalue gamma_d>0, by reflection symmetry and positivity
of the constant and coordinate second moments. FAM12 gives the actual
matrix-density lower bound M_T>=c_0 gamma_d e^(-KT)I on the target box.
FAM5 bounds its ACTUAL spatial denominator. Hence, for T in [a,b],

    BOX:
    A_T(x)>=kappa_K I_(d+1),
    kappa_K=[c_0 gamma_d a^d/||r||_infinity]e^(-2Kb),     (FAM13)

for p_T-almost every |x|<R_y. The usual bounded Gaussian matrix gives
the structural upper bound. This is unblurred conditional moment
domination on the open old-age strip, not a bound for a copied posterior.

Finite mixtures of genuine birth times and compact source positions
preserve the two numerator/denominator bounds before division, provided
all retained ages belong to [a,b] and the same source constants apply.
An immutable tag does not alter the construction. Multiplying by a
bounded endpoint ground g>0 multiplies the matrix lower constant by
inf_(|v|<=1)g(v), and the denominator upper constant by ||g||_infinity.
Thus the analogous ACTUAL grounded conditional matrix also has a fixed
positive lower bound.

CAO's unweighted conservative current interface therefore applies to
this proper class. In fact FAM12 gives direct common spatial mass for
two genuine nontrivial product colors, so the overlap conclusion here
does not need the external adjoint theorem. This finite/additive
communication mechanism is inherited; FAM13 records its explicit
conditional-moment and denominator form.

## FAM6. What repeated sources and a Frostman premise have not repaired

The argument works even for a spatial point mass at birth. Thus positive
spatial-source dimension is not the missing input for this finite class.
The load-bearing additional input is the finite deterministic envelope
for ALL nonadditive feedback after the actual product birth.

For the usual replacement of a general microscopic row by an additive
one below a cutoff rho, the envelope outside that cutoff can have

    K_rho=(Lambda-lambda)|S^(d-1)| rho^(-sigma)/sigma.

FAM13 then supplies only a lower constant of the form
exp(-C rho^(-sigma)). It tends to zero as the microscopic cutoff is
removed. A Frostman upper bound on the source does not change this
specific proposal-count or no-proposal cost. No uniform CAO premise
for the original infinite-feedback law follows.

A useful exact remaining requirement would be an endpoint argument that
replaces the e^(KT) denominator control and e^(-KT) receiving component
by constants paid by a finite small-mark moment, or by the actual native
source/field work, uniformly when K_rho diverges. One cannot replace the
entire actual small-mark path by an independent shift: FIM/GFE show that
its fine activity can reveal the fresh receiver. Nor can a finite spatial
blur be inserted in place of the unblurred conditional comparison.

This note supplies a complete quantitative proper-class inequality and
locates the nonuniform activity cost. It is not a resolution of the
arbitrary original-row moment problem or the target Holder estimate.

## Sources and provenance

- AIC, `research/2026-11-04-window/regularization_additive_inner_phase_compactness.md`,
  blob `2d72acc538d218f142cfab5edcd422703982bc2b`, and independent audit
  `4216b05915fe4b7660cf1a3b83aed8f6c32a337e`: exact deterministic-driver
  extension, retained feedback, and legitimate conditioning order. AIC
  explicitly credits older no-outer-jump communication mechanisms.
- BAM1, `research/2026-11-04-window/core_buffered_adjoint_maximal_regularities.md`,
  blob `c6bb9281fb7ccea6b5067a1594f88d976438def1`, with root audit
  `9550b8d0429c2b68e0cde596f46f6c410d0df527`: prior positive-time density
  bounds for additive stable plus finite coarse feedback, from arbitrary
  initial phase laws. FAM5 instead exploits the actual product receiver
  for the elementary T^(-d) spatial bound and its exact count factor.
- FIM v1, `challenge_future_increment_receiver_decoding_and_actual_endpoint_moments.md`,
  blob `7c351400ecccdc8cf876565912d9fb026254db9b`, independently audited
  `3677e1a4f5f9d73f24d4275f97599c2c503fcb0e`: the actual future-increment
  conditioning obstruction and the earlier spatial-plateau moment proof.
- CAO, blob `8239f5ca07a37993f6f6de34bf1954e6c64848a8`, and audit
  `495398ac3da46fd60e8386845cc7f0a296e8f7a8`: open-region actual conditional
  matrix/current interface. AJS/IFC provide the full-tail conditional
  maximal estimate used in FAM8; their source/version bindings are in FIM.

No new general finite-class communication theorem is claimed. The
source-aware upper bound FAM5 and explicit unblurred CAO consequence
FAM13 are the quantitative statements reconstructed in this note.
