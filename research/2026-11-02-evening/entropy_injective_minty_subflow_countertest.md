# Injective convex Minty projection does not preserve normal subflow domination

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: complete auxiliary countertest; independent reconstruction requested.
The example has zero jump row, so it does not refute any assertion that uses
the original strictly positive stable lower floor.

## IMS1. The proposed stronger lifting statement

A possible way around EMD's tagged mass debt is the following assertion:

    If G is an injective Lipschitz map, S_tilde is a normal acyclic current,
    S=G_#S_tilde, and T=B S is normal with 0<=B<=1, then there is a normal
    T_tilde<=S_tilde with G_#T_tilde=T.                         (IMS1)

Here <= means parallel nonnegative subcurrent domination. Values of the
multiplier on DG-kernel mass may be chosen freely. Injectivity excludes
NSL's separated-fiber boundary obstruction, and IMS1 does not require the
naive choice B composed with G on invisible mass.

IMS1 is nevertheless false in the ACTUAL convex Minty geometry of two free
nonatomic whole-graph streams. The obstruction is a first integral of the
chosen old lift. The tagged physical stream does not preserve that first
integral, and every dominated lift would have to preserve it.

This is stronger than the generic separated-sheet example. It does not
exclude a different normal lift of T; such a lift exists here, but it has
a rank component on the invisible pressure set and is not parallel to the
old lift.

## IMS2. Two free Cantor streams and their whole ordinary graph

Let mu be the standard nonatomic middle-third Cantor probability on [0,1].
Independently choose Y with law mu and I in {0,1}, each value of I having
probability one half. Set on a buffered finite time interval

    X_t=Y+I t,       V_t=I.

The velocity is a bounded true martingale, with no jumps and zero bracket.
The characteristic phase law is the mixture of the static stream V=0 and
the translating stream V=1. Its spatial marginal and CDF are

    mu_t=(1/2)mu+(1/2)(translation by t)_#mu,
    F(t,x)=(1/2)F_mu(x)+(1/2)F_mu(x-t).                       (IMS2)

For Lebesgue-almost every t, mu and its translate by t are mutually
singular. Indeed mu is concentrated on a Lebesgue-null compact K, and
Fubini gives mu(K+t)=0 for almost every t. Thus the two stream velocities
are determined by (t,X_t) for dt dP almost every point. Measurable
Radon--Nikodym disintegration provides a Borel graph field u in {0,1}.

All spatial marginals are nonatomic, and F is jointly continuous. Both
streams solve X'=V. This model retains the moment and convex geometry
needed below, but it has no positive stable lower channel. It is not a
counterexample to the kinetic target.

The physical old characteristic current is

    S=(mu_t, (1/2)(translation by t)_#mu)dt.

The static-stream current

    T=((1/2)mu,0)dt                                               (IMS3)

is a normal positive subcurrent T=B S, with a Borel multiplier 0<=B<=1
(and B in {0,1} at ordinary graph points). In the interior both currents
have zero divergence. A nonnegative smooth time cutoff chi makes them
finite with boundary only where chi' is supported. Work below on a strip
I0 strictly inside the plateau chi=1, for example I0=(1/4,3/4).

The multiplier is itself an actual posterior of a permanent initial tag:
B(t,X_t)=E[1_(I=0)|t,X_t] at ordinary times. Thus the example is not based
on an arbitrary physical multiplier unrelated to the actual streams.

## IMS3. The injective physical Minty map and old normal lift

Define

    U(t,x)=E(x-X_t)_+.

Each integrand is a convex function of (t,x), since X_t=Y+I t is affine.
The nonatomicity and bounded velocities make U continuously differentiable:

    U_x=F(t,x),       U_t=-(1/2)F_mu(x-t).

Let S_M=Id+grad U. It is continuous and strongly monotone, hence injective,
and its inverse G on the completed Minty image is 1-Lipschitz. On buffered
common charts write y=(a,b), G(y)=(t,x), and

    m(y)=F(G(y))=b-x(y).

The usual convex resolvent identity gives m locally Lipschitz. In the
rank-chart notation of MEC,

    Dz=[[alpha,beta],[-beta,delta]],   z=(t,m),
    K_1=rotgrad m=(delta,beta).                               (IMS4)

The vector field K_1 is locally bounded and divergence-free. It is exactly
the old eta=1 Minty current, and

    G_# K_1=S,       grad m dot K_1=0.                        (IMS5)

For clarity, this identification is independently available without a
stable-row theorem. Spatially convolve the two streams and U by the same
positive Gaussian. At each smooth observation scale e, put G_e=S_(M,e)^(-1)
and m_e=F_e composed with G_e. Ordinary cofactor calculus gives

    K_(1,e)=rotgrad m_e,
    (G_e)_# K_(1,e)=S_e^obs.

The convex resolvents G_e and m_e converge locally uniformly to G and m,
and have uniform local Lipschitz bounds. Hence K_(1,e) converges weak-* to
rotgrad m, with locally bounded mass and zero interior boundary.
Continuity of normal-current pushforward under uniformly convergent maps
with uniform Lipschitz constants gives IMS5 as S_e^obs tends to S.
Equivalently IMS5 is MEC3 for eta=1, with zero actual source.

At the observation scales, the conditional velocity lies in [0,1], so
the inverse-rank formulas give

    0<=beta_e<=delta_e.

This passes to the limit. Thus K_1 lies in the fixed cone
{(p,q): p>=0, 0<=q<=p}. After the time cutoff it is acyclic: its first
coordinate strictly increases along every nonzero oriented piece.
This is a genuine normal acyclic old lift.

No different physical preimages are identified by G. Projected mass can
vanish on DG-kernel portions, as in the inherited Minty geometry, but
there is no cancellation between distinct fibers. All the hypotheses
proposed in IMS1 are therefore present.

## IMS4. Every dominated normal lift preserves rank

Suppose that a normal T_tilde<=chi(t)K_1 pushes to chi T. Domination means

    T_tilde=b(y) chi(t(y)) K_1(y)dy,        0<=b<=1.

Since m is Lipschitz and K_1 has ordinary locally integrable density,

    dm(T_tilde)=0.                                           (IMS6)

Push T_tilde through the Lipschitz map z=(t,m). Its rank component is zero.
Its time component is uniquely determined by the given physical image.
For every bounded continuous phase coefficient phi(t,m), the pushforward
identity against the time form gives

    (z_#T_tilde)_time(phi)
      =(1/2) integral chi(t) phi(t,F(t,x)) mu(dx)dt.            (IMS7)

The coefficient phi(t,F(t,x)) is continuous; finite-mass current testing
also allows the equivalent Borel coefficient formulation. No derivative
of the physical CDF is used in IMS7.

Because G is injective on the common compact support, pushforward of a
finite signed zero-current through G is injective. Thus the boundary of
T_tilde is the unique pullback of the physical boundary. In particular
it has no mass over the time strip I0 where chi=1. The same is true of
the boundary of z_#T_tilde. Combining this with IMS6--7 yields

    partial_t [ (F(t,.))_#mu ] = 0 on I0.                    (IMS8)

Indeed z_#T_tilde is a horizontal current with precisely that time-slice
measure, multiplied by one half. Thus its rank law, and in particular
its rank first moment, must be independent of time on I0.

## IMS5. The static stream's rank mean changes

For independent Y,Y' of law mu, nonatomicity gives E F_mu(Y)=1/2.
Using IMS2,

    E F(t,Y)
       =1/4+(1/2) P(Y-Y'>=t).                                (IMS9)

The difference law Y-Y' has no atoms, and its support is [-1,1]:
the middle-third Cantor set satisfies K-K=[-1,1], and the product
measure has full support on K x K. Consequently

    P(a<Y-Y'<b)>0   whenever -1<a<b<1.

Thus the right side of IMS9 is continuous and strictly decreasing on
(0,1), contradicting IMS8 on I0. No normal dominated lift T_tilde exists.

This contradiction also applies directly to the full threshold current.
Tensor both currents with a nonnegative smooth threshold weight supported
in 2<c<3. Since V is either 0 or 1, the old below-threshold horizontal
current is the full characteristic current there and its hinge-source
component is zero. The projection is G times the identity in c, still
injective. A dominated three-dimensional lift would have zero c component;
integrating in c would give the forbidden two-dimensional dominated lift.

## IMS6. Why ordinary normality is still compatible with this example

The valid normal lift of the static stream is the MEC entropy current
for an entropy equal to one at velocity 0 and zero at velocity 1. Its
pressure secant is nonzero:

    s_eta(0,1)=-1.

Therefore its rank derivative is ell_eta, not zero. The corresponding
opposite rank component of the other stream cancels when the two tagged
lifts are added to obtain K_1. Such cancellation is invisible in the
physical projection and occurs at the SAME upstairs points; injectivity
of G does not prevent it.

The kernel part of the old current has a fixed direction. Choosing a
different scalar multiplier on that part cannot create the missing rank
direction. The issue is therefore not an unfortunate choice of values
of B on invisible mass. It is the stronger requirement that the new
normal lift be a parallel positive subcurrent of this particular old
lift.

For the exact kinetic investigation, bounded entropy weights may still
admit a finite normal lift with additional signed pressure directions.
EMD's tagged difference term is precisely where such directions appear.
IMS disproves a purely geometric positive-domination shortcut; it does
not rule out source-specific cancellation using the even diffuse row.

Source dependencies: MEC1--3, especially K_1=(delta,beta) and
K_eta dot grad m=ell_eta, frozen blob 0a5de89675a4fa7b169949f60adc026adeedf2a9;
TNC4 for the full threshold projection, frozen
a6df6797bf4dc522d7da34c4478637094c281c0f. The free-stream construction,
nonatomic graph check and rank-moment contradiction are derived here.
