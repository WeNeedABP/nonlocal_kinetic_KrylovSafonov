# Polynomial terminal open-box support for every actual stable kinetic law

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete quantitative support lemma; independent audit requested.

This strengthens the support input CEG2. The original-law probability
of a prescribed terminal phase box is bounded below by a power of its
radius. The proof uses three large impulses in a short final interval,
so their likelihood cost is polynomial. It is a GLOBAL actual-law
statement: the successful trajectories can reach velocities of order
r^(-sigma). It supplies neither a phase density nor a Doeblin bound
for arbitrary measurable terminal sets.

## PBO1. Statement and exact hypotheses

Fix d>=1, 0<sigma<2 and 0<b<=B<infinity. Consider an already constructed
conservative law with

    X_t=X_0+integral_0^t V_u du,

continuous X, cadlag V, no continuous velocity martingale, zero
symmetric-truncation velocity drift, and predictable jump compensator

    k_t(w)|w|^(-d-sigma)dw dt,
    b<=k_t(w)<=B,       k_t(w)=k_t(-w).

Past-dependent coefficients are permitted. Assume X_0=V_0=0, while an
arbitrary initial sigma field F_0 and its retained randomness may be
present. Let e be a deterministic unit vector and let B_0 be either e
or -e, with an F_0-measurable choice of the sign.

There are structural constants c>0 and r_*>0 such that, for
0<r<r_*,

    P(|X_1|<r, |V_1-B_0|<r | F_0) >= c r^Q,        (PBO1.1)

where the following explicit, nonoptimal exponent suffices:

    Q=3[sigma(d+sigma+1)+d+1].                      (PBO1.2)

The same result holds after conditional kinetic normalization of any
positive deterministic time window. No initial moment is needed,
because normalization subtracts the retained initial phase. Constants
are independent of the predictable row and the retained history.

## PBO2. A compact phase event before the short steering interval

Uniformly for 0<u<=1 and R>=1, the stable upper bound gives

    P(sup_(t<=u)|V_t|>R | F_0) <= C R^(-sigma).     (PBO2.1)

Indeed split at a constant multiple of R. The expected number of
larger jumps is at most C R^(-sigma). The compensated bounded-mark
martingale has expected quadratic variation at most C R^(2-sigma),
so Doob's inequality gives the same error for a maximal displacement
of order R. All compensation on a bounded symmetric annulus vanishes
by evenness. This reasoning works when the cutoff exceeds one too;
no unbounded-tail first moment is used.

Choose a structural R so large that the right side is at most 1/4.
Set

    h=eta r^sigma,       s_*=1-h,

where eta>0 will be a sufficiently small structural constant. Ensure
h<1/2 by choosing r_* small. Since |X_t|<=sup_(u<=t)|V_u| for t<=1,

    G={|X_(s_*)|<=R, |V_(s_*)|<=R},
    P(G | F_0)>=3/4.                               (PBO2.2)

It remains to prove the terminal box bound conditional on F_(s_*) on
G. Work in relative time u in [0,h] and write the retained phase as
(x_0,v_0), with both norms at most R.

## PBO3. Three impulses with nonvanishing large mark sizes

Let Y=L e, with L=10(R+1), and choose nominal relative times

    u_1=h/4,       u_2=h/2,       u_3=3h/4.

The following increments take the free trajectory through position Y
at u_2 and return it to terminal phase (0,B_0):

    w_1 = 4(Y-x_0)/h - 2v_0,
    w_2 = -8Y/h + 4x_0/h + v_0 - B_0,
    w_3 = 4Y/h + 2B_0.                             (PBO3.1)

To verify this, the three successive postjump velocities are

    q_1 = 4(Y-x_0)/h-v_0,
    q_2 = -4Y/h-B_0,
    q_3 = B_0.

At u_2 the position is Y; at u_3 it is -h B_0/4; the final quarter
interval ends at zero. Uniformly on G and h<=1,

    c_R/h <= |w_j| <= C_R/h,      j=1,2,3.        (PBO3.2)

The distant intermediate waypoint ensures the lower bounds. Thus no
needed impulse degenerates into a forbidden small mark for some
retained initial phase.

Choose disjoint time windows J_j centered at u_j of length a h r and
mark radius rho=a' r. Here a,a'>0 are fixed sufficiently small constants
depending on R. If exactly one jump with mark in B(w_j,rho) occurs in
J_j, for each j, the terminal velocity error from the mark perturbations
is at most 3rho. The terminal position error is at most

    sum_j |s_j-u_j||w_j| + sum_j(h-s_j)rho
        <= C_R a r + 3h rho.                       (PBO3.3)

Choose a,a' so that these errors are below r/4. They remain fixed as
r decreases.

## PBO4. A short-interval finite-rate tilt

Fix epsilon=kappa r with a small constant kappa>0. On the final
interval change only the compensator of marks |w|>epsilon. On J_j,
replace it by total integrated intensity one, with mark law the equal
mixture of the uniform distributions on

    B(w_j,rho),       B(-w_j,rho).

Set this new large-mark intensity to zero outside the three windows.
Conditional on F_(s_*), the prescribed intensity Q(u,w) is deterministic
and even. All its marks are larger than epsilon for small r_*.
It has total integral three and density bounded by

    Q(u,w) <= C_R h^(-1) r^(-d-1).                 (PBO4.1)

The original large-mark rate integrated over this interval is at most

    C B h epsilon^(-sigma)
       = C B eta kappa^(-sigma),                  (PBO4.2)

independent of r. The finite-rate likelihood with ratio
Q/[k|w|^(-d-sigma)] is a true conditional mean-one martingale. As in
CEG2, this follows directly from bounded-ratio exponential moments of
the original finite-rate count. Ratios may be zero off the windows;
only absolute continuity of the tilted law with respect to the old law
is used.

The compensated |w|<=epsilon martingale M^epsilon has no common jumps
with the likelihood. Under the tilt it retains its small-jump
compensator and obeys

    E_tilt sup_(u<=h)|M^epsilon_u|^2
        <= C B h epsilon^(2-sigma)
        = C B eta kappa^(2-sigma) r^2.             (PBO4.3)

The exact path decomposition is

    V_(s_*+u)=v_0+M^epsilon_u
                   +sum_(s_*<t<=s_*+u, |Delta V_t|>epsilon)Delta V_t.

Only bounded-annulus compensation is removed, and it is zero by
evenness. The new intensity is even as well. No hidden drift or
large-tail first moment enters the skeleton.

## PBO5. Fixed tilted success probability and polynomial transfer

Under the tilted conditional law the large-mark random measure has
deterministic compensator Q, hence its Poisson law. Let A be the event
of exactly one jump in each window, with the desired w_j sign, and no
other large jumps. Then

    P_tilt(A | F_(s_*)) = e^(-3)/8 =: p_0.         (PBO5.1)

Choose eta small enough in PBO4.3 that the conditional probability of
sup|M^epsilon|>=r/4 is at most p_0/2. No independence between this
martingale and A is required. On their successful intersection, velocity
error is less than r/2, and position error is at most r/4+h r/4<r/2,
after the harmless earlier margin choices. Thus the desired terminal
box has tilted conditional probability at least p_0/2.

On A exactly three likelihood jump factors occur. On the steering
balls, PBO3.2 and the stable lower bound give

    Q/[k|w|^(-d-sigma)]
        <= C h^(-(d+sigma+1)) r^(-d-1).

Using h=eta r^sigma, every factor is bounded by C r^(-q), where

    q=sigma(d+sigma+1)+d+1.

The exponential compensator factor is bounded independently of r by
PBO4.2. Hence the complete likelihood satisfies

    Z_h <= C r^(-3q)       on A.                   (PBO5.2)

For the successful event E subset A,

    p_0/2 <= E[Z_h 1_E | F_(s_*)]
           <= C r^(-3q) P(E | F_(s_*)).

This gives conditional original-law success at least c r^Q on G.
Integrating and using PBO2.2 proves PBO1.1.

This proof changes only a short final interval. Its expected original
large-mark count stays bounded there; the polynomial cost comes from
three rare, large steering marks and narrow mark/time windows. It does
not require any regularity of the original coefficient in state or
mark.

## PBO6. Quantitative input at the critical velocity-graph exponent

Let gamma=1/(1+sigma), and suppose g(t,.) is globally gamma-Holder with
constant H at a deterministic terminal time t. In CEG3 one may choose

    r(H)=c_0(1+H)^(-1/gamma),

with a fixed small c_0, so r+H r^gamma<1/2. PBO1 then gives, for every
0<h_0<t and every retained past,

    P(|e.V_t-g(t,X_t)| >= (1/2)h_0^(1/sigma)
                                      | F_(t-h_0))
         >= c(1+H)^(-Q/gamma).                    (PBO6.1)

This is a polynomial dependence on the critical Holder constant in the
conditional escape bound. CEG's terminal martingale-convergence argument
still yields zero graph mass. It does not provide a rate of terminal
martingale convergence, and PBO6.1 alone is not a uniform power estimate
for arbitrarily thin tubes at a fixed terminal time.

For subcritical or merely continuous graphs the normalized modulus may
deteriorate with h_0. A radius-dependent escape probability tending to
zero does not contradict martingale convergence on a positive-mass
event. No extension to arbitrary Borel graphs is inferred.

## Sources and exact remaining limitations

- CEG: scalar_critical_terminal_velocity_graph.md,
  ecf6e60e5fc904a227ada3495850d37162c718cf. The finite-rate tilt interface
  and endpoint graph argument were independently reconstructed in
  cutoff_audit_critical_terminal_velocity_graph.md.
- OCG: one_coordinate_geometric_steering_20261026.md,
  0d7cdbfeb77664d6d9e3ed111b870007e93ef84b.
- SLR: steering_likelihood_rates_20261026.md,
  d263c16848ce7fe5350c42a29ea1678e6433c9bc.
- SBR: short_ballistic_two_reset_polynomial_overlap_20261027a.md,
  5672a80f4172d8033d11d72914e686061793a2bf. Read in full in the final
  inheritance check.

OCG/SLR already obtain polynomial likelihood bounds for controlled
near-meeting records. SBR already supplies the short-flight / large
velocity-excursion principle: for a common additive baseline plus a
FINITE adaptive remainder of rate N, it suppresses that remainder only
for time O((1+N)^(-1)) and obtains polynomial exact phase overlap. The
present lemma does not claim that principle as new. It records a
different prescribed-terminal full-phase box lower bound in the ORIGINAL
law for arbitrary predictable full stable rows, with a direct
three-impulse proof and explicit exponent. No finite adaptive remainder
or common additive realization is assumed. Its successful paths are not
confined to a fixed local velocity cylinder. No arbitrary-set
minorization, spatial communication, phase absolute continuity, or
resolution of the unrestricted Holder problem is asserted.
