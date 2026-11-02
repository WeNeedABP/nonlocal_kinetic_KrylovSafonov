# Universal weighted partner traces at genuine velocity sources

Date: 2026-11-02. Author: /root/rank_source, using /root's independent
global Gaussian weighted-partner identity.
Status: new all-row auxiliary source theorem; audit requested.
No unweighted crossing-count or BV-rank premise is used.

## USP1. Actual scope and the unified trace

Use the actual scalar bounded-jump kinetic martingale law of PPA/MEC:
X'=V, V is cadlag and purely discontinuous with zero symmetric drift,
the stable row is increment-even with its retained small-mark lower
floor, and the bracket density is uniformly bounded. Assume finite
first position moment and E sup |V|^6 finite on a buffered finite
strip. Assume the WHOLE ordinary graph. Spatial marginals are
nonatomic at every time by FTC/PTC. Every 0<sigma<2 and every allowed
row ratio are admitted; no proper CIE restriction is imposed.

Take a genuine bounded-rate annular category of the first velocity's
actual jumps. Its marks are bounded and bounded away from zero. For
source-almost every retained birth tau, write

    m_0=R_tau, u_0=V_(tau-)=u(tau,m_0),
    w=Delta V_tau, v_+=u_0+w,
    d_h=R_(tau+h)-R_tau, Delta_h=|d_h|.

Source cohorts are buffered in time and may first be exhausted by
compact mass strips and bounded incoming velocity and position.
The sign of d_h is eventually the sign of w, and d_h is eventually
nonzero. Define the actual positive partner measure

    Z_(tau,h)(dv')
      =E'[sum_(tau<r<=tau+h, transverse meetings)
                     |V_r-V'_r| delta_(V'_r)(dv') | first path].

For every bounded continuous phi,

    Delta_h^(-1) integral phi(v') dZ_(tau,h)
                                    ->|w| phi(u_0)           (USP1)

in the finite source-Palm probability measure. This holds through
all small deterministic ages. The quotient can be set to zero at
the negligible pre-asymptotic ages where Delta_h=0.

The source scale is explicit:

    q_0=Q_m(tau,m_0)>0: d_h/h ->w/q_0,
                       K_W(tau,h)/h ->w^2/q_0;

    q_0=0:             Delta_h/h ->infinity,
                       K_W(tau,h)/h ->infinity,              (USP2)

where K_W=Z_(tau,h)(R). The clock assertions in USP2 are in source
probability. The rank assertions are source-almost sure all-age
statements. The additional geometric record bound is

    sup_(0<=s<=h)|d_s|/Delta_h ->1.                          (USP3)

The velocity in USP1 is the PRE-source ordinary value. This is not
an ordinary receiving graph trace at the later weighted crossings.

## USP2. The exact universal weighted identity used here

For a compact smooth eta, let C_eta and G_eta be the ordinary
cumulative entropy and its bounded actual generator source. Define
the continuous adapted prefix

    P_eta(t)=C_eta(t,R_t)-integral_(s0)^t G_eta(r,R_r)dr.

For eta(v)=v the source is zero and C_v=A; for eta=1, P_1=R.
The global Gaussian weighted-partner identity gives, simultaneously
on all interior time intervals [s,t],

    Z_phi(s,t)
       =V_t [P_phi(t)-P_phi(s)]
        -integral_s^t [P_phi(r)-P_phi(s)] dV_r
        -[P_(v phi)(t)-P_(v phi)(s)].                      (USP4)

Here phi is compact smooth, and also phi=1 for total mass. The left
side is the actual |V-V'|-weighted meeting sum averaged over the
independent partner. The stochastic integral is an ordinary adapted
martingale integral. No claim that P_eta or R is BV is included.

The independent proof first replaces 1_(X'<=X) by its spatial Gaussian
cumulative. The smoothed prefix is adapted and absolutely continuous,
with derivative E'[eta(V') (V-V') g_e(X-X')]. Product integration by
parts gives USP4 with the positive Gaussian W^2 tube on the left.
Uniform nonatomicity and the bound |L eta|<=C_eta give uniform
convergence of the cumulative values and source primitives; bounded
bracket pays the stochastic-integral limit. WCP's transverse and
subquadratic small-speed limits identify the positive tube limit.
The conditional partner clock has no time atoms, because the partner
spatial marginal is nonatomic at EVERY time. A monotone-grid argument
therefore gives a simultaneous continuous-process identity before
random source endpoints are substituted. These are the interfaces
of the global proof being used here.

In particular the true stopping source tau and its true post-source
continuation may be used in USP4. No forced Palm continuation and
no future-conditioned martingale law appear.

## USP3. Source geometry and compact-entropy endpoint traces

The source chart arguments in SIE3 and CMF2 use only the all-row
PPA/MEC/MCC structures. At source-almost every point, ordinary source
compensation hits the common differentiability set of the actual
inverse charts and of the locally Lipschitz compact entropy potentials.
The actual chart path is continuous, and the post-source physical
increment is h(1,v_+)+o(h).

At q_0>0, p=0 and the physical inverse differential is invertible.
Its expansion gives d_h/h ->w/q_0 and

    [C_eta(tau+h,R_(tau+h))-C_eta(tau,R_tau)]/h
                      ->G_eta(tau,R_tau)+eta(u_0)w/q_0.

The source integral divided by h tends to G_eta(tau,R_tau): G_eta is
uniformly Lipschitz in mass, rank is continuous, and ordinary right
time differentiation holds at the compensated pre-source point.

At q_0=0, the physical inverse differential has range span(1,u_0).
The actual post-source direction is transverse to that range. Thus
Delta_h/h tends to infinity, the sign is sign(w), and the entropy
endpoint increment divided by d_h tends to eta(u_0). The bounded
source integral is negligible at this larger scale.

Consequently, for

    A_eta(s)=P_eta(tau+s)-P_eta(tau),

both source components give the unified all-age statement

    A_eta(s)/d_s ->eta(u_0).                             (USP5)

The same holds for eta=1 and eta(v)=v, by the rank and A chart
coordinates. These are continuous adapted processes; BV is neither
asserted nor needed.

For q_0>0, the nonzero linear source derivative immediately implies
USP3. For q_0=0, use firm nonexpansiveness BETWEEN ages s<h as in
CMF2, not just between the birth and one endpoint. The source inverse
expansion and uniform post-source right continuity give

    w(d_h-d_s)>=-C h-o(1)(|d_h|+|d_s|), 0<s<h.

After using the common source sign and Delta_h/h ->infinity, this
is USP3. In particular, with M_eta(h)=sup_(s<=h)|A_eta(s)|,

    M_eta(h)/Delta_h<=|eta(u_0)|+o(1).                 (USP6)

## USP4. Adapted freezing does not require BV of the prefix

Fix one eta and set M_eta(s)=sup_(r<=s)|A_eta(r)|. It is continuous,
adapted and nondecreasing. Define A_eta/M_eta to be zero when its
denominator is zero, and form the ordinary stochastic integral

    Z_eta(s)=integral_tau^(tau+s)
                         [A_eta(r-tau)/M_eta(r-tau)] dV_r.

This is a bounded predictable martingale transform. Conditional
Doob gives E_tau sup_(s<=h)|Z_eta(s)|^2<=C h. Stochastic associativity
and integration by parts with the BV process M_eta give

    integral_tau^(tau+h) A_eta(r-tau)dV_r
       =M_eta(h) Z_eta(h)-integral_0^h Z_eta(s)dM_eta(s).

Hence its absolute value is at most 2 M_eta(h) sup|Z_eta|. This
calculation is legal for EVERY continuous adapted A_eta; no derivative
or Stieltjes integral of A_eta has been used.

Define the freezing remainder entirely through the right side of
the universal identity:

    E_eta(h)
       =[V_(tau+h)-v_+] A_eta(h)
                          -integral_tau^(tau+h) A_eta(r-tau)dV_r.

The preceding bound gives

    |E_eta(h)|/M_eta(h)
      <=sup_(s<=h)|V_(tau+s)-v_+|+2 sup_(s<=h)|Z_eta(s)|. (USP7)

Both terms tend to zero in source-Palm probability, with conditional
second moments at most C h. The actual source category has finite
expected count; conditional expectation at each true source pays
the summed estimate. Combine USP6--7 to obtain

    E_eta(h)/Delta_h ->0 in source-Palm probability.    (USP8)

The random endpoint Delta_h is only used after this adapted estimate.
It is not inserted into a stochastic integrand or a conditional law.

## USP5. Positivity identifies the complete source pair

Use USP4 with phi and v phi. In the notation above it reads

    Z_phi(tau,tau+h)
       =v_+ A_phi(h)-A_(v phi)(h)+E_phi(h).

Equations USP5 and USP8, together with sign(d_h)=sign(w), give USP1
for compact smooth phi. For phi=1, use P_1=R and P_v=A to obtain
K_W/Delta_h ->|w|. Positivity then removes a compact velocity cutoff
equal to one near the bounded incoming velocities and proves the
bounded continuous-test assertion.

The first actual velocity at every early meeting stays close to
v_+, by post-source right continuity. Therefore the full two-label
weighted partner measure satisfies, for bounded continuous Phi,

    Delta_h^(-1) E' sum_(tau<r<=tau+h)
          |V_r-V'_r| Phi(V_r,V'_r)
                         ->|w| Phi(u_0+w,u_0)          (USP9)

in source probability. Thus both endpoint velocities in the leading
source-created weighted pressure are identified. Their being distinct
does not identify the later ordinary receiving velocity.

## USP6. All-row linear weighted-clock moments on finite-density births

For the strong positive-q version retain the explicit localization

    q_0>=c_0>0, |V_(tau-)|<=B_0,
    nu_tau^(4)([X_tau-r,X_tau+r])<=L r for every r>0,
    nu_t^(4)(dx)=E[(1+|V_t|^4)delta_(X_t)(dx)].       (USP10)

WSC's actual conditional weighted Tanaka clock, bounded jumps and
bounded bracket give all conditional moments of the pair weighted
clock, with the fixed polynomial dependence on its initial relative
velocity. There is no CIE input in that estimate. Introduce p
independent partners, use conditional Holder and the true future
increment bins as in WSC, and retain the necessary initial cone

    |X_tau-X'_tau|<=C h(1+|V'_tau|+2^k).

The conditional moments leave one factor 1+|V'_tau| per partner.
On 1+|V'_tau| comparable to 2^j, USP10 bounds its cone integral by

    C L h 2^(-3j)(2^j+2^k).

The sum in j is at most C L h 2^k. The bounded-jump conditional
future-increment tails have arbitrarily high polynomial decay and
pay the k sum. Independent partners contribute one h factor each.
Thus for every finite integer p>=1,

    E sum_(USP10 sources tau) K_W(tau,h)^p
                                         <=C_p |I| (Lh)^p. (USP11)

This is the linear-density version of WSC's weighted-clock argument.
It never estimates an unweighted crossing count. Even a bounded
density for the first source mark is unnecessary for USP11 itself;
the category's bounded rate and bounded marks suffice.

USP11 gives all needed uniform integrability. On the localized q_0>0
cohort, USP1--2 and USP9 therefore hold in every finite source-Palm
Lr after normalizing by h, with limits respectively

    (w^2/q_0) phi(u_0),
    (w^2/q_0) Phi(u_0+w,u_0).                       (USP12)

These localizations exhaust source-almost every positive-q point:
the quantile inverse argument identifies this part with the spatial
absolutely continuous component, and the finite fourth-moment
measure has finite centered maximal density at Lebesgue-almost every
point. No uniform unlocalized Lr bound is claimed.

## USP7. Exact advance and remaining obligation

The weighted source partner trace is now universal in the explicit
bounded-jump finite-moment scalar whole-graph scope. Proper CIE and
PRC are no longer needed for this weighted assertion. The all-row
Gaussian identity supplies a valid stochastic replacement for the
unavailable unweighted BV chain rule.

This does not prove that rank itself is BV, does not bound the
unweighted meeting count, and does not assert a later receiving graph
trace. UPT's unweighted and total-rank-variation conclusions still
retain their proper CIE assumptions. At critical q_0=0, USP1 and
USP9 are only probability limits; no quotient uniform integrability
is supplied by the argument.

For TEC, the result removes its old proper-class restriction on the
initial weighted lower--lower leakage test. The remaining task is to
connect that actual source cohort to the relevant positive normal
threshold-current restriction, or obtain another legal receiving
trace/renormalization estimate. Source pressure may still move through
dense critical or collapsed receiving sets. Neither a complete
whole-graph exclusion nor the original full regularity target is
claimed here.

## Supporting arguments

- AES, root_actual_entropy_stochastic_chain.md,
  bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8: independently proved
  global Gaussian weighted-partner chain rule, with exact interface
  USP4 and no BV requirement for its continuous adapted primitives.
- WCP: universal Gaussian weighted crossing limit, H6 uniform
  integrability and absence of time atoms after partner averaging.
- PPA14, MEC and MCC6: actual source chart and entropy derivatives.
- SIE3 and CMF2: geometric source scales and maximal-rank excursion.
- WSC and PSP2's weighted-clock argument: the linear-density
  all-row moment refinement USP11, separated from unweighted CIE.
