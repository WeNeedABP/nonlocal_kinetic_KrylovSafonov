# Two admissible controls can segregate the same smooth prior on shrinking terminal slabs

Date: 3 November 2026. Author: `/root/communication`.
Status: complete auxiliary consequence of SRS/STS; independent audit requested.

## TSG1. Statement

Fix the SRS parameters `0<sigma<2`, T, `0<eta<1/4`, and a physical
small-jump cutoff epsilon. There are TWO actual common-state-field
kinetic laws P_+ and P_- with the SAME smooth compact full-phase
initial probability density, the SAME physical time interval, and
rows

    K_±(t,x,v,v+w)
      =[1+(a_±(t,x,v)-1)1_(|w|<=epsilon)] nu(w),
    |a_±-1|<=eta/2,                                      (TSG1)

such that their unconditioned normalized time-position occupations

    m_h^±(dt,dx)
      =h^(-1)1_(T-h<t<T) P_±(X_t mod 2pi in dx)dt

satisfy

    ||m_h^+-m_h^-||_TV ->1,
    (m_h^+ wedge m_h^-)(all)->0                          (TSG2)

as h decreases to zero. The two rows are individually common state
fields, but are NOT asserted equal to one another. Both laws are
actual and conservative, have the fixed full stable lower and upper
bounds, zero symmetric velocity drift, and no continuous martingale.

This refutes an occupation-overlap assertion formulated solely for
two arbitrary admissible predictable rows, even from the same smooth
prior, if the selected common time slab is allowed to shrink toward
a deterministic terminal time. It does NOT refute overlap for the
same original kernel/profile family.

## TSG2. Exact sign-paired construction

Use the SAME frequency sequence, stage calendar, smooth H, and initial
density of SRS, and replace its amplitude theta once by +theta and
once by -theta. The stage definitions become

    rho_±=P_z f_± ±theta H(z/Delta_n) f_± cos(k_n y),

    (a_±-1)rho_±
      =∓theta H L_r^(-1)L(f_± cos(k_n y))
       ∓theta Delta_n^(-1)H' L_r^(-1)(f_± cos(k_n y)).

Every estimate establishing positivity, coefficient bounds, stage
existence, and physical cutoff preservation in SRS uses absolute
theta. The same deterministic lower bounds on k_n and sufficiently
late starting index N therefore serve both constructions. Their
two Riesz products have factors `1+theta cos(k_n y)` and
`1-theta cos(k_n y)`, respectively.

For the finite average `F_n=n^(-1)sum_(j<=n)cos(k_j x)`, the active
frequency expectation is +theta/2 in the first law and -theta/2 in
the second, with the same variance bound `1/(2n)`. The identical
two-stage offset bound in STS transfers both assertions from the
outgoing coordinate to physical position.

Let E_+ be the fixed spacetime Borel set defined in STS13 using
`F_(j-2)>=theta/4` during physical stage j, and let E_- use
`F_(j-2)<=-theta/4`. These sets are disjoint. The STS proof gives

    m_h^+(E_+)->1,                m_h^-(E_-)->1.

It follows that `m_h^-(E_+)<=1-m_h^-(E_-)->0`, proving TSG2.
The same conclusion holds for every deterministic probability time
weight supported on `(T-h,T)`; no different clocks or conditioning
on a successful future event are used.

## TSG3. Stops, small perturbations, and exact limitations

For any delta>0, choose one sufficiently large finite genuine
spatial/velocity exit radius R for BOTH laws, using their common
uniform upper moment bound. Their live occupation measures then
have total masses at least `1-delta` and put asymptotically at least
`1-delta` mass on the disjoint E_+, E_-, respectively. Consequently
the common mass of the two live subprobability occupations is at
most `2delta+o(1)`. The original exit records are retained.

Each law separately has the SRS coupling to an additive reference
with residual velocity quadratic activity
`C eta T epsilon^(2-sigma)`. For sigma<1 its expected residual
velocity total variation is also at most
`C eta T epsilon^(1-sigma)`, directly by integrating |w| against
the positive residual row in SRS28. Neither small physical budget
prevents the normalized terminal-slab segregation.

The two laws start from the SAME phase prior. If an initial binary
label were attached to choose the sign, that label would deliberately
be independent of the initial state. It is therefore NOT initially
readable by an original continuous profile. No original-U martingale,
small receiving energy, or two-anchor sharp modulus is constructed.
The sign-dependent coefficients must not be silently identified with
a single common feedback row in a joint original-profile realization.

For the original SOT/GSL route, this proves that a closing lower
overlap cannot use only separate stable comparability and a common
physical clock. It must retain common-kernel information, original
profile fidelity, or another premise that excludes the two-control
construction. The unrestricted Holder target remains unresolved.

## Sources

SRS: `communication_small_residual_terminal_singularity.md`,
frozen blob `aa54c044fbf495b6b355afd07b5bd6f9cdceae55`.

STS: `communication_shrinking_slab_fixed_borel_obstruction.md`,
frozen blob `f6f6653f2020354beaf5f47b25826bc1ad040683`.
