# Partial Legendre pressure defect for an actual kinetic martingale

Date: 2026-10-28. Author: /root/source_geometry.
Status: auxiliary structural theorem; independent audit requested.
The final directional-variation premise is NOT established. No whole
Borel velocity graph or immutable spatial label is excluded here.

## PLD1. Actual hypotheses and statement

Let (X,V) be a real actual kinetic process on [0,T], with X'=V,
continuous X, and a square-integrable cadlag martingale V. Assume
E|X_0|^2+E|V_T|^2<infinity. No Markov property or bound on V is imposed.
Suppose its WHOLE projected spacetime occupation has a density:

    dt Law(X_t)(dx)=rho(t,x) dt dx.

Define the moment densities m,e by

    m dt dx=dt E[V_t delta_(X_t)],
    e dt dx=dt E[V_t^2 delta_(X_t)].

They exist because both measures are absolutely continuous with respect
to rho dt dx. Set b=m/rho on {rho>0}, with any finite value elsewhere,
and P=e-m^2/rho on {rho>0}, with P=0 elsewhere. Thus P>=0 and
P=rho Var(V_t | X_t=x) in the spacetime-disintegration sense.

There is a nonnegative Radon measure nu on (0,T)x(0,1), the partial
Legendre defect below, whose absolutely continuous part satisfies

    d nu_ac / (dt dp) = P(t,Z(t,p))                 (PLD1.1)

almost everywhere. Here Z is the canonical position quantile. In
particular, if the WHOLE law is monokinetic, V=b(t,X) dt times P-a.e.,
then nu is singular with respect to dt dp.

This conclusion does not assume bounded velocity, continuous CDFs at
every exceptional time, a mass-coordinate chain rule for the momentum
equation, or a legal restriction to a velocity-bounded subpopulation.
Spatial absolute continuity is an explicit hypothesis, not a result.

## PLD2. Convex call potential and its partial conjugate

Put

    U(t,x)=E[(x-X_t)_+].

The first and second moment assumptions make this finite and continuous.
In distributions on the open spacetime strip,

    U_xx=rho,       U_tx=-m,       U_tt=e.           (PLD2.1)

One direct verification first replaces the positive part by a smooth
convex function h. Differentiate E h(x-X_t) once using X'=V. Apply the
martingale product formula to V_t h'(x-X_t) for the second derivative.
The finite-variation position has zero quadratic covariation with V,
and the martingale integral has mean zero after the usual L2
localization. This gives E[V_t^2 h''(x-X_t)]. Passing to the positive
part in distributions proves (PLD2.1). Mixed and spatial derivatives
follow by the same bounded-test calculation. No velocity jump kernel
is changed in this argument.

Conditional Cauchy--Schwarz makes the Hessian matrix

    D^2U = [[e,-m],[-m,rho]]

positive semidefinite almost everywhere. Hence U has its convex
representative, and U is locally W^{2,1}. The finite continuous
expectation above is that representative. Let

    F(t,p)=sup_x {p x-U(t,x)},       0<p<1.

The standard one-dimensional quantile identity, obtained by integrating
the CDF or by the subgradient relation p in partial_x U, is

    F(t,p)=integral_0^p Z(t,a) da.                  (PLD2.2)

In particular F is finite on the open mass interval. The function
-F(t,p)=inf_x[U(t,x)-p x] is convex in t for each fixed p: convexity
of U applied to near-minimizers proves the defining convex inequality.
Thus F is concave in t. Define

    Q=-partial_t F,       nu=partial_t Q=-partial_tt F>=0.
                                                        (PLD2.3)

Concavity and local boundedness give a Radon measure nu. It can also
be obtained by integrating the one-dimensional concavity measures of
F(.,p) against dp. This disintegration will identify its AC part.

## PLD3. The quantile time derivative is paid by the actual coupling

The increasing coupling minimizes squared displacement on the line.
The original pair (X_s,X_t) is an admissible coupling, so

    integral_0^1 |Z(t,p)-Z(s,p)|^2 dp
      <= E|X_t-X_s|^2
      <= (t-s) integral_s^t E|V_r|^2 dr.            (PLD3.1)

Alternatively, the first inequality follows directly by the elementary
uncrossing inequality for ordered pairs and approximation by empirical
measures. Difference quotients in (PLD3.1) are uniformly bounded in
L2(dt dp). Therefore Z belongs to H1 in time with values in L2(0,1).
For almost every p choose its AC time representative and write
u=partial_t Z. For almost every (t,p),

    Z(t+h,p)=Z(t,p)+u(t,p) h+o(|h|).               (PLD3.2)

This representative can be used as a conjugate maximizer at every
time. Indeed at every rational time it agrees for almost every p with
the usual quantile and hence satisfies p in partial_x U(t,Z(t,p)).
Remove the union of those null p-sets. Continuity of U and of the
chosen Z path passes this subgradient inequality to every time. Thus
F(t,p)=p Z(t,p)-U(t,Z(t,p)) for all t for almost every fixed p, including
times with atoms or vacuum gaps. No equality at a specific exceptional
quantile value is silently assumed.

The AC quantile paths give a continuity equation whose current is
Z(t,.)_#(u(t,.)dp). The original continuity equation has current
m(t,x)dx. Their difference has zero spatial derivative, and is a
finite signed measure in x for almost every t; the only finite
constant distribution on the whole line is zero. Thus the currents
agree. For almost every t the position marginal has density rho and
is nonatomic, so its quantile is injective up to a dp-null set. It
follows that

    u(t,p)=b(t,Z(t,p)) a.e.,       Q_p=-u.         (PLD3.3)

The last identity is distributional, by commuting the derivatives of
F and using F_p=Z. This proves the needed quantile velocity statement
directly; it does not identify the rank of an arbitrary original path
with a constant mass label.

## PLD4. Alexandrov expansion identifies the AC defect

Convex U is twice differentiable in the Alexandrov sense at Lebesgue
almost every physical spacetime point, with quadratic Hessian equal
to the entries in (PLD2.1). At such a point (t,x),

    U(t+h,x+k)=U+U_t h+U_x k
               +(e h^2-2m h k+rho k^2)/2
               +o(h^2+k^2).                       (PLD4.1)

The quantile push-forward identity gives, for any nonnegative Borel g,

    integral dt integral_0^1 g(t,Z(t,p))dp
       = integral g(t,x)rho(t,x)dt dx.             (PLD4.2)

Consequently the Alexandrov exceptional set, the set {rho=0}, and
all exceptional physical sets used to define m,e,b pull back to
dt dp-null sets. This is the exact use of spatial occupation AC.

At almost every remaining (t,p), put x=Z(t,p). Then U_x(t,x)=p,
rho(t,x)>0, and (PLD3.2)--(PLD3.3) give k=b h+o(|h|). Insert this
displacement in (PLD4.1) and use the exact conjugate identity from
PLD3 at t+h. The linear k terms cancel and one obtains

    F(t+h,p)=F(t,p)-U_t(t,x)h
                 -[e-m^2/rho](t,x)h^2/2+o(h^2).
                                                        (PLD4.3)

There is no need to estimate a maximizer from a general two-variable
subgradient perturbation: its actual quantile displacement is already
O(h) at the almost-everywhere points being used.

For a one-dimensional concave function, the coefficient in its
second-order expansion is the density of its distributional second
derivative at almost every point. Applying this fact on almost every
p slice and then using the disintegration in PLD2 proves (PLD1.1).
In particular the whole-graph condition makes P=0 and leaves only a
singular positive mass-coordinate measure nu.

## PLD5. A useful directional-variation lemma

Let nu be a nonnegative Radon measure on a planar rectangle with
coordinates (t,p), suppose nu is singular with respect to dt dp, and
suppose additionally that partial_p nu is a locally finite signed
Radon measure. Then, on every smaller rectangle, both nu and
partial_p nu are carried by N x (p_0,p_1) for some Lebesgue-null
set N of times. This is stronger than joint singularity alone.

Here is a distributional proof. Work on one smaller rectangle and
choose a finite positive time measure lambda dominating the time
projections of nu and |partial_p nu| on a slightly larger rectangle.
Disintegrate them as nu_t(dp)lambda(dt) and sigma_t(dp)lambda(dt).
Testing with products of a time function and a member of a countable
dense family of smooth compact p-tests shows that

    D_p nu_t=sigma_t

as one-dimensional distributions for lambda-a.e. t. A finite measure
on an interval whose distributional derivative is a finite measure
is a BV function times Lebesgue measure there. For completeness,
take a BV primitive f of sigma_t; the distribution nu_t-f dp has
zero derivative and hence is a constant times dp. Therefore write
nu_t=f_t(p)dp locally.

Disintegrating a joint null carrier of nu shows that f_t=0 dp-a.e.
for the part of lambda absolutely continuous with respect to dt.
The identity D_p nu_t=sigma_t then also makes sigma_t zero there.
The singular part of lambda is carried by one null time set N,
which carries both measures on the smaller rectangle. A countable
rectangle exhaustion gives the corresponding local statement.

Applied to PLD under the whole-graph premise, the extra condition is

    partial_p nu=-partial_t u is a Radon measure. (PLD5.1)

The actual velocity may have finite variation along each path when
sigma<1, but that does NOT prove (PLD5.1): u is velocity at a POSITION
QUANTILE, and changes of rank can create extra variation. Likewise,
finite weighted physical entropy productions have not here been
transformed into (PLD5.1). Both are exact unpaid possibilities.

## PLD6. Scope and the remaining source bridge

This result sharpens WEB3 by replacing its additional bounded-speed
framework with an actual finite-moment coupling and by identifying
the AC part of the positive defect. It is compatible with the PCT
pair-crossing budget. In fact, integrating (PLD2.2) over p yields

    integral_0^1 F(t,p)dp
       =E X_t/2-E|X_t-X'_t|/4,

so the time projection of nu is one quarter of the second derivative
of the expected independent-pair distance. Joint singularity of nu
does NOT force that time projection to be singular: moving singular
carriers can have an AC time projection. PLD5 explains one specific
additional variation estimate that would pay this distinction.

Even a singular common time carrier would still have to be connected
legally to the original nonlocal entropy production or to actual
paths before concluding a contradiction. No current or martingale
identity is restricted to a singular measure component here. The
spatial binary-label premise also does not imply the whole velocity
graph used for the singularity consequence. The unrestricted target,
the graph exclusion, and the weighted-entropy support theorem remain
unresolved.
