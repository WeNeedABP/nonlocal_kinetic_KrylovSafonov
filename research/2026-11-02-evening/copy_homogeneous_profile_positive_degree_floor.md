# A positive degree floor for global sign-changing stationary kinetic profiles

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
Dimension: one position and one velocity coordinate. All 0<sigma<2.
This excludes a specific counterexample architecture. It does not prove
the unrestricted kinetic Holder estimate or impose homogeneity on the
original problem.

## HPD1. Statement and exact extremal convention

Put k=1+sigma and, for a velocity function f, define

    delta_w f(v)=f(v+w)+f(v-w)-2f(v),
    M^- f=(1/2) integral [lambda(delta_w f)^+
                           -Lambda(delta_w f)^-]|w|^(-1-sigma)dw,
    M^+ f=(1/2) integral [Lambda(delta_w f)^+
                           -lambda(delta_w f)^-]|w|^(-1-sigma)dw.

The inequalities below use the usual patched viscosity convention:
at an upper contact use v partial_x U-M^+ U<=0, and at a lower
contact use v partial_x U-M^- U>=0, retaining the original function
outside the small velocity test interval.

For every fixed 0<sigma<2 and 0<lambda<=Lambda there is gamma_*>0
such that no nonzero function U can have all the following properties
with 0<gamma<gamma_*:

1. U is continuous on R^2 minus the origin, is kinetic homogeneous,

       U(r^k x,r v)=r^gamma U(x,v),       r>0,

   and has both signs on that punctured plane.
2. On the entire punctured plane it satisfies

       M^-_v U <= v partial_x U <= M^+_v U             (HPD1)

   in the patched viscosity sense.

A homogeneous function continuous on the kinetic unit sphere is
bounded there. Its growth is therefore at most C(1+|v|^gamma) at each
bounded x, so the tails in HPD1 are meaningful when gamma<sigma.
The theorem chooses gamma_* below sigma. Homogeneity also defines
U(0,0)=0 continuously for each positive gamma, but no equation or
second-order touching condition at that point is used in this proof.

The same conclusion applies to classical profiles realized by any
increment-even measurable row with the fixed stable bounds: such a
profile necessarily satisfies HPD1. The proof concerns the much larger
extremal-inclusion class and does not require preservation of a chosen
coefficient under compactness.

## HPD2. Primary ordinary parabolic input away from zero velocity

The sole external regularity input is Chang-Lara--Davila,
*Regularity for solutions of non local parabolic equations*,
[arXiv:1109.3247v2](https://arxiv.org/pdf/1109.3247), Theorem 5.1,
PDF pages 26--27. The theorem and its kernel normalization were checked
directly on 3 November. It gives interior space/time Holder bounds for
the TWO extremal inequalities, for every fixed order in (0,2), with
even stable kernels and a bounded weighted L1 tail. It assumes no
translation invariance or coefficient continuity for that estimate.

On a velocity interval 0<a<=v<=b, regard x as parabolic time. HPD1
becomes the two ordinary nonlocal parabolic inequalities in v, with
kernel bounds lambda/b and Lambda/a. On -b<=v<=-a use time tau=-x.
The source normalization has the factor 2-sigma; enlarge its ellipticity
constant so its interval contains [lambda/b,Lambda/a]. This is legal
at fixed sigma. Its weighted norm uses (1+|v|^(1+sigma))^(-1).

Thus every family with uniform local bounds and uniform sub-sigma
velocity growth is equicontinuous on compact subsets of {v!=0}.
The source's time-continuity of the weighted tail follows here by
ordinary continuity and dominated convergence. In particular this
input pays the apparent angular endpoint x=0, v!=0.

No supercritical bounded-drift theorem is invoked at v=0. That point
is treated by the following elementary, centered argument.

## HPD3. A one-scale elliptic oscillation reduction with bounded drift

Fix B>=0. There exist theta in (0,1), epsilon_0>0 and tau_0>0,
depending only on sigma,lambda,Lambda,B, with this property. Suppose
u is continuous, has integrable stable tails, and

    |u|<=1 on (-1,1),
    integral_(|y|>1) (|u(y)|-1)^+ |y|^(-1-sigma)dy<=tau_0,
    M^-u+b u'<=epsilon_0,
    M^+u+b u'>=-epsilon_0       on (-1,1),
    |b|<=B.                                             (HPD2)

Then osc_(-1/2,1/2) u<=2-theta. Only this one-scale statement allows
an arbitrary bounded drift; its iteration below is centered at a
point where the drift vanishes quadratically.

Proof. At least one of {u<=0} and {u>=0} has measure at least one in
(-1,1). Negating u interchanges the inequalities, so suppose the first
set G has that measure. Fix a smooth bump beta, supported in (-3/4,3/4),
equal to one on [-1/2,1/2], with 0<=beta<=1.

Replace u outside (-1,1) by min(u,1), calling the result v. Inside
(-3/4,3/4) this changes either extremal by at most C Lambda tau_0:
for |x|<3/4 and |y|>1, |y-x| is bounded below and its stable kernel
is at most C |y|^(-1-sigma). Therefore the upper-contact inequality is

    M^+v+b v'>=-epsilon_0-C Lambda tau_0.                (HPD3)

If u>1-theta somewhere in (-1/2,1/2), the function v+theta beta
has a global maximum greater than one, attained inside (-3/4,3/4).
At that point x0, the smooth upper test is a constant minus theta beta.
For every permitted row, the corresponding patched function
g=v+theta beta is at its global maximum. On G its deficit from that
maximum is at least 1-theta. Consequently, for theta<=1/2,

    L_row g(x0)<=-c lambda |G|<=-c lambda.

This uses only receivers in (-1,1), whose distance from x0 is at
most two. In the viscosity argument choose the patch radius small
enough to miss G, since v(x0)>1-theta>0. All other centered increments
of the patched g are nonpositive. Since |L_row beta|<=C Lambda,

    M^+v(x0)+b(x0)v'(x0)
              <=-c lambda+C theta(Lambda+B).            (HPD4)

Choose theta so the last positive term is at most c lambda/4, then
choose epsilon_0 and tau_0 so their cost in HPD3 is at most
c lambda/4. This contradicts HPD3. Thus u<=1-theta on (-1/2,1/2),
which proves the reduction. The proof for the opposite measure case
uses -u. All constants are finite for each fixed order 0<sigma<2.

## HPD4. Centered continuity when the drift vanishes quadratically

Let 0<=bar_gamma<sigma. Suppose F is continuous, satisfies

    |F(z)|<=K(1+|z|)^bar_gamma,
    M^-F+b(z)F'<=f(z)<=M^+F+b(z)F' on (-1,1),
    |b(z)|<=B |z|^2,          |f(z)|<=D.                (HPD5)

There exist eta>0 and C, depending only on the displayed fixed
parameters, such that

    osc_(-r,r) F<=C r^eta,       0<r<=1.                (HPD6)

Here is the full tail/normalization iteration. Choose eta<sigma/2
small below, put r_j=2^(-j), and choose a large M. Construct nested
closed intervals [m_j-a_j,m_j+a_j], with

    a_j=M r_j^eta,        m_0=0,
    F((-r_j,r_j)) contained in [m_j-a_j,m_j+a_j].

Choose M>=K 2^bar_gamma so the j=0 condition holds. Define

    u_j(z)=[F(r_j z)-m_j]/a_j.

Its drift coefficient is r_j^(sigma-1)b(r_j z), bounded on (-1,1)
by B r_j^(sigma+1)<=B. Its source is bounded by
(D/M)r_j^(sigma-eta)<=D/M. The stable extremals retain the SAME
lambda and Lambda after scaling.

It remains to verify uniformly the exterior-tail hypothesis of HPD3.
Nested intervals give |m_j-m_l|<=a_l-a_j for l<j and
|m_j|<=M-a_j. If 1<|z|<=r_j^(-1), select l<j with
r_(l+1)<r_j|z|<=r_l. Then

    |u_j(z)|<=2 a_l/a_j-1<=2(2|z|)^eta-1.

The tail excess on that region is bounded by

    2 integral_(|z|>1) [(2|z|)^eta-1]|z|^(-1-sigma)dz
                                                        <=C eta. (HPD7)

For |z|>r_j^(-1), the global growth bound and |m_j|<=M-a_j give

    |u_j(z)|<=C(K/M) r_j^(bar_gamma-eta)|z|^bar_gamma
                                     +r_j^(-eta)-1.

The corresponding excess integral is at most

    C(K/M)r_j^(sigma-eta)
             +C[r_j^(sigma-eta)-r_j^sigma]
                   <=C K/M+C eta.                     (HPD8)

For the last inequality use
r^(sigma-eta)(1-r^eta)<=eta(-log r)r^(sigma-eta)
and the uniform maximum of the last expression. Thus the entire
tail excess is <=C eta+C K/M, including j=0.

First choose eta small enough that C eta<=tau_0/2 and
2^(-eta)>=1-theta/2. Then choose M so that C K/M<=tau_0/2 and
D/M<=epsilon_0. HPD3 gives an oscillation at most
(2-theta)a_j on (-r_j/2,r_j/2). It fits inside a subinterval of the
previous interval with half-length a_(j+1), because
2a_(j+1)>= (2-theta)a_j. Choose that subinterval as the next one.
This proves the induction and HPD6. In particular
|F(z)-F(0)|<=C|z|^eta near zero.

The argument has NOT iterated a general bounded drift at arbitrary
centers. It uses exactly r^(sigma-1)b(rz)=O(r^(sigma+1)) at zero,
which remains favorable when sigma<1. No differentiability of F is
assumed; HPD3 uses patched contacts only.

## HPD5. Apply the centered lemma to kinetic homogeneous profiles

Assume towards contradiction that HPD1 admits degrees gamma_n decreasing
to zero. Put bar_gamma=min(sigma/2,1/2), discard finitely many indices,
and use the kinetic max gauge

    r(x,v)=max(|x|^(1/k),|v|),
    Sigma={r=1}.

Normalize max_Sigma |U_n|=1. Homogeneity gives the uniform growth
|U_n(x,v)|<=max(1,r(x,v)^bar_gamma). In particular each bounded
x interval has uniform weighted velocity tails.

For e in {+1,-1}, set F_(n,e)(z)=U_n(e,e z). Then on the half-plane
e x>0,

    U_n(x,v)=|x|^(gamma_n/k)
                 F_(n,e)(e v/|x|^(1/k)).

The simultaneous reflection (x,v)->(-x,-v) preserves the kinetic
equation. Differentiation for smooth tests and the change w=|x|^(1/k)y
in the velocity integral give, for BOTH signs,

    M^-F_(n,e)+(z^2/k)F_(n,e)'
       <= (gamma_n/k)z F_(n,e)
       <=M^+F_(n,e)+(z^2/k)F_(n,e)'.                  (HPD9)

For a viscosity test phi of F at z0, its homogeneous lift
x^(gamma_n/k)phi(v/x^(1/k)) near x=1 is a test of U. A harmless
strictifying quadratic in x can be sent to zero. On the fiber x=1,
the nonlocal patched receivers are exactly those of the profile test.
This proves HPD9 without assuming classical derivatives of F.

The growth bound is |F_(n,e)(z)|<=max(1,|z|^bar_gamma), and the
right side of HPD9 is uniformly bounded on (-1,1). HPD4 supplies a
uniform modulus at z=0. HPD2 supplies equicontinuity at every point
of Sigma with v!=0. The only remaining points of Sigma are
(+1,0) and (-1,0), and HPD4 covers their profile neighborhoods.
Together these facts give equicontinuity on the compact set Sigma.

Pass to a uniformly convergent subsequence on Sigma. Homogeneity and
gamma_n->0 extend this convergence locally uniformly on the punctured
plane to a continuous degree-zero U_0. Its normalization and signs obey

    max_Sigma |U_0|=1,       min_Sigma U_0<=0<=max_Sigma U_0. (HPD10)

It also satisfies HPD1 off the origin. To check stability, use nearby
strict contacts and the smooth patched test for small velocity marks.
On bounded marks the functions converge at every receiving point
except possibly the single mark hitting the origin when x=0. That
single mark has zero Lebesgue measure, and the common local bound
gives dominated convergence around it. Large marks are dominated
uniformly by C(1+|w|^bar_gamma)|w|^(-1-sigma). No receiving tail
or state-dependent coefficient is silently passed to a limit.

## HPD6. A global degree-zero limit must be constant

Here is a direct maximum argument using the full punctured plane.
Let S=max_Sigma U_0, which is also its global supremum by degree-zero
homogeneity. It is attained at some nonzero (x0,v0). A constant upper
test at that point, patched in a small velocity interval, has zero
transport derivative. Since every receiving value is at most S,

    0<=M^+(patched U_0)(x0,v0)<=0.

The positive lower row therefore forces the ENTIRE velocity fiber
U_0(x0,v)=S, at every nonzero point of that fiber, by continuity.
The single origin value, if encountered, has no effect on the integral.

If x0=0, both axis values U_0(0,1) and U_0(0,-1) consequently equal S.
If x0!=0, homogeneity makes the whole corresponding open half-plane
equal S, and continuity at the two nonzero axis points gives the same
conclusion. Thus both velocity-axis values equal S in every case.

For either half-plane profile F_e(z)=U_0(e,e z), degree-zero
homogeneity and continuity at the axes now give

    lim_(z->+infinity) F_e(z)
       =lim_(z->-infinity) F_e(z)=S.

If F_e were not constant, it would have a global minimum m<S at a
finite z. A constant lower test in HPD9 with gamma=0 has derivative
zero. Every centered increment is nonnegative and, since the profile
is nonconstant, some positive-measure set of increments is strictly
positive. Hence M^-(patched F_e)>0, contradicting HPD9. Both profiles
are therefore constant S, and U_0 is constant on the punctured plane.

This contradicts HPD10: a constant with both weak signs is zero, whereas
its supremum absolute value is one. The contradiction proves HPD1's
positive structural degree floor.

## HPD7. Relation to the saved probes and remaining target

The following saved files were read before this investigation:

* `../2026-10-28-window/counterexample_probe_monotone_kinetic_front.md`,
  blob `5672dc9dd35e4157176fe2bd64721e256993af6f` (MKF). Its degree-zero
  half-space argument excludes monotone fronts and then all profiles
  with finite endpoint limits. Its strict fiber-extremum reasoning
  underlies HPD6; no first maximum-principle claim is made here.
* `../2026-10-28-window/counterexample_probe_escaping_extrema.md`,
  blob `a34f25fed3fc6224507d4e9f10602e9c3f27b63c` (EEX). Its escaping
  supremum analysis handles bounded Riccati profiles without endpoint
  limits at superunit orders, leaving a critical-order half-space
  trace question. HPD does not settle that unrestricted profile
  question. It uses GLOBAL angular continuity and compactness to
  prevent escape of extrema in a vanishing-positive-degree family.
* `../2026-10-28-window/counterexample_probe_angular_control_compactness_audit.md`,
  blob `8a0bd5a8db7ac122ade20ffafe747bbe3f736789`. That audit concerns
  paired angular KERNEL controls and a radial-variation proper class.
  It is a different compactness problem from angular solution
  profiles, and is not used as an unstated hypothesis here.

The direct exclusion includes nonmonotone, sign-changing profiles and
the critical order sigma=1; it does not rely on an invalid C2 test at
the kinetic origin. It is specific to exact global stationary
homogeneity and one position/velocity dimension. General time-dependent
failures, higher-dimensional angular geometry, and the repository's
actual signed communication gate remain open.

### Provenance correction after the complete stationary theorem was located

The following stronger inherited results were then located and read in
full on 3 November. They must be taken into account when interpreting
the scope of HPD; a new general stationary Holder theorem is NOT claimed.

* `../../stationary_holder.md`, blob
  `6284deb73f74ef832b40ac7e9d3773ce692776c7`, ST1--6, already proves a
  structural local Holder estimate for every bounded scalar stationary
  CLASSICAL function satisfying the two extremal inequalities with a
  bounded source, at arbitrary contrast and every stable order. ST2--3
  use a fixed-set scalar crossing, coarea, and literal finite-remainder
  processes; ST4 pays the receiving tails; ST5--6 use the SAME directly
  checked Chang-Lara--Davila theorem away from grazing velocity.
* `../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
  blob `ca515cb48068f2035f7e33d02cae35c98bcd2384`, PSH1--7, already extends
  that result to arbitrary velocity dimension when there is just ONE
  active stationary position coordinate. Its fixed-set crossing remains
  scalar, with vector velocity fibers.

Those theorems already rule out bounded classical stationary or planar
counterexample families of the type motivating this probe; HPD must not
be advertised as a first exclusion of that architecture. HPD instead
records a direct compactness/maximum argument for the precise global,
sub-stable-growth, continuous patched-viscosity class stated in HPD1,
with the equation imposed only off the origin. Its centered
quadratic-drift oscillation lemma and this exact formulation have been
proved here without an unproved extension of ST from classical to
viscosity solutions. Whether a separately justified approximation and
removable-point argument makes this precise scope an inherited ST
corollary is not needed or asserted. In particular, absence of classical
regularity in HPD1 is not itself a claim of a new counterexample class
for the original classical target.
