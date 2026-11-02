# The common log potential pays spatial flow distortion in a quadratic velocity class

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: complete conditional scalar lemma; self-checked, independent
audit requested. This retains the exact QLE potential and its kinetic
equation. It does not assume an arbitrary bounded transport surrogate
has the same property.

## QFD1. Local hypotheses

Work on a physical time-position patch I times J in one dimension.
Let, for |v|<=V with V>0 fixed,

    F(t,x,v)=a(t,x)+b(t,x)v+(c(t,x)/2)v^2,                  (QFD1.1)

where a,b,c are C1 in t,x, with the additional ordinary smoothness
needed for differentiating the resulting classical spatial flow.
It is enough to prove the statements first for smooth coefficients;
the same estimates pass to C1 coefficients by local approximation
when the displayed uniform hypotheses and buffered paths persist.

Fix B>0 and suppose

    D(t,x)=2B-c(t,x) in [d0,d1],      0<d0<=d1<infinity,   (QFD1.2)
    |(partial_t+v partial_x)F(t,x,v)|<=M
                                      for every |v|<=V.   (QFD1.3)

At every center z under consideration, assume the original quadratic
log-envelope maximizer is attained in this quadratic source region,
with all competing velocities/tails placed as in QLE. The unique
maximizer in the region is then

    beta(t,x,z)=(2Bz+b(t,x))/D(t,x).                       (QFD1.4)

The global-envelope qualification prevents silently replacing a
different exterior winner by this stationary point. Alternatively
the flow lemma below can simply be read for the explicitly defined
field (QFD1.4); the envelope interpretation then requires the stated
attainment check separately.

Let z(t) be any bounded Borel center path, including a cadlag path
with arbitrarily many jumps. Consider a classical/Caratheodory solution

    X'(t)=beta(t,X(t),z(t)).                               (QFD1.5)

All paths and the interpolated paths used below must stay in the
physical patch and satisfy |beta|<=V. The claim is local under this
buffered-path condition; no stopped boundary is discarded.

## QFD2. The paid kinetic derivative is a cubic polynomial

At a fixed physical (t,x), write q(v)=(partial_t+v partial_x)F. Then

    q(v)=a_t+(b_t+a_x)v+(c_t/2+b_x)v^2+(c_x/2)v^3.         (QFD2.1)

If q=q0+q1 v+q2 v^2+q3 v^3 and |q|<=M on [-V,V], elementary
coefficient recovery gives

    |q2|<=2M/V^2,
    |q3|<=4M/V^3,
    |q''(v)|<=28M/V^2=:Q,       |v|<=V.                   (QFD2.2)

For the first bound use q(V)+q(-V)-2q(0)=2q2 V^2. For the second,

    q(V)-q(-V)-2[q(V/2)-q(-V/2)]=(3/2)q3 V^3.

The numerator has absolute value at most 6M. Finally
q''(v)=2q2+6q3 v. No differentiation of a merely measurable kernel,
source or coefficient field is used to recover these coefficients.
The finite-degree hypothesis is essential here.

## QFD3. Exact compensation of the spatial derivative

Differentiating D beta=2Bz+b with respect to x gives

    beta_x=(b_x+c_x beta)/D.                              (QFD3.1)

Since D depends only on t and X, not on the center z, its composition
with the absolutely continuous path X is itself absolutely continuous,
even when z has infinitely many jumps. Along that path,

    D'=-c_t-c_x beta,
    q''(beta)=c_t+2b_x+3c_x beta,
    D'=2D beta_x-q''(beta).                               (QFD3.2)

This is the common-potential/PDE identity. The potentially large
instantaneous beta_x is paid by a bounded endpoint change of D plus
the bounded cubic coefficient q''.

On every subinterval [s,t] within the patch,

    integral_s^t beta_x(u,X_u,z_u)du
      =(1/2)log[D(t,X_t)/D(s,X_s)]
          +(1/2) integral_s^t q''(u,X_u,beta_u)/D(u,X_u)du. (QFD3.3)

Therefore the scalar spatial flow multiplier satisfies

    sqrt(d0/d1) exp[-Q(t-s)/(2d0)]
       <=exp(integral_s^t beta_x)
       <=sqrt(d1/d0) exp[Q(t-s)/(2d0)].                    (QFD3.4)

No pointwise structural bound on b_x,c_x or beta_x was assumed.
Unlike a generic bounded spatial feedback, this exact quadratic
envelope cannot have arbitrarily large integrated expansion at fixed
paid kinetic derivative and fixed D bounds.

## QFD4. Upper distortion under changes of initial position or center path

For a fixed center path, the derivative of the local classical flow
with respect to its initial position is exp(integral beta_x), so
(QFD3.4) directly bounds it. For two center paths z0,z1, interpolate
z_theta=(1-theta)z0+theta z1 and suppose all resulting paths stay
in the buffered patch. Since

    beta_z=2B/D<=2B/d0,

the variational equation and variation of constants give, with
C_T=sqrt(d1/d0) exp[QT/(2d0)] for a time interval of length at most T,

    |X_T(z1)-X_T(z0)|
        <=C_T (2B/d0) integral_0^T |z1(s)-z0(s)|ds.         (QFD4.1)

One may include differing initial positions, adding
C_T |X_0^1-X_0^0| on the right, provided the corresponding initial
interpolation also remains buffered. For merely Borel center paths,
the variational equation is an ordinary linear equation with
measurable time coefficients; localization gives the usual finite
solution-dependent bounds needed to justify differentiation, and
(QFD3.4) then replaces them by the displayed structural estimate.

In particular changing one additive center mark by a on a time
interval of length A changes the final physical position by at most
C_T (2B/d0) A |a|. This is precisely an upper measure-distortion
input of the type used by LTC's two-mark argument. When additionally
|beta(t,x,z)-z|<=r on the selected tube, the affine covering estimate
is unchanged. An actual independent additive center channel and a
buffered geometry would therefore give the same conditional density
component there, with this compensated flow constant replacing an
assumed exp(K_x T). No claim of such a channel for arbitrary original
rows is made.

## QFD5. When the original logarithmic PDE pays the hypothesis

For F=-log U, the exact original equation is

    T_v F=integral[1-exp(F(v)-F(v+w))]K_(t,x,v)(dw)-h/U.

Thus QFD1.3 follows whenever the ACTUAL collision value has a uniform
two-sided bound throughout the chosen velocity interval and h/U is
uniformly paid there. A single upper-contact inequality at one center
does not establish this interval-wide premise.

For example, a bounded log height, a fixed buffered region where F
is exactly quadratic with uniformly bounded coefficients, and a
bounded normalized source suffice: the even small-mark collision is
bounded using the quadratic Taylor expansion, while the fixed large
marks are bounded by the log-height ratio. All constants and the
receiving-tail buffer must remain fixed in any use. This is an
explicit sufficient situation, not an assertion that the full target
supplies it without further work.

The affine-velocity subcase c=0 is even simpler: q''=2b_x, so the
same bounded-PDE hypothesis directly bounds b_x. It excludes the
naive sharp focusing field beta=z-r sign(x) from being obtained with
fixed paid data through a uniformly bounded affine log potential.
An arbitrary bounded transport countertest need not satisfy this
common-potential PDE restriction.

## QFD6. Exact obstruction beyond quadratic velocity dependence

For a general smooth F, let beta be a nondegenerate interior maximizer
and D=2B-F_vv(t,x,beta). Then beta_x=F_xv/D. If the center is smooth
and beta is differentiable along the path, the corresponding identity
is

    D'=2D beta_x-(T_v F)_vv(t,X,beta)
                                  -F_vvv(t,X,beta) beta'. (QFD6.1)

The last term vanishes in QFD1.1. For a jumping or infinite-activity
center, D itself can jump through its beta dependence, and the exact
jump/Itô correction must additionally be retained. QFD3.2 does not
apply unchanged. Also a bounded general q=T_vF does NOT bound q_vv;
that inference was justified above only by the cubic polynomial
identity and finite coefficient recovery.

The next genuine extension is to pay these two missing quantities by
the actual nonlocal receiving energy or a valid weak center-Jacobian
balance, while retaining source history and endpoints. Their omission
would merely reintroduce the unsupported spatial-control relaxation.

Dependencies: QLE envelope identity and exact logarithmic PDE; LTC
only for the conditional channel consequence. The polynomial bounds,
compensated identity and flow estimates are proved in this note.
