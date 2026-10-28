# What near-identity ballistic quadratic retention accumulates into

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: exact iteration of the BQP short-window inequality and identification
of its terminal-conditioning boundary. This is not an impossibility theorem
for every use of BQP, nor a solution of the all-time label problem.

Inputs read in full: `reset_trace_ballistic_weight_quadratic_production.md`
(BQP), `label_rigidity_conditional_parent_renewal.md` (PCR), and the underlying
`natural_scale_weighted_covariance_coercivity.md` (NVC). Use BQP's bounded-jump
actual-law setting, W(v)=(1+|v|^2)^(-m), m>=1, and an integrable positive
polynomial spatial kernel phi_r. The short-window form holds in every dimension
and order, with the tail exponent p>d. Its conditional null sets may be chosen
simultaneously in the observation center and quadratic direction, by bounded
conditional domination and a countable continuity argument.

## BIB1. Predictable recentering gives a genuine exp(-CT) accumulation

Fix r>0 and a deterministic partition 0=t_0<...<t_N=T with every step
Delta_j<=r. Let Y_0 be any finite F_0-measurable spatial center, and define

    Y_(j+1)=Y_j+Delta_j V_(t_j),
    G_j=W(V_(t_j))phi_r(Y_j-X_(t_j)),
    a(v)=(1,v)^T,       E_vel=diag(0,I_d).

The center Y_(j+1) is measurable at the parent time. Applying the simultaneous
conditional BQP inequality with that center makes its parent ballistic weight
exactly G_j. Thus

    E[G_(j+1)a(V_(t_(j+1)))a(V_(t_(j+1)))^T |F_(t_j)]
       >=exp(-C Delta_j)G_j
                         [a(V_(t_j))a(V_(t_j))^T+c Delta_j E_vel],

    exp(-C Delta_j)G_j
       <=E[G_(j+1)|F_(t_j)]<=exp(C Delta_j)G_j.           (BIB1.1)

All displayed weighted matrices are bounded for fixed r, so tower and Loewner
order are legitimate without velocity moments. Induction gives

    E[G_N a(V_T)a(V_T)^T|F_0]
       >=exp(-CT)G_0[a(V_0)a(V_0)^T+cT E_vel],

    exp(-CT)G_0<=E[G_N|F_0]<=exp(CT)G_0.                 (BIB1.2)

Indeed the j-th injection has factor exp[-C(T-t_j)] times
E[G_j|F_0]>=exp(-Ct_j)G_0. Summing the Delta_j gives T. Hence the
near-identity constants really DO accumulate without a cost exploding like
exp(-CT/r). This part of the proposed strategy is valid.

## BIB2. Its limiting observation is an initial-position weight

Because V is cadlag, its left Riemann sums converge pathwise to its time
integral on every finite interval. As the mesh tends to zero,

    Y_N ->Y_0+int_0^T V_s ds=Y_0+X_T-X_0,
    Y_N-X_T ->Y_0-X_0.                                  (BIB2.1)

Consequently

    G_N a(V_T)a(V_T)^T
      ->W(V_T)phi_r(Y_0-X_0)a(V_T)a(V_T)^T.              (BIB2.2)

The weighted quadratic matrix is dominated by a deterministic constant times
r^(-d), since W(v)(1+|v|^2) is bounded. Conditional dominated convergence
passes (BIB1.2) to

    phi_r(Y_0-X_0) E[W(V_T)a(V_T)a(V_T)^T|F_0]
       >=exp(-CT)W(V_0)phi_r(Y_0-X_0)
                                  [a(V_0)a(V_0)^T+cT E_vel].

The factor phi_r(Y_0-X_0)>0 is F_0-measurable and cancels. Thus the final
result is exactly

    E[W(V_T)a(V_T)a(V_T)^T|F_0]
       >=exp(-CT)W(V_0)[a(V_0)a(V_0)^T+cT E_vel],         (BIB2.3)

with the analogous weighted mass bounds. It is a useful conditional velocity
moment estimate, but it is not coercivity after observing a fixed X_T+rG.
The observation radius and spatial center have disappeared from the limit.

If Y_0=X_0, the centers themselves converge to X_T, but G_N then converges
to the constant spatial factor phi_r(0) times W(V_T). This choice does not
restore final spatial localization.

## BIB3. Where a terminal spatial restriction would enter

The tempting next step is to condition (BIB1.2) or (BIB2.3) on X_T, or to
multiply it by an arbitrary terminal spatial test before expectation. That
is not justified by conditional Loewner order with respect to F_0. In general,
E[A|F_0]>=E[B|F_0] does not imply
E[1_E A|F_0]>=E[1_E B|F_0] for a terminal event E.

Such a terminal tilt is precisely the posterior operation whose fresh
variance must be controlled. BQP does control it for ONE final spatial weight,
but then the backward ballistic horizon is the remaining time T-t_j. Iterating
that deterministic-center family uses its interpolating constants, not the
short-window constants at every stage. Their total deterministic debit is

    C int_0^T [1+(h/r)^sigma]dh
       =C[T+T^(sigma+1)/((sigma+1)r^sigma)]

in the one-dimensional 1<p<sigma regime, or the analogous p-power debit in
BQP6. This diverges as r tends to zero. Splitting the physical interval into
smaller pieces does not reset the remaining backward horizon.

Equivalently, at fixed deterministic center y the parent weight is
W(V_s)phi_r(y-X_s-Delta V_s), not W(V_s)phi_r(y-X_s). Replacing one by the
other changes the observation. Allowing the center to follow the known parent
velocity removes that discrepancy only by producing the path-following
observation in BIB2.

## BIB4. Exact all-time spatial visibility does not license that restriction

Let I be a conserved initial tag with I=chi(t,X_t) for dt tensor P-almost
every point. It is F_0-measurable, so every inequality above may be multiplied
by 1_(I=i) and accumulated separately for either tag. This adds no conditional
spatial coercivity: the limiting estimate is still (BIB2.3) within each initial
tag branch. The exact label identity does not turn a terminal spatial event
into an initial measurable event.

At times where the identity holds, a terminal event {X_t in B} is contained
in one tag branch only if B has the corresponding deterministic label. Even
then it is generally a proper terminal subset of that branch; the initial
tag inequality cannot be restricted to it. At an arbitrary deterministic
terminal time the dt-almost-everywhere label statement also needs its usual
choice of a good time; this issue is separate from the invalid restriction.

Thus predictable recentering proves a real accumulation theorem, but it
retains initial rather than final spatial localization. The required new
step is a signed or localized identity that controls the terminal posterior
restriction while using the exact all-time label. Neither replacing the
conditional matrix by its unconditional average nor asserting generic entropy
monotonicity supplies this step. PCR's KES example already rules out the latter
for arbitrary conserved tags. This note leaves open a genuinely label-specific
use of the retained parent material-derivative square.
