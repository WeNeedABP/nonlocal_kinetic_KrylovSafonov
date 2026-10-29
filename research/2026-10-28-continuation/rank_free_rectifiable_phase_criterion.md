# Free-law rank rigidity for a phase carrier of sigma-finite length

Date: 2026-10-28. Author: /root/l1_quantile.
Status: positive auxiliary criterion; independent audit requested.
This extends the free-law investigation to a critical-dimensional proper
class. It makes no claim for an actual changing-velocity stable process.

## FRC1. Statement

Use the free paths X_t(a,v)=a+t v on a bounded open interval J, with
finite initial phase measures mu_0,mu_1 and bounded velocities. Suppose
both spacetime spatial occupations have ordinary L1 densities rho_i,
with rho_0 rho_1=0 almost everywhere. Suppose every deterministic-time
spatial marginal of mu_0 is nonatomic. Assume mu_1 is carried by a Borel
set E with sigma-finite one-dimensional Hausdorff measure H1.

Then, for mu_0-almost every observed phase point, its cross-CDF against
mu_1 is locally absolutely continuous and constant. Moreover mu_0 tensor
mu_1 gives zero mass to pairs of free paths whose order changes inside J.

The energy hypothesis s>1 from FRE is not used. The new carrier premise
is also not inferred from ordinary spatial L1 occupation. Countable sums
of the present class and FRE's finite-energy pieces are allowed.

## FRC2. The spatial projections force rectifiability of the reference measure

At one good time the spatial projection of mu_1 is absolutely continuous.
Since that projection is Lipschitz, mu_1 gives zero mass to every
H1-null phase set. In particular, on each finite-length part of E it
is absolutely continuous with respect to H1.

Decompose each such finite-length set into a countably rectifiable part
and a purely unrectifiable remainder. The elementary decomposition can
be obtained by selecting countably many Lipschitz graphs whose union
maximizes covered H1 mass; any positive intersection of the remainder
with another Lipschitz graph would contradict that maximality.

For the purely unrectifiable remainder, the Besicovitch projection
theorem gives Lebesgue-null orthogonal projections in almost every
direction. Its statement was checked in the primary source Terence Tao,
"A quantitative version of the Besicovitch projection theorem via
multiscale analysis", arXiv:0706.2646v2, Theorem 1.6 and Definition 1.5:

https://arxiv.org/pdf/0706.2646

The finite-length Borel hypotheses are exactly those of that theorem;
the countable decomposition handles sigma-finite length. The directions
of (a,v)|->a+t v, t in J, form an open arc with a smooth nondegenerate
parameterization. Choose t outside both the projection-exceptional set
and the null set of times where the actual spatial marginal lacks its
density. The reference measure of the purely unrectifiable remainder
is then zero. Thus mu_1 is carried by countably many Lipschitz graphs
and has an H1 density on them.

Disjointize these pieces. On each graph use a bi-Lipschitz graph
parameterization gamma(s)=(a(s),v(s)), after a rotation if necessary.
The restricted measure has the form gamma_#[h(s)ds], h>=0 integrable.
The derivative gamma'(s) exists and is nonzero almost everywhere.

## FRC3. Critical crossing parameters lie on tangent phase lines

For an observed phase point z=(a_0,v_0), the crossing time with the
reference point gamma(s) is

    tau_z(s)=(a(s)-a_0)/(v_0-v(s)).                   (FRC3.1)

Restrict temporarily to |v(s)-v_0|>=1/n and bounded parameter intervals.
There tau_z is Lipschitz, and its derivative vanishes precisely when

    a'(s)(v_0-v(s))+(a(s)-a_0)v'(s)=0.              (FRC3.2)

At a point where gamma' exists, (FRC3.2) says that z belongs to the
tangent line through gamma(s) with direction gamma'(s). If v'(s)=0,
then a'(s)!=0 and (FRC3.2) would force v_0=v(s), contrary to the
restriction. Otherwise the finite crossing time at any such centre is

    t_s=-a'(s)/v'(s).

If t_s belongs to J, this tangent line is exactly the level line of
the linear projection (a,v)|->a+t_s v through gamma(s). The no-atom
assumption at EVERY deterministic t_s gives mu_0 mass zero to this
line. Fubini over h(s)ds therefore shows that, for mu_0-almost every z,
the reference measure of critical parameters with tau_z(s) in J is
zero. The parameter-exceptional set where gamma' does not exist already
has zero reference measure.

The one-dimensional area formula now implies that the crossing-time
pushforward is absolutely continuous on J: on every restricted piece,
a Lipschitz real function with nonzero derivative h(s)ds-almost
everywhere pushes that measure to an AC measure. Exhaust over n and
parameter intervals, and then over the countably many graph pieces.
Pairs of equal velocity do not change order; the diagonal contributes
nothing, since mu_1 has no point atoms.

This argument controls the conditional hitting-time measure, not just
its total mass or its value at almost every spatial offset.

## FRC4. Finish by the paid cone argument

Each reference free line contributes one signed step to the observed
cross-CDF. The AC crossing-time measure from FRC3 gives a locally AC
cross-CDF, with total variation at most mu_1(R^2). The pointwise
expression and its AC version agree at every time, because the
crossing-time measure has no atoms.

Exactly as in FRE5, at almost every observed spacetime point the
reference spatial CDF has derivative rho_1=0. The bounded-velocity
cone comparison bounds its increment along the observed free path by
the reference CDF increment over an interval of radius 2B|h| at the
same time. That is o(|h|), so the cross-CDF derivative is zero almost
everywhere. Its now-proved absolute continuity makes it constant.

Finally restrict observed and reference initial velocities to opposite
sides of rational thresholds. On each such pair of subpopulations the
cross-CDF is monotone, so constancy excludes crossings without signed
cancellation. Countably many thresholds cover all distinct velocities.
This proves FRC1.

## FRC5. What remains outside the two free criteria

Together, FRE and FRC pay the free-law trace for reference phase pieces
with finite energy above dimension one or with sigma-finite H1 carrier.
They do not cover arbitrary critical-dimensional measures carried by
sets of non-sigma-finite H1 measure and with no positive-mass
supercritical-energy decomposition. Nor do they apply to the curved
sample paths of an actual stable law without a new argument.

All-time atomlessness has a precise role here: it excludes observed
mass on a tangent phase line even when its associated focus time is an
exceptional time for the L1 occupation. The older atomic-focus free
counterexample violates exactly this condition. The mere absence of
an atom at almost every time would not justify FRC3.
