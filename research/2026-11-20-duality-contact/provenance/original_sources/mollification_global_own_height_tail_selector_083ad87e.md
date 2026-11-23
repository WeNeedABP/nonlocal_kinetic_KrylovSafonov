# One global own-height inequality and an actual passive-tail feedback

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **GOT34**.
Status: exact one-sided global LP, causal finite-penalty feedback
construction, and a re-derived mean native own-height budget on that
law. The remaining scalar dual sign is open. No individual height
subsolution, arbitrary-stop source estimate, original W square-work
budget, or inverse-power birth estimate is imported onto this new law.

Complete sources read: PTS34
**1f42952965916a45d0d37cd245a8e80580bb04c9**; original ODP32
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and its audit; ZDH32
**5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78** and its audit;
QFF34; TQB34; TNF34 and its matching audit; and SWQ34
**3cdaf5671739f34a4c31858ff7b01737618599a9**. The new reason for
weakening ODP's equality is that the PASSIVE TQB/SWQ contradiction
needs an aggregate own-height fine bound and the true exit budget,
not both deterministic field source inequalities.

## 1. Exact global constraint and the resources it is intended to preserve

Keep the native classical fields, original comparison row and two
anchors. Write the globally nonnegative literal slacks as

    F_i=i+(1-2i)W_j+G_i+E_j=alpha H_i,
    F_i(0,z_i)<=2delta_j.                          (G1)

The ZBU barrier estimate holds for EVERY even row in
`ell=lambda/2 <=q<=U=Lambda+lambda/2`. In the live source box it
therefore gives, for `q=k_*+u` on the controlled annulus A,

    (T+L_q)F_i
       <=A_0 alpha+epsilon_j
                 +(1-2i)(1/2)int_A a(z,w)u(z,w)nu(dw),
    a(z,w)=delta_(0,w)^2 W_j(z).                   (G2)

The deterministic epsilon_j includes the original equation error,
classical exterior-annulus drift debt, and cutoff source debt. Those
are chosen to tend to zero first at fixed alpha, exactly as in ODP.
The symbol A_0 is a structural barrier constant, not a mark set.

Let `M_i(t)=Law(Z_t;I=i,t<tau_j)` be the ACTUAL LIVE labelled pair
under the law to be constructed, let M=M_0+M_1, and define

    r_i=dM_i/dM,       s=r_0-r_1=1-2r_1.           (G3)

For a candidate control at this physical time put

    A_M(u)=(1/2)int M(dz)int_A s(z)a(z,w)u(z,w)nu(dw).
                                                            (G4)

This is exactly the EXTRA drift of the ORIGINAL mean own W term,
after conditioning the immutable label on its actual live source.
Only the SINGLE inequality

    A_M(u)<=0                                      (G5)

is needed to keep that mean source from increasing. It is global in
the source state and physical mark at each time. It is weaker than
ODP's statewise equality and weaker than a statewise signed inequality.
The acceptance rule will still be a deterministic function of current
time and state once the live marginal flow is frozen; it does not
read the individual path's label.

All assertions below use this live pair when imposing G4. Replacing
it by the posterior of a different conservative population inside
the constraint would not preserve the stopped own-height budget.

## 2. The exact one-sided dual has one nonnegative scalar per time

Use the finite, cutoff/padded-tested tail coefficient c_M of PTS P5,
now formed from the live pair. Its source posterior is G3 and its
output tests are the actual common quadratic classifiers.

For the shrinking wedge, replace PTS's fixed age interval by the
declared deterministic interval `[e,H-zeta t]`, and set the objective
to zero after its closing time. Every bound below is dominated by
the fixed rectangle `[e,H]`. Thus the constructed objective can be
matched to SWQ exactly rather than optimized on a different age set.

Put

    J_M(u)=(1/2)int M(dz)int_A c_M(z,w)u(z,w)nu(dw),
    l=ell-k_*,       r_control=U-k_*.

The complete finite-stage constrained gain is

    D_M^+(c,a_s)=sup{J_M(u):
                       l<=u<=r_control, A_M(u)<=0},
    a_s(z,w)=s(z)a(z,w).

Its exact dual is

    D_M^+(c,a_s)
      =inf_(tau>=0)(1/2)int M(dz)int_A
          [r_control(c-tau a_s)_+
                             +(-l)(c-tau a_s)_-]nu(dw).     (G6)

This is the same elementary scalar support-function argument as ODP,
but the multiplier tau is nonnegative and independent of BOTH z and w.
If a_s is not zero in `L1(M nu)`, a control of the form
`u=-(lambda/2)sign(a_s)` is strictly feasible. The two-sided interval
margin makes the dual coercive as tau tends to infinity. At a
positive minimizer the tie-set interpolation gives A_M=0; at tau=0
the right-derivative condition gives an unconstrained maximizer with
A_M<=0. If a_s=0 a.e. the constraint is vacuous. This proves G6,
including the degenerate and atomic cases, without an abstract
source-state compactness assertion.

In particular,

    D_M^+(c,a_s)>=(lambda/4)inf_(tau>=0)
                                     int M int_A|c-tau a_s|nu. (G7)

Only a NONNEGATIVE GLOBAL multiple of a_s is undetected. For example
`c=tau_0 a_s`, tau_0>=0, gives gain zero; `c=-tau_0 a_s` with tau_0>0
generally gives a positive feasible gain. The previous arbitrary
state-dependent, two-sided parallel multiplier has not survived this
enlargement. This algebra alone does not determine the sign of the
uncontrolled reference current in the positive parallel case.

## 3. A smooth finite penalty avoids the discontinuous feasible-set map

The hard constraint changes with the source posterior s. We do NOT
claim the old equality-projection continuity proof covers that change.
Instead fix finite eta>0 and L_pen>0 and maximize

    J_M(u)-(eta/2)int M int_A r0(w)u^2 nu
                         -L_pen[A_M(u)]_+^2,
    l<=u<=r_control,      r0=min(|w|^2,1).          (G8)

The functional is strictly concave on the nonzero weighted Hilbert
space. Its canonical maximizing control is

    u_(M,tau)(z,w)
       =clip_[l,r_control] [(c_M(z,w)-tau s(z)a(z,w))/(2eta r0(w))],

    tau_M=2L_pen[A_M(u_(M,tau_M))]_+ >=0.         (G9)

For fixed M the function `B_M(tau)=A_M(u_(M,tau))` is continuous
and nonincreasing: the product `s a` times its clipped affine control
decreases with tau at each source and mark. Hence
`tau-2L_pen[B_M(tau)]_+` is strictly increasing with slope at least
one in the monotone-difference sense. It has one nonnegative zero.
This also gives a Borel definition at every time; zero-mass source
sets use the declared probability-vector convention.

Let C_tail denote a uniform upper bound for the positive linear
objective J_M on controls in the interval and source mass at most one.
PTS P7 gives, at the fixed finite ages and split,

    C_tail<=C kappa^(-sigma)int_e^H w_age(h)dh/h<infinity.   (G10)

Testing zero control in G8 yields

    J_M(u_M)>=0,
    [A_M(u_M)]_+<=sqrt(C_tail/L_pen),
    0<=tau_M<=2sqrt(C_tail L_pen).                 (G11)

More strongly, compare with ANY exactly feasible G5 control. Its
penalty is zero and its quadratic cost is at most
`C eta int r0 nu`, uniformly in the annulus. Thus the ACTUAL penalized
linear gain obeys

    J_M(u_M)>=D_M^+(c,a_s)-C eta int r0 nu.         (G12)

This inequality does not require taking a limit of maximizing controls.
Choose at stage j, for example,

    L_pen,j >= C_tail/(alpha eps_j^own)^2,
    eps_j^own ->0.                                (G13)

Then the extra global mean own drift is at most `alpha eps_j^own`
at EVERY physical time, while G12 retains the exact one-sided gain
up to the vanishing quadratic regularization. All parameters are
finite during the construction. A bounded limiting multiplier is
not asserted.

## 4. The global penalty still has a Lipschitz proposal map

This step is needed to realize G8 on its own law. At fixed output
cutoff/padding and positive ages, PTS proves the uniform output-test
Lipschitz bound and the source-posterior identity

    int N |r_i^M-r_i^N|
       <=||M_i-N_i||_TV+||M-N||_TV.                (G14)

The classical a is bounded on the finite source box and annulus;
r0 is bounded away from zero there. For a fixed
`0<=tau<=2sqrt(C_tail L_pen)`, clipping in G9 and G14 show

    |B_M(tau)-B_N(tau)|<=C_j||M-N||_TV.            (G15)

To see the carrier explicitly, the measure `s M` is exactly M_0-M_1.
Split this signed measure difference first, then integrate the
remaining control difference against N. Its dependence on c and s
is linear-Lipschitz before clipping, and G14 supplies the weighted
posterior estimate. No lower bound for an original density is used.

The monotonicity in G9 gives the exact root comparison

    |tau_M-tau_N|
       <=2L_pen |B_M(tau_N)-B_N(tau_N)|.          (G16)

Thus tau_M is Lipschitz at these finite parameters. Returning to G9
and using G14 once more yields

    int N(dz)int_A |q_M(z,w)-q_N(z,w)|nu(dw)
                                         <=C_j||M-N||_TV. (G17)

The constant may diverge as the declared regularizations are removed.
Only its finiteness at each stage is needed. This proof treats the
law-dependent constraint through its smooth global penalty; it does
not assume continuity of the hard sign constraint at s=0.

## 5. An actual killed positive-renewal law, with true exit records

Use the known constant-ell kinetic stable baseline killed at its
first exit from the declared source box. Its positive sub-Markov
propagator is denoted P^B; its transition measures are dominated by
those of the full constant baseline and have densities at positive
times. There is no rough-coefficient transition theorem here.

The proposal operator N(M) uses the nonnegative excess `q_M-ell`
on the finite annulus. A proposal landing outside the source box is
killed, with its TRUE receiving state and time recorded. As in PTS,
G17 gives an L1-Lipschitz nonlinear rate-measure map. With
`L0=Lambda nu(A)`, the live mild equation is

    M_i(t)=exp(-L0 t)P^B_(0,t) M_i(0)
      +int_0^t exp[-L0(t-s)]P^B_(s,t)
                               [N_i(M(s))+L0 M_i(s)]ds.    (G18)

The bracket is nonnegative and has mass at most L0 times its input
mass. Picard contraction on short intervals and iteration therefore
give one positive live flow with total mass at most one. As in PTS,
bounded measurable positive-time L1 flows allow the initial atoms
without assuming their total-variation continuity at zero.

Freeze this deterministic live flow. Its row is now a Borel function
of time, state and mark, common to both labels. Interlacing the
actual killed baseline and finite proposals gives the genuine stopped
process whose live marginal is G18. The literal crossing receiver is
known from that path construction; it is not replaced by a cemetery
value in the native field calculation.

One may also continue this frozen row conservatively after the first
exit, using the same predetermined exterior extension. The live part
remains G18. Such an extension does not retroactively replace the live
posterior in G4 by the conservative posterior.

## 6. Re-derived aggregate native source, and exactly its scope

Condition on the true live source state and the analysis label in
the stopped Dynkin formula. Summing G2 against the ACTUAL M_i and
using G4 and G11 gives

    sum_i int M_i(t,dz)(T+L_q)F_i(t,z)
       <=A_0 alpha+epsilon_j+alpha eps_j^own.      (G19)

Consequently, for every DETERMINISTIC t in the native horizon,

    E F_I(t wedge tau_j,Z_(t wedge tau_j))
       <=2delta_j+(A_0 alpha+epsilon_j+alpha eps_j^own)t. (G20)

At a fixed classical source box this stopped Dynkin calculation is
integrable directly: sender derivatives are bounded on the box and
the true large receiver values have subcritical growth controlled by
the original upper stable row. Thus one need not apply the global
constraint to a different, additionally localized posterior. The
usual subcritical cutoff limit retains the literal exit value.

Taking j first at each fixed alpha gives the SAME deterministic-time
own-height estimate needed in QFF:

    limsup_j E H_I(t wedge tau_j,Z_(t wedge tau_j))<=A_0 t. (G21)

This is an aggregate estimate on this new law, proved from its own
constraint. It is not a pointwise inequality for either H_i. It is
not an estimate at arbitrary extra stopping times or conditional
future cohorts. In particular ODP's full W square-work and the
individual inverse-power birth ledger have NOT been re-established
by G19--21. They cannot be imported without another proof.

The actual upper row remains U, so the original growing-box exit
probability tends to zero j-first. The native global pair barrier is
deterministic and unchanged. Markov's inequality using G21 therefore
gives QFF's low-own-height core estimate on the live pair; every
observer tail and true exit is still counted. This supplies the
weighted fine face on the SAME new law. Initial anchor masses and
the positive initial observation in SWQ are unchanged.

The clipped-W physical classifier is also still accurate at
deterministic times: the literal identity G1, `G_i>=-c0 alpha` and
`E_j>=0` imply

    |I-clip_[0,1]W_j|<=F_I+c0 alpha

on live states. This yields O(alpha) mean classifier error, plus
the true exited mass on a conservative continuation. It does not
by itself bound the quadratic variation of W_j.

## 7. Exact exit payment in the passive quadratic ledger

For the live pair the forward equation contains its actual exit
sink. At positive observer age this is a finite L1 source measure.
The quadratic first variations lie in [0,1], and the quadratic
overlap is globally one-Lipschitz in the sum total-variation norm.
Thus the entire observed loss caused by removing an exited
subpopulation is at most its removed mass, including an atom in
the exit-time distribution. In a rectangle or SWQ wedge its total
debit is at most

    [int_e^H w_age(h)dh] P(tau_j<=T)
       <=[H/(1-delta)]P(tau_j<=T),   delta<1.      (G22)

The regularized forward equation is L1 absolutely continuous in the
flight frame away from this finite sink, by TNF N5--7. The ordinary
chain rule there and the Lipschitz bounded-variation bound at the
sink prove the TQB/SWQ inequality with G22 retained. No exact
linearization at a possible macroscopic removal atom is required.

Alternatively, at fixed positive ages the conservative and live
tail actions differ by a quantity tending to zero with the exit
probability. To justify that version uniformly, first use uniform
upper-row tightness and finite tail rate to remove remote outputs;
on each remaining output compact, each live cohort has a fixed
positive mass in a source compact for large j, so positivity of K_h
gives a uniform observed-density lower bound. The posterior tests
are then Lipschitz under the live/conservative total-variation error.
This is a finite-age uniform argument, not a reverse data-processing
claim.

## 8. What the new global selector actually leaves

The exact gain G6/G12 belongs to the newly constructed live law and
its own declared tail objective. The original-k_* comparison is on
that SAME law and its same output tests. All output padding, control
annulus, penalty tolerances and true exit errors are removed first
at fixed alpha and positive ages. No convergence of the actual laws
or of their multipliers is presumed.

After TQB's inner absorption and SWQ's faces, the scalar obstruction
is now a NONNEGATIVE tau(t) multiplying `s(z)delta^2 W_j(z,w)`
globally in source and mark. This is a strictly more restrictive
parallel class than PTS's arbitrary tau(t,z)delta^2W_j. It is a
new concrete dual route, but no lower sign for its surviving
reference current is supplied here. Positivity of a regression
square, a sign guess near an own minimum, or an unproved bounded
multiplier cannot replace that last argument.
