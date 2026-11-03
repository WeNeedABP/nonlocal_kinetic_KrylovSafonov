# A fixed broad receiving channel survives the near-identity hybrid

Date: 2026-11-03. Author: /root/communication.
Status: new auxiliary marked-source/current transfer; independent audit
requested. It constructs a positive broad receiving component directly
from actual events. It does not extract a positive normal subcurrent of
a mixed horizontal/vertical current or prove spatial overlap.

## BRC1. Two DISJOINT actual channels in the same original row

Work in the scalar full-row HGT/NIB setting on a fixed horizon [0,T].
The original physical law P has bounded initial phase support, immutable
initial label I, and the actual predictable even row K with the original
stable lower and upper bounds. For the future-kernel assertion in BRC7,
use the same state-only actual Markov family already required by MRP/EOS;
the event and current comparisons themselves do not need that extra
Markov assumption.

Choose once and for all a fixed broad ball B>0 and channel

    j_B(w)=j0 1_(0<|w|<B),       lambda_B=2Bj0,
    Gamma_B(dw)=1_(|w|<B)dw/(2B),
    0<j0<=lambda/(4B^(1+sigma)).

Then j_B<=K/4. NIB's tiny channel j_N remains at most K/2.
At each original physical mark assign DISJOINT channel coins with
probabilities j_B/K and j_N/K, leaving the residual probability.
Equivalently fix the broad channel first, then mark j_N inside the
residual K-j_B. Their sum is at most 3K/4.

Both channel compensators are deterministic; their finite point
processes have no common events. The conditional exponential formula
therefore makes them independent Poisson random measures, relative
to the enlarged original filtration, with their respective deterministic
intensities. In particular the fixed broad channel can be retained
consistently while the tiny N-channel varies.

Condition only the tiny counts on NIB's all-block success event E_N:

    Q_N=P(.|E_N),       R_N=1_(E_N)/c_N,
    c_N=P(E_N),        delta_N=1-c_N,        c_N>=1/2.

NIB's likelihood martingale changes the tiny first-event hazard only.
At a broad-channel event it has no jump; the broad compensator under Q_N
is STILL exactly

    lambda_B dt Gamma_B(dw).                              (BRC1)

One can also read this directly from the deterministic future tiny-count
success probabilities. The physical future under Q_N still contains all
of its genuine tiny conditioning; it is not replaced by an unconditioned
future in this step.

## BRC2. The genuine marked broad-source measure

Use HGT's hybrid indicator H_N and the same genuine fidelity-alive
indicator A. At a broad source use their PREDICTABLE prevalues.
This includes a broad event that itself causes fidelity death; its true
POSTdeath face remains part of the complete HGT current.

Let beta_N be the finite positive measure obtained by summing, over
broad-channel events in a fixed retained interval J=[a,b],

    A_(tau-) H_N(tau-).

Retain jointly the source time, physical position, PREvelocity u, actual
mark w, POSTvelocity u+w, immutable label, and the entire original
physical trajectory. In particular its actual postsource future is
available as a measurable retained mark.

Before retaining future-dependent marks, compensation gives

    beta_N^pre(dt,dx,du,I)
         =lambda_B bar_mu_N(dt,dx,du,I),
    beta_N(dt,dx,du,dw,I)
         =beta_N^pre(dt,dx,du,I) Gamma_B(dw).           (BRC2)

Here bar_mu_N is the ordinary HGT alive hybrid population. The equality
is an actual source identity. It does not identify a posterior at a
singular time or an independently resampled future.

For the original alive law P, define beta_P identically without H_N.
The total source mass is

    mass(beta_N)=lambda_B integral_J mass(bar_mu_N,t)dt.

For K sufficiently large and N sufficiently large, HGT's genuine death
and missing-mass estimates give the structural positive bound

    mass(beta_N)>=lambda_B |J|[1-C/K-epsilon_N].        (BRC3)

Conditional-color versions use the same actual construction, with the
corresponding fixed positive initial-color weights or normalization.

## BRC3. Even the ENTIRE physical future transfers in total variation

Write N_B(J) for the original broad Poisson count in J. For every
bounded measurable source-record test F, including a function of the
whole retained physical future, the difference between beta_N and beta_P
is bounded by

    ||F||_infinity {
       E_P[N_B(J)|R_N-1|]
        +E_QN sum_(broad tau in J) A_(tau-)[1-H_N(tau-)] }.

The first term costs a genuine square-root path-law error:

    E_P|R_N-1|^2=delta_N/c_N<=2delta_N,
    E_P N_B(J)^2=lambda_B|J|+(lambda_B|J|)^2.

For the second term BRC1 and predictable compensation give exactly
lambda_B times the HGT missing ordinary spacetime mass, at most
lambda_B tau_m. Thus

    ||beta_N-beta_P||_var
       <=C_(lambda_B,J) sqrt(delta_N)+lambda_B tau_m.    (BRC4)

This is variation of measures on the SAME source-record space with the
actual physical path retained. It controls arbitrary fixed measurable
future labels. It uses no path-closeness-to-density inference and is
unaffected by SRS's terminal singularity.

For PRE/POST phase records alone the compensation formula improves the
bound: HGT/NIB's phase-law variation gives

    ||beta_N^pre-beta_P^pre||_var
       +||beta_N^post-beta_P^post||_var
            <=C lambda_B[|J| delta_N+tau_m].             (BRC5)

The genuine death functional is kept the same on both laws. Comparing
instead with an unkilled original source adds its explicitly retained
death loss. Formula BRC4 is the precise payment for forgetting the tiny
conditioning while preserving a broad event's original future; that
future is not declared unconditioned at finite N.

## BRC4. A positive normal vertical component, with actual future marks

For the physical threshold r set

    H_r(u,w)=(r-u-w)_+-(r-u)_+ +w 1_(u<r).

For every actual mark this is nonnegative, with

    integral H_r dr=w^2/2,
    partial_r H_r
       =[1_(u+w<r)-1_(u<r)]dr+w delta_u(dr).            (BRC6)

Define the marked positive coefficient V_N by integrating H_r dr
against the entire beta_N source record. The physical current orientation
matching RHF is DOWNWARD, namely -V_N e_r.

Each marked fiber is a finite normal vertical current. Its complete
boundary is the negative of BRC6; its unsigned boundary mass is
2|w|<=2B. Hence future marks can be retained without assuming any
regularity of those marks. In particular one does not use evenness to
cancel a future-dependent weighted first moment.

After the future/mark record is projected out, the actual independent
uniform-ball average cancels w delta_u and gives

    E_r(u)=(B-|r-u|)_+^2/(4B),
    partial_r E_r(u)=Gamma_B{u+w<r}-1_(u<r).

The unmarked coefficient therefore has exact total mass

    mass(V_N)=(B^2/6) mass(beta_N).                     (BRC7)

Its unmarked derivative variation is at most (B/2)mass(beta_N).
The marked boundary can have larger variation because its compensator
atoms cancel only after the mark projection.

For any RHF strip |r|<L with L>B, the subtraction at mark lengths
>|u|+L is zero on this ball channel. The original full-row vertical
coefficient decomposes exactly as

    Z_K[bar_mu_N]=V_N+Z_(K-j_B)[bar_mu_N] >=V_N.        (BRC8)

This is an equality of UNMARKED positive vertical coefficients.
A compatible marked representation of that channel uses the genuine
per-mark hinges BRC6 and keeps their compensators. It is not an
assertion of pointwise domination inside every previously chosen
symmetrized future-mark lift.

The component is constructed directly from the unchanged original row.
No extra broad event has been forced and its rate remains fixed. It is
not NIB's shrinking-radius connector.

The mixed whole current generally does NOT split additively in its vector
mass as this vertical current plus a residual current. Thus BRC8 is not
a positive normal-subcurrent or Smirnov ancestry assertion. Both the
vertical current and its subtraction from the whole current are normal,
but mass-additive geometric subcurrent conclusions do not follow.

## BRC5. Positive compact mass and original-profile fidelity

The original stable upper-row maximal bound and bounded initial phase
support give uniform compact PREphase tightness on J. Q_N<=2P transfers
it. Predictable broad-source compensation then does the same for beta_N.
Choose a fixed PREvelocity/position compact carrying, say, half of its
positive mass; choose L larger than its velocity radius plus B. A
predictable restriction to that compact keeps the entire hinge in
|r|<L and leaves a positive mass bounded below structurally, by BRC7.
All current localization faces are retained in the ordinary way.

Now assume the actual original profile has the paid square fidelity

    M_t=U(t,Z_t)-integral_0^t f(s,Z_s)ds,
    E_P(M_T-I)^2<=Delta,
    Delta_U=Delta+T^2||f||_infinity^2.

The elementary source argument RLF5--6 uses only original martingale
compensation and its bracket. It is valid here for full tails; it does
not import the bounded-jump FPE receiving trace. For ALL broad sources,

    E_P sum [|U_pre-I|^2+|U_post-I|^2]
                                        <=C Delta_U.

Since R_N<=2 and A_pre H_pre<=1, the SAME true source squares under
beta_N obey

    e_pre,N+e_post,N<=C Delta_U.                        (BRC9)

No first-source slab selection and no inverse tiny-radius factor enter.

BVW's unweighted kernel bounds pay the receiver error of the unmarked
vertical coefficient and its boundary. If the entire future record is
retained, the per-mark unsigned boundary in BRC6 is controlled instead
by the PRE and POST square errors, exactly as in RLF12--14 with weight
one. Since source mass stays bounded,

    integral |U(t,x,r)-I| dV_N
       +integral |U(t,x,r)-I| d|partial_r V_N|
                                    <=C_B sqrt(Delta_U).       (BRC10)

For the marked boundary the total variation is understood before
forgetting the retained record, and BRC10 still holds.

Consequently the complete original-U vertical work of -V_N e_r obeys

    |<div(U[-V_N e_r])-U div[-V_N e_r],phi>|
       <=C_B sqrt(Delta_U)(||phi||_infinity
                                   +||partial_r phi||_infinity). (BRC11)

For colored fibers subtract the immutable constant I before estimating.
No derivative of a merely continuous U is used. Every compensator atom,
threshold cutoff and source-caused death record remains explicit.

## BRC6. Transfer through HGT's actual chart, without old subcurrents

A pure vertical current can be pushed by any specified measurable base
map S(t,x), retaining r and the physical/source/future record. Its
threshold derivative is unchanged. Thus BRC6, BRC10 and BRC11 survive
the same positive observation and actual completed base push used by
HGT, with identical constants.

Moreover BRC4 controls the coefficient and its entire marked boundary
in variation before the push, up to the bounded factors B^2/2 and 2B.
HGT gives uniformly close actual map values for the full/hybrid/P
comparisons and the small common-clock perturbation. Testing a marked
one-form that is uniformly Lipschitz in the base and threshold, and
merely bounded measurable in the retained future record, gives the same
test-location split as HGT:

    source-measure variation error
          +uniform map displacement times bounded source mass.

Thus a joint common-observation subsequence transfers this positive
broad vertical component and its complete marked boundary to the fixed
original-P chart. The original physical source/future marks are retained
through the inverse identification. No derivative of a transition
between charts is taken.

This statement does not lift an arbitrary birth-history H into the
horizontal part of an old chart. The object transferred is the explicit
normal vertical component just constructed from genuine broad events.

## BRC7. Exact conditional communication, and the remaining obstruction

The construction gives broad velocities at their ORIGINAL time and
position. It creates no new spatial overlap. This can be stated sharply.

For two normalized original color laws, let

    m_i^R(dt,dx)=1_J(t) dt P_i(X_t in dx, |V_t|<=R),

with the same optional genuine restrictions, and let beta_i^post be
their fixed-B broad source POSTmeasure. If B>R, then

    beta_i^post
       >=[lambda_B/(2B)] m_i^R(dt,dx)
                                  1_(|v|<B-R)dv.

Hence their actual phase-source common mass satisfies

    overlap(beta_0^post,beta_1^post)
       >=lambda_B(1-R/B) overlap(m_0^R,m_1^R).          (BRC12)

Projection gives the converse upper bound by lambda_B times the
corresponding unrestricted time-position overlap. These are measures
on a common time-position-velocity space, not time-frozen comparisons.

If BRC12 supplies a positive common POSTphase measure, the actual
same-field Markov future kernel preserves it, with the source time
retained. This proves a common component of the subsequent ORIGINAL
physical path laws. Immutable color marks must be forgotten when
measuring that physical overlap; genuine color-dependent future deaths
subtract their true lost masses. Under Q_N the exact whole-future
transfer cost is already BRC4.

On the other hand, at a common POSTphase,

    |U|+|U-1|>=1,       U^2+(U-1)^2>=1/2.

BRC9--10 force the common source mass to be small for a sharp faithful
family. Thus a structural LOWER bound for the original time-position
overlap in BRC12 would contradict the sharp family. That lower bound
has not been proved here.

SOT/PST already establish the related original spatial-tag/segregation
necessity. No first discovery of that necessity is claimed. The new
interface is the fixed-rate broad channel's exact passage through NIB/HGT,
including arbitrary fixed measurable ORIGINAL future records, positive
vertical normality, and all retained compensator/source faces.

Compact base-entropy potentials have zero work on this pure vertical
component, just as in BSA. Its positive mass and paid original-U work
therefore do not assign a sign to the remaining horizontal current.
A useful receiver component is now present without a fictitious positive
subcurrent assumption; actual spatial communication remains the separate
mathematical obligation.

## Frozen provenance

- HGT: pairing_rare_gap_hybrid_population_chart_transfer.md,
  038f85d9f5412a958d99e8f9310c53f8ec7eed3c, fully audited in HGA.
- NIB: alternative_near_identity_block_conditioning_and_current_transfer.md,
  04b48a7b0b0181166032b649127b8db50910bbad, read completely.
- RHF: ../2026-11-02-evening/root_all_order_renormalized_threshold_current.md,
  2024eac9d5d8f4123c4e51cb9cc9e58930e930b0, read completely.
- BVW: ../2026-11-02-evening/copy_ball_source_original_profile_vertical_work.md,
  66125a0cf98f6a1cb2d527af75f5b072eef5fa71, read completely.
- BSA: ../2026-11-02-evening/copy_ball_source_absorption_and_work.md,
  b47f539048c5fb593d1be778efe4120a487fa8d0, read completely.
- RLF: communication_receiving_log_source_profile_fidelity.md,
  9f2404ef16798de5df4142a03da419e6e3d9e74d; only its elementary PRE/POST
  martingale square proof and per-mark hinge calculation are used.
- SOT: ../2026-11-02-evening/entropy_source_segregation_original_occupation.md,
  71133b015320fa3ded205ee5e704c57c51dbc441, read completely.

The complete target remains unresolved.
