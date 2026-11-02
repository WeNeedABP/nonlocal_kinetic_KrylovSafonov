# Projected linear traces and BV ranks in every dimension

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: proved reduction of the d-dimensional near-isotropic class
to AAP/BLT/LPC. Independent audit requested. It preserves actual
history dependence and does not prove the unrestricted Holder target.

## PLT1. Exact normalized projection of the actual row

Let d>=1 and 0<sigma<2. Write

    j_(d,sigma)(w)=c_(d,sigma)|w|^(-d-sigma)

for the isotropic Levy density normalized so its generator has Fourier
symbol -|xi|^sigma. Consider an actual kinetic law X'=V with predictable
increment-even row K_t(w), bounded initial phase, and

    K_t(w)=a_0 j_(d,sigma)(w)+R_t(w),
    |R_t(w)|<=theta_* a_0 j_(d,sigma)(w),            (PLT1)

where theta_* is an admissible relative AAP row window. AAP9 permits
one numerical theta_* for all stable orders. The amplitude a_0 is fixed;
it is not an arbitrary predictable scalar amplitude interval.

Fix a deterministic unit vector e. The projection

    x_t=e.X_t, v_t=e.V_t

is an actual scalar kinetic process x'=v, in its original full
filtration. Its jump row is

    k_t^e(u)=integral_(e-perp) K_t(u e+z) dz,
    integral_(e-perp) j_(d,sigma)(u e+z) dz
                                      =j_(1,sigma)(u). (PLT2)

The normalization equality follows either by the scalar Fourier
symbol of a test depending only on e.v or by the elementary radial
integral. Thus k_t^e=a_0 j_(1,sigma)+r_t^e with
|r_t^e|<=theta_* a_0 j_(1,sigma). Substitution z->-z proves evenness.
The projected row is allowed to depend on all orthogonal coordinates,
the full control history, and time: AAP requires no scalar Markov
representation. Symmetry also cancels the truncation-drift difference
between truncating |w| and truncating |e.w|.

For two independent actual copies, the projected velocity difference
has the summed row. Its reference amplitude and error both double,
so the same relative theta_* applies. The two copies and every later
response remain actual.

## PLT2. A small full-mark floor becomes a finite-activity error

Suppose PLT1 is required only for |w|<=r_*, while outside that ball
the actual row is arbitrary even and bounded by Lambda|w|^(-d-sigma).
Define the reference extension

    Khat_t(w)=K_t(w) for |w|<=r_*,
    Khat_t(w)=a_0 j_(d,sigma)(w) for |w|>r_*.

Its projection satisfies the global scalar AAP condition by PLT2.
The signed difference B_t=K_t-Khat_t is supported outside r_* and,
for every fixed 0<q'<sigma, obeys

    integral (1+|w|^q') |B_t|(dw)<=C_(r_*,q').       (PLT3)

Its scalar pushforward B_t^e is an even signed finite measure with

    integral (1+|u|^q') |B_t^e|(du)<=C_(r_*,q'),     (PLT4)

uniformly over e and the actual history. It need NOT be supported
away from u=0: a large transverse jump may have tiny projection.
Consequently one must not cite BLT's scalar large-u cutoff literally.
Instead use its already proved renormalized second-difference bound,
which holds for every u:

    |delta_u^2 U_q(D,Y)|
      <=C[1+|Y|^q'+|u|^q'+|D|^(q'/(1+sigma))
                                      +log^-(|D|)]. (PLT5)

Integrating PLT5 against the finite measure in PLT4 pays the SAME
ordinary buffered error as BLT6, uniformly in small q. Its expectation
is finite by projected spatial PTC and upper maximal q' moments.
The two test mollifiers preserve this estimate with shifted arguments.
This proves the small-full-mark-floor reduction without introducing
a false small-projected-mark cutoff or changing the physical law.

## PLT3. All-dimensional conclusions for each fixed projection

Projected spatial PTC is uniform over unit e under the isotropic
structural bounds. It gives the positive-time non-atomicity and
negative-log estimates used by BLT and LPC. Therefore, on every
buffered strip [s,T], and for levels z in a compact set,

    sup_(0<delta<=1) E integral_s^T
      eta_delta(e.(X_t-X'_t)-z) |e.(V_t-V'_t)| dt<=C. (PLT6)

In particular the projected paths have finitely many meetings at
each fixed level, with finite expected count; all these meetings are
transverse almost surely. The LPC logarithmic hitting bound also holds:

    P(inf_(s<=t<=T) [|e.(V_t-V'_t)|
       +(b|e.(X_t-X'_t)-z|)^(1/(1+sigma))]<=epsilon)
                                         <=C/log(1/epsilon). (PLT7)

Let F_t^e be the CDF of e.X_t and set the ACTUAL projected rank

    R_t^e=F_t^e(e.X_t).

It is continuous, has a uniform marginal at each time, and

    E TV(R^e;[s,T])<=C.                             (PLT8)

The proof of smooth-rank absolute continuity uses PLT6 itself for
Fubini, so no first velocity moment is needed, including sigma<=1
with the original full stable tails. Expected unweighted projected
rank current is a finite signed measure and vanishes on every bounded
Borel test of (t,R^e).

Constants may depend on d,sigma,a_0, the upper bounds, buffer, horizon,
initial bound and r_*, but can be chosen uniformly over deterministic
unit e. Each almost-sure statement is for a fixed e and fixed z;
countable families can be intersected. No simultaneous assertion for
every uncountable direction and level is inferred. Fubini does give
the corresponding almost-every-direction version if desired.

## PLT4. Scope relative to the mathematical target

These are conclusions for an actual global near-isotropic row class,
or its specified small-full-mark version. They do not remove the
small-relative-oscillation hypothesis from the original problem.
For a law only defined up to exit from a local PDE domain, the usual
extension/localization obligations must still be retained; this note
does not replace them by a global row assertion.

Projected BV ranks and finite meetings do not identify velocities on
their variation traces with Borel representatives known only in
ordinary occupation. The same mixed source/trace gate remains in
every dimension. In particular PLT7 is a projected pair statement;
it is not an unproved simultaneous all-direction noncollision theorem.
