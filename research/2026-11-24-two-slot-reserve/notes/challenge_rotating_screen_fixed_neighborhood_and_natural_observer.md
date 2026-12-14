# Fixed source neighborhoods and the natural observer version of the rotating-screen bound

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **RSE38**, version 1.
Status: written extension of RSH38; independent audit pending.

Source RSH38 is notes/challenge_rotating_screen_native_fidelity.md,
exact blob 05fec1305fd6a28c0be26d8963bd4a61f4a6e362.
Its independent audit is
notes/transfer_audit_rotating_screen_native_fidelity.md,
exact blob 5efe14b7cd92d2ae53567d49f08b1709e5d38785.
The source version is preserved unchanged.

## 1. Initial neighborhoods need not shrink with the final slab

Keep RSH's exact actual law, normalized directions l(u), native
source inequality, endpoint fields, true path-domain condition,
and entrance-plus-forcing budget B_native. Replace its initial
balls of radius rho/100 by the following FIXED boxes:

    E_r={|X|<=r_*, |Y-2|<=d_*/8},
    E_c={|X|<=r_*, |Y|<=r_*},

where r_*>0 is fixed and sufficiently small. Assume cohort0
has mass at least c_r w in E_r, and cohort1 has mass at least
c_c in E_c. Enlarge the fixed endpoint tangential collar R_*
once to contain all compact landing curves from E_c.
Take rho_* small compared with d_* and r_*.

Then all conclusions (11)--(14) of RSH38 remain valid:

    B_native>=c min[w, epsilon_k w^(1/(sigma+1))].     (1)

In particular for w=1/k, eta=pk and sigma<=1 the budget is
at least c/k, incompatible with H/k tending to infinity.

**Proof.** Condition first on the actual initial phase z.
For a rare initial phase in E_r, choose the sign of the forced
normal displacement AWAY from its initial offset Y-2. A jump
with normal displacement of magnitude in [4rho,5rho], plus
small noise at most rho/20, ends outside |Y-2|<=2rho.
Its endpoint remains within |Y-2|<=d_* for small rho because
the initial offset is at most d_*/8. The tangential coordinate
stays in the fixed R_* collar. The same stable mark intensity
rho^(-sigma), no-other-large-proposal event and conditional
small-martingale estimate from RSH therefore apply uniformly.

In the regime rho<=C_0 epsilon_k^(1/sigma), use the same sign
choice with the larger fixed-multiple scale
R_0=A_0 epsilon_k^(1/sigma). For small epsilon_k this still lies
inside the zero-color0 collar and outside the thin slab, yielding
the same c w lower bound.

For a common initial phase (X_0,Y_0) in E_c, center the forced
base-mark window at

    h=(2-Y_0)/l_2(u),

and give it width rho/(20|l_2(u)|). Since E_c is fixed and small,
the mark lies in a fixed nonzero annulus uniformly in z and u.
Its intensity is comparable to rho. Its deterministic endpoint
has Y-coordinate two and a tangential coordinate in a fixed
compact set; the conditional small noise places it in the actual
zero-color1 slab. This gives the same c epsilon_k rho loss.

The prescribed large-proposal sets are measurable functions of
the INITIAL point and normalized time. One conditions on the
initial point before fixing them, then applies the same exogenous
Poisson event and integrates over the initial cohort. No event
is chosen using future small-noise information. Thus the
independence and predictability argument in RSH is unchanged.
Optimizing the same two bounds proves (1).

## 2. Natural observer eta=p: a fixed fraction of the rare mass is lost

Now use the natural observer power eta=p, retaining all other
kinetic definitions. The physical velocity unit and normalized
jump activity become

    r_v=sqrt[A/(2(m+1))] tau_0^(1/sigma),
    epsilon_*=[2(m+1)/A]^beta,                        (2)

so epsilon_* is a fixed positive structural constant independent
of p,k,H. The normalized directions l(u) are the same as in RSH.

Under the same FIXED rare initial box E_r and the same final
zero-color0 collar, there is a structural c_*>0 such that

    B_native>=c_* w                                 (3)

for every 0<sigma<2 and every sufficiently small rho.
The common initial mass is not needed for this conclusion.

**Proof.** Pick a fixed normal displacement interval inside,
say, [d_*/3,d_*/2], with sign away from the initial Y-2.
Its deterministic endpoint lies in a strictly interior subregion
of the final zero-color0 collar. Because |l_2(u)| is bounded
above and below on I, the corresponding physical marks lie in
one fixed nonzero annulus and have a fixed positive stable
intensity. Their tangential landing set is compact and is included
in the declared R_* collar.

Let a_*>0 be a fixed noise margin smaller than all these distances
to the collar boundaries. Choose a SMALL fixed proposal cutoff
r_cut>0 below the forced mark annulus so that

    C epsilon_* r_cut^(2-sigma)<=a_*^2/4.

This is possible precisely because sigma<2. Conditional on the
large-proposal configuration, Doob's inequality then gives small
noise at most a_* with probability at least one half.

The probability of one prescribed base proposal and no other
proposal above r_cut is

    epsilon_* lambda J_*
         exp[-epsilon_* Lambda theta nu_sigma(|h|>=r_cut)]>0.

Every quantity here is fixed structurally. The exponential may
be small, but it does not depend on p,k,H or rho. For rho small
enough the event lies outside the rare slab and inside the actual
zero-color0 collar. Each rare initial phase therefore has a
uniform positive probability of ending with v_0=0. Integrating
its mass and invoking the original native source inequality gives
(3).

This argument does not require epsilon_* to be small and does
not use the epsilon_k ->0 limit from RSH Section 7. It uses a
fixed small proposal cutoff to control all remaining small noise.

## 3. Consequences and limitations

With w=1/k and a native budget O(1/H), (3) excludes the specified
persistent natural-observer slab whenever H/k tends to infinity,
at EVERY stable order sigma<2.

The fixed-box version strengthens the bridge from an evolving
cluster configuration to a genuine fidelity debit. It removes an
unnecessary requirement that the initial cohort mass concentrate
inside a box of width rho.

Neither extension derives the initial rare mass from a single
terminal snapshot. Neither excludes a newly created rare population,
a different final geometry, or a prior with other high-color supports
inside the declared zero collar. Those hypotheses must be checked
before applying the result to an actual candidate history.
The inequalities concern the original law and native fidelity;
they do not reinstate the unrestricted static comparisons refuted
by ZBS38.

