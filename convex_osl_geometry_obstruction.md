# Joint convexity and a monokinetic singular Hessian do not give OSL graphs

Version COG1, 2026-10-24. **Candidate, self-checked; separate review pending.**
This is a counterexample to a geometric implication proposed after CTP6.
It uses zero diffusion and therefore does not refute any estimate for the
positive-ellipticity target. All probabilities below have compact support.

## COG1 — An explicit initial measure and its curve-null property

Let

    C={sum_(n>=1) a_n 4^(-n): a_n in {0,3}},
    E=C x C,

and let nu be the fair Bernoulli measure on C. Set mu_0=nu x nu. Each
level-n square has side 4^(-n) and mu_0 mass 4^(-n). Hence

    mu_0(B(z,r)) <= C_0 r,                         (COG1.1)

for every r>0: choose n with 4^(-n)<=r<4^(1-n); a ball meets only a
bounded number of the level-n squares, since their lower-left corners
are a subset of the grid of mesh 4^(-n). In particular mu_0 is absolutely
continuous with respect to H^1. Covering E by its 4^n level-n squares
also gives H^1(E)<infinity, while (COG1.1) gives H^1(E)>0.

For completeness, E charges no Lipschitz curve. If gamma:I->R^2 is
Lipschitz on a bounded interval and A=gamma^(-1)(E), then both coordinate
images gamma_i(A) lie in the Lebesgue-null set C. The one-dimensional
area formula applied to each Lipschitz gamma_i gives gamma_i'=0 almost
everywhere on A. The curve area formula then gives H^1(gamma(A))=0.
Thus mu_0(gamma(I))=0. Countable unions of such curves also have zero
mu_0 mass. This argument establishes pure 1-unrectifiability without
using approximate tangents.

The only projection theorem used below is the following primary-source
input. Tao, *A quantitative version of the Besicovitch projection theorem
via multiscale analysis*, arXiv:0706.2646v2, Theorem 1.6, states that a
purely unrectifiable planar set of finite spherical length has zero
Favard length. His Example 1.8 identifies precisely C x C above as such
a set. Spherical length and H^1 are comparable. Consequently

    Leb(C+t C)=0 for Lebesgue-almost every t in (0,1). (COG1.2)

Indeed, x+t v is a positive scalar multiple of the orthogonal projection
in direction (1,t), and t->arctan(t) preserves null sets on this interval.
Primary text inspected at https://arxiv.org/pdf/0706.2646, Theorem 1.6
and Example 1.8, printed pages 2--3. No quantitative Favard estimate is
needed here.

## COG2 — Free transport and a jointly convex physical potential

Draw (X_0,V_0) with law mu_0 and set

    V_t=V_0,        X_t=X_0+t V_0,        0<t<1.

Write mu_t=Law(X_t,V_t), rho_t=Law(X_t), and

    m(dt,dx)=dt rho_t(dx),
    j(dt,dx)=dt integral v mu_t(dx,dv),
    q(dt,dx)=dt integral v^2 mu_t(dx,dv).

These bounded-velocity measures satisfy the exact free moment equations

    partial_t m+partial_x j=0,
    partial_t j+partial_x q=0                         (COG2.1)

inside the time interval. Their initial/final traces are finite measures.
The compact set

    F={(t,x): 0<=t<=1, x in C+t C}

has two-dimensional Lebesgue measure zero by (COG1.2) and Fubini, while
m is supported on F and has total mass one. Thus the entire projected
spacetime occupation measure is singular, at positive Lebesgue time.

Define

    W(t,y)=E |X_0+t V_0-y|.

It is jointly convex and globally Lipschitz in (t,y). Its matrix Hessian
is the finite-on-compacts positive matrix measure

    D^2_(t,y) W
      =2 dt integral delta_(X_0+t V_0-y)
                    [[V_0^2,-V_0],[-V_0,1]] dmu_0. (COG2.2)

In particular W_yy=2m, W_ty=-2j, and W_tt=2q. Every matrix component
is singular with respect to dt dy, since it is dominated by 2m.

## COG3 — The singular Hessian really is monokinetic and rank one

Disintegrate dt mu_t over m, and write

    u=dj/dm,       c=dq/dm,       V=c-u^2>=0.

Here 0<=u<=1. The elementary moment-interaction argument MI1--MI2
applies to (COG2.1) with only the finite endpoint sources. Explicitly,
extend the three measures by zero in time and convolve with a common
positive smooth approximate identity. Positivity of the moment matrix
is preserved, and the interaction identity obtained by multiplying the
second equation by the spatial primitive of m gives

    integral (m_epsilon q_epsilon-j_epsilon^2) dt dx <= C, (COG3.1)

with C independent of epsilon. Only bounded velocities, total mass one,
and the finite endpoint sources enter C. Cauchy--Schwarz under the
convolution measure gives

    ((sqrt(V) m)*phi_epsilon)^2
      <=m_epsilon q_epsilon-j_epsilon^2.

Thus sqrt(V)m has an L^2(dt dx) density. Since m is wholly singular,
V=0 m-almost everywhere. The conditional velocity measure is therefore
delta_(u(t,x)), and (COG2.2) becomes

    D^2_(t,x) W=2 [[u^2,-u],[-u,1]] m.              (COG3.2)

The density matrix has rank one at m-almost every point. This proves
the required monokinetic property directly from the moment equations;
no restriction of a kinetic PDE to its singular part is performed.

## COG4 — Every countable spatial OSL graph family has zero mass

Fix t. Say a function b on a subset A of R has a finite upper one-sided
Lipschitz constant if for some finite L and all x,y in A,

    (b(x)-b(y))(x-y)<=L |x-y|^2.                    (COG4.1)

L may depend on the graph and on t. Then w(x)=b(x)-Lx is nonincreasing
on A. For any two points of its graph, Delta x Delta w<=0. In rotated
coordinates

    a=(x-w)/sqrt(2),       btilde=(x+w)/sqrt(2),

one has |Delta btilde|<=|Delta a|, and distinct graph points have
distinct a. The transformed graph is contained in a 1-Lipschitz graph,
by the usual Lipschitz extension on the a-axis. Undoing the rotation
and shear shows that the original graph is a Lipschitz curve on each
bounded a interval, hence a countable union of Lipschitz curves.

The inverse free-transport shear

    (x,v)->(x-t v,v)

is linear and Lipschitz, and maps any such curve to a Lipschitz curve.
COG1 consequently implies, for EVERY t and every graph satisfying
(COG4.1),

    mu_t({(x,v):x in A, v=b(x)})=0.                (COG4.2)

Now allow a countable family b_n(t,x), with domains and graphs jointly
Borel, and suppose each time slice has a finite OSL constant (with no
uniform bound required). Tonelli and (COG4.2) give

    integral_0^1 mu_t(union_n graph b_n(t,.))dt=0.  (COG4.3)

By COG3, this says precisely that no such family covers any positive
m-mass of the monokinetic slope u. The conclusion also covers graph
pieces defined only on arbitrary Borel subsets of the spatial line.
The same argument works for a finite lower OSL bound, by reversing
the monotonicity/rotation.

## COG5 — What is and is not ruled out

Joint convexity of W, a wholly singular spatial occupation measure,
the exact mass/momentum equations, bounded velocities, and a rank-one
monokinetic Hessian density do NOT force the velocity slope to lie in
countably many spatial OSL graphs, even locally in a positive time
interval. Adding a smooth convex function to W also leaves its singular
Hessian and this obstruction unchanged, though the resulting whole
Hessian need not retain the probability-moment interpretation.

The example omits all positive jump production. It does not satisfy
CTP2.2 with lambda>0, and it is not a target counterexample. A usable
graph decomposition for actual elliptic laws would need additional
information from collision production or the positive focused budget;
it cannot be inferred from the stated convex/Hessian geometry alone.
