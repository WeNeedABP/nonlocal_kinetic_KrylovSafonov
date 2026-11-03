# Inactive compact entropy work on positive active chart density

Date: 2026-11-03. Author: `/root/trace_geometry`, from `/root`'s first
own-chart Jacobian identity.
Status: auxiliary derivation; independent audit requested.
The identity includes collapsed chart points but does not rule out
departure into the critical set of physical time.

## OIW1. One fixed weighted law and one synchronized chart

Fix h and keep OCC's positive active measure nu, its finite-source
completion, the common entropy-source time stretch, and its smooth
approximations. In this note the ACTUAL active measure is on the whole
ordinary graph:

    nu(dt,dx,dv)=nu_base(dt,dx) delta_(u(t,x))(dv).

Its velocity/phase cutoffs are those of OCC, so |v|<=R on nu. The
ordinary graph and the actual selected-law scope are premises inherited
from FPE/FAT; they are not established here for the unrestricted target.

Let S_n be the smooth completed chart, G_n=S_n^(-1)=(tau_n,xi_n),
and J_n=det DS_n. The inverse maps converge locally uniformly to the
1-Lipschitz convex resolvent G=(tau,xi). Let c_eta,n be the pulled-back
cumulative active entropy for eta compact smooth and zero at the two
cemetery velocities. OCC gives uniform Lipschitz bounds and locally
uniform convergence to c_eta. The cumulative entropy may use the
completed total measure, since eta vanishes at both cemeteries.

Write rho_nu,n for the observed active density and rho_tot,n for the
completed total density. At every positive scale,

    0<=rho_nu,n/J_n<=1,
    partial_(y_1) tau_n=(1+rho_tot,n)/J_n
                                      >=rho_nu,n/J_n.    (OIW1)

The limiting active chart density will be denoted m(y), to avoid
confusion with the threshold coordinate c.

## OIW2. Retain the ordinary phase mark before passing to the chart

Attach to each observation its ORIGINAL physical base z=(t,x) and
velocity v sampled from the fixed measure nu. In chart coordinates
the unmarked active velocity measure is

    n_n(dy,dv)=nu_n(G_n(y),dv)/J_n(y) dy.                 (OIW2)

Its base density is rho_nu,n/J_n, bounded by one. The observation error
in the original physical base tends to zero, and G_n converges uniformly
on each retained chart compact. Every joint limit therefore satisfies

    z=G(y).

The marginal of the retained ORIGINAL pair (z,v) is still nu. It is
supported on the Borel graph v=u(z), regardless of whether that graph
is closed. Consequently the limiting active chart phase measure is

    n(dy,dv)=m(y)dy delta_(u(G(y)))(dv),    0<=m<=1.       (OIW3)

This is a joint-mark argument, not the passage of a discontinuous
function u through a weakly convergent physical observation. It is
valid at fixed h. When m=0, no value of u(G(y)) is being specified.

Passing OIW1 weakly and using uniform convergence of the Lipschitz
inverse maps gives

    partial_(y_1) tau >= m       almost everywhere.       (OIW4)

In particular grad tau is nonzero at almost every point with m>0.

## OIW3. The first entropy Jacobian passes exactly

At positive smoothing, the ordinary matrix calculation gives

    Jac(tau_n,c_eta,n)=rho_eta,n/J_n.                    (OIW5)

The source terms cancel in this FIRST Jacobian; no assertion that their
individual cofactors vanish is required. The two functions on the left
are uniformly Lipschitz and converge locally uniformly. Write their
Jacobian in distributional divergence form, for example

    Jac(f,g)=partial_1(f partial_2 g)
                         -partial_2(f partial_1 g).

Uniform convergence of f and weak convergence of the bounded gradients
of g pass this expression. The products are uniformly bounded, so the
distributional limit is the ordinary almost-everywhere Jacobian of the
two Lipschitz limits. The right side passes by the marked phase measure
OIW3. Thus

    Jac(tau,c_eta)=m eta(u(G(y)))       almost everywhere. (OIW6)

No division by a weakly limiting posterior or determinant is involved.
The second Jacobian contains the cumulative-source cofactor and is not
needed for the conclusion below.

On the set `{m>0, eta(u(G(y)))=0}`, equations OIW4 and OIW6 imply

    grad c_eta = b_eta(y) grad tau                         (OIW7)

for a finite measurable scalar b_eta. This is the elementary planar
fact that two vectors with zero determinant are parallel, using that
the second vector is nonzero. The coefficient need not be uniformly
bounded near m=0. On `{m>=1/j}` it is bounded by the fixed Lipschitz
constant times a constant depending on j; this exhaustion suffices for
all measure products below.

## OIW4. Exact physical-time projection of the normal current

Let T be OCC's limiting ACTIVE threshold current, with horizontal
part H. Work on a compact threshold strip where its cutoff equals one
and a chart box away from its explicitly retained cutoff faces.
At each positive scale its horizontal part is

    H_n=(DS_n)(rho_nu,n^(<c),j_nu,n^(<c))/J_n.

The inverse derivative cancels exactly:

    grad tau_n dot H_n=rho_nu,n^(<c)/J_n.                (OIW8)

To pass the left side, use the entire normal current and its true
boundary:

    grad tau_n dot H_n=div(tau_n T_n)-tau_n div T_n.

Uniform convergence of tau_n, weak convergence of the currents and
boundaries, and their uniform normal bounds identify the limit. OCC's
horizontal base absolute-continuity bound then identifies that limit
with the unambiguous measure `grad tau dot H`.

The right side passes through OIW3. Indeed, after integrating against
a continuous compact test in the threshold c, its indicator `v<c`
becomes a continuous bounded primitive in v. Therefore

    grad tau dot H
       =m(y)1_(u(G(y))<c) dy dc.                        (OIW9)

Similarly the spatial projection is
`grad xi dot H=m u 1_(u<c)dy dc`, but OIW9 alone suffices here.
These are projection identities, not a claim that the full horizontal
current is absolutely continuous jointly in (y,c). Its base projection
is bounded as in OCC; threshold concentration is still permitted.

## OIW5. Inactive entropy work vanishes even at collapsed points

Fix k and eta compact smooth with support contained in (-infinity,k].
Define the inactive positive-density region

    O_k={(y,c): m(y)>0, u(G(y))>c>=k}.                   (OIW10)

On its base points eta(u)=0, so OIW7 holds. On the same region the
measure in OIW9 is zero. Multiplying first on `{m>=1/j}` and then
exhausting j gives the exact signed-measure identity

    1_(O_k) grad c_eta dot H = 0.                      (OIW11)

The horizontal base absolute continuity pays all almost-everywhere
gradient identities. No gradient is assigned arbitrarily on a current
exceptional set. Importantly, OIW11 does NOT assume `det DG>0`:
it applies equally to collapsed chart points with positive active
density m. It does not use old-chart MCC, an ordinary pressure
one-endpoint anchor, or vanishing of the cemetery/source cofactors.

Every normal positive subcurrent T_f of T has the same conclusion.
In Euclidean vector-measure language a mass-additive subcurrent has
the form `T_f=theta T`, `0<=theta<=1` at current-almost every point.
Thus its horizontal base bound and both zero-work restrictions are
inherited. In particular this applies to MBC's marked boundary-driven
cohorts, without identifying them with original stochastic histories.

## OIW6. Actual downward births are on the paid positive-density region

MBC7's source projection argument has a useful strengthened conclusion.
Let P be one fixed-h actual positive birth contribution in the incoming
cutoff plateau, and write its original physical density as

    q=dP/d(nu_base dc).

Retain the original parts q<=K in the joint marked observation. Their
chart projections satisfy, before the limit,

    P_(n,K) <= K (rho_nu,n/J_n) dy dc.

Pass to a common subsequence for a countable exhaustion of K. The
limiting truncated measures obey `P_K<=K m(y)dy dc`. Their omitted
mass is at most the ORIGINAL tail `integral_(q>K)q d(nu_base dc)`,
which tends to zero. Hence not only Lebesgue absolute continuity but
the stronger assertion holds:

    P << m(y)dy dc.                                    (OIW12)

The same is true of the uncancelled birth measure and every bounded
source-mark selection. Original downward source marks have
`v_post<c<v_pre=u(G(y))` after joint physical pushback. They therefore
start, almost surely for their marked birth measure, at positive-m
points on the inactive side of the threshold. Compact entropy
potentials with support below a retained lower threshold have the
OIW11 zero-work identity throughout that positive-m inactive region.

This is a measure-theoretic statement about the cohort's start law and
its current work. It does NOT assert a pointwise tangent at the initial
endpoint of every curve or a positive interval during which that curve
stays in the same Borel region.

## OIW7. Zero-density work is confined to critical physical time

There is a further exact refinement, suggested by `/root`. On
`{m=0, |grad tau|>0}`, OIW6 gives

    Jac(tau,c_eta)=0

for EVERY compact eta, without a velocity-support restriction. The
same planar argument makes grad c_eta parallel to grad tau there,
while OIW9 has zero right side for every threshold. Exhausting by
`{|grad tau|>=1/j}` proves

    1_({m=0,|grad tau|>0}) grad c_eta dot H=0.            (OIW13)

It holds for each positive subcurrent as well. Since OIW4 implies
`m=0` wherever `grad tau=0`, the only unhandled zero-active-density
entropy work is therefore on

    Z_tau={y: grad tau(y)=0}.                            (OIW14)

MBC's actual birth law is absolutely continuous with respect to m dy dc,
so it gives no mass to this critical set. That does not mean a current
arc starting outside it is prevented from entering it or acquiring
work there.

## OIW8. The precise remaining departure branch

Along MBC's almost-everywhere normal-current arcs, every compact
c_eta has an absolutely continuous trace, and OIW11 controls its
work whenever the arc lies in the positive-m inactive region. OIW13
also pays its zero-density work off Z_tau. The construction still
permits departure into Z_tau, where the parallel-vector argument has
no nonzero vector to use. Such departure can occur without a positive
interval of physical-time constancy; a merely Borel region need not
retain a starting arc for any length of time.

Similarly, after the arc reaches the active side `u<c`, the right side
of OIW9 is no longer zero. Nothing here identifies the active pair work
on those portions with the actual source's stopped-future pair law.
One must still control the critical-time departure/return work,
or supply a legal source-pair trace that gives that control. The exact
source cancellation/receiving-log reduction remains MBC25--26.

No zero-work identity on ALL collapsed pressure, no automatic tangent
to the original Borel velocity graph, and no target closure follows.

The inherited CCV countertest was reread in full at blob
`36e9a1ed9c97136db50e5da0280e55f05ecf5bb7`,
`../2026-11-02-window/rank_cone_current_vacuum_countertest.md`.
It has a bounded current in a fixed cone, a bounded positive Lebesgue
source carried by its vacuum, and a Lipschitz Hamiltonian. Accordingly
source absolute continuity, a fixed cone, and compact entropy
Lipschitz continuity cannot be substituted for the missing
source/moment-specific critical-set argument. OIW makes no such
divergence-locality inference.

## Supporting versions

- OCC `entropy_owned_chart_compact_entropy_calculus.md`,
  `5697a2620905ca513212dd908f0ba104edf18ed5`, with trace audit
  `c17780caf2c2fd3f63e25d9ebff31d6ca588db0d`.
- MBC `trace_marked_boundary_source_cohorts.md`,
  `0325d2704a3f9c2f89f6586777a972517c3617e2`.
- The inherited TEC compact-entropy current identity supplies the
  comparison: its ordinary positive-J inactive formula is not being
  transferred to this new chart. OIW derives the displayed identities
  afresh from this chart's synchronized approximants and actual marks.
