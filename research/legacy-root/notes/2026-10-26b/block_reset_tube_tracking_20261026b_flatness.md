# Stable-scale tube tracking by repeated microscopic resets

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: written auxiliary proof, author checked; independent review requested.
This gives an actual-law tube probability for the full increment-even
stable-like class. Its application below improves a scalar periodic-profile
diagnostic; it does not prove the unrestricted kinetic Hölder target.

Put sigma=2s in (0,2). The velocity dimension d is arbitrary. Fix positive
a,b, a bounded horizon T_0, and a fixed macroscopic jump threshold rho>0.
Constants may depend on d,sigma,lambda,Lambda,a,b,T_0,rho and the fixed
macroscopic skeleton bounds, but not on the microscopic consistency cutoff,
the oscillation of the coefficient, the tube width, or the number of blocks.

## BRT1. Actual law and the conditional tube statement

Consider the explicitly constructed approximating OU process

    dX_t=-(aX_t+V_t)dt,
    dV_t=-bV_t dt+dL_t,

whose increment-even predictable jump coefficient k_zeta satisfies
lambda<=k_zeta<=Lambda and is lambda for |w|<zeta. It may depend arbitrarily
and measurably on time and the current phase-space state. The actual law is
constructed from a full additive lambda-stable process and finitely many
residual proposals, as in SCI1--SCI4. Equivalently, its accepted jump
driver has an upper Poisson proposal measure

    dt |w|^(-d-sigma)dw du,       0<u<Lambda,

and every proposal with u<lambda is guaranteed accepted. Symmetric
compensation is used for the small jumps. The assertions below are uniform
in zeta>0; a PDE application subsequently chooses zeta for the individual
classical profile.

Condition on a complete configuration of proposals with |w|>rho during
[0,T], 0<T<=T_0, such that every proposal in it is guaranteed accepted.
Let (bar X,bar V) be the deterministic OU skeleton started at the same
initial point and using exactly those realized macroscopic jump times and
marks. The remaining proposal driver, |w|<=rho, is independent of this
configuration. For sufficiently small 0<eta<=eta_0,

    P{ sup_(t<=T)|V_t-bar V_t|<=C_0 eta,
       sup_(t<=T)|X_t-bar X_t|<=C_0 T eta
       | complete macroscopic proposal configuration }
         >= exp(-C T eta^(-sigma)).                      (BRT1.1)

The conditional assertion holds for almost every such macroscopic
configuration, with constants independent of its times and number of
jumps. Its coefficient may still depend on the current state driven by
both parts of the noise. No future accepted-jump event is conditioned on.

The constant C_0 can be removed from the velocity tube radius by replacing
eta with eta/C_0 and adjusting C. A fixed proportional position radius is
then retained. We use C_0 to keep the block estimates simple.

## BRT2. Why blocks may cross macroscopic jumps

After conditioning on the complete macroscopic proposal configuration,
the actual process and its realized skeleton make exactly the same
macroscopic jumps. Therefore their velocity error

    E_t=V_t-bar V_t

has NO macroscopic jumps and obeys

    dE_t=-bE_t dt+dL_t^(micro),                           (BRT2.1)

where the accepted microscopic driver retains its original state-dependent
coefficient. Its acceptance rule is predictable in the filtration enlarged
by the known macroscopic schedule. Increment evenness still gives zero
small-jump compensator there.

Consequently the microscopic blocks below need not fit between successive
macroscopic jumps. They may cross any number of those jumps. This removes
the short-gap issue when the designated crossings are faster than eta^sigma.
Only the actual realized skeleton is used for this global comparison; a
nominal skeleton with slightly different macroscopic jump times is treated
separately in BRT6.

## BRT3. One block resets a known error at structural positive probability

There are fixed c_*,p_*>0 with the following property. Let a block have
length h in [c_* eta^sigma/2,c_* eta^sigma], and suppose its known initial
velocity error satisfies |E_0|<=eta/8. Conditional on all past microscopic
information and on the complete macroscopic schedule, there is probability
at least p_* that

    sup_(t<=h)|E_t|<=C_0 eta,     |E_h|<=eta/8.           (BRT3.1)

Here and below time is shifted to the start of the block. Choose nominal
times theta_1=h/3, theta_2=2h/3, and nominal microscopic jumps

    w_1=(eta/2)e_1,
    w_2=-exp(-b theta_2)E_0
          -exp[-b(theta_2-theta_1)]w_1.                  (BRT3.2)

The choice of w_2 uses ONLY the known error at block start and the first
NOMINAL mark, not any future actual mark or acceptance. It makes the
deterministic endpoint error exactly zero:

    exp(-bh)E_0+exp[-b(h-theta_1)]w_1
                     +exp[-b(h-theta_2)]w_2=0.

Choose eta_0 and c_* so that bh<=1/10. Then both marks have magnitude in
[eta/4,3eta/4]. Allow their times windows of radius delta_t h and their
marks Euclidean balls of radius delta_w eta, where delta_t,delta_w are
fixed sufficiently small positive constants. The windows are ordered and
disjoint. The deterministic endpoint error for every such realized pair
is at most eta/32. This follows by the Lipschitz bound for exp(-bu) on
the bounded block horizon and the two mark errors. Throughout the block
the sum of the initial error and the two bounded impulses is at most
C_0 eta, including inside the two time windows. No small uniform velocity
comparison between two shifted jump times is asserted or needed.

Fix a sufficiently small structural r in (0,1/8), and split the
microscopic proposals at r eta. Require exactly the two proposals just
described in r eta<|w|<=rho, with acceptance marks below lambda, and no
other proposals in that size range during the block. For eta_0 small
the two mark balls are inside this range. The intensity of each prescribed
time-and-mark rectangle is bounded below by

    c h eta^d eta^(-d-sigma) >= c'>0,                    (BRT3.3)

including the guaranteed lambda mark interval. The expected number of
all proposals above r eta in the block is at most

    C h(r eta)^(-sigma)<=C c_* r^(-sigma).

Hence the prescribed medium-proposal configuration has a structural
positive conditional probability, uniformly over E_0 in its core ball.
The centers of its second mark window are measurable functions of E_0;
this does not change the conditional lower bound.

Conditional additionally on that COMPLETE medium-proposal configuration,
the remaining |w|<=r eta driver is independent. Its accepted small sum M
is a martingale for the enlarged filtration, because the acceptance rule
is even at each current state. Its conditional quadratic-variation bound is

    E sup_(t<=h)|M_t|^2 <= C h(r eta)^(2-sigma)
                         <=C c_* r^(2-sigma) eta^2.     (BRT3.4)

The OU convolution satisfies

    int_0^t exp[-b(t-u)]dM_u
       =M_t-b int_0^t exp[-b(t-u)]M_u du,

so its maximum obeys the same L2 bound up to a fixed factor. Choose r
and c_* so that the probability its supremum exceeds eta/32 is at most
one half. Adding this error to the realized deterministic endpoint error
keeps |E_h|<=eta/8. The entire velocity error remains <=C_0 eta.
Multiplying the medium-configuration and small-noise probabilities proves
BRT3.1. The constants need not be numerically large; only positivity and
uniformity matter.

This construction uses the original law throughout. It selects events of
guaranteed accepted proposals; it does not change the jump intensity or
apply a likelihood ratio.

## BRT4. Iteration, short total horizons, and position control

When T>=c_* eta^sigma, take

    L=ceil[T/(c_* eta^sigma)],       h=T/L.

Then h lies in [c_* eta^sigma/2,c_* eta^sigma]. The initial error is zero,
and on every successful block the endpoint returns to the core |E|<=eta/8.
Successive conditional lower bounds give probability at least p_*^L.
Since L<=2T/(c_* eta^sigma),

    p_*^L >= exp(-C T eta^(-sigma)).                     (BRT4.1)

There is no final short remainder. In particular the block count is
independent of the number and spacing of macroscopic jumps.

If 0<T<c_* eta^sigma, no correcting jumps are needed. Require no
microscopic proposal larger than r eta; its probability is at least
exp(-C T eta^(-sigma)). Conditional on that event, (BRT3.4) with h=T
and the OU convolution estimate give probability at least
`1-C T eta^(-sigma)` for a fixed C_0 eta tube, after fixing r and C_0.
Decrease c_* so this quantity is at least one half, and use
`1-z>=exp(-2z)` for 0<=z<=1/2. This yields (BRT4.1) in the short-horizon
case as well. There is no requirement to return to the smaller core at
this final time.

The position error Y=X-bar X solves

    Y'_t=-aY_t-E_t,       Y_0=0.

On the velocity event,

    |Y_t|<=int_0^t exp[-a(t-u)]|E_u|du<=C_0 T eta.

This completes BRT1.1. The proof requires no rough-generator uniqueness;
all laws are the explicitly constructed constant-small-jump approximations.

## BRT5. The eta^(-sigma) exponent is sharp for a velocity tube

For a fixed realized macroscopic skeleton, suppose the desired event is
`sup_(t<=T)|V_t-bar V_t|<=A eta`, with fixed A. Every guaranteed lambda
microscopic jump with

    2A eta<|w|<=rho

forces departure from the tube: the pre-jump error is at most A eta,
while the error jump is w. These guaranteed microscopic proposals form
an independent Poisson substream even after conditioning on the macro
configuration. For sufficiently small eta their rate is at least
c_A eta^(-sigma). Therefore

    P{velocity tube | macro configuration}
        <= exp(-c_A T eta^(-sigma)).                    (BRT5.1)

Simultaneous micro and fixed macro jump times have conditional probability
zero. Thus the scale of the exponent in BRT1.1 is optimal for this kind of
fixed-width velocity-tube event. This says nothing about other overlap
mechanisms or the truth of the target regularity estimate.

## BRT6. Combining with a prescribed nominal macro skeleton

Suppose a nominal skeleton on [0,T], T<=T_0, has J macroscopic velocity
jumps with sizes in one fixed annulus [rho_0,R_0], where rho_0>2rho, and
remains in one fixed bounded rectangle uniformly in J. Prescribe disjoint
time windows, contained in [0,T], of radius delta and mark balls of radius
delta around those nominal jumps, and require no other upper proposals
with |w|>rho. Restrict every prescribed acceptance mark to u<lambda.
For sufficiently small delta, the Poisson configuration probability is
at least

    exp(-C T) (c delta^(d+1))^J.                         (BRT6.1)

This uses ordered disjoint windows, so there is no missing factorial.
Conditional on any such realized macro configuration, BRT1.1 applies
with the same constants. If delta=c eta^m for one fixed m>0, the combined
probability is at least

    exp[-C{T eta^(-sigma)+J log(1/eta)}].                (BRT6.2)

As usual, constants absorb fixed factors and eta_0<=e^(-1).

The realized and nominal skeleton positions are O(J delta)-close
globally: the position impulse response vanishes at its jump time and
is Lipschitz in that time on [0,T_0]. Their velocities are O(J delta)-close
only OUTSIDE the prescribed time windows, when both have completed the
same impulses. Inside a window the discrepancy is O(1+J delta), because at most one
bounded nominal jump is unmatched and the other impulse errors sum to
O(J delta). Thus both remain in a fixed bounded rectangle when J delta
is uniformly bounded. A nominal crossing construction
with c eta time guards away from its jump windows and error tolerance
c eta is preserved whenever J delta and the BRT1 errors are small
compared with those margins. No false uniform velocity closeness across
shifted macroscopic jump times is used.

For the specified event of J macroscopic proposals on a bounded horizon,
the Poisson upper bound P{N_macro>=J}<=(e C T/J)^J for J sufficiently large
also shows a cost of order J log J is unavoidable. This observation is
restricted to the specified macroscopic-proposal mechanism.

## BRT7. Improved scalar temporal-degree bound

Apply BRT6 to the corrected QTG3 skeleton in
`quantified_temporal_degree_gap_20261026b.md`, frozen hash
`fa3aba1e79f42a17bce8397881e862af20f6e7fc`.
It has J_N<=C N macroscopic jumps on a structural bounded horizon and
crossing interval width ell_N=c/N. Its designated crossing portions are
guarded from the macro jump windows by c/N. Keep the macro windows and
mark errors delta_N=c_5 N^-3 from that source. Take eta=c_8/N, where c_8
is small enough to absorb C_0 and C_0 T_* in BRT1. Then J_N delta_N=O(N^-2),
and both the actual position and the crossing-portion velocity errors are
smaller than the required c/N margins. Consequently the same crossings
and inverse-speed gaps hold with probability at least

    exp[-C{N log(N+1)+N^sigma}].                         (BRT7.1)

No change is made to the original contact-energy estimates, common spatial
sample set, phase interpolation, or microscopic PDE consistency order.
Repeating QTG4 with (BRT7.1) therefore yields the stronger bound

    nu^2 <= exp(C_K Psi_new(N))
             e/min(omega^(4N),1),
    Psi_new(N)=N log(N+1)+N^sigma.                       (BRT7.2)

For the value-only approximation setting of QTG6, the identical reasoning
gives

    nu^2 <= exp(C_K Psi_new(N))
             (e+eta_approx^2)/min(omega^(4N),1).         (BRT7.3)

Here N is an integer at least one and the approximating polynomial uses
the SAME phase omega q. The notation eta_approx distinguishes value error
from the tube width in BRT1.

For omega bounded below by a positive constant and fixed positive compact
oscillation, e->0 forces, with L=log(1/e),

    N >= c L/log(2+L),       0<sigma<=1;
    N >= c L^(1/sigma),      1<sigma<2.                  (BRT7.4)

Likewise uniform value-approximation rates
`eta_approx,N<=A exp(-a_0 N^r)` with r>max(1,sigma) imply the same
`nu<=C_theta e^theta` conclusion as QTG6 for every theta<1/2. Ordinary
smoothness does not imply such uniform approximation data.

## Exact remaining scope

The tube lemma is all-dimensional, but BRT7 inherits the scalar crossing
and temporal-profile hypotheses of QTG. There is no occupation estimate
for arbitrary measurable receiving sets, no derivative-free spatial
flatness conclusion, and no resolution of the unrestricted target.
