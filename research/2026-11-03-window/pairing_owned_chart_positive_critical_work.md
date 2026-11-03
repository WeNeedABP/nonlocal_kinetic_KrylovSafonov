# Positive inactive and critical-time entropy work in the actual owned chart

Date: 2026-11-03. Author: `/root/intrinsic_pairing`.
Status: new auxiliary whole-graph current estimate; independent audit
requested. It pays positive compact-entropy work on the inactive and
critical-time branch after multiplication by h. It does not identify a
geometric cohort with an original stochastic descendant or bound its
birth mass by its entropy work.

This is a statement about a NORMAL current and its Lipschitz potentials
in the SAME owned chart. It is distinct from SAC's fixed physical-test
negative norm and does not insert a chart pullback into SAC.

## PCW1. Exact inherited population, chart, and whole-graph premise

Use precisely FPE/FAT's scalar bounded-jump actual law on a fixed horizon,
with its genuine finite bounded source of rate lambda, zero initial age,
and ordinary whole graph

    mu(dt,dx,dv)=dt M_t(dx)delta_(u(t,x))(dv).

The local stable lower floor is global in state/history on a fixed
small-mark ball; the full upper stable bound and the pure-jump even
convention remain in force. The initial phase and the fixed bounded
jump size have the moment scope already used in FPE/OCC. Write

    c=1/h, a_h=E[T_h|Z],
    B_h=1+psi(a_h), psi(a)=(1+a)log(1+a)-a,
    L_c=1+log(1+lambda+c).

Choose the fixed NONNEGATIVE compact physical and velocity cutoffs of
FSC/TCM/OCC. The physical time support lies strictly inside a fixed
positive-time buffer. The active phase population is

    nu_h=zeta(t,x)chi_R(v) B_h mu,

with zeta,chi_R between zero and one and active velocities |v|<=R.
Use the two fixed exterior cemetery velocities +/-M, M>R, and the
actual finite entropy-source clock of OCC. The chart is its own
completed convex chart, constructed at fixed h. Its inverse is
G_h=(tau_h,xi_h).

Let T_h be the limiting ACTIVE original-threshold current on a fixed
threshold strip [-L,L], with all genuine source and cutoff faces.
Let c_eta,h be the corresponding compact entropy potential, for
eta in C_c^2(R), eta>=0, eta(+M)=eta(-M)=0. OCC gives normality,
horizontal base absolute continuity, and the intrinsic work measure

    W_eta,h=div(c_eta,h T_h)-c_eta,h div T_h.

OIW identifies the active chart phase as

    m_h(y)dy delta_(u(G_h(y)))(dv), 0<=m_h<=1,
    partial_1 tau_h>=m_h,
    d tau_h(T_h)=m_h 1_(u(G_h)<r)dy dr.              (PCW1)

No value of u(G_h) is assigned where m_h=0. All these statements are
at fixed h and on the same synchronized observation/completion.

## PCW2. The only singular compact-entropy source has a favorable sign

The active entropy source from OCC19 is

    s_eta,h
      =zeta integral L_K(chi_R eta)d(B_h mu)
       +zeta integral chi_R eta dQ_h
       +integral chi_R eta(partial_t zeta+v partial_x zeta)d(B_h mu),

where Q_h is the actual FPE phase source. Since eta vanishes at both
cemetery velocities, the cemetery source terms OCC20 vanish exactly
for THIS entropy. Cemeteries remain in the chart and the current.

Split time projections into their Lebesgue absolutely continuous and
singular parts. The generator and smooth-cutoff terms above have
absolutely continuous time projections. FPE's ordinary decay term has
the same property. Both actual source terms are absolutely continuous
in time as well: their PREtrace is predictable, their receiving trace
is FAT's genuine Borel gamma_h on the POSTsource measure, and the
source has a deterministic dt compensator. Nonnegativity and fixed-h
integrability justify the compensation. No arbitrary ordinary phase
value is evaluated at an event.

Consequently the singular-time part is exactly

    s_eta,h^sing
       =-timeposproj[zeta chi_R eta (R_non,h)^sing].  (PCW2)

Here the singular part is taken with respect to PHYSICAL time, and
the true receiving phase of R_non is retained. All factors multiplying
this positive remainder are nonnegative. Thus s_eta,h^sing<=0 as a
measure. Its cumulative source is likewise nonpositive:

    G_eta,h^sing(dt,x)=s_eta,h^sing(dt,(-infinity,x])<=0.

This sign is specific to the actual FPE source and eta>=0. It would
not follow for an arbitrary signed phase source or arbitrary entropy.

## PCW3. A source-work decomposition on one lawful observation sequence

At every common positive observation, OCC16 gives exactly

    W_eta,h,n
       =[G_eta,h,n rho_nu,h,n,<r]/J_h,n
           +P_eta,h,n,                              (PCW3)

where the pair term is

    P_eta,h,n=integral Omega_eta,r(v,w)dLambda_aa,h,n,
    Omega_eta,r(v,w)
      =[eta(v)1_(w<r)-eta(w)1_(v<r)]/(w-v).

Both endpoints belong to the SAME active population. Its integrated
threshold bound is

    integral_(|r|<=L)|P_eta,h,n|dr
           <=C_(eta,R,L) pi_active,h,n/J_h,n,
    pi_active=(1/2)integral (v-w)^2nu(dv)nu(dw).      (PCW4)

The active-cemetery work is identically zero because eta(+/-M)=0;
it is not dropped from the normal-current construction.

Decompose the source term of (PCW3) into A_h,n, from the time-AC source,
and S_h,n, from the singular source. At FIXED h each has uniformly finite
mass on the retained chart sets. Indeed the cumulative source is bounded
by a finite positive time measure, and
`sup_t mass(nu_h,t)<=C L_c` by LAC. Its product with the active density
has total mass bounded by this finite supremum times that clock mass.
The singular term satisfies S_h,n<=0 before any limit.

Use one common subsequence for the current, all source/boundary fields,
the potentials, and these three finite work pieces. Their sum is the
unique intrinsic work W_eta,h from OCC12. Thus, as signed measures,

    W_eta,h=A_h+S_h+P_h,       S_h<=0,              (PCW5)
    |P_h|(all retained chart x threshold)
       <=C_(eta,R,L) liminf_n integral pi_active,h,n dt dx.

The last inequality uses lower semicontinuity of variation. A further
subsequence may be chosen to realize a finite liminf. No separately
identified pointwise product of weak source fields is assumed.

## PCW4. The time-AC work is absolutely continuous with the actual time flux

This step is a measure comparison in the chart. It does NOT infer
source-clock nullity from a physical dt-null set.

Let g_h(t)dt dominate the time projection of |s_eta,h^ac|, so g_h is
integrable at this fixed h. For A>0 multiply this AC source by

    b_A(t)=min(1,A/g_h(t)),

with the evident value at g_h=0. Its cumulative source G^A satisfies
`|G^A(t,x)|<=A`. The remaining cumulative source is bounded by
`g_h(t)1_(g_h(t)>A)`. Perform the SAME positive observation on this split.

Writing

    theta_h,n=rho_nu,h,n,<r/J_h,n dy dr,

the bounded piece of its work obeys

    |A_h,n^A|<=A theta_h,n.

OIW's actual joint phase and time-flux identity gives

    theta_h,n -> theta_h
             :=m_h(y)1_(u(G_h(y))<r)dy dr.          (PCW6)

Its bounded piece therefore has every weak limit dominated by A theta_h.
For the tail, integrate in original physical coordinates, where the
Jacobian cancels. Positive observation preserves the timewise active
mass bound. Hence, uniformly in observation,

    |A_h,n-A_h,n^A|
       <=2L [sup_t mass(nu_h,t)]
                      integral_(g_h>A) g_h(t)dt.    (PCW7)

The right side tends to zero as A increases, at fixed h. A countable
truncation diagonal proves

    A_h << theta_h.                                (PCW8)

In particular A_h gives zero mass to {m_h=0}, hence to the critical set
`Z_tau,h={grad tau_h=0}`. It also vanishes on the positive-density
inactive region u(G_h)>r. This conclusion retains the actual completed
source fibers; it has not evaluated a singular source at a chosen
physical-time representative.

The order is essential: FIRST fix h, perform this source-density
truncation and common observation/completion argument, and only then
send h to zero. No uniform h truncation threshold is needed or claimed.

## PCW5. Bounded-jump compatibility of the APT pressure input

APT was written for full stable tails. Its proof uses the full lower
floor only for the original positive-age concentration input. FTC
supplies exactly that input for the present bounded-jump law with a
global-in-state small-mark floor: attach an independent finite-rate
stable tail as an AUXILIARY proof device, and restrict to no added jump.
This gives a MULTIPLICATIVE comparison with PTC, not an additive error.
The actual FPE population and source retain their unchanged bounded-jump
row throughout.

All other APT inputs survive directly. Its bounded arctan pressure test
uses only the even upper row and at most four actual distinguished source
events for a pair. Its source-conditioned velocity moments are at least
as strong here; its finite factorial source-cohort decomposition uses the
same deterministic original source clock. It does not use the opposite-
color linear crossing count or a full-tail lower bound in these steps.

Thus on each buffered slab of length h, for

    bar_nu_h=(1+psi(a_h))mu/L_c,

APT gives

    limsup_(observation->0) integral_s^(s+h) int
       g_e(X-X')(v-w)(arctan v-arctan w)
                       dbar_nu_h dbar_nu_h dt
         <=C[h log(1/h)]^gamma,                    (PCW9)
    gamma=beta p/(beta+p)>0,
    0<p<min(1,sigma), for example p=sigma/2.

Here beta is the buffered FTC/PTC exponent. Constants depend on the
fixed lower-floor radius, source, buffer and horizon, not on h.

For Gaussian observation, the compact-support encounter proof in APT
is extended by splitting g_e into its part on |D|<=A e and its Gaussian
tail. The conditional bounded-test pressure potential pays the latter
by its probability mass. Send e to zero first at fixed A, then A to
infinity. This gives the same estimate for OCC's Gaussian observation.

The OCC completion can be taken on this same lawful diagonal. At fixed
positive spatial width, the active densities and bounded velocity moments
are bounded in x and integrable in time; their time convolutions and
quadratic products converge in L1 when time observation is removed.
Then choose the common spatial/time diagonal. No estimate for unrelated
cross-time pairs is used.

## PCW6. The raw pair work is o(1/h) on a macroscopic buffered horizon

The fixed nonnegative cutoffs only decrease positive pair pressure.
For two active velocities in [-R,R],

    (v-w)^2<=(1+R^2)(v-w)(arctan v-arctan w).

Restoring the RAW population B_h mu introduces exactly L_c^2 in its
quadratic pressure. Partition the fixed buffered horizon into O(1/h)
slabs. Applying (PCW9) on each slab, then retaining the normalization h,
gives

    h limsup_n integral pi_active,h,n dt dx
       <=C_R L_c^2[h log(1/h)]^gamma ->0.            (PCW10)

The bounded final partial slab is covered by an adjacent full buffered
slab. This is not the invalid unnormalized sum of h^gamma. The factor h
is part of the asserted current estimate. The logarithmic factor is
explicit and is dominated by the positive power of h.

The genuine singular source-clock term need not have a small mass.
It remains in S_h with its favorable NONPOSITIVE sign. No estimate
of it by a physical dt-nullity argument has been used.

## PCW7. Positive inactive/critical work, including normal positive cohorts

Fix k and eta>=0 supported below k, with r>=k in the retained threshold
strip. Define the inactive region by

    I_h,k={m_h>0, u(G_h)>r>=k}
                         union {m_h=0, r>=k}.

OIW11 gives W_eta,h=0 on the first set. OIW13 gives zero work on the
part of the second set where |grad tau_h|>0. On its remaining critical
part, (PCW8) gives A_h=0 and (PCW5) gives S_h<=0. Consequently

    (W_eta,h)^+(I_h,k)
       <=|P_h|(all retained chart x threshold).

Together with (PCW10),

    h (W_eta,h)^+(I_h,k)
       <=C_(eta,R,L) L_c^2[h log(1/h)]^gamma ->0.   (PCW11)

This is a chart-level positive-work estimate, including the critical
physical-time set. It does not assert that all critical work is zero:
the actual singular reverse remainder can contribute NEGATIVE work.

Let T_h,f be any already constructed MASS-ADDITIVE positive normal
subcurrent of this same T_h, for example a geometric boundary-driven
cohort supplied by MBC. Then T_h,f=theta_h T_h with 0<=theta_h<=1
at current-almost every point. The intrinsic Lipschitz product rule
gives W_eta,h,f=theta_h W_eta,h and hence

    h (W_eta,h,f)^+(I_h,k)
       <=C_(eta,R,L) L_c^2[h log(1/h)]^gamma.        (PCW12)

This conclusion uses domination of the WHOLE intrinsic work measure.
It does not multiply a separately limiting pair kernel by an arbitrary
history flag or identify that kernel with a source-conditioned actual
path pair. IMS's obstruction to a generic subcurrent lift is respected:
the subcurrent must already exist in this very owned chart.

## PCW8. What is paid and the remaining activation obligation

The previous OIW inactive-work ledger had two possible critical-time
mechanisms: source-clock work and lower--lower pair work. The time-AC
source component now vanishes there by actual measure domination; the
singular component is nonpositive by the genuine FPE phase remainder;
and the positive pair component is o(1/h) by (PCW10).

This does NOT yet bound the surviving birth mass in MBC25--26. A cohort
can enter the ordinary active region `u<r`, and its start on the inactive
side does not by itself force a fixed positive compact-entropy increment
before that entry. The graph is merely Borel, and no quantitative
activation-distance or source-to-active-trace inequality has been proved.
The actual negative remainder and every threshold/endpoint cutoff face
remain in the complete balance.

Thus a closing argument must still prove a lower bound relating the
surviving actual birth measure to the positive work just controlled, or
identify a compatible actual source/active pair trace which supplies it.
No favorable sign for arbitrary whole-chart work, no identification with
EWR, and no unrestricted target resolution are claimed.

## Exact sources and novelty

- OCC: `../2026-11-02-evening/entropy_owned_chart_compact_entropy_calculus.md`,
  `5697a2620905ca513212dd908f0ba104edf18ed5`, read completely.
- OIW: `../2026-11-02-evening/trace_owned_chart_inactive_entropy_work.md`,
  `bdd85471c4300dd2c8ba67adf9dfc1a0182111c6`, read completely.
- FPE: `../2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
  `2e4c173f72fdad9b71a21afb867c032fc7fa156b`.
- FAT: `../2026-11-02-evening/entropy_full_row_age_trace_and_coin_assembly.md`,
  `e1c476a9eeac57fc19e5a1d3fb5bf6602db074e2`, read completely.
- LAC: `../2026-11-02-evening/entropy_logarithmic_age_source_and_chart_budget.md`,
  `e66b02c47e844a23d47258155a76a595dac243a4`.
- FTC: `../2026-11-02-window/current_small_mark_completion_concentration.md`,
  `d15b87dee21c3c77af26452736516fc0854db66d`, read completely.
- APT: `pairing_posterior_age_total_pressure_decay.md`,
  `165ecd18b4a1dbc8e3698e4281919e4dd3ea7ebf`, proof reread completely.
- MBC: `../2026-11-02-evening/trace_marked_boundary_source_cohorts.md`,
  `0325d2704a3f9c2f89f6586777a972517c3617e2`, exact boundary-cohort and
  receiving-positive reduction retained.
- TEC: `../2026-11-02-window/rank_threshold_entropy_curve_identity.md`,
  `7a717a35a82d5b0d91ad83282f4986cd034ac199`, read completely to check
  the lower--lower leakage and activation limitation.

The new steps are the time-AC source-work domination, the actual singular
source sign, the bounded-jump APT compatibility check, and the resulting
normalized positive-work estimate for genuine normal own-chart cohorts.
