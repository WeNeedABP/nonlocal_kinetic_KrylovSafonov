# Position strong Markovity excludes absolutely timed velocity jumps

Date: 2026-10-28. Core argument: /root; formalization: /root/label_rigidity.
Status: exact conditional theorem in every dimension. The position strong
Markov hypothesis has NOT been obtained for the target law.

## PSM1. Precise hypotheses

Fix T>0. Let X be a continuous adapted R^d-valued process on [0,T] and let
V be cadlag with

    X_t=X_0+integral_0^t V_s ds.

Work in a right-continuous filtration. Then V is adapted even if this was
not separately assumed: for t<T its right derivative is the limit of
future difference quotients of X, hence is F_(t+)=F_t-measurable.

Assume the POSITION process has the following time-inhomogeneous strong
Markov property. There is a Borel probability kernel P_(t,x) on continuous
future paths, with paths extended constantly after the terminal horizon,
such that for every stopping time tau<T the conditional law of
(X_(tau+r))_(r>=0), with the same constant terminal extension, given F_tau
is P_(tau,X_tau). This explicit path-kernel version follows from the usual
strong Markov transition property when its Borel transition family and
continuous-path realization are supplied; it is the hypothesis used here.

Assume also that the jump measure of V has predictable compensator

    nu(dt,dw)=K_t(dw) dt,

with finite intensity on |w|>epsilon locally after the usual localization,
for every epsilon>0. In particular the stable-comparable kinetic jump
characteristics satisfy this condition. No lower bound or moment bound
is needed in the argument.

Then V has no jumps in (0,T), almost surely.

## PSM2. A Borel derivative field forced by the right germ

On continuous future-path space define the Borel map

    D(omega)=lim_(n to infinity) n[omega(1/n)-omega(0)]

when that limit exists finitely, and define D=0 otherwise. The existence
set and D are Borel because they are obtained from a sequence of continuous
evaluations. Every actual shifted path has D=V_tau when tau<T: cadlag V
is right-continuous, so the right derivative of its time integral exists
and equals V simultaneously at all times before T.

For each coordinate j define

    b_j(t,x)=tan integral arctan(D_j(omega)) P_(t,x)(domega).

This is a finite Borel function. The integral lies strictly between
-pi/2 and pi/2 since arctan(D_j) does pointwise. No integrability of D is
needed. For each stopping time tau<T, strong Markovity and the right-germ
identity give

    integral arctan(D_j) dP_(tau,X_tau)
       =E[arctan(V_(tau,j)) | F_tau]
       =arctan(V_(tau,j)),

and hence

    V_tau=b(tau,X_tau) almost surely.                    (PSM2.1)

The Borel field is the same for all stopping times. No assertion of one
common null set over uncountably many stopping times is required below.

## PSM3. Predictable compensation compares the pre- and post-jump values

The process B_t=b(t,X_t) is predictable: (t,X_t) is a continuous adapted
space-time process and a Borel composition preserves predictable
measurability. Applying (PSM2.1) at deterministic times and then Fubini,

    B_t=V_t=V_(t-) for dt times P-almost every (t,omega).

Thus H_t=1_(B_t != V_(t-)) is predictable and zero dt times P-almost
everywhere. For each epsilon>0, the compensator identity gives, after
localization if necessary,

    E sum_(0<t<T, |Delta V_t|>epsilon) H_t
       = E integral_0^T H_t K_t({|w|>epsilon}) dt =0.     (PSM3.1)

Consequently B_t=V_(t-) at every jump larger than epsilon, almost surely.
Enumerate those jumps by stopping times, stopping also before T-1/n and
localizing their number if needed. Formula (PSM2.1) at each member of this
countable family gives B_t=V_t there. Thus such a jump must have
V_t=V_(t-), a contradiction. Taking epsilon through positive rationals
and n through the integers proves that no jump occurs in (0,T).

In a purely discontinuous stable-comparable kinetic law the lower kernel
requires jumps of every fixed finite annular size with positive intensity.
Therefore its position process cannot have the strong Markov property
specified in PSM1 on a positive open time interval.

## PSM4. Why this does not yet exclude the limiting graph

Strong Markovity of (X,V) is a different property. A relation V=b(t,X)
holding dt times P-almost everywhere need not hold at jump stopping times,
so it cannot automatically reduce the phase strong Markov property to
position strong Markovity. The explicit one-departure martingale in
`label_rigidity_markovization_scope.md` has a strong Markov phase process,
an exact whole-occupation graph, and an ordinary Markov position process,
but the position process fails strong Markovity at the departure time.

The theorem therefore isolates an exact additional premise that would be
sufficient. Neither preservation of one-time graph marginals under an
arbitrary phase Markov selection nor ordinary deterministic-time position
Markovity supplies that premise. No Markovization of the actual LSP law
is asserted here.
