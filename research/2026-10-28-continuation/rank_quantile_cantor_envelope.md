# A regular quantile family can have a singular rank along a smooth path

Date: 2026-10-28. Author: /root/l1_quantile.
Status: exact deterministic countertest, not a two-density counterexample
and not an actual stable law. Independent audit requested.

## QCE1. Construction

Let nu be the standard nonatomic middle-thirds Cantor probability on
[0,1], let C(t)=nu([0,t]) be its continuous cumulative function, and let
T:(0,1)->[0,1] be its increasing quantile. Thus T pushes Lebesgue
measure on (0,1) to nu. The quantile is strictly increasing (it has
jumps at the plateau values of C, but no constant interval), and

    |{b:T(b)<=t}|=C(t).

For 0<=t,a<=1 set

    G(t,a)=integral_0^a (t-T(b))^2 db.                 (QCE1.1)

For every fixed t, G(t,.) is absolutely continuous and strictly
increasing: the integrand vanishes at at most one b, since T is
strictly increasing. Its a derivative is strictly positive and finite
for Lebesgue-almost every a. Moreover G is jointly continuous and
uniformly Lipschitz in t, since

    G_t(t,a)=2 integral_0^a (t-T(b))db,
    |G_t|<=2.

Each reference marginal

    mu_t=G(t,.)_# [1_(0,1)(a)da]

is nonatomic and has an ordinary L1 spatial density. Indeed an
absolutely continuous strictly increasing function with derivative
positive a.e. has absolutely continuous inverse. More directly, the
one-dimensional area formula applied to G(t,.) shows that the inverse
image of every spatial null set has measure zero: on that inverse
image the integral of the positive a derivative is zero. Thus mu_t is
absolutely continuous. Its density at x=G(t,a), where the derivative
exists and is positive, is

    rho_t(x)=1/(t-T(a))^2.

This identity is only an almost-everywhere density formula; it is not
evaluated on the exceptional envelope below. The total mass is one,
so dt mu_t has an ordinary L1 density on the compact time interval.
The reference paths a|->G(.,a) have uniformly bounded velocities.

## QCE2. A C2 observed path has the singular Cantor rank

Set A(t)=C(t), and define X(t)=G(t,A(t)). Quantile substitution gives

    X(t)=integral_0^1 (t-r)_+^2 nu(dr).                (QCE2.1)

The equality follows because {b:T(b)<=t} is an initial interval of
length C(t), up to its null boundary. Differentiation of the bounded
integrand, using that nu has no atoms, yields

    X'(t)=2 integral_0^1 (t-r)_+ nu(dr),
    X''(t)=2 C(t).

Consequently X is C2 and |X'|<=2. Nevertheless its exact rank under
mu_t is

    F_t(X(t))=C(t),                                  (QCE2.2)

where F_t is the CDF of mu_t. This follows from strict monotonicity of
G(t,.). The rank is continuous, nonconstant, and purely singular: its
derivative is zero almost everywhere, and it maps the time-null Cantor
set onto the whole interval [0,1]. It has no absolutely continuous
version agreeing with it almost everywhere.

Thus joint time-Lipschitz regularity of an ordered quantile, ordinary
L1 reference densities at every time, atomlessness, and a smooth
observed path do NOT imply the Lusin-N property for the actual rank.
A chain rule that inserts the almost-everywhere reciprocal derivative
of G along X would be invalid in this example.

## QCE3. Precise limits and the extra hypothesis still needed

The observed law here is the single deterministic path X. Its
spacetime occupation is concentrated on its graph and is singular.
It therefore violates the observed-occupation absolute continuity
required by LOF/LFS and by the proposed two-L1 criterion. In fact the
reference density is positive for almost every x in its spatial
support. A nonzero absolutely continuous observed occupation cannot
be spatially segregated from it inside that support. This construction
must not be promoted to a two-density label counterexample.

One can put an immutable tag on the deterministic path and give the
reference family the other tag: assigning the first tag precisely on
the graph of X is valid, because each reference marginal is nonatomic.
That only reiterates the singular-observed-occupation limitation.
Neither family has the stable jump source.

The example is an envelope, not a transverse actual crossing. At every
t one has the exact identity

    X'(t)=G_t(t,C(t)).                                (QCE3.1)

No unproved chain rule is needed for this identity: compare the two
explicit integral formulas. Hence any positive theorem using actual
source non-tangency, two absolutely continuous occupations, or their
segregation could still exclude this mechanism. The example isolates
why quantile time regularity and positivity of its spatial derivative
alone cannot supply the missing rank trace.

## QCE4. Relation to the remaining two-L1 problem

If G(t,.) is locally absolutely continuous with positive derivative
almost everywhere on a rank interval, the reference spatial density
is positive almost everywhere in its image. Spatial segregation and
an absolutely continuous opposite occupation then give zero opposite
mass in that image. A genuinely nontrivial two-L1 situation therefore
needs the singular part of the quantile's spatial derivative: it maps
rank-null sets onto positive-length spatial regions where the
reference density vanishes. This is the vacuum of the reference
marginal, not a singularity of its ordinary density measure.

For a time-dependent ordered quantile, the outstanding geometric
question is how those singular spatial parts can move under a uniform
time-Lipschitz bound. No stationarity of their carriers is proved here.
The formal measure equation

    partial_t(D_a G)=partial_a(G_t da)

has an absolutely continuous bounded flux, but this does not by itself
make the singular mass constant: for example
(1-t)delta_0+t 1_(0,1)da has bounded flux and changing singular mass.
A theorem strong enough to control the carriers or actual opposite
rank traces would need an additional argument.
