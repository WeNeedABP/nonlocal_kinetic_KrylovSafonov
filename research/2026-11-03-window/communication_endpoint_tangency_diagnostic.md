# A constant-clock endpoint diagnostic for a graph-supported occupation

Date: 2026-11-03. Author: /root/communication.
Status: exact auxiliary countertest. This is NOT an even-row stable
process, NOT a counterexample to the target, and NOT a refutation of
an endpoint argument which genuinely uses the fixed broad even source.

Attribution correction before publication, requested by /root: the
waiting-Cantor mechanism below independently reconstructs the inherited
OWC calibration, with the velocity sign reflected. It is not a new
obstruction. The complete original argument is
../2026-11-02-window/rank_one_way_partial_coordinate_calibration.md,
blob 50f7ea8e33ab8cccc2d23b20b84b8f11fede1dd5, which also contains the
stronger explicit partial-rank BV and singular-occupation calculation.
The only added observations here are the uniform Frostman estimate
for a particular Cantor measure, the endpoint-tangency formulation,
and the explicit warning about a constant clock with null later marks.

## ETD1. A nonatomic waiting law and an actual jump

Let C be the middle-third Cantor subset of [0,1], and let nu be its
standard probability measure. It is nonatomic, supported on a
Lebesgue-null set, and satisfies

    nu([x-r,x+r]) <= C_0 r^beta,   beta=log(2)/log(3).       (ETD1)

The elementary proof chooses the generation k with
3^(-k-1)<2r<=3^(-k): an interval of this length meets a bounded number
of generation-k Cantor intervals, each of mass 2^(-k).

Let A have law nu and let S be an independent exponential time of rate
lambda>0. Define, for t>=0,

    X_t=A+(t-S)_+,        V_t=1_(t>=S).                     (ETD2)

Thus X is absolutely continuous, V is cadlag and has one genuine jump
of size +1. The event has compensator
lambda 1_(t<S) dt. Its PRE phase is (A,0) and its POST phase is (A,1).
No future is replaced.

The complete phase law at a deterministic positive time is

    mu_t(dx,dv)
      =e^(-lambda t)nu(dx)delta_0(dv)
       +[int_0^t lambda e^(-lambda s)
                          nu(dx-(t-s))ds]delta_1(dv).       (ETD3)

The second spatial measure has Lebesgue density

    g_t(x)=int 1_(0<x-a<t) lambda e^(-lambda(t-x+a))nu(da).
                                                               (ETD4)

In particular 0<=g_t<=lambda and it gives zero mass to C. Hence, for

    u(t,x)=0 if x in C,      u(t,x)=1 if x not in C,

the ordinary phase law is concentrated on v=u(t,x), for every
deterministic t. Along every trajectory this equality holds for
Lebesgue-a.e. t. A moving trajectory can return to C only on the
translate of a null subset of the time line.

The original spatial marginals retain a uniform Frostman estimate
on every finite time window:

    sup_x mu_t^X([x-r,x+r])
         <=C_0 r^beta+2lambda r<=C r^beta,  0<r<=1.        (ETD5)

They have no atoms, including at positive age.

## ETD2. The true birth and descendant measures

The genuine jump's time-position birth measure is

    beta_birth(dt,dx)=lambda e^(-lambda t)dt nu(dx).        (ETD6)

It is exactly lambda times the incoming phase-zero occupation
measure. On this positive measure of births, the incoming ordinary
graph gives u(t,x)=0, whereas the actual outgoing right derivative is

    lim_(r downarrow 0) (X_(t+r)-X_t)/r=1.                (ETD7)

Every genuine postbirth descendant is nevertheless a sublaw of the
same original process: it is the process restricted to S<=t.
Its time-position occupation is absolutely continuous with respect
to the full ordinary occupation, with density between zero and one.
The larger assertion that a source endpoint's outgoing derivative
must equal the ordinary graph value at that endpoint is therefore
false under just these three premises:

- the ordinary law is graph-supported;
- the source endpoint measure is absolutely continuous with respect
  to ordinary time-position occupation;
- the descendant occupation is a positive dominated subpopulation
  of the original law.

The failure is at the endpoint, not at the curve-a.e. tangent:
after birth the curve has the ordinary graph velocity 1 for almost
every time.

## ETD3. What a constant clock does and does not add

One can realize S as the first event of an independent rate-lambda
Poisson clock N. At its first event the phase jumps by +1; at every
later clock event it is left unchanged. This augmented marked clock
has deterministic compensator lambda dt on the whole time interval.
Its nontrivial first-event source remains ETD6. Thus the existence of
a constant auxiliary clock, by itself, does not repair ETD7.

This augmentation is NOT the repository's genuine fixed nonzero
source channel: its later mark is zero and its nontrivial mark is
one-sided. Neither the clock version nor ETD2 has increment evenness,
a broad mark density, or a stable lower floor. In the actual problem,
those retained structures could impose an endpoint theorem unavailable
in this diagnostic. Any such proof must use them at the missing
endpoint step, rather than only invoke absolute continuity of births
and descendants.

For example, replacing the first jump by an independent broad even
mark is not a harmless modification of this example: distinct outgoing
velocities can then overlap at the same ordinary base points, destroying
the claimed graph. No such modification is asserted here.

## ETD4. Relevance to the present trace investigation

LCF's actual linear-age CDF continuity and OMB's small physical cohort
motion concern a different, full-row setting. They are not hypotheses
needed to establish ETD1--7. This elementary example isolates the logical
endpoint gap in a proposed pathwise activation argument; it supplies
no obstruction to a quantitatively proved even-source communication
estimate.

The actual problem remains unchanged. In particular this diagnostic
does not construct a bounded classical solution or disprove any
structural Holder estimate.
