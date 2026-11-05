# A native reduction to disjoint finite loci of positive supersolutions

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: FLR. Status: conditional native reduction; independent
audit requested. The finite-height spatial propagation statement in
FLR5 is NOT proved. The exact saved target remains unresolved.

This formulation keeps the original source, the exact sharp modulus,
and synchronized approximation sequences. It does not replace them
by a class of arbitrary martingale laws or by weakly converging labels.
Inputs: NCI, NPL and NET, all read at their current audited versions.

## FLR1. A fixed-strip native positive family

Fix a finite native strip `[0,H+1]`. Choose NPL's fixed polynomial
barrier Phi and a constant K so that, for a sequence `alpha_j->0`,
the native classical diagonal gives

    h_(j,0)=W_j/alpha_j+K Phi,
    h_(j,1)=(1-W_j)/alpha_j+K Phi,
    h_(j,i)>=Phi>=1.                                    (FLR1)

The source equations retain the original row and imply

    T h_(j,i)+L_(k_j)h_(j,i)<=C_H Phi+o_j(1)
                                      <=C_H h_(j,i)+o_j(1)
                                                               (FLR2)

on every fixed source compact. Increase the native classical index
at each alpha so that the original source divided by alpha tends to
zero. Also require the sharp prelimit same-time seminorm error to
be `o(alpha_j)`, which is allowed by NCI's fixed-alpha convergence.
There is no claim that a separate smooth approximation preserves
that seminorm.

Each label has a bounded value at its corresponding original native
anchor, and both anchors remain in a fixed compact at a common
initial time. Every fixed time and phase compact has a future buffer.
The full classical-index/exterior diagonal from NCI and NPL is retained.

## FLR2. A short-time finite-level synchronization lemma

The following consequence of NET is needed before applying a
same-time modulus to spacetime recovery sequences.

Suppose `h_j(t_j,x_j,v_j)<=M`, the points lie in a fixed compact, and
`delta_j->0` is nonnegative. There exist later points

    (t_j+delta_j,x'_j,v'_j),
    |x'_j-x_j|+|v'_j-v_j|->0,
    h_j(t_j+delta_j,x'_j,v'_j)<=M+o(1).                  (FLR3)

Here the source family is the one in FLR1--2. This is an existence
statement for a selected contact continuation, not a claim about
every maximizer flow.

For a direct proof set `f_j=1-alpha_j h_j<=1`. Fix the velocity
center `c=v_j`, and use the quadratic velocity supremum with strength
`B_j=alpha_j b_j`, where

    b_j->infinity,       delta_j b_j^(sigma/2)->0.

When `delta_j=0`, no continuation is needed. For positive delta one
may take, for example, `b_j=delta_j^(-1/sigma)`.
If G is that supremum, put `D=(1-G)/alpha_j`. At every active input,
the source height and the penalty are both at most D. The positive
original curvature is bounded by

    C alpha_j b_j^(sigma/2) D^(1-sigma/2).

The original source in FLR2 contributes at most `C alpha_j D+o(alpha_j)`
on the reached compact. The same Euler maximizer construction as NET
therefore yields a selected path with

    D(t)<=M+o(1)+C integral_0^t
                [D(s)+b_j^(sigma/2)D(s)^(1-sigma/2)] ds.

Its Bihari estimate gives `sup_(t<=delta_j)D(t)<=M+o(1)`.
Every active velocity differs from c by at most `sqrt(D/b_j)`, and
the spatial path has that mean active velocity. Thus its spatial
displacement is at most
`delta_j(|v_j|+O(b_j^(-1/2)))`. At the endpoint choose any actual
active velocity; its original h value is at most D. This proves FLR3.
NET's finite classical mesh is sent to zero first, as usual.

This argument also covers a locally bounded initial sequence of
levels converging to m, with the endpoint bound `m+o(1)`.

## FLR3. Common epigraph limits and exact finite-level separation

Extract one subsequence on which BOTH families in FLR1 Gamma-converge to extended
lower-semicontinuous functions

    h_0,h_1:[0,H]xR^(2d)->[1,infinity].

Here is an elementary epigraph construction. Take the closure E_j of
each epigraph in the proper metric space
`[0,H+1]xR^(2d)x[1,infinity)`. Its distance function is 1-Lipschitz.
The bounded anchor values give a uniform bound on those distances
on every compact. A diagonal Arzela--Ascoli extraction makes the
distance functions converge locally uniformly. Minimizing points for
a bounded distance remain in a compact, so the limit is the distance
to the nonempty closed limiting set E. Each E_j is upward closed in
its last coordinate, and this property passes to E. Thus E is an
extended-function epigraph; its local set convergence gives both the
Gamma lower bound and finite-value recovery sequences. The closures
do not change any fixed classical compact for large j. Possible
exterior Borel conventions are therefore not used to alter the
original source or its actual receiving values.

Apply this construction to both labels with the SAME index
subsequence. Each native anchor has a finite limiting value after
extracting its compact location as well. The extra strip buffer
allows all later-time synchronization to remain in the valid domain.

The important conclusion is not merely disjointness at the original
anchors. If, at one time t,

    h_0(t,z_0)<=m_0<infinity,
    h_1(t,z_1)<=m_1<infinity,

then the exact same-time gauge rho_0 from STF/NCI satisfies

    rho_0(z_0,z_1)>=exp[-(m_0+m_1)].                      (FLR4)

To prove it, take both Gamma recovery sequences on the common index
subsequence. Their times need not initially agree. Continue the
earlier point to the later recovery time by FLR3. Both times now
agree, both phase points still converge to the desired limits, and
both h values are at most the asserted limiting levels plus o(1).
The positive barrier terms in FLR1 give

    W_j(z_(1,j))-W_j(z_(0,j))
                      >=1-alpha_j(m_0+m_1+o(1)).

The native sharp seminorm is `1+o(alpha_j)` on this compact, hence

    rho_0(z_(0,j),z_(1,j))^alpha_j
                      >=1-alpha_j(m_0+m_1+o(1)).

Take logarithms and pass to the limit. This proves FLR4. In particular
the two finite loci at any common time are disjoint, and their bounded
sublevel sets have a definite positive kinetic separation. A mere
spacetime liminf with unsynchronized times would not prove this.

## FLR4. The extended viscosity inequality and its exact fiber consequence

For the increment-even class define

    M^- f = (1/2) integral
       [lambda(delta_q^2 f)_+-Lambda(delta_q^2 f)_-] nu(dq).

The lower epigraph limit satisfies, in the extended viscosity sense,

    T h_i+M^- h_i<=C_H h_i.                              (FLR5)

The convention is a smooth LOWER test at a finite value, patched to
the actual h outside a small velocity ball. This is the supersolution
inequality for the proper backward operator `-T-M^-+C_H`.
At such a contact, the patched operator is a well-defined element of
`R union {+infinity}`: its near part is controlled by the smooth test,
and its exterior negative part is bounded by twice the finite source
value because h is nonnegative.

For completeness, strict lower tests recover nearby lower contacts
of the classical family by epigraph convergence. Replace the original
row by M^- in the favorable direction. The source values converge.
On finite annuli the lower-limit property and Fatou's lemma pass the
positive curvature; the exterior negative part is dominated by the
bounded source values and the finite exterior stable measure. The
small ball is evaluated on the smooth test. This proves FLR5 without
weak convergence of products involving k or differentiating any row.

At EVERY genuine finite lower contact, FLR5 forces

    integral_(|q|>r) h_i(t,x,v+q) nu(dq)<infinity
                  for each fixed r>0.                    (FLR6)

Thus that receiving velocity fiber is finite for Lebesgue-almost every
velocity. This assertion is deliberately restricted to genuine lower
contacts. A finite point of an arbitrary lower-semicontinuous extended
function may have no lower jet, and FLR does not ignore that issue.

If both colors had finite lower contacts at the SAME spacetime point
`(t,x)` (possibly at different velocities), FLR6 would make both h
functions finite at almost every common velocity. That contradicts
FLR4. Therefore their finite lower-contact projections in `(t,x)`
are disjoint as well.

## FLR5. The precise remaining qualitative gate

A sufficient closing result would be a finite-height propagation or
contact-set theorem showing that two native extended positive
supersolutions obtained above, each with its finite anchor, must have
overlapping finite loci at some later common phase point; it would
also suffice to obtain overlapping spacetime projections of genuine
finite lower contacts.

No such theorem is established here. The missing word is FINITE:
successively finer steering approximations may reach a desired point
only while their height bound tends to infinity. NET's endpoint tube
does not prevent this, and a discontinuous maximizing selection does
not supply a degree or a density bound. Likewise a dimension estimate
for an unrelated occupation does not prove overlap of these loci.

The actual new reduction is FLR3--6: synchronized native epigraph
limits, an exact positive separation of all finite sublevels, and a
source-paid velocity-fiber statement at finite lower contacts. A
successful spatial finite-height propagation argument for this class
would act on the original native obstruction, rather than on an
unnecessarily broad class of controlled laws.
