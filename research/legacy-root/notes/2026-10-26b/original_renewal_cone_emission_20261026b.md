# Original renewals emit cone curves supported by the same occupation measure

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary measure identity and cone-persistence consequence,
self-checked; independent review pending. No absolute continuity or
positive-overlap conclusion is claimed.

Provenance: PMB/FVG supplied the exact all-original-tag bookkeeping.
The parent emphasized uniform positive cone persistence and suggested
testing a resolvent/curve-representation route. Complete MF
`multifocus_probe.md` (1fd2bf4564b7e1a63f06ba3516b065afda978763)
and MI `moment_interaction.md`
(eac872ed9584705971170a3f79db6be08550a871) were read. MI already proves
that any singular projected component is monokinetic. The present
identity is a possible additional interface, not a replacement proof
of MI or a claim that its rough-graph obstruction has been removed.

## RCO1. Future occupation after real original marks

Use an existing original Markov kinetic law, stopped at a retained exit
tau<=T, and let

    nu(A)=E int_0^tau 1_A(r,X_r)dr.

An augmented Markov state may retain necessary hereditary flags. Choose
a fixed bounded velocity density H supported strictly inside a cone
interval J in dimension one, and reserve a REAL original channel qH as
in PMB. Its count is N_r, with N_r<=a rate-q candidate count on [0,T].
The full lower-bound/channel premise is required; a pure deleted cutoff
needs its consistently thinned channel and is not silently included.

Fix an age ell>0. At every real tag theta<=tau, start a child from the
actual post-tag state and use the SAME original continuation. End its
segment at the first of theta+ell, tau, or velocity exit from J. Define
eta_(J,ell) as the expected sum of these child segment occupations,
projected onto physical time and position. Equivalently,

    eta_(J,ell)(A)
      =E int_0^tau W_(J,ell)(r)1_A(r,X_r)dr,             (RCO1.1)

where W counts tags in [r-ell,r] whose post-tag velocity path has stayed
in J through r. This equality is pathwise before expectation. In
particular 0<=W<=N_r and

    eta_(J,ell) << nu,
    eta_(J,ell)(total)<=ell E N_tau<=ell qT.             (RCO1.2)

There is no uniform bound for d eta/d nu asserted here. Count control
does not imply such a conditional density bound.

By the marked compensator and Markov property, the SAME eta can be
obtained by independently continuing a child from every post-mark birth
state. Its birth measure is the original pre-stop occupation, followed
by the fresh H velocity channel. Thus this is a genuine original-law
renewal identity, not a comparison with a law whose coefficients were
frozen or whose noise was deleted. Complete source records can be kept
as common coordinates if the corresponding conditional continuation is
retained consistently.

## RCO2. Uniform cone persistence at interior births

Suppose supp H has velocity margin a>0 inside J, all velocities in J
have magnitude at most R, J lies inside the admitted live velocity domain,
and a birth occurs at least R ell away from the spatial boundary and
ell before the final clock. For geometric
killing only, the original even-kernel maximal estimate gives

    P_(birth)[U_s stays in J for 0<=s<=ell]
                                  >=1-C ell a^(-sigma). (RCO2.1)

Use a fixed smaller margin when needed. On this event transport excludes
spatial exit throughout the same interval. For ell structurally small,
the probability is at least 1/2, uniformly over the birth point, H mark,
original coefficient, and admitted full-baseline approximation. Arbitrary
additional source stops are not covered without their own survival bound.

Consequently the cone-child occupation emitted from any set B of such
interior birth bases has total mass at least

    (q ell/2) nu(B),                                  (RCO2.2)

when the prestate coordinate has been integrated out and the original
qH channel is active on B. The individual curves are Lipschitz in
(r,x), with tangent (1,-U_r) almost everywhere lying in the specified
cone. Their time length is ell on the good event. This is uniform
positive-length emission, not merely a weak approximation at age zero.

If a Borel set E carries all of nu, (RCO1.2) implies that every emitted
occupation charges E^c by zero. Disintegrating the nonnegative birth/
child integral shows that, for nu-almost every admitted birth base,
the corresponding child paths lie in E for almost every future time
before their segment stop. Combining with (RCO2.1), such a point emits
a positive-probability length-ell cone curve supported in E up to a
one-dimensional null set. This assertion concerns time occupation; it
does not assert that every single point of the curve belongs to E.

## RCO3. What curve representations are actually obtained

Each eta_(J,ell) is an integral of one-dimensional measures on curves
in its cone. Because the speed of (r,X_r) lies between 1 and
sqrt(1+R^2), its time measure and arc length are comparable by fixed
constants. Thus eta has a cone curve representation of the usual
Alberti type. RCO1 gives its absolute continuity WITH RESPECT TO nu.

For two disjoint velocity cones J_0,J_1 we obtain eta_0<<nu and
eta_1<<nu, with positive global masses under the interior hypotheses.
This is NOT two independent curve representations of the SAME nu:
the Radon--Nikodym densities of eta_0 and eta_1 may vanish on different
parts of nu. Neither positive mass nor common emission bases supplies
the missing reverse domination nu<<eta_i. Their common part could still
be zero. Therefore an absolute-continuity theorem requiring independent
representations of one measure cannot yet be applied.

This is compatible with MI's result. On the singular projected part,
the conditional velocity is a single measurable u(r,x); curve
representations of that singular part can remain in its one tangent
direction. The new velocities prescribed at renewal births occur at
zero-time endpoints. RCO2 ensures a genuine following cone segment, but
that segment may enter another portion of nu, including its absolutely
continuous part. No equality of the two portions follows from RCO1.

## RCO4. A geometric resolvent does not by itself repair the direction

Let R be a positive child-occupation operator with lifetime at most ell
and a probability mark mixture covering two cones. Its mass norm is
at most ell. For 0<b ell<1 and a finite initial birth measure beta,

    nu_* = sum_(n>=0) b^n R^n beta

is a finite positive measure and satisfies

    R nu_*=(nu_*-beta)/b <=nu_*/b.                       (RCO4.1)

Each cone component of R nu_* is therefore dominated by nu_*. This
packages all generations and makes their one-way domination transparent.
It still gives no reverse domination by either individual cone component.
In a finite physical window the source beta and time causality also
prevent treating this resolvent as a stationary equilibrium without an
additional argument. PMB/FVG color budgets for finite or growing
generations do not themselves supply such reverse domination.

## Exact next obligation

Prove a quantitative common-component statement for the two emitted
cone measures, or a structural theorem preventing a singular monokinetic
component from continually sending cone children into disjoint pieces
of its occupation. A proof must use more than the existing one-way
renewal domination, positive-length persistence, and fixed-projection
slab estimates. The target and this geometric step remain open.
