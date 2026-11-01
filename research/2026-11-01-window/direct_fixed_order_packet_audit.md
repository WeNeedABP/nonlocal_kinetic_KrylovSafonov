# Independent reconstruction of the fixed-order dense-packet extension

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_second_packet_fixed_order_extension.md` as read on this
date, together with its SPK and SOD dependencies.
Outcome: **NO GAP FOUND in the fixed-order estimate.** The constants
remain order dependent; the unrestricted solution and Neumann summation
are not closed.

The normalized velocity after j shifts has coefficient z+C_j in the
terminal direction e because every completed free flight adds its
duration times that same original e. All frequency-shift contributions
are exactly the fixed vectors M_j,N_j displayed in FOP2. In particular
the coefficient of the original terminal gap h in the final velocity
frequency remains xi. This independently checks the single h-line
factor R^(-1), irrespective of interaction order.

For the shifted-flight lemma, the threshold
tau0=min(1,lambda^(sigma/p),(1+C)^(-sigma)) simultaneously controls
the uncertain z scale and the accumulated duration C. The reverse
affine bound and z=lambda^(-1/p)y give a uniform small-tau constant;
the extra endpoint mark terms lambda^(-sigma/p)+(1+C)^sigma are paid
by tau0. The endpoint coercivity bound C/tau then gives precisely
the additional log(1/lambda)+log(1+C). No unproved supremum/integral
interchange is needed.

The innermost-first coefficient order is valid. After removal of the
free-before spatial and velocity factors, the earliest frequency shift
appears in none of the remaining flight kernels, so its variation costs
epsilon. Integrating its preceding duration and mark by the shifted-flight
lemma removes dependence on the next shift. Repeating this step works
backward through the word. The cumulative C_j is bounded by r times
the largest admitted normalized duration even if one enlarges the
positive time domain, so its logarithm is included in C_r. Later shifts
are never reselected separately at each earlier duration or mark.

For an early earliest interaction, at least one of the r+1 free flights
has length a/(r+1). A long outer flight gives exponential shell decay.
For a long middle flight, reserving half its damping supplies a coercive
phase payoff for the shorter prefix. Integrating the first deeper hazard
with the other half costs 2q, and the remaining deeper word costs
q^(r-j-1). There is no need that 2q<1 because only that finite word is
being bounded. The shorter prefix proof requires only this coercive
payoff, not a literal free evolution from initial time.

Finally the outer mark scaling is R^(sigma/p), so the single line factor
R^(-1) yields the stated shell decay R^(-1/p), with the middle logarithms.
The resulting H_x^s range s<1/(2p) follows by dyadic summation. Both the
low-frequency region and arbitrary initial probability are paid by the
finite-word hazard bound and |f0|<=1.

The logarithmic flight cost cannot be discarded at this level: take d=1,
e=1,N=-1,M=-1 and choose z=1+tau^(-1/sigma) in the supremum. The
flight velocity is the constant tau^(-1/sigma), its exponent equals a
constant, and its complete stable mark integral is comparable to 1/tau.
Thus its integral up to T has an actual log T lower bound. This tests
the enlarged geometric kernel only; it does not construct one coefficient
field attaining every such supremum through an arbitrarily long word.

The time-simplex constraint alone does not supply a factorial denominator
for independent logarithmic duration integrals. Any full-series conclusion
needs a further estimate retaining cancellations, compatibility of one
coefficient field across words/times, or another summation norm.
