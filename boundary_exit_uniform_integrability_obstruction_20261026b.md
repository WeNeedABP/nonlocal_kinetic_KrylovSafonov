# Bounded inflow can have non-uniformly-integrable kinetic outflow

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary construction, self-reconstructed; separate audit requested.

The complete target is in `launch_message.txt`. This is NOT a counterexample
to its Holder estimate. It rules out extending BIR's GENERIC boundary-law
domination to all target kernels, even allowing constants to depend on one
fixed positive tube width. The inflow is a single fixed bounded smooth
velocity density; the outflow concentrates on velocity sets of vanishing
Lebesgue measure. All kernels are time- and position-independent, a proper
subclass for which backward Holder results already exist in the repository.

The load-bearing existing input is IM2 in `invariant_measure_probe.md`,
hash `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, together with that file's
explicit finite-shell process construction and uniform modulo-reset
coupling. The complete source was read. Its invariant measures alone
would not prove the bounded-inflow statement; the fast-period rescaling
and exact kinetic time change below supply that missing transfer.

## BEO1. Precisely retained finite-shell input

Fix 0<sigma<2 and 0<lambda0<Lambda0. IM2 constructs, for each sufficiently
large N, a finite list of disjoint shell frequencies n_j and a real
increment-even periodic kernel

    k_N(v,w)=b_N(v,w)|w|^(-1-sigma),
    b_N(v,w)=a0+e sum_(j=1)^N
        1_(1/n_j<=|w|<2/n_j) cos(n_j v),
    a0=(lambda0+Lambda0)/2,   e=(Lambda0-lambda0)/2,

with the SAME bounds lambda0<=b_N<=Lambda0. Its circle invariant
probability mu_N and a Borel set E_N satisfy

    H(E_N)<=2/(m0^2 N),
    mu_N(E_N)>=1-36/(m0^2 N),                         (BEO1.1)

where H is normalized Haar measure on R/(2pi Z), and m0>0 depends only
on the fixed parameters. The finite frequency list may depend on N.
No geometric-frequency assertion is needed.

All selected increment shells lie inside |w|<2. The periodized kernel
therefore contains a uniform destination reset at the fixed rate

    gamma=2pi a0 (4pi)^(-1-sigma)>0.

This follows by reserving the constant increment density
`a0(4pi)^(-1-sigma)` on the interval [2pi,4pi): integration over one
full period produces a uniform destination modulo 2pi. After that
reset, two circle copies can use the same future original noise.
Consequently, for EVERY initial circle probability xi,

    ||xi P_t^N-mu_N||TV <=2 exp(-gamma t).             (BEO1.2)

Here total variation is sup over tests of absolute value at most one.
The rate gamma is independent of N and of all shell frequencies. The
whole original kernel is even; the reserved reset channel need not be
even separately. Its remaining nonnegative channels restore the full
original kernel and its zero symmetric compensation drift.

## BEO2. Fixed smooth initial velocities and fast microscopic mixing

Fix

    J=(1/4,5/8),      J0=(3/8,1/2),

and one nonnegative C-infinity probability density H0 compactly supported
in J0. The same H0 will be used for every N. For a spatial microperiod
parameter epsilon_N>0 define the real-velocity kernel

    k_(N,epsilon_N)(v,w)
      =b_N(v/epsilon_N,w/epsilon_N)|w|^(-1-sigma).    (BEO2.1)

It has the same stable bounds lambda0,Lambda0 and increment evenness.
Let Z^N be its actual real-velocity process, started with density H0.
For finite N this is the explicit additive-small-jump/finite-proposal
construction in IM1, scaled in velocity. It exists for all times.

Modulo the period 2pi epsilon_N, the rescaled phase Z_s^N/epsilon_N
evolves by the unscaled circle process at time s epsilon_N^(-sigma).
Thus (BEO1.2), regardless of the initial phase law, gives

    P(Z_s^N/epsilon_N mod2pi in E_N)
      >=mu_N(E_N)-2 exp(-gamma s epsilon_N^(-sigma)). (BEO2.2)

The initial velocity need not be stationary or microscopically biased.

There is a constant C0 depending only on sigma,Lambda0 and the fixed
distance from supp H0 to the complement of J such that

    P(Z^N leaves J before spatial-clock time L)<=C0 L. (BEO2.3)

To verify this, split real increments at half that fixed distance.
The larger-jump counting probability is O(L); the remaining compensated
small jumps have zero drift by evenness and quadratic-variation rate
bounded by a fixed constant. Their L2 maximal inequality is also O(L).
The constants are independent of N, epsilon_N and shell frequencies.

Choose ONCE a positive tube width L so small that

    L<1/64,       C0 L<=1/8.

For each large N choose epsilon_N<=1/N sufficiently small that
`2 exp(-gamma L epsilon_N^(-sigma))<=1/16`, and require
`36/(m0^2 N)<=1/16`. Then (BEO2.2--3) imply

    P(Z^N stays in J on [0,L],
      Z_L^N/epsilon_N mod2pi in E_N)>=3/4.           (BEO2.4)

Define

    A_N={u in J: u/epsilon_N mod2pi in E_N}.

Counting complete periods and at most two partial periods gives

    |A_N|<=|J| H(E_N)+4pi epsilon_N<=C/N ->0.        (BEO2.5)

Thus the fixed bounded smooth initial H0 has become concentrated in
the specified small velocity sets by the SAME fixed positive time L,
while a fixed positive part of its law has stayed in J throughout.

## BEO3. An exact kinetic conversion from spatial clock to physical time

Choose one fixed smooth function a:R->(0,infinity), with positive bounded
upper/lower bounds, equal to v on the whole interval J. For example it
may be chosen between 1/8 and 1 and equal to v on a neighborhood of the
closure of J. Define the ORIGINAL receiving kernel

    K_N(v,v+w)=a(v) k_(N,epsilon_N)(v,w).             (BEO3.1)

It is measurable, increment-even and satisfies the fixed tuple

    (lambda0/8)|w|^(-1-sigma)
       <=K_N(v,v+w)<=Lambda0 |w|^(-1-sigma).

It is independent of position and time. Its actual velocity process
is the bounded time change of Z^N: set

    B(s)=integral_0^s 1/a(Z_q^N)dq,
    A=B^(-1),       U_t=Z^N_(A(t)).

The clock is strictly increasing and bi-Lipschitz. Changing variables
in the original stopped test martingale verifies generator a(v)k_N;
no general rough martingale-problem theorem is being assumed.

Launch the kinetic receiver from X_0=L with velocity law H0, with the
literal backward transport X'_t=-U_t. Kill at the first velocity exit
from J or spatial exit from the static tube (0,L). Before velocity exit,
the identity a(Z)=Z gives exactly

    integral_0^t U_r dr
      =integral_0^(A(t)) Z_s^N/a(Z_s^N) ds=A(t),
    X_t=L-A(t).                                      (BEO3.2)

Hence the receiver immediately enters through the right boundary.
On the event in BEO2.4 it exits through the left boundary at time B(L),
with exit velocity Z_L^N in A_N. Since Z stays in J,

    (8/5)L <= B(L) <=4L.                              (BEO3.3)

All velocity-exit overshoots remain separate retained terminal events.
In particular, if nu_N is the left-exit law for this single launch,

    nu_N([0,4L] times A_N)>=3/4.                       (BEO3.4)

This is an actual original-kernel kinetic exit law, not a stationary
velocity measure being silently inserted into a kinetic equation.

## BEO4. Fixed bounded boundary inflow and failure of every uniform UI bound

Fix T0=1/8 and inject at the right boundary with the same bounded
intensity for every N,

    beta(r,u)=1_(0<r<T0) H0(u).

The relative inward speed is u>=1/4, so the prescribed incoming phase
density beta/u is bounded by 4||H0||infinity. Every receiver has fresh
independent driving randomness and is killed as above. Let N_N denote
the total left-exit measure of this population on time and velocity.
Time homogeneity and BEO3.4 give

    N_N([0,T0+4L] times A_N)>=3T0/4,                  (BEO4.1)
    Leb([0,T0+4L] times A_N)=(T0+4L)|A_N| ->0.        (BEO4.2)

Each N_N is absolutely continuous in (time,velocity). Indeed Z_L^N has
a density by the finite-shell actual construction; the surviving
endpoint sublaw is dominated by that law. Integrating the independent
launch time r over (0,T0) shows, for every nonnegative test Phi,

    integral Phi dN_N
      <= E integral_R Phi(t,Z_L^N)dt.

The right side has density in both variables. No bound uniform in N
on that density is asserted.

Equations BEO4.1--2 prove that this family of outflow densities is not
uniformly integrable relative to ordinary time-velocity Lebesgue measure.
Thus there is no parameter-only modulus omega(e)->0 controlling outgoing
mass of all sets of reference measure e for these fixed tubes and fixed
bounded inflows. In particular no uniform Lp bound with p>1, no fixed
superlinear density-functional bound, and no BIR-style pointwise
domination constant can hold for the full increment-even kernel class.
Allowing constants to depend on the fixed positive L does not help.

The example also fits a compact region of the literal target domain:
the spatial tube lies in B_(1/2), receiver velocities before exit lie
in J subset B1, and choosing backward start time t_star=3/4 gives
physical times in (1/2,1) because T0+4L<3/16. Exterior velocity values
are never prescribed artificially. No candidate nonregular solution f
is constructed or claimed.

## Exact consequence for the active research route

BIR's common-reference theorem and near-extremum exclusion are not
contradicted: the kernels BEO3.1 have no common reference with the uniform
bound needed to force those generic outflow estimates. The full-class
extension must use a solution-specific color estimate, exploit a
different original observation measure, or require a more narrowly
scoped geometric comparison than generic bounded-inflow outflow UI.
Simply replacing bounded common-reference density by some fixed generic
Lp or superlinear receiver estimate is blocked by BEO4.

This is an obstruction to that proposed auxiliary estimate only.
Concentrating receiving distributions does not produce irregular bounded
backward solutions; the exact unrestricted Holder target remains open.
