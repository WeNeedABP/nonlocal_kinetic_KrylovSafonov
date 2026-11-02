# Fresh-clock contraction under the actual whole-population reference

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact extension of FCE to the actual entropy perspective;
independent audit requested. It contracts additional clock information,
not the complete spatial entropy or the physical current.

## OWC1. The terminal whole weight preserves the B/REST structure

Use the actual fresh A/B/REST categorization of PRV/FCE. The A count
N_A has deterministic finite rate lambda_A, W_u=2^(-N_A(u)), and
G_u=2-W_u. Fix a terminal time t and write M=E G_t. On the original
path and category space introduce the OLD reference probability

    dQ=(G_t/M)dP.

Let H_u contain the original physical/control history and all revealed
A/B data through u. The original future A count has deterministic
Poisson increments in this filtration, so the density martingale is

    M_u^G=E_P[G_t|H_u]
         =2-exp[-lambda_A(t-u)/2]W_u,  u<=t.        (OWC1)

It jumps only at A events. In particular it has no continuous
martingale part and no common jump with a B or REST compensated test.
The martingale product formula, first after localization, shows that
every such compensated B or REST test remains a local martingale
under Q. Their actual predictable compensators are unchanged:

    B: J(dq,dw)du,  REST: r_u(w)dw du.

Thus the same domination j(w)<=c r_u(w) holds, with the SAME c.
The actual future B clock C on (s,t] is still Poisson and independent
of H_s under Q. No physical Markov assumption is used. A intensities
under Q may change; they are not used as unchanged intensities here.

The exact fresh-seed B-to-REST identity also survives directly. In
PRV's nonpredictable identity insert the factor G_t/M. The whole
physical path and A data, hence G_t, are invariant under the single
B-to-REST reclassification. Therefore

    E_Q sum_B F(deleted C)
       =E_Q sum_REST int [J(dq,dw)/(r_u(w)dw)]F(C).

This statement is on the same joint Campbell spaces as PRV. Together
with the preserved compensators it supplies both the incoming and
posthistory versions needed in FCE. No terminal weight is treated as
predictable merely because it is bounded.

Consequently FCE's proof applies under Q with its SAME strict constant
theta=c/(1+c): Poisson entropy inequality, exact reclassification,
and the posterior-martingale entropy remainder are all preserved.
This is a proof by those ingredients, not an assumption that an
arbitrary change of reference leaves a strong-data-processing constant
unchanged.

## OWC2. An independent current observation is an admissible initial label

Fix s<t. Let Y be any measurable function of H_s and independent
auxiliary seeds, including the independently resampled observation
clock and its Gaussian/Student noises from IOC/RDC. The tilt G_t
does not read these independent seeds, so their independence survives
under Q. Actual future C remains independent of (H_s,Y).

For every nonnegative bounded B/REST-invariant payoff A through t,
FCE and convexity give, Q-almost surely in Y,

    Ent_C(E_Q[A|Y,C])
       <=E_Q[Ent_C(E_Q[A|H_s,C])|Y]
       <=theta E_Q[Ent_Q(A|H_s)|Y]
       <=theta Ent_Q(A|Y).                          (OWC2)

Include the independent seeds in H_s in this formula when Y is not
measurable from physical history alone. Conditional on Y the clock
still has its unmodified Poisson law. A current observation built
from the SAME actual future C, or a physical endpoint after s when
using an earlier anchor, does not satisfy this premise.

## OWC3. The actual old/recent perspective is exactly the weighted entropy

Let Z_h(t) be the actual terminal discounted recent weight, with
0<=h Z_h(t)<=G_t, and put

    A=1+Z_h(t)/G_t,  1<=A<=1+1/h.

This payoff is invariant under B-to-REST relabeling. On the observed
space Y define the physical old/recent measures by

    m_Y(B)=E_P[G_t 1_(Y in B)],
    n_Y(B)=E_P[Z_h(t)1_(Y in B)],

and similarly retain (Y,C) for the labeled pair. These are exactly
the terminal-Doob population measures projected at current s, since
conditional expectation may first be taken on the current history.
Because Q was tilted by G_t,

    m_Y=M Q_Y,
    1+dn_Y/dm_Y=E_Q[A|Y],
    1+dn_(Y,C)/dm_(Y,C)=E_Q[A|Y,C].

The old reference clock is independent of Y. Set

    F_Y=H_psi(m_Y,n_Y),
    F_(Y,C)=H_psi(m_(Y,C),n_(Y,C)),
    F_path=E_P[G_t psi(Z_h(t)/G_t)].

The linear terms in psi(r)=(1+r)log(1+r)-r cancel in entropy
differences. Multiplying OWC2 by M and integrating Y therefore gives
the exact actual-perspective inequality

    0<=F_(Y,C)-F_Y
        <=theta [F_path-F_Y],                       (OWC3)

or F_(Y,C)<=theta F_path+(1-theta)F_Y. The fine and coarse measures
use the SAME actual law, same terminal weights and same observation;
only the actual future-clock label is removed. No covariance built
from C is inserted into the payoff or observation.

OWC3 does not imply F_(Y,C)<=theta F_path, and it does not contract
the C-independent entropy already present in F_Y. If the payoff is
H_s-measurable, the left side is zero even when F_Y is large.

## OWC4. The path entropy genuinely carries the rare-birth logarithm

The general upper bound is

    F_path(t)<=E Z_h(t) log(1+1/h),                  (OWC4)

because psi(r)<=r log(1+r). It cannot in general be replaced by an
h-uniform mass cost, even for a fully admissible actual law.

More precisely, suppose the fixed accepted finite-A source has
positive mass and a fixed remaining horizon delta_T>0. Its actual
birth weights are b_r=W_(r-)/2 at accepted A events. Choose a finite
K>=1 such that accepted births on {N_A(T)<=K} still have positive
expected count. Such K exists by monotone convergence from the
positive source mass and the almost surely finite total A count.
On this event b_r>=2^(-K-1). For every t in [r,r+h], h<delta_T,

    Z_h(t)>=2^(-K-1)e^(-1)/h,
    G_t<=2.

Hence, for all sufficiently small h, G_t psi(Z_h(t)/G_t) is at least
c_K h^(-1)log(1/h) whenever one of these birth intervals is active.
At most K such intervals overlap, so their union has length at least
h/K times their number. Integrating in t and then taking expectation
gives

    int_0^T F_path(t)dt>=c_source log(1/h)            (OWC5)

for some fixed c_source>0 and all small h. No anticipative quantity
is compensated in this argument; it is a pathwise interval bound
followed by expectation. Together with (OWC4) and the finite source
mass, this gives the order log(1/h) for the integrated path entropy
of every such nonzero fixed finite-A cohort.

Thus OWC3's right side contains a real rare-birth information budget.
The actual spatial recent entropy from the singular-source reduction
need only diverge without a specified rate; it cannot be substituted
for this path entropy by an unsupported comparison. Resampling the
observation clock and changing to the exact old reference make the
clock-contraction interface rigorous, but leave the signed physical
current and the complete coefficient-one entropy gate unresolved.
