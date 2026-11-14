# Conditional velocity fibers and exact transport coercivity

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FVC**, version 1.
Status: exact conditional transport theorem and a proved separation
from the all-phase likelihood spread premise. Independent audit requested.

The relevant dispersion for a common spatial field is the law of V
conditional on the EXACT spatial point. It is not the covariance of
the joint phase under a blurred output. This note identifies the exact
coercivity quantity, its useful sufficient conditions, and an existing
audited example separating the two kinds of dispersion. It provides no
new actual-law counterexample or receiving field trace.

## 1. The exact optimized absolute transport cost

Let nu be a probability on R^d with finite first moment. For p in R^d
define its directional absolute dispersion by

    d_nu(p)=inf_(a in R) int |a+p.v| nu(dv).                  (FVC1)

Let S=p.V, and let m be ANY median of S: P(S<=m)>=1/2 and
P(S>=m)>=1/2. Then

    d_nu(p)=E|S-m|
           =int_R min{F_S(s),1-F_S(s)} ds.                   (FVC2)

The value of the distribution function at its atoms does not affect
the Lebesgue integral. Indeed the one-sided derivatives of
b -> E|S-b| have opposite signs exactly at its medians. Integrating
the lower and upper tails around a median gives

    E|S-m|=int_(-infinity)^m F_S(s)ds
                       +int_m^infinity [1-F_S(s)]ds,

which equals FVC2 because a distribution function is at most 1/2
strictly below a median and at least 1/2 strictly above it.

There is also the exact centered bounded-covariance dual formula

    d_nu(p)=sup{ E[b(V) p.V] : |b|<=1, E b(V)=0 }.          (FVC3)

Every admissible b gives E[b p.V]=E[b(a+p.V)]<=E|a+p.V|.
For the reverse inequality take b=sign(S-m) off {S=m}. On {S=m}
choose one constant in [-1,1] so that E b=0. Such a constant exists
by the two median inequalities. Then b(S-m)=|S-m| almost surely.
If the median atom has zero mass, the signs already have mean zero.

For two independent copies V,V' with law nu,

    (1/2) E|p.(V-V')| <= d_nu(p) <= E|p.(V-V')|.           (FVC4)

The first bound is the triangle inequality around any deterministic
center. For the second, average the candidate center p.V' in FVC1.
Thus the exact median cost and the conditional independent-pair cost
are equivalent with universal constants; neither requires symmetry.

The map p -> d_nu(p) is a seminorm. For the triangle inequality use
separate almost-minimizing centers for two directions and add them.
Its kernel consists exactly of directions for which p.V is almost
surely constant. In particular, if nu is not supported on a proper
affine hyperplane, d_nu is a norm. Its continuity follows from the
finite first moment, so its minimum on the unit sphere is positive
for this ONE fixed nu. A uniform estimate across a family requires
a uniform lower bound for that minimum.

Consequently the following are equivalent, with the SAME constant c:

    E|a+p.V| >= c rho |p| for every a,p;
    inf_(|e|=1) d_nu(e) >= c rho;
    for every unit e there is |b_e|<=1, E b_e=0,
                    E[b_e e.V] >= c rho.                  (FVC5)

The last line may equivalently use a supremum; FVC3 attains it by a
median sign. This is the exact one-sided bounded-covariance witness
needed for absolute transport coercivity. A single witness can
control only the directions to which its covariance vector responds.

## 2. Squared transport and sufficient spread hypotheses

If nu has finite second moment, direct completion of the square gives

    inf_a E(a+p.V)^2 = p^T Cov_nu(V) p
                     =(1/2) E[(p.(V-V'))^2].              (FVC6)

The minimizing a is -p.EV. Thus a lower covariance-matrix bound is
necessary and sufficient for the corresponding squared coercivity.
It does not by itself imply a structural absolute coercivity bound.
For example, in dimension one,

    nu_epsilon=(1-epsilon) delta_0
                +(epsilon/2)(delta_(epsilon^(-1/2))
                              +delta_(-epsilon^(-1/2)))

has variance one but d_nu(1)=sqrt(epsilon) for epsilon<1/2.
Uniform tail control would be an additional premise in such a
conversion. All these measures have finite moments individually.

A convenient sufficient condition requiring no moment conversion is

    sup_(|e|=1,b in R) nu{|e.V-b|<=r} <=1-eta.             (FVC7)

For any a,p the complementary event gives directly

    E|a+p.V| >=eta r |p|,
    E(a+p.V)^2 >=eta r^2 |p|^2.                           (FVC8)

These lower bounds remain valid as extended integrals when a moment
is infinite. In particular, a conditional small-ball power
nu{|e.V-b|<=epsilon rho}<=C epsilon^beta gives FVC8 at
r=rho(2C)^(-1/beta), eta=1/2. These are conditional bounds on the
EXACT fiber. Replacing them by a bound after spatial mixing is not
permitted.

Another sufficient condition in a fixed direction e is the existence
of a center b_e with masses at least eta on EACH of

    {e.V<=b_e-r},               {e.V>=b_e+r}.

Every candidate center lies on one side of b_e, so the opposite mass
is at distance at least r. The same bounds FVC8 follow in that
direction. This form does not require all-center small-ball control.

For a marked fiber with bit I, write pi_i=P(I=i)>0 and
m_i=E[V|I=i]. Then

    E|a+p.V| >=min(pi_0,pi_1)|p.(m_1-m_0)|.               (FVC9)

To prove it in the dual formula use
b=(I-pi_1)/max(pi_0,pi_1), with its sign reversed if necessary.
Its mean is zero, its absolute value is at most one, and

    E[b V]=min(pi_0,pi_1)(m_1-m_0).

Equivalently the available witness is the conditional covariance of
I and V, divided by max(pi_0,pi_1). In several dimensions this one
mean difference gives only a directional estimate; full coercivity
needs enough directional witnesses or a condition such as FVC7.

## 3. Exact application to a common spatial field

Disintegrate any finite spacetime-phase population as

    mu(dt,dx,dv)=m(dt,dx) nu_(t,x)(dv).                  (FVC10)

No density of m in dt dx is assumed. Let theta(t,x) be a C^1 spatial
field, and suppose the displayed integrals are defined. At almost
every fiber, regardless of its actual temporal derivative,

    int |partial_t theta+v.grad_x theta| nu_(t,x)(dv)
                         >=d_(nu_(t,x))(grad_x theta).   (FVC11)

With finite conditional second moments the exact pointwise identity is

    int |partial_t theta+v.grad_x theta|^2 nu_(t,x)(dv)
      =|partial_t theta+E[V|t,x].grad_x theta|^2
          +(grad_x theta)^T Cov(V|t,x) grad_x theta.      (FVC12)

These are pointwise algebra, followed if desired by integration
against m. They do not integrate by parts, differentiate a density,
or assert that the separately minimizing temporal derivatives arise
from one globally defined field.

For every original or natural velocity jump generator in the native
problem, including its canonical velocity drift and every full tail,

    L_Q theta=0,       Gamma_Q theta=0,
    D_Q theta=partial_t theta+v.grad_x theta.            (FVC13)

All receiving differences and velocity derivatives are identically
zero. Thus FVC11 controls the FULL kinetic generator for a common
spatial field. It is precisely the part that zero velocity square
work alone cannot see.

At a literal native product birth the receiving law is

    B_s(dx,dv,di)=m_(s,i)(dx) eta(v)dv,
    eta=r_0 g/a_* >0,                                 (FVC14)

as recorded exactly in PSP. Its fixed positive Student density has
structural velocity mass in fixed separated balls, uniformly over
directions. For example choose a small fixed ball around each of
2e and -2e: the infimum of eta on their enclosing compact annulus
is positive, and their volumes are fixed. These give the two-sided
condition of Section 2 uniformly in e. Hence at this literal source

    int |D_Q theta| eta(v)dv >=c |grad_x theta|,
    int |D_Q theta|^2 eta(v)dv >=c |grad_x theta|^2.     (FVC15)

The squared lower bound is valid even if the chosen Student tails
do not have a finite second moment. The exact finite-variance
formula FVC12 is used only when that moment exists.

FVC15 would convert a PAID literal-source full-generator trace of
a common spatial theta into spatial derivative work. It does not
provide such a trace. The saved native velocity-regularized field
and dynamic/resolvent field cannot be substituted merely because
their VALUES are close to theta. Their derivatives and the RTC
parent-versus-receiver spatial commutator remain separate obligations.
An evolved native cohort need not retain the product conditional
fiber FVC14; no propagation of FVC15 is asserted here.

## 4. All-age joint posterior spread does not imply fiber coercivity

There is an exact separation using the ALREADY AUDITED CGL graph;
no additional geometric construction is needed. Take just ONE of
its two branches,

    mu_0=Law(X,V_0(X)),       X uniform on J.           (FVC16)

The proof of CGL Sections 4--6 applies within each parent and EACH
color separately before mixing the actual posterior weights. CGQ's
one-quarter refinement uses the same parentwise argument. Therefore
mu_0 alone has the following all-age property: for 0<h<=1, every
positive likelihood with

    h^2 |partial_x log L|+h |partial_v log L|<=A,

every unit (a,b), every center z, and 0<epsilon<=1,

    [int L 1_(|aX/h^2+bV/h-z|<=epsilon)dmu_0]
                           /[int Ldmu_0]
                       <=C_(m,A) epsilon^(1/4).         (FVC17)

The likelihood denominator is retained. The support is compact, so
all phase moments exist. Nevertheless its EXACT conditional fiber is

    Law(V|X=x)=delta_(V_0(x)) for almost every x,
    Cov(V|X=x)=0,          d_(nu_x)(p)=0.              (FVC18)

Thus even all-scale, all-phase likelihood spread and all finite
moments do not force ANY positive exact-fiber coercivity constant.
A positive full covariance of the joint (X,V) under a blurred
observation, or its Schur complement, is a different quantity from
Cov(V|X=x). Conditioning on exact X is a singular refinement and
cannot be obtained by silently using the same spread constant.

Conversely the two-branch CGL prior used by SGL has equal conditional
weights and V_1(x)-V_0(x)=D=5/2. Its exact fiber dispersion in one
dimension is

    d_(nu_x)(p)=(D/2)|p|,
    Cov(V|X=x)=D^2/4.                                 (FVC19)

The absolute minimum is attained at ANY center between the two
projected velocities. Integrating FVC11 yields exactly SGL's
D/2 times the spatial total variation, for every choice of the
common temporal derivative. That prior's high amplitude spatial
labels therefore have large unavoidable full transport work.

The single-branch example FVC16 is frozen. It does not construct an
actual stable kinetic law or contradict any native theorem. The
positive information from FVC is a sharp formulation of the extra
conditional-fiber input needed to convert an ACTUAL source trace
into spatial coercivity; the existing joint-posterior information
alone cannot supply that input.

## Exact dependencies and attribution

- CGL v1: `f5d27575512523cac3abdef2197696128e1e7d06`.
- CGQ v1: `1f2875cbaf4cd879c420408c72ca0fb10ae799b9`.
- SGL v1: `c414a368e1c51bd1165e8812ff0e9fffbb79ea84`.
- PSP v1: `f998306154b493f47ae87cacf99fb67493e367ec`.

Root requested the invariant conditional-fiber formulation after
the SGL transport lower bound. The median, dual, pair, and variance
identities are proved in full here. The single-branch separation is
a direct corollary of the existing CGL/CGQ parentwise proofs, not
a new claim of novelty for a separately constructed example.
