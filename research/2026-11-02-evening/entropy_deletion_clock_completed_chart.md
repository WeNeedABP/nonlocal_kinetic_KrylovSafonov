# A completed deletion clock with favorable compact entropy work

Date: 2026-11-03. Author: `/root/entropy_gate`, following `/root`'s
request to retain the time-singular FPE source explicitly.
Status: auxiliary completed-lift construction; independent audit requested.

This constructs a PARTICULAR source-completed chart. It is not an
identification with an observation-selected older chart or lift.
The favorable statement concerns the explicitly marked deletion-clock
work. Ordinary physical-time pressure can remain at the same limiting
chart points and is not assigned that sign.

## DCK1. Exact positive phase law and signed source assumptions

On a compact physical interval I=[t0,t1] let nu_t be positive finite
phase measures satisfying

    (partial_t+v partial_x)nu=L_K^*nu+Q.              (DCK1)

The ORIGINAL scalar increment-even row is retained. For the present
application use FPE's fixed-h bounded-jump/H6 scope and

    nu_t=[1+psi_age(a_h(t,.))]mu_t,
    psi_age(a)=(1+a)log(1+a)-a.

Its actual right and left phase traces, finite source, and moment
payments are the ones in FPE/FAT/LAC. In particular, on this fixed-h
interval assume the following paid properties:

* sup_t mass(nu_t) and a sufficient uniform velocity moment are finite;
* the one-sided phase traces are positive, narrowly regulated, and
  have nonatomic spatial marginals;
* Q is a finite signed phase measure, and its time-singular part is
  NONPOSITIVE: Q^sing=-R^sing with R^sing>=0.

The FPE application has precisely this last sign. Its birth measure
is time-absolutely continuous by original compensation, its ordinary
decay and original generator are multiplied by dt, and only the
nonnegative reverse remainder can contribute a time-singular source.
This does not assert that the reverse remainder itself has a time
density.

For completeness, the actual FPE one-sided weighted phase laws are
positive: fixed-h supremum moments of the regulated age projection
give uniform integrability; the physical phase has no fixed-time
jump, so taking its deterministic one-sided limit gives
E[B_(t- or t+) delta_(Z_t)]. These are absolutely continuous with
respect to the actual mu_t. Its every-time spatial nonatomicity
therefore transfers to both traces. The same bounds pay the fixed-h
velocity moments used below.

Choose true entropy endpoints outside the countable time-atom set
of Q. Endpoint atoms can instead be included with their full
entrance/exit clock pieces; none is discarded by this convention.
Write the Lebesgue time decomposition

    Q(dt,dz)=q_t(dz)dt-R^sing(dt,dz).

The singular measure is allowed to have BOTH atoms and a singular-
continuous time marginal.

## DCK2. The exact monotone clock and positive phase interpolation

Define the finite control measure and increasing clock by

    beta(dt)=dt+projection_t|Q|(dt),
    A(t)=(t-t0)+|Q|((t0,t] times phase).

Let r range over [0,L], L=beta(I), and let t=theta(r) be the
continuous nondecreasing generalized inverse with each jump of A
filled by a flat interval. Since beta>=dt, theta is 1-Lipschitz.
Put

    b(r)=theta'(r),          0<=b<=1,
    E={r:b(r)=0}.                                      (DCK2)

At a time atom t, the phase equation on bounded smooth tests gives

    nu_(t+)-nu_(t-)=Q({t},.)=-R^sing({t},.).           (DCK3)

The dt generator and transport terms have no atom. On its inserted
clock interval, of length m_t=|Q({t},.)|(phase), set

    nubar_r=nu_(t-)-zeta R^sing({t},.),
    zeta=(r-A(t-))/m_t,       0<=zeta<=1.             (DCK4)

This is positive, since it is the convex interpolation of the two
positive traces, and is decreasing as a phase measure there. At
non-atomic clock times use nubar_r=nu_(theta(r)), with the compatible
regulated representative. The resulting phase curve is narrowly
continuous after the atoms have been filled.

Push the nonatomic part of Q through t->A(t), retaining its phase
mark, and spread each atom uniformly on its inserted clock interval
with the SAME phase measure Q({t},.)/m_t. The resulting source has
a disintegration

    Qbar(dr,dz)=qbar_r(dz)dr,
    |qbar_r|(phase)<=1 for almost every r.             (DCK5)

This is the standard one-dimensional measure change of variables,
and can be checked directly against a continuous scalar clock test:
Lebesgue measure dr is the nonatomic push of beta together with its
inserted atom lengths. In particular dt=b(r)dr. The positive part
of Q was time-absolutely continuous, so

    qbar_r<=0 as a phase measure for almost every r in E.          (DCK6)

The singular-continuous time part is retained on E just as the atoms
are. There is no new positive birth on that clock set.

For every compact smooth phase test phi, DCK1 says its phase pairing
is a BV function of physical time. The scalar BV chain rule under
this monotone completed clock, and the explicit interpolation at
its jumps, give the EXACT clock equation

    (partial_r+b(r)v partial_x)nubar
               =b(r)L_(K(theta(r)))^*nubar+qbar_r.    (DCK7)

This statement is verified on a countable determining test family;
positivity and the fixed-h moment/tightness bounds identify the
whole marked phase law. It is not a new Markov or physical path law.
Physical transport and all original physical marks occur with the
factor b. On E there is only the negative deletion source.

## DCK3. Bounded cumulative data and a lawful observation order

Use the bounded readout p(v)=arctan(v), B=pi/2. Denote the complete
clock entropy source for eta by

    s_eta(r,dx)=b(r) int L_K eta(v)nubar_r(dx,dv)
                              +int eta(v)qbar_r(dx,dv),
    G_eta(r,x)=int_(y<=x)s_eta(r,dy).

The original full bounded-test generator is bounded. Hence, with
M_*=sup_r mass(nubar_r),

    |G_1|<=1,
    |G_eta|<=C_eta M_*+||eta||_infinity.               (DCK8)

The same holds for the particular noncompact bounded readout p.
The cumulative balances are

    F_r=G_1-b j,          F_x=rho,
    (C_p)_r=G_p-b P_p,    (C_p)_x=m_p,
    (C_eta)_r=G_eta-b j_eta,
    (C_eta)_x=rho_eta,                               (DCK9)

where P_p=int v p(v)nubar>=0 and m_p=int p(v)nubar.

Now smooth ONLY IN SPACE, using a common positive compact smooth
kernel for the full phase, original marked row flux, all sources
and cumulatives. Time smoothing is deliberately not used: mixing
different b(r) with different velocities could destroy positivity
of Cov(bv,p(v)). Spatial smoothing leaves b(r) scalar in every
posterior and preserves DCK9 exactly.

The fixed-h velocity moments and DCK8 make the smoothed cumulatives
locally (indeed on the retained extension globally) Lipschitz in r.
They are smooth in x. Their derivative formulas hold almost
everywhere in r, which is sufficient for the direct inversion,
area formula and Lipschitz current push below.

For a global auxiliary chart one may freeze the two endpoint phase
laws outside [0,L], set b=0 and qbar=0 there, and keep theta constant
at the corresponding physical endpoint. This preserves the bounded
cumulatives and their continuity and creates no phase jump. The
actual current is still restricted with its true two time faces.

## DCK4. Direct nonconservative chart and its inverse

At a positive spatial observation choose a constant A0 large enough
that, with a=A0-G_p,

    a>=1+2B|G_1|.

DCK8 pays this choice independently of the spatial observation.
Define

    S(r,x)=(A0 r-C_p(r,x), x+F(r,x)).

Its almost-everywhere derivative and determinant are

    DS=[[a+bP_p,-m_p],[G_1-bj,1+rho]],
    J=a(1+rho)+bP_p+b COV+m_p G_1,
    COV=rho P_p-j m_p>=0,
    J>=(a/2)(1+rho)+bP_p+b COV.                      (DCK10)

The proof of COV positivity is the same monotone pair identity as
BMC. The signed m_p G_1 term is absorbed by the chosen a. The
inverse adjugate is

    DG=J^(-1)[[1+rho,m_p],[bj-G_1,a+bP_p]].           (DCK11)

Using |j|<=rho+(4/pi)P_p gives a uniform inverse Lipschitz bound.
For global inversion first solve x+F(r,x)=y2. Along that solution
the derivative of A0 r-C_p is J/(1+rho)>=a/2>=1/2 almost
everywhere in r. The function is absolutely continuous and differs
from A0 r by at most BM_*, so it is strictly increasing onto R.
This gives the required bi-Lipschitz observed chart without a
temporal smoothing or a convex-gradient assertion.

On the completed nonatomic phase curve, the cumulative maps are
continuous. The spatial observations converge locally uniformly;
uniform inverse Lipschitz bounds give an injective limiting forward
chart and its Lipschitz inverse on the retained clock strip.

## DCK5. Whole current, compact chains and exact physical pushback

Take the threshold

    zeta(r,v)=p(v)-kappa(theta(r)-t0),
    kappa>=max(0,sup L_K p).

Its nonnegative vertical test flux is

    Wbar_a=b(r)[(kappa-L_K p)1_(zeta<a)+E_a],         (DCK12)

with the SAME full-row hinge Bregman E_a as BMC. In particular it
vanishes on E. The exact clock current is

    Tbar=(rho_a,b j_a,-mathcal Wbar_a),
    div Tbar=qbar_r(zeta<a)dr da.                     (DCK13)

Its smooth physical-space, clock and threshold cutoff faces, and
its two true clock-time faces, are retained. Common spatial
observation preserves this equation with the corresponding
conditional original row.

The chart horizontal estimate follows from BMC's pair calculation
with b COV in place of COV. The additional term G_1 rho_a is paid
by |G_1|rho/J. The single terms a rho_a and b j_a are also paid by
DCK10. The vertical threshold integral is at most C b rho/J.
Thus the ENTIRE lifted current has bounded base variation on each
compact threshold strip. Its source and all cutoff faces have
finite normal mass.

For compact smooth eta the two entropy adjugates are BMC's formulas
with b multiplying all transport pair terms; the first additionally
contains -G_1 rho_eta. DCK8--10 give a uniform spatial-observation
Lipschitz bound for C_eta composed with G. The full normal-current
and potential-boundary product passage therefore constructs a
particular limiting lift and its whole entropy work.

Its pushback first by G and then by

    Pi(r,x,a)=(theta(r),x,a)

is EXACTLY the original physical current with threshold
p(v)-kappa(t-t0). Indeed DPi sends the three clock components to
(b rho_a,b j_a,-mathcal Wbar_a), and dt=b dr on the non-flat part.
The inserted deletion intervals have zero physical current. Their
own negative source and their two phase endpoint faces cancel upon
that projection; they must not be deleted separately. Normal-current
pushback for the WHOLE lift follows from the uniformly Lipschitz
inverse homotopies and the fixed Lipschitz Pi.

## DCK6. The deletion-clock entropy work has a definite sign

At positive spatial observation, the exact whole compact work is

    grad c_eta dot Hhat_a
       =[G_eta rho_a+b(r)(rho_eta j_a-j_eta rho_a)]/J. (DCK14)

Let eta>=0. On E, the original row and streaming are absent and
qbar_r is a nonpositive phase measure. Positive spatial observation
therefore gives G_eta<=0. Equation DCK14 becomes exactly

    1_E grad c_eta dot Hhat_a
                    =1_E G_eta rho_a/J<=0.           (DCK15)

No velocity graph is needed on the added clock. For any bounded
nonnegative interior localization, this marked work has uniformly
bounded variation. After changing variables its absolute mass on
a clock set H subset E is at most

    C_(eta,L) M_* |H|.                               (DCK16)

Retain r as a joint mark in the observation limit. It agrees with
the inverse chart clock coordinate, and DCK16 keeps its marginal
dominated by C 1_E dr. Every resulting deletion-work limit is thus
a NONPOSITIVE measure, with its prescribed singular-continuous and
atomic deletion clock marks retained.

This is a statement about the piece selected at the PAID clock
level BEFORE passing observations. A Borel restriction of a normal
current to E need not itself be normal. Moreover ordinary-clock
pressure may concentrate at clock values in E during the spatial
limit. Such additional pressure is not included in DCK15 and is
not assigned its sign. No total-work-on-a-critical-set theorem is
being inferred from this marked deletion piece.

## DCK7. Application and the remaining source obligation

For the nonlinear FPE law the construction pays its time-singular
negative remainder without assuming a time density or replacing
the original generator. It retains the whole marked phase law and
creates no new positive birth on b=0. On b>0 any inherited ordinary
whole-graph property transfers under the time change. No graph is
required on the deletion intervals, where DCK15 is favorable.

This completed lift is not automatically equal to an earlier
common-time-observation lift. It does not eliminate ordinary
physical-time critical pressure, identify an actual post-source
history with a positive parallel subcurrent, or pay the receiving-log
constant. Those obligations remain exactly separate.

Sources: FPE `2e4c173f72fdad9b71a21afb867c032fc7fa156b`, personally
read in full; LRE `6f8b5fb266ed83c40314f7029a035e9b3e9c9e80`,
personally read in full; FAT/LAC for actual regulated traces and
fixed-h source moments; BMC `0374640cb5ac478f3fd0e12196447fd1d4e34107`
for the direct bounded-moment determinant and current calculus.
The nonconservative determinant was proposed independently by
`/root`; its clocked version and the favorable deletion-work piece
are reconstructed explicitly here.
