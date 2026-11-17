# Independent audit of SPV28 v1

Date: 2026-11-17 UTC. Reviewer: /root/receiving_exit.
Candidate: notes/material_spacetime_projection_besov_and_frequency.md.
Frozen Git blob: 3469c01e8c7029cbdd26c17f1fe1820fd8b420d2.
Verdict: **NO_GAP_FOUND at the written auxiliary scope**.
This is a written mathematical review, not a formal verification and not
a resolution of the unrestricted target.

## Scope inspected

The claim concerns an existing actual kinetic semimartingale with the
FULL predictable increment-even row in [lambda,Lambda], zero
symmetric-truncation drift, no continuous velocity martingale part,
and X'=V. The bit is measurable at the initial sigma field. The
occupation stops at its actual tau, with true terminal V_tau and
overshoots retained. Its nonnegative time weight is fixed C1.
There is no Markov, initial moment, initial density or coefficient
regularity assumption.

I read the candidate in full, PTC at
research/2026-10-28-continuation/source_power_terminal_projection_concentration.md
(blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca), and PAV27 at
research/2026-11-17-morning-continuation/notes/root_one_projection_time_average_besov_density.md
(blob 8d61813e51b9604f6cf0a98c1229359ad5436f00). The PTC input is the
previously proved actual-law slab theorem; this audit does not purport
to re-prove its entire older FCR dependency.

## Checked statements and calculations

1. **Uniform center and initial-color normalization.** PTC's velocity
projection is uniform over every center and has a power beta<sigma.
It may be applied under P(.|I=i), since initial conditioning preserves
the predictable original row bounds. Multiplying back by pi_i gives
SPV2 with no inverse rare-color factor. The integral
int_0^H t^(-beta/sigma)dt is finite, proving SPV3. Stopping is only
positive domination; no survival-conditioned generator is invoked.
The described independent stable continuation after tau preserves
the complete actual stopped path and gives the required unconditional
full-row law for this upper bound.

2. **Off-resonant generator.** For arbitrary real c, the cutoff
chi((e.v-c)/delta)/(e.v-c) and its first two derivatives are bounded
by C delta^(-1-j). Multiplication by kappa_R with R>=1 preserves
those bounds. Even pairing over the ENTIRE stable measure gives
C delta^(-3)delta^(2-sigma)+C delta^(-1)delta^(-sigma),
hence the asserted C delta^(-1-sigma). There is no first-difference
estimate incorrectly integrated across zero.

3. **Exact stopped derivative identity.** With S=a t+b.X,
S'=|b|(e.V-c). Consequently the product formula has transport
factor |b| kappa_R chi, exactly the density of the off-resonant
positive measure. Division by |b| yields SPV7. Its right hand side
retains the true terminal face, initial face, eta' integral and full
generator term. All are finite measures acting on the scalar test.
The compensated jump martingale is true on the bounded strip by
the bounded f increment, its square small-mark bound and finite
large-mark intensity. The transport cancellation is bounded, so
no velocity moment is needed to remove localization.

4. **Near-time directions.** If |b|<1/(8R), then on |v|<=3R
one has |a+b.v|>=sqrt(1-1/(64R^2))-3/8>1/2.
Thus kappa_R/(a+b.v) is smooth by zero extension, its j-th
derivative costs C R^(-j), and the paired full generator costs
C R^(-sigma). The product formula gives a BV density directly
with structural variation C pi_i. There is no discarded slab
or division by |b| in this case.

5. **Translation estimate and density.** The off-resonant derivative
bound is C pi_i |b|^(-1)delta^(-N), N=1+sigma, and the positive
discard is C pi_i delta^beta. The BV translation inequality and
delta=(|h|/|b|)^(1/(N+beta)) prove SPV9. Since
|b|>=1/(8R) in this branch, this proves SPV5 with
alpha=beta/(N+beta). The coarse h range follows from total mass.
Convolution of the resulting TV translation bound converges in TV,
so absolute continuity is obtained rather than assumed. PAV's
dyadic Lp interpolation proves the stated strict p<1/(1-alpha)
range; dividing by pi_i and multiplying back explains linear
color scaling.

6. **Intervals, energies and Fourier transform.** A finite BV density
has essential supremum at most its total variation. Thus an interval
of length 2r costs C pi_i r |b|^(-1)delta^(-N), plus the discarded
slab; the same optimization yields SPV10. Layer cake split at
r=1/R gives SPV11 with C_gamma pi_i R^gamma for gamma<alpha.
Choosing h=pi/k in SPV5 gives the scalar Fourier estimate and
hence the stated JOINT spacetime Fourier decay for
q=zeta/|zeta|. In the cone |omega|>=8R|xi| the untruncated reciprocal
test has denominator bounded away from zero on the support,
giving C pi_i/|omega| with the eta' and terminal terms retained.

7. **Unlocalized and moment-paid variants.** Without kappa_R, the
off-resonant reciprocal still has the same bounded derivatives and
bounded transport product, for any slope c. This gives SPV13--14
but no all-direction constant near b=0. The pure-time density is
eta(t)P(I=i,t<tau), whose BV property follows from monotonicity
of the survival subprobability. Under the explicit occupation
moment SPV15, positive tail domination costs
pi_i M_q0 R^(-q0). Balancing with (R|h|)^alpha gives exactly
alpha_full=alpha q0/(alpha+q0), retaining the stated moment factor.

## Material limitations retained

SPV28 does not infer a full spacetime density from scalar projection
densities or Fourier decay. It does not furnish arbitrary Borel tests,
conditional velocity spread, a general material decoder, or a normal
trace. Independent spacetime occupations can be paired by conditioning
on one point; SAME-clock pairs have atomic pure-time difference and
are not covered by an all-direction conclusion. A bounded positive
change of law transfers positive small-ball/energy and Lp consequences
by domination, but not the TV/Besov conclusion. No hidden future
conditioning, velocity clipping, initial moment or derivative of q
was used in the reviewed proof.

The next unresolved interface remains a genuine same-clock or
material-time communication estimate for the complete scalar decoder.

Fixed project window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
