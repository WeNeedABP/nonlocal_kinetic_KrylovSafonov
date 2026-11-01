# Independent audit: a matched reset exits the relative-frequency tube

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_packet_frequency_tube_exit_test.md`, verified Git blob
`4e383115f2f41c35b29b944b84c4128899db10a9`.

**PASS.** FTE1--FTE4 are valid for one coefficient at each N and its actual
positive Neumann law. The example disproves a uniform relative-frequency
modulus and a small relative-tube-exit probability. It does not contradict
PRC's mismatch estimates or provide an occupation-integrability counterexample.

The coefficient's two Fourier atoms have negative masses -epsilon/2;
their variation has the positive atoms used by A_N. Mark evenness follows
from the symmetric band W_N, and all nonconstant activity lies in a
finite band away from zero. The actual construction and the identity
f_N=sum A_N^rF0 with nonnegative terms therefore follow from BCS2--3.

For the common-time coupling, before any event the two velocity frequencies
are rN and r(N+D). On r in [H,2H], w in W_N, and 0<D<N/2, their absolute
mark phases both lie in a fixed compact subinterval of (0,2pi), for example
[1/2,9/5]. Hence the overlap of the selected accepted rates is at least
c epsilon N^(sigma/p). The joint event rate is at most the sum of the
two marginal total hazards. Its integrated value through time 2H is
bounded uniformly:

    integral_0^(2H) C [r(N+D)]^sigma dr
                               <=C N^sigma H^(1+sigma)=C.

Thus the probability that the FIRST joint event is a common selected
accepted mark during [H,2H] is at least c epsilon. This includes the
probability of no prior mismatching event; the argument is not implicitly
conditioning on a successful coupling.

The shared shift is exactly (-N,-rN). Its two post-event states are
(0,0) and (D,rD). Before that event the relative distance is D/N, so
the path lies in any fixed relative tube containing that ratio. After
the event it exits every tube |Delta eta|<=u|eta1| with finite u. This
proves the lower bound for a MATCHED reset exit, uniformly as D/N tends
to zero. PRC5 only controls unmatched events before exit and remains valid.

At terminal spatial frequency N, the same selected single write resets
both coordinates to zero. Its earlier payoff is exactly one, since the
free initial characteristic is one and the zero frequency has zero hazard.
The outer rate-volume and damping estimates therefore give
f_N(T,N,0)>=c epsilon.

At terminal frequency N+D, every word's spatial frequency is D+jN for
an integer j, and its magnitude is at least D when 0<D<N/2. All nonempty
words have earliest interaction time at least T-2H>=T/2. Uniform affine
coercivity gives

    integral_0^s |eta+r xi|^sigma dr>=c_T |xi|^sigma
                                           for s>=T/2,

so every final free payoff is at most exp(-c_T D^sigma), regardless
of all velocity writes. The no-write term satisfies the same bound.
Each positive r-word integration measure has mass at most q^r. Summing
these nonnegative bounds proves FTE4. Taking D=sqrt(N) proves the claimed
failure of a relative modulus with constants uniform over this class.

The absolute-frequency difference in this choice tends to infinity, so
the example is compatible with PRC8's global small-ABSOLUTE-difference
estimate. It leaves the reset-packing question unresolved: a successful
spatial occupation upper bound must count the locations and time widths
of these peaks rather than assume that matched tube exits are rare.
