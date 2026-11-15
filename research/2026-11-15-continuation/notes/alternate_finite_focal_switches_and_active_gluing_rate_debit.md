# Two precise obstructions to common-row memory architectures

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Status: proved corollary and auxiliary comparison; independent audit requested.
This note tests possible classical counterexample architectures. It constructs
no counterexample and gives no unrestricted Holder theorem.

## FSC1. A fixed finite number of focal stages remains a proper Holder class

Fix an integer K>=1. Add to the complete authoritative target the following
coefficient hypothesis: the time interval admits a partition into at most
K consecutive intervals, and on interval j

    q(t,x,v,w)=kappa_j(t,x+(S_j-t I)v,w),                         (FSC1)

where S_j is real normal and kappa_j has the original stable bounds and
increment evenness. There is no separate current-velocity argument within
any stage. Partition times and matrices are arbitrary. Zero-length stages
may be added to pad a partition.

Then the exact target holds with some positive exponent and constant
depending only on d,sigma,lambda,Lambda,K. In particular a bounded number
of temporal changes of outgoing focus does not evade the inherited
focal-class theorem. This is a corollary of NFH's raw-law proof, with its
entire original-classical reduction retained.

Here are the only extra compactness steps needed. Kinetic/Galilean scaling
changes each S_j to a real scalar multiple of S_j minus a real scalar
multiple of I, so normality is preserved. The time partition remains a
partition with at most K pieces. The coefficient extension, original
even-channel removal and small-increment replacement used in FPH/NFH can
be performed on each deterministic time piece; each still has the focal
form. Harmless baseline extension pieces can be included with a fixed
increase of the finite count.

A hypothetical structural failure therefore supplies the SAME raw
finite-interlacing diagonal and exact tagged limiting law used in NFH.
After a subsequence, all finitely many raw partition endpoints converge
in the compactified time line. Select a closed positive-time interval
inside the limiting law's horizon avoiding these endpoints. For all
large indices this interval lies in one raw stage; its stage number can
also be fixed by a subsequence.

On that stage compactify the real normal matrices exactly as in NFH2.
Shrink the interval once more to avoid all finite real block limits.
The projective matrices then have the common norm/inverse/derivative
bounds of NFH2. The transformed raw W is a literal common Markov
velocity family independent of transformed position on this interval,
even though the preceding and subsequent stages have different focal
coordinates. NDF/LTF are conditional from the left endpoint and accept
arbitrary incoming phase/tag laws, so those other stages do not change
the Fourier majorant. Its passage to the SAME exact spatially tagged law
and the smooth-density/full-support contradiction are precisely NFH4.

This excludes structural failure within FSC1. The constants need not be
uniform as K tends to infinity. Simultaneous dependence on two distinct
focal coordinates generally recovers separate velocity information and
is not covered by temporal switching in FSC1.

Exact inherited input:
`../../2026-10-28-continuation/normal_focal_kernel_exact_holder.md`,
blob `9e7210dadbf55a100d7afb4a9daf27231bc290d5`, and its audit
`normal_focal_holder_coupling_audit.md`,
blob `b158ddb7da749edd66f2c6afebbb530456cafe5b`.
The full source and audit were read. This corollary does not purport
to re-audit every earlier sharp-failure dependency retained by NFH.

## GRD1. The actual cost of replacing two rows by one selector

The following comparison is independent of FSC1. Use either a nonkinetic
velocity process, or a kinetic state Z=(X,V) with a fixed common physical
transport. Let q_0(t,z,w),q_1(t,z,w) be two original increment-even
Markov rows with the same lambda,Lambda. Assume that for some r_0>0 they
share the same additive even stable row on |w|<r_0. Above r_0 their
state dependence is smooth and bounded, as in a finite-interlacing
construction; their complete large tails are retained.

For a selector chi(t,z) in [0,1] define ONE common row

    q_chi=chi q_0+(1-chi)q_1,

and the finite active discrepancy rate

    A(t,z)=integral |q_0(t,z,w)-q_1(t,z,w)|
                              |w|^(-d-sigma)dw
           <=C_(d,sigma)(Lambda-lambda) r_0^(-sigma).          (GRD1)

Let P_i be the actual q_i law from initial distribution zeta_i and let
P_chi^i be the common q_chi law from that SAME initial distribution.
All laws use the same physical transport and actual endpoint T.

The usual probability TV convention is used in this section, with
distance at most one. Then

    TV(P_i at T, P_chi^i at T)
       <=E_i integral_0^T |i-1+chi(t,Z_t)| A(t,Z_t)dt,          (GRD2)

where the factor is 1-chi for i=0 and chi for i=1. Equivalently write
these two factors separately; no hidden color is supplied to q_chi.

For clarity, GRD2 is proved by a literal coupling. Couple the initial
states identically, use the SAME additive inner driver, and use the
same upper Poisson proposals and uniform acceptance marks above r_0.
Before the first different acceptance, the physical states agree.
Its instantaneous hazard is exactly the integral of the absolute
difference of the two acceptance densities, namely (1-chi)A or chi A.
After disagreement continue both marginal constructions normally.
First-disagreement compensation gives

    P(first disagreement<=T)
       <= E_i integral_0^T discrepancy_rate(t,Z_t)dt.

The original law on the right is the unmodified q_i law; the stopped
pre-disagreement integral is only enlarged to that full positive
integral. Endpoint TV is at most the coupling disagreement probability.
There is no future-conditioned compensator and no limiting Borel
martingale selection.

By the triangle inequality,

    TV(P_0 at T,P_1 at T)
       <=TV(P_chi^0 at T,P_chi^1 at T)
         +integral_0^T integral A(t,z)
              [(1-chi)mu_0(t,dz)+chi mu_1(t,dz)]dt,            (GRD3)

where mu_i are the ACTUAL q_i time marginals.

## GRD2. Optimizing the active classification debit

If zeta_0=zeta_1, the first term in GRD3 vanishes, because it is one
common row and one common initial law. Let m=dt(mu_0+mu_1) and let
p_i be the Radon--Nikodym densities of dt mu_i relative to m. Optimizing
the selector pointwise gives the necessary dynamic-overlap inequality

    TV(P_0 at T,P_1 at T)
       <=integral A(t,z) min(p_0(t,z),p_1(t,z)) m(dt,dz).        (GRD4)

For a Borel selector the finite-interlacing comparison is already legal.
If a smooth common row is required, smooth selectors in [0,1] approximate
the minimizing selector in L1 of the finite measure A m. Applying GRD3
to those selectors and passing the debit to its infimum proves the same
bound without importing a possibly nonclassical common-row solution.

Thus two smooth finite-head laws from the same initial distribution
cannot be glued with a vanishing active error while retaining a positive
terminal separation. Their ordinary unweighted overlap may be tiny:
the rate A can diverge as the inner cutoff decreases.

In particular, if A<=A_N and a proposed classifier has integrated
unweighted error e_N, the sufficient comparison error is A_N e_N.
Proving merely e_N->0 does not prove that the common smooth row tracks
both original laws. GRD4 implies e_N>=c/A_N whenever that tracking
construction would preserve terminal TV at least c.

The pointwise minimization must use the variables the common selector
can actually read. For an outgoing selector chi(t,Y), define the WEIGHTED
pushforwards alpha_i=(t,Y)_#(A(t,z)dt mu_i(t,dz)). The optimized debit is
integral min(d alpha_0/d alpha,d alpha_1/d alpha)d alpha, where
alpha=alpha_0+alpha_1. One may push the active rate and the unweighted
marginals separately only if A itself factors through (t,Y). A full-phase
classifier cannot silently replace the restricted outgoing classifier.

## GRD3. A velocity-only readout cannot decode an arbitrarily fine code for free

For a nonkinetic common row q_chi(t,v,w), the ordinary parabolic estimate
proved in VRH2--4 gives a structural beta in (0,min(1,sigma)) with

    TV(P_chi_(0,T)(v,.),P_chi_(0,T)(v',.))
       <=C min(1,(|v-v'|/T^(1/sigma))^beta).                    (GRD5)

Here q_chi is smooth in the base variables with the specified common
inner row, so its bounded smooth backward payoffs are classical.
Apply the ordinary estimate to each such payoff, scale time/velocity,
and use regular-measure duality. The reflection hypothesis of the
LATER kinetic theorem in VRH is not used by its separately proved
ordinary parabolic input.

For probability initial laws define

    d_(beta,T)(zeta_0,zeta_1)
       =inf_(couplings pi) integral
                    min(1,(|v-v'|/T^(1/sigma))^beta) dpi.

The same mixture coupling and GRD3 give, uniformly over smooth selectors,

    TV(P_0 at T,P_1 at T)
       <=C d_(beta,T)(zeta_0,zeta_1)+active_classification_debit. (GRD6)

Therefore if the two written velocity codes converge weakly to the same
initial law, the bounded transport cost tends to zero. A positive terminal
readout separation still requires a positive active debit. In a rapid
write phase of length h, starting with the same velocity receiver, the
original upper stable maximal estimate gives
d_(beta,T)<=C(h/T)^(beta/sigma), by coupling the common initial velocity
and using the conditional beta-moments of the two future increments.

This statement concerns a subsequent VELOCITY-ONLY common readout.
It does not assume that a general kinetic common row depending on both
X and V has GRD5. A simultaneous spatial/velocity feedback mechanism
would lie outside this particular obstruction.

Exact ordinary input:
`../../2026-11-03-evening/counter_coordinate_reflection_holder.md`,
blob `f2a66a35848715c473ec6dbdd1126d4cbf7a92a5`, Sections VRH2--4,
read in full for this use.

For an outgoing common selector, the analogous transverse initial-input
term is the explicit OCT bound
C min(1,(|delta|/H^(1/sigma))^(sigma/(d+sigma))). Its current source is
`alternate_outgoing_common_row_conditional_translation_tv.md`,
blob `744bc937b6e4bc4c90ce2664e8ed9da526637ea1`, with independent
audit `../audits/spatial_audit_outgoing_conditional_translation_tv.md`,
blob `2ad01dc24b9a56c353788c2a24a5e7eba44082bc`.

## 4. What remains for a genuinely different construction

The common-row periodic classical interface PCE permits a smooth full-tail
coefficient with essential separate dependence on V. Its finite-grid
diagnostics do not yet construct continuum separation, and LAC exposes
a large aliasing residue in the first grid. Neither FSC1 nor GRD6 rules
out that full class.

A viable memory/write-back construction would have to do all of the
following in one actual smooth row: retain the initial information while
changing which phase coordinate carries it; pay the active mismatch when
any separate-row construction is used as an approximation; retain the
complete small-jump floor; and produce a fixed-tuple sequence beating
every positive exponent. A bounded number of pure focal stages and an
unpaid singular-carrier classifier do not provide such a sequence.

The newly recovered AHO theorem also excludes nonzero ancient CLASSICAL
continuously homogeneous profiles of arbitrarily small positive degree
with one active spatial coordinate and arbitrary velocity dimension:
`../../2026-11-02-evening/copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`,
blob `deac493c48f58a4eedffa7ce84dcab077b2ead56`, read in full.
Its hypotheses include the stated sub-stable receiving growth and
continuity at nonzero terminal points. It does not exclude every
time-dependent cascade or justify a homogeneous-tangent extraction
from a general sharp family.

No new homogeneous profile, same-row continuum discriminator, BFT
bad-fiber tail estimate, or target resolution is claimed here.

