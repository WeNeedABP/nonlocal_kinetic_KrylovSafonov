# An L1-only rank criterion for ordered reference marginals

Date: 2026-10-28. Author: `/root/source_geometry/anomaly_audit`.
Status: scoped positive theorem with a direct geometric proof; awaiting
independent reconstruction. No unrestricted L1 theorem or stable-law
counterexample is claimed.

## LOF1. Precise global statement

Let J be an open time interval. Let X have continuous, locally absolutely
continuous paths and let I in {0,1} be an immutable tag with positive
probabilities. A sufficient condition for the path regularity is
`X'=V` with locally bounded cadlag V; no martingale assumption is used.
Suppose a Borel binary function chi satisfies

    I=chi(t,X_t),                 dt times P-almost everywhere.

Suppose the tag-0 spacetime occupation has an L1_loc density:

    P(I=0,X_t in dx) dt = rho_0(t,x) dt dx.             (LOF1.1)

Assume the tag-1 spatial MARGINALS admit one deterministic ordered
reference coordinate map Phi:J times R->R. More precisely, write
`mu_1(t,dx)=P(I=1,X_t in dx)` and assume

    mu_1(t,.)=Phi(t,.)_# [rho(a) da] for a.e. t in J,
    rho in L1(R), rho>=0, integral rho=P(I=1).
                                                               (LOF1.2)

No assertion that actual tag-1 paths follow Phi is required. This is a
representation of marginals, not a deterministic-flow representation
of the reference stochastic process. No semigroup identity for Phi is
assumed.

For each t, Phi(t,.) is an increasing homeomorphism of R. The triangular
map and its inverse

    T(t,a)=(t,Phi(t,a)),
    T^(-1)(t,x)=(t,Psi(t,x))

are jointly locally Lipschitz on J times R. In particular, the hypothesis
requires the inverse coordinate Psi to be locally Lipschitz jointly in
time and position, not merely continuity of each spatial inverse.

Define the unnormalized reference CDF

    F(a)=integral_(-infinity)^a rho(s) ds,
    H_1(t,x)=P(I=1,X_t<=x)=F(Psi(t,x)).                (LOF1.3)

The marginal equality, initially assumed only a.e. in time, in fact
holds at every deterministic time. For each bounded continuous test f,
both `E[1_{I=1}f(X_t)]` and `integral f(Phi(t,a))rho(a)da` are continuous
in t by path continuity, continuity of Phi, and bounded convergence.
Their a.e. equality therefore extends to every t. This justifies the
actual-CDF identity (LOF1.3) at every deterministic time.

Then, almost surely on {I=0},

    H_1(t,X_t) is constant in t on J.                 (LOF1.4)

If rho has full support, in the precise sense

    integral_a^b rho(s) ds>0 whenever a<b,            (LOF1.5)

then `Z_t=Psi(t,X_t)` itself is constant on each connected time interval
J. Consequently every tag-0 path also follows a single reference
trajectory:

    X_t=Phi(t,Z_*),                         t in J.   (LOF1.6)

Only ordinary L1 densities are required. No product integrability,
boundedness, Lp exponent above one, or dual density estimate appears.
The reference tag occupation is itself absolutely continuous because
T^(-1) is locally Lipschitz; no stronger density bound is asserted.

## LOF2. Pullback of the occupation and segregation

For tag-0 paths set `Z_t=Psi(t,X_t)`. A locally Lipschitz map composed
with a locally absolutely continuous curve is locally absolutely
continuous. This can be applied on successive compact subintervals
of J, where the curve has compact image. Thus Z has locally absolutely
continuous paths. In the bounded-cadlag setting of the proposed
diagnostic, Z is locally Lipschitz.

The pulled-back tag-0 occupation has a density beta_0(t,a) with respect
to dt da. To verify this without a formal Jacobian substitution, take
a Lebesgue-null Borel set E in the coordinate plane. The locally
Lipschitz map T sends E to a Lebesgue-null set, using a countable compact
localization. By (LOF1.1), the tag-0 occupation gives T(E) zero mass.
Its pullback therefore gives E zero mass. Radon--Nikodym produces
beta_0 in L1_loc; on compact time intervals its total mass is finite.

The pulled-back tag-1 occupation is exactly

    dt rho(a) da,

by the marginal identity (LOF1.2). This does not assert that the
coordinate of an individual tag-1 path is constant. Put

    chi_tilde(t,a)=chi(t,Phi(t,a)).

The actual-label identities on the two pulled-back occupations give

    chi_tilde beta_0=0,
    (1-chi_tilde)rho=0,                  dt da-a.e.

Therefore

    beta_0(t,a)rho(a)=0,                 dt da-a.e.,  (LOF2.1)

and hence, almost surely on {I=0},

    rho(Z_t)=0 for Lebesgue-a.e. t in J.              (LOF2.2)

One may fix any nonnegative finite Borel representative of rho, changing
it on a null set if necessary. Absolute continuity of the pulled-back
tag-0 occupation makes (LOF2.2) independent of that choice. There is no
evaluation of an a.e. spatial derivative along an exceptional path.

## LOF3. The geometric lemma paying the rank trace

**Lemma.** Let rho>=0 be locally integrable on an interval A, let
`F(b)-F(a)=integral_a^b rho(s) ds`, and let
`z:[c,d]->A` be absolutely continuous. If

    rho(z(t))=0 for a.e. t,

then F(z(t)) is constant on [c,d]. If rho gives positive mass to every
nonempty open subinterval of A, then z itself is constant.

**Proof.** Set `E={t:rho(z(t))>0}`; this is a null set. Absolute
continuity of z implies the Lusin-N property `|z(E)|=0`. One elementary
justification is to cover E by open intervals of arbitrarily small
total length and use absolute continuity of the integral of |z'| to
bound the sum of the oscillations of z on those intervals. Their image
intervals cover z(E), so its outer Lebesgue measure is zero.

If F(z(s)) and F(z(t)) differed for some s,t, let a and b be the smaller
and larger of z(s),z(t). Then

    integral_a^b rho>0,

so `{y in (a,b):rho(y)>0}` has positive Lebesgue measure. Continuity of
z implies that every such y is attained between s and t. Every time
at which it is attained belongs to E, so this positive-measure set
would be contained in z(E), a contradiction. Thus F(z) is constant.
If every open interval has positive rho mass, F is strictly increasing,
and constancy of F(z) implies constancy of z. This proves the lemma.

The proof does not invoke a chain rule for the composition of two
arbitrary absolutely continuous functions. In particular, it never
inserts rho(z(t)) into an unproved formula for the derivative of F(z).
The absolute continuity used for the null-image argument belongs to
the spatial coordinate path z, where it is independently justified.

Applying the lemma to (LOF2.2) on a countable exhaustion by compact
time intervals proves (LOF1.4)--(LOF1.6).

## LOF4. Local coordinate domains and fixed staying events

The same argument has a local form. Let J and A now be open intervals,
with A possibly bounded. Suppose

    U={(t,Phi(t,a)):t in J,a in A}

is open, each Phi(t,.) is increasing onto its spatial section U_t,
and T is a jointly locally bi-Lipschitz homeomorphism from J times A
onto U. In particular, Psi is jointly locally Lipschitz on U.

It is enough to have a measurable family of reference submeasures of
the tag-1 spatial marginals. Let nu_t be finite nonnegative measures
such that

    nu_t <= mu_1(t,.) for a.e. t in J,
    nu_t=Phi(t,.)_# [rho(a) da],
    rho>=0, rho in L1(A), integral_A rho>0.            (LOF4.1)

In particular nu_t is supported in U_t. No actual fixed path
subpopulation realizing nu_t is required, and nu_t need not satisfy
the kinetic equation of such a subpopulation. Domination is used only
to inherit the actual tag-1 spatial label: `chi=1` for
`dt nu_t(dx)`-almost every point.

Assume the original tag-0 occupation is absolutely continuous locally
on U and the same actual-label identity holds there. Pulling back the
two occupations as above proves, for almost every tag-0 path,

    rho(Psi(t,X_t))=0 for a.e. t with (t,X_t) in U.    (LOF4.2)

On every connected component C of the open set

    {t in J:(t,X_t) in U},

the path `Z_t=Psi(t,X_t)` is locally absolutely continuous. The lemma
therefore gives constancy on C of

    F_A(Z_t),        F_A(a)=integral_{s in A,s<=a} rho(s) ds.

If rho gives positive mass to every open subinterval of A, then Z_t
itself is constant on C. Consequently X follows one of the prescribed
reference trajectories throughout that component. The assertion is
simultaneous on the components: use rational compact subintervals
inside the open time set, followed by continuity and a countable
exhaustion. No stopping-time or adaptedness property is required.

Equivalently, fix `[c,d]` compactly inside J and a compact interval
K inside A, and restrict to the single staying event

    E={I=0 and (t,X_t) in U and Psi(t,X_t) in K
                                  for every t in [c,d]}.

On E the same rank constancy holds throughout [c,d]. Restriction to E
preserves absolute continuity because its occupation is dominated by
the original tag-0 occupation. E need not be adapted. This argument
does not restrict an evolution equation to U or to the submeasure
nu_t: it uses only measure domination, marginal pullback, and the
absolutely continuous coordinate paths of the observed population.
No reference boundary-flux identity is asserted or needed.

For x in U_t the reference-submeasure CDF is exactly

    H_nu(t,x)=nu_t((-infinity,x])=F_A(Psi(t,x)),

so the local conclusion is constancy of this dominated reference CDF
along observed paths. It is not asserted to equal the full tag-1 CDF
when nu_t is a strict submeasure.

A fixed actual reference subpopulation is one sufficient special case.
For example, if a single measurable weight `0<=W<=1_{I=1}` and coordinate
A_ref satisfy

    E[W 1_{A_ref in da}]=rho(a)da,
    X_t=Phi(t,A_ref) for every t in J, W dP-a.e.,

then `nu_t=E[W delta_(X_t)]` satisfies (LOF4.1). The stronger pathwise
condition in this example is not an assumption of the local theorem.

## LOF5. Concrete coverage and remaining L1 question

A directly checkable example of the flow hypothesis is

    Phi(t,a)=a+h(t),       Psi(t,x)=x-h(t),

where h is locally Lipschitz. The reference marginal family is then
the translate by h(t) of one fixed L1 measure; the reference particles
themselves need not travel with velocity h'. With bounded cadlag h',
the resulting prescribed paths for the opposite tag are compatible
with the requested kinetic path regularity. The reference density rho
may be any L1 density of the appropriate tag mass, including an
unbounded density outside every desired higher-Lp class. Under spatial
segregation and an absolutely continuous opposite-tag occupation,
the opposite-tag path must have constant F(X_t-h(t)); with full support
it must satisfy `X_t-h(t)=constant`.

The stationary case h=0 is particularly transparent: a moving
absolutely continuous path cannot cross an interval of positive
stationary reference mass while spending almost every time outside
the reference density's positive set. Spatial full support makes every
nonconstant excursion cross such an interval. This avoids both
deterministic atom focusing and singular Cantor reference measures.

The observed tag's occupation absolute continuity in (LOF1.1) is
essential to that argument. For example, take a stationary tag-1 law
with a full-support L1 density and a deterministic tag-0 path X_t=t.
Declare chi=0 on the line x=t and chi=1 elsewhere. The label identity
holds for both tags, but the observed cross-CDF is the nonconstant
function F(t). The observed spacetime occupation is singular on that
line, so this example violates (LOF1.1), and its deterministic tagged
marginals are atomic. It is only a scope check, not the diagnostic
requested in the original two-AC, nonatomic problem.

Likewise, knowing only that an observed occupation has a nonzero
absolutely continuous component does not authorize this proof on that
component. Such a decomposition need not correspond to a fixed path
subpopulation. The local restriction in LOF4 is legitimate because it
uses a single fixed event whose entire restricted occupation is
dominated by an already absolutely continuous occupation. No analogous
path restriction is inferred from a measure's Lebesgue decomposition.

Accordingly, the requested nonconstant-rank diagnostic cannot exist
within the ordered-marginal class of this note, even at mere L1 density
regularity. The argument does not prove that an arbitrary cadlag
bounded-velocity reference marginal family admits such coordinates.
It does not decide the unrestricted two-L1-occupation problem, and no
stable source hypothesis has been used or inferred.
