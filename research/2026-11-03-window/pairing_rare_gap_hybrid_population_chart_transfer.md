# Rare-gap hybrid populations have a small true source clock

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new auxiliary construction and chart-transfer theorem; audit requested.
This removes the order-N reset clock from FBP by retaining the full population
on tiny deterministic prefixes. It does not estimate the common remaining
macroscopic current favorably, nor identify it with the EWR copy current.

## HGT1. The actual near-identity law and the hybrid population

Use NIB's ONE original law P, its N-block conditioned law Q_N, and FBP's scalar
full-tail binary setting. The fixed original interval [a,b] is buffered by a
positive original age. Put

    ell=(b-a)/N,  nu=q/ell,  p=1-exp(-q),  c_N=p^N>=1/2.

The original deterministic uniform-ball channel is j=nu Gamma_r, with radius
r^sigma=lambda |B_1|ell/(2q), and j<=K/2. In each block [s_k,s_k+ell] let
tau_k be its FIRST actual channel event. Under Q_N it occurs by the right
edge almost surely. Before tau_k the residual row is K-j and the first-event
rate is

    r_k(t)=nu+kappa_k(t),
    kappa_k(t)=nu/[exp(nu(s_k+ell-t))-1].             (HGT1)

The full Q_N row is K plus its genuine extra source while unborn. Its total
expected EXTRA source mass is m_N=Nq exp(-q)/p, as in NIB. Original channel
events are never counted as extra events.

Choose 1<=L<q and a deterministic trim time in each block,

    d=ell L/q,  t_k=s_k+d.

Let H_t=1 throughout each prefix [s_k,t_k], and H_t=B_t=1_(tau_k<=t)
after that prefix. At t_k use the right convention: the still-unborn
population is deleted. It returns at its TRUE first source, subject to any
genuine individual fidelity death. Set H=1 outside [a,b]. Since B=1 at each
block's right edge, there is NO order-one reset at the next block boundary.

Let A_t=1_(t<theta) be the genuine fidelity-alive indicator, with immutable
label I retained. The full, missing, and hybrid ordinary phase populations
are respectively

    mu_t=E_QN[A_t delta_(Z_t)],
    m_t=E_QN[A_t(1-H_t)delta_(Z_t)],
    bar_mu_t=mu_t-m_t=E_QN[A_t H_t delta_(Z_t)].       (HGT2)

They are genuine same-law restrictions. The symbol m_t here is a phase
measure, not NIB's scalar total extra mass m_N. Every formula also holds
with the immutable mark I carried jointly. The conditional law and death
functional are unchanged.

At the trim time define the actual surviving incoming measure

    eta_k=E_QN[A_(t_k)1_(tau_k>t_k)delta_(Z_(t_k))].

A coincident genuine death is resolved first by the retained actual right
alive convention. It creates no fictitious missing initial mass.

## HGT2. Exact missing-population source, with small VARIATION

After t_k and before tau_k, the missing population runs with row K-j and is
killed at its first channel event, with predictable rate r_k=nu+kappa_k.
It is also killed by a genuine fidelity death strictly before that event.
Let D_res be the corresponding actual POSTdeath phase measure. A death at
the same first channel event is not counted a second time in D_res.

For the actual original-channel arrival operator write

    J_*m(dt,dx,dv')=nu dt int Gamma_r(d(v'-v))m_t(dx,dv).

This notation retains the original departure/arrival marks and the original
row; no new conditional kernel for the color is substituted. Relative to the
ORIGINAL full K, the exact missing-population equation is

    (partial_t+v partial_x-L_K^*)m=Q_m,
    Q_m=sum_k delta_(t_k)eta_k - J_*m - kappa m dt - D_res.
                                                               (HGT3)

To check the sign, its equation relative to K-j has killing -r_k m. Since
L_j^*m=J_*m-nu m, restoring K changes that source to
-r_k m-L_j^*m=-J_*m-kappa m. The first-event disappearance is a PREphase
kill for this missing law: it has no postevent population. Its effect on
the hybrid's actual POSTbirth is recorded explicitly below.

All terms after the initial trim measures in HGT3 are NONPOSITIVE phase
measures. The missing population is zero at the end of each block, because
its first event occurs by then or a genuine death has already occurred.
Taking total mass in its genuine killed-process balance gives

    ||J_*m||+||kappa m dt||+||D_res||=sum_k ||eta_k||.

Therefore

    |Q_m|([a,b] x phase)<=2 sum_k ||eta_k||.           (HGT4)

This is a TOTAL-VARIATION estimate, not merely weak signed cancellation.
It does not divide by a small survival probability or bound kappa itself.

NIB's exact unborn law gives

    ||eta_k||<=epsilon_N,
    epsilon_N=[exp(-L)-exp(-q)]/p<=exp(-L)/p,
    sup_t ||m_t||<=epsilon_N,
    tau_m:=int_a^b ||m_t||dt
                      <=(b-a)exp(-L)/(p q).          (HGT5)

The last bound integrates the true exponential survival after t_k. Thus
|Q_m|<=2N epsilon_N, while the whole missing ordinary spacetime mass is
even smaller.

## HGT3. All hybrid source marks and genuine deaths remain actual

Write the full alive law's phase source relative to K as

    Q_full=S_extra-D_full,

where S_extra is the exact signed extra-channel arrival-minus-departure
source and D_full is the genuine POSTdeath measure. Then

    Q_hyb=Q_full-Q_m                                (HGT6)

is the exact hybrid source. In particular

    |Q_hyb|<=|Q_full|+|Q_m|,
    |Q_full|<=2m_N+||D_full||.                       (HGT7)

For clarity, HGT6 can also be read in actual positive-source chronology.
On a late missing interval, the extra part of the full source is
kappa( Gamma_*m-m). Combining it with -Q_m gives

    kappa(Gamma_*m-m)+J_*m+kappa m
                         =(nu+kappa)Gamma_*m.

This is precisely the TRUE first-event POSTphase birth measure. A genuine
death caused by that same event cancels its actual nonsurviving postphase;
it is not assigned a prephase value or deleted. The hybrid source thus
consists of the full extra source on the early prefixes, the true surviving
late first-event POSTbirths, the rare trim deaths, and every genuine death
that occurs while the hybrid is active. Its variation satisfies HGT7.

If the original profile family has its usual genuine fidelity-death bound,
NIB's bounded whole-path density gives ||D_full||<=C/K. Hence

    |Q_full|+|Q_hyb|<=C[m_N+1/K+N epsilon_N].         (HGT8)

Without fidelity killing the 1/K term is absent. Sharp external endpoint
faces, if inserted by a localization, remain their actual faces and are not
called small by HGT8.

## HGT4. A single uniformly bounded clock for both corrected charts

The actual bounded-spatial-primitive identities prove MC1 for mu, m and
bar_mu: H has finite expected jump variation from HGT4, the underlying
full row remains, and Q_N's positive local transport is dominated by
c_N^(-1) times that of P. Thus no unproved flux-at-infinity condition is
being inferred merely from a local phase equation.

Choose ONE positive time measure beta that dominates, with the usual fixed
MC constants,

    dt + projection_time |Q_full| + projection_time |Q_m|.

It dominates the full and hybrid mass/arctan/compact-entropy sources. Its
total mass is bounded by

    C[1+m_N+1/K+N epsilon_N].                         (HGT9)

Use the SAME clock A(t)=t-s_0+C_0 beta((−infinity,t]) for both charts and the
same positive observation of all phase, original-generator, source and
current data. No dt/ell normalization is added N times. We are constructing
one global chart on a fixed physical interval.

Let F,C_psi be the full population's spatial CDFs and bar_F,bar_C_psi the
hybrid ones. Since their difference is the positive missing measure,

    |F-bar_F|<=epsilon_N,
    |C_psi-bar_C_psi|<=(pi/2)epsilon_N.               (HGT10)

The full/hybrid maps at every common positive observation are

    S_e=(A_e-C_psi,e, x+F_e),
    bar_S_e=(A_e-bar_C_psi,e, x+bar_F_e).

Positive observation preserves HGT10. The exact MC determinant/coercivity
argument therefore yields uniformly Lipschitz inverses G_e,bar_G_e and

    ||S_e-bar_S_e||_infty<=C epsilon_N,
    ||G_e-bar_G_e||_infty<=C epsilon_N.               (HGT11)

For the second inequality evaluate S_e at bar_G_e(y) and use the Lipschitz
bound of G_e. This proves uniform closeness; it does NOT infer a Lipschitz
transition between two forward charts. At source-time atoms both maps use
their common observed completion and retain the same physical marks.

Extend the two laws outside the retained interval by the same actual
endpoint convention. Their difference is zero there, so this comparison
creates no endpoint discrepancy.

## HGT5. Both-factor binary pressure difference is O(N epsilon_N)

Use the same genuine binary mixture, fixed fidelity K, and BCI/PAP's actual
pair algebra. The matrix and threshold vector for the hybrid are both
formed from bar_mu. Thus their product difference has the nonnegative pair
multiplier

    1-H_t H_t'.

On the early prefix this is zero. Later in the block it can be nonzero
only if at least one path was still unborn at t_k, an event measurable at
that deterministic trim time and of probability at most 2epsilon_N.

The conditional monotone-pressure potential after t_k is uniformly bounded;
the conditional opposite-original-color linear potential is bounded by C_K.
Before each first event the residual row K-j retains half the stable lower
floor and the original upper bound, and a pair has at most two such events
remaining in that block. Their marks are bounded uniformly as r shrinks.
These are exactly FBP2's checked varying-channel hypotheses.

Multiply those conditional estimates by the trim event and sum the N
blocks. On compact physical base and ORIGINAL threshold r strips, the exact
same-posterior pair formula yields

    limsup_e ||N_e h_i,e-bar_N_e bar_h_i,e||
                           <=C_(K,L) N epsilon_N.    (HGT12)

The same holds for the uncolored vector and the combination with any SAME
bounded physical receiver U(t,x,r). The threshold-straddling estimate is
MC13/STC1. No |H-H'||v-w| term is introduced: both matrix and current were
restricted together. This is still not a bound for N h_(H i) with N formed
from the full population alone.

The common time observation is removed after fixing the space observation,
as in BCI4. All pressure bounds are established before that diagonal.

## HGT6. Compare the whole physical numerators, then their image currents

Fix one common smooth physical localization, independent of N, on a compact
position/original-threshold strip. Retain all of its derivative faces and
the specified RHF gauge. LVM supplies some q_0>1 such that

    E_QN int |V|^q_0 1_(X in compact)dt<=C.

Since Q_N<=2P as a path measure, the same structural local estimate works
for every N. Holder on dt dQ_N and HGT5 gives

    ||j_m||_local<=C tau_m^(1-1/q_0),
    ||rho_m||<=tau_m.                                (HGT13)

RHF's exact local original-threshold bound int_(−L)^L Z_L<=C_L rho
gives vertical-current difference at most C_L tau_m. This uses the original
full K in both populations, with its actual joint marks, so positivity and
linearity in the population apply.

For the horizontal chart numerator use MC12 with the SAME A. The difference
of a=A'-G_psi between the two populations is the missing entropy source
G_psi,m; its total time domination is at most

    C[|Q_m|+tau_m]<=C[N epsilon_N+tau_m].             (HGT14)

The analogous mass-source difference is bounded by |Q_m|. Terms in which
the common clock multiplies the missing density cost at most epsilon_N
times the bounded total clock, by HGT5 at EVERY time and before completion.
Terms in which the source-clock difference multiplies the hybrid density
cost HGT14 times its mass bound. The single velocity-flux difference is
HGT13. The pressure matrix-product difference is exactly HGT12.

Consequently the ENTIRE two chart-push numerator measures, expressed on the
same physical base and original threshold, satisfy

    ||M_e-bar_M_e||_local
       <=C_(K,L)[N epsilon_N+tau_m^(1-1/q_0)] +o_e(1),
    M_e=(DS_e h_i,e,-Z_i,e),
    bar_M_e=(Dbar_S_e bar_h_i,e,-bar_Z_i,e).          (HGT15)

At fixed N the error goes to zero in the lawful common-observation order.
The constants include the fixed physical cutoff. Density terms tau_m and
epsilon_N are absorbed in the displayed bound for small parameters.

The numerator masses themselves are uniformly bounded at fixed K. The
global original P monotone/opposite-label clock bounds transfer to Q_N by
its bounded path likelihood; positive restriction gives the same bounds
for bar_mu. The clock, vertical, and local transport pieces were just paid.

Push M_e and bar_M_e through (S_e,Id_r) and (bar_S_e,Id_r). For a compact
bounded Lipschitz one-form omega, split its difference into the numerator
difference and the change of test location. HGT11 and HGT15 give

    |T_hat_i(omega)-bar_T_hat_i(omega)|
       <=C_K[N epsilon_N+tau_m^(1-1/q_0)+epsilon_N]
                                         ||omega||_(bounded-Lipschitz).
                                                               (HGT16)

This argument compares actual physical numerators and uniformly close map
values. It does not differentiate an inter-chart transition and therefore
does not assume the transfer excluded by WCO.

The complete physical boundary difference is at most C_L|Q_m| plus the
fixed cutoff-gradient times the physical current difference HGT13. Its two
image locations are uniformly close as well. Thus the same bounded-Lipschitz
comparison holds for the full pushed BOUNDARIES. Every trim death, late birth,
fidelity death and threshold-cutoff face is included.

## HGT7. What can be discarded from the tiny prefixes

The full hybrid equals the full Q_N population during a prefix of length d.
PAP/FBP2 applied on that deterministic prefix gives pressure mass at most
C_K d^gamma, gamma=beta sigma/(beta+sigma). Hence all N prefixes together
have pressure mass at most C_K N d^gamma.

Their total physical duration is N d=(b-a)L/q. LVM and RHF pay their ordinary
horizontal/vertical current masses by C[(L/q)^(1-1/q_0)+L/q]. In the common
chart, the original bounded-test dt clock has the same small duration cost.
The extra-source and hybrid-source clock contributions cost at most
C[m_N+N epsilon_N]. The genuine fidelity-death clock can still cost C/K;
it is not assumed absolutely continuous in physical time.

Thus, away from separately retained external endpoint faces, the hybrid
chart current's marked mass over these prefixes is bounded by

    C_K N(ell L/q)^gamma
       +C[(L/q)^(1-1/q_0)+L/q+m_N+N epsilon_N+1/K].    (HGT17)

Take L=2 log N and q=N^a_0 with a_0>1/gamma-1. Then all terms except the
explicit C/K vanish as N grows. The uncolored unkilled version has no such
death term. This shows that the hybrid chart current is concentrated on
actual post-first-source phases in the fixed-K/then-K sense.

This last statement is about CURRENT MASS with physical time retained as
a mark. Restricting a normal current sharply to the union of prefixes or
their complement creates order-N time faces. Those restricted boundaries
are NOT assigned small variation by HGT17. The globally defined hybrid
current, whose only switches are the rare trim gaps, is the normal object
used in HGT16. No arbitrary history subcurrent is extracted from an old
chart using HGT17 alone.

## HGT8. Original continuous-profile work and the remaining gain

At a fixed original continuous U, its source/receiver physical marks pass
through both inverse maps as in MC. Uniform inverse closeness HGT11 gives
the usual locally uniform comparison of U composed with the two inverses.
Equivalently keep U(t,x,r) as the SAME physical mark before both pushes.
HGT15, the full boundary comparison, and uniform continuity of a fixed
chart test and its derivative then imply convergence of the COMPLETE
intrinsic works

    div[(U composed with G)T_hat_i]
                       -(U composed with G)div T_hat_i

and their hybrid versions, against fixed C1 chart tests. For C2 tests the
test-location errors have the explicit O(epsilon_N) bound. Continuity of U
is enough; no derivative of U is invoked. Observation is removed first at
fixed original profile and parameters, with its true physical marks.

This is a transfer statement. The common limiting macroscopic pressure and
work need not be small or have a favorable sign. NIB separately transfers
the EWR whole copy current between P and Q_N, but HGT does not identify that
copy current with either chart current. Nor does concentration of chart
mass on post-source phases identify a positive Smirnov source cohort or
its original stochastic future. Those remain necessary additional steps.

The new result is narrower and exact: the raw-born construction's order-N
source VARIATION is avoidable by a rare-gap hybrid, with a common bounded
clock, uniformly close actual inverses, and a direct complete-current and
boundary comparison. It preserves every changed face instead of replacing
the source clock by a weak cancellation estimate.

## HGT9. The same argument reaches a fixed original-P chart

There is also a direct extension from the full Q_N chart to the ORIGINAL P
chart, rather than merely a physical-coordinate comparison. Retain exactly
the same genuine death functional and immutable labels on P and Q_N. Write
delta_N=1-c_N and R_N=dQ_N/dP. Then

    E_P|R_N-1|=2delta_N,  |R_N-1|<=3,
    sup_t ||mu_t^QN-mu_t^P||_var<=2delta_N,
    ||D_QN-D_P||_var<=2delta_N.                       (HGT18)

The last inequality holds because the actual one-death marked measure is
a positive path functional of mass at most one. The extra Q_N source has
variation at most 2m_N. Thus the phase-source difference, including its
actual POSTdeath marks, has variation at most C(m_N+delta_N).

Choose a FIXED original clock measure beta_0 containing a fixed multiple of
dt and twice the original death-time measure D_P. Since D_QN<=2D_P, it
dominates both populations' death contribution. For the three P, full Q_N,
and hybrid charts take the common clock

    beta_N=beta_0+C projection_time |S_extra^QN|
                         +C projection_time |Q_m|.  (HGT19)

Its difference from beta_0 has total mass at most C(m_N+N epsilon_N). All
three actual corrected charts satisfy MC with uniform inverse bounds.

Under this same clock their spatial CDFs/arctan CDFs differ uniformly by
C(delta_N+epsilon_N). The inverse argument in HGT11 applies verbatim. The
physical local flux difference between P and Q_N satisfies, by LVM and
Holder under the ORIGINAL path law,

    int E_P[|R_N-1||V_t|1_(X_t in compact)]dt
                       <=C delta_N^(1-1/q_0).         (HGT20)

The original-row RHF vertical difference costs C_L delta_N. NIB6 supplies
the exact binary pair-numerator difference
C_K delta_N log(e/delta_N), uniformly in the common observation. The clock
and cumulative-source differences are paid by HGT18 and m_N exactly as in
HGT14--15. Hence the complete P/Q_N numerator, boundary, map and inverse
comparison is bounded by

    C_K[delta_N log(e/delta_N)
                         +delta_N^(1-1/q_0)+m_N].     (HGT21)

Combine HGT21 with HGT16 to compare the hybrid normal current and its whole
boundary directly to those of P in this common clock. Every term tends to
zero when delta_N,m_N,N epsilon_N,tau_m tend to zero.

Finally remove the common clock perturbation on the P side. For the SAME P
population the map built with beta_N differs from its fixed beta_0 map only
in the first coordinate A_N-A_0, whose sup norm is at most
C(m_N+N epsilon_N). Its numerator difference is exactly the additional
clock measure times the threshold density, and therefore has mass at most
C_L(m_N+N epsilon_N). The physical boundary is unchanged. The same
uniform-inverse and test-location argument proves convergence to the FIXED
original-P chart and its current. No transition-map derivative is used.

This removes the old-chart transfer issue for this SPECIFIC near-identity
hybrid construction. It does not identify EWR's posterior copy-current
integrand with a physical chart product, control an arbitrary born-only
subcurrent, or give a favorable sign for the common limiting work.

## Frozen sources and provenance

- NIB, alternative_near_identity_block_conditioning_and_current_transfer.md,
  blob 04b48a7b0b0181166032b649127b8db50910bbad: exact whole-law likelihood,
  first-source hazard, extra-source mass and original-current transfer.
- FBP, alternative_fast_birth_pressure_transfer.md,
  blob b73614a415cce76b3b01c4bcaadf4e1e3fce1bce: exact both-factor restriction
  and prefix pressure argument, read completely.
- MC, ../2026-11-02-evening/root_measure_clock_bounded_moment_chart.md:
  blob ca74c551d2bc91ec3c3e46a48b05ecfc784914e8;
  complete cumulative-balance premise, common finite-measure clock, actual
  inverse, original RHF threshold current, physical pushback and completion.
- LVM, ../2026-11-02-evening/trace_actual_local_velocity_moments.md,
  blob 40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878: local q_0>1 occupation.
- PAP and BCI at their frozen versions in this window; STC1 for the exact
  original-r threshold-straddling bound.

The hybrid construction and its positive missing-source decomposition are
new here. The first-source selection and pair potentials are inherited
from the cited same-law results and are used only in their checked scope.
