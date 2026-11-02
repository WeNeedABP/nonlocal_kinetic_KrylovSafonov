# Critical-source partner traces at every stable order by adapted martingale freezing

Date: 2026-11-02. Author: /root/rank_source.
Status: new auxiliary extension of CSP; independent audit requested.
The earlier finite-first-variation commutator remains valid, but is
not needed for the weighted trace proved here.

## CMF1. Scope and strengthened conclusion

Use PPA/MEC's actual scalar bounded-jump whole-graph law, finite first
position moment and E sup |V|^6 finite. The velocity is a genuine
square-integrable martingale with uniformly bounded predictable
bracket density. Retain a proper CIE/PRC class, so that the actual
rank and the compact-entropy partner clocks below are continuous BV.
Every 0<sigma<2 allowed by that proper class is admitted. In particular
NO condition sigma<1 or sigma+a_0<1 is imposed here.

Take genuine bounded-rate annular sources with marks bounded away
from zero, and retain buffered sources with bounded incoming velocity
and position and q(tau,R_tau)=0. Write

    u_0=V_(tau-), w=Delta V_tau, v_+=u_0+w,
    d_s=R_(tau+s)-R_tau, Delta_h=|d_h|.

The all-row geometric source calculation in CSP3/SIE already gives
Delta_h/h ->infinity and sign(d_h)=sign(w) eventually. It in fact
has the following stronger consequence, proved below:

    sup_(0<=s<=h)|d_s|/|d_h| ->1
                              source-almost surely. (CMF1)

For the actual positive weighted partner measure

    Z_(tau,h)(dv')=E'[sum_(tau<r<=tau+h, meetings)
                              |V_r-V'_r| delta_(V'_r)(dv')]

one then has, for every bounded continuous phi,

    integral phi(v') dZ_(tau,h)/Delta_h
                                  ->|w| phi(u_0)   (CMF2)

in the finite source-Palm probability measure, through all small
deterministic ages. In particular K_W/Delta_h ->|w| and K_W/h tends
to infinity in probability. No L1 assertion for these quotients and
no receiving ordinary graph trace is made.

The only proper-class input beyond the all-row source geometry is
the actual continuous-BV crossing representation. The velocity
freezing below uses martingale adaptedness, rather than absolute
first jump variation or an unweighted-clock bound divided by Delta_h.

## CMF2. Firm monotonicity controls the whole preceding rank excursion

Fix a source outside the common source-null exceptional set. The
actual continuous chart path is Y_(tau+s), and the inverse z is
Frechet differentiable at Y_tau. At q=0, with p the finite ordinary
density of Pi and u=u_0, the expansion is

    Y_(tau+s)-Y_tau
       =L(s,d_s)+e_s,
    L=[[1+p,-u],[u,1]],
    |e_s|<=epsilon_h(s+|d_s|) for 0<s<=h,
    epsilon_h ->0.                                  (CMF3)

The uniform form follows directly from the little-o remainder at
the one source point and continuity of the chart path. The actual
post-source velocity is right continuous, so uniformly for 0<s<h,

    [G(Y_(tau+h))-G(Y_(tau+s))]/(h-s)
                         =(1,v_++r_(s,h)),
    |r_(s,h)|<=omega_h, omega_h ->0.                 (CMF4)

Apply firm nonexpansiveness BETWEEN these two future chart points.
Discarding its nonnegative right side gives

    [Y_(tau+h)-Y_(tau+s)] dot (1,v_++r_(s,h))>=0.

Insert CMF3--4. The coefficient of d_h-d_s is exactly v_+-u=w.
The time coefficient is finite at the fixed source. Therefore, for
some finite source-dependent C and a number eta_h tending to zero,

    w(d_h-d_s)>=-C h-eta_h(|d_h|+|d_s|), 0<s<h.    (CMF5)

All sufficiently small d_s have the sign of w, and |w| is bounded
away from zero on the source category. Absorbing eta_h yields

    sup_(s<=h)|d_s|
       <=[(1+o(1))/(1-o(1))]|d_h|+C h/(1-o(1)).    (CMF6)

Since |d_h|/h tends to infinity, the upper ratio tends to one.
The lower ratio is at least one because s=h is included. This proves
CMF1. It controls the largest preceding excursion, not the total
variation: small oscillations of large cumulative variation have
not been excluded.

## CMF3. A general adapted BV/martingale normalization lemma

Let A_s be any adapted continuous finite-variation process on the
actual interval [tau,tau+h], starting from zero, and let

    M_s=sup_(tau<=r<=s)|A_r|.

The process M is continuous, adapted and nondecreasing. Define the
bounded predictable integrand A_s/M_s to be zero when M_s=0, and set

    Z_s=integral_tau^s (A_r/M_r) dV_r.

The actual conditional bracket bound and Doob's inequality give

    E[sup_(tau<=s<=tau+h)|Z_s|^2 | F_tau]<=C h.     (CMF7)

Stochastic integration by parts, using the continuous BV process M,
gives

    integral_tau^s A_r dV_r
        =M_s Z_s-integral_tau^s Z_r dM_r,

    |integral_tau^s A_r dV_r|
                              <=2 M_s sup_(tau<=r<=s)|Z_r|. (CMF8)

There is no quadratic-covariation term with M. A second integration
by parts gives the exact velocity-freezing error

    integral_tau^s (V_r-V_tau) dA_r
      =(V_s-V_tau)A_s-integral_tau^s A_r dV_r.      (CMF9)

Thus, with the quotient taken as zero when M_(tau+h)=0,

    sup_(s<=tau+h)|integral_tau^s(V_r-V_tau)dA_r|
                                         /M_(tau+h)
      <=sup_(s<=tau+h)|V_s-V_tau|+2 sup_(s<=tau+h)|Z_s|. (CMF10)

Both terms on the right tend to zero in actual source-Palm
probability; each has conditional second moment at most C h.
This estimate does not use TV(A), a future-conditioned martingale
law, or a deterministic lower bound on the random normalizer M.
The normalization is paid by the running maximum before stochastic
integration. Localizing A first justifies the formula without an
extra integrability assumption on its unnormalized size.

For finitely many expected annular births, summing CMF7 over the
actual stopping times is legitimate by conditional expectation and
the bounded source rate. A retained pre-source cohort can be included
without changing the argument. The normalized integrand stays
predictable after each true source.

## CMF4. Apply the lemma to the actual signed partner clocks

For eta in C_c^2 define, along the first actual path,

    A_eta(s)=C_eta(tau+s,R_(tau+s))-C_eta(tau,R_tau)
                   -integral_tau^(tau+s) G_eta(t,R_t)dt.

This is adapted and continuous. PRC/CIE's independent-partner Ito
identity makes it a continuous BV process and identifies

    dA_eta(r)=E'[sum_meetings sign(V_r-V'_r)
                                      eta(V'_r) delta_r].     (CMF11)

The compact-entropy source Taylor expansion is

    A_eta(s)/d_s ->eta(u_0),                         (CMF12)

because its source integral is O(s)=o(|d_s|). Its little-o remainder
is uniform over all sufficiently small s. Combine CMF1 and CMF12:

    sup_(s<=h)|A_eta(s)|/Delta_h
                                      <=|eta(u_0)|+o(1).       (CMF13)

The same assertion holds for eta=1, where A_1(s)=d_s, and eta(v)=v,
where A_v(s)=A(tau+s,R_(tau+s))-A(tau,R_tau). The latter follows
from the chart coordinate A=t-a; the BV partner formula is justified
by the CIE count/velocity moment localization already used in PSP5.

Apply CMF10 to A_eta. CMF13 bounds the ratio between its running
maximum and Delta_h in source probability. Consequently

    [integral_tau^(tau+h)(V_r-v_+) dA_eta(r)]/Delta_h
                                        ->0 in probability. (CMF14)

Even when eta(u_0)=0 the estimate remains valid; then the maximum
ratio in CMF13 tends to zero. The endpoint normalizer Delta_h is
not inserted as a stochastic integrand and is never used for
conditioning on a future event.

## CMF5. Positivity finishes the all-order weighted partner trace

For compact smooth phi, combine CMF11--12 for eta=phi and
eta(v)=v phi(v), and multiply the first identity by v_+. This gives
the frozen signed limit

    E' sum sign(V-V')(v_+-V')phi(V') /Delta_h
                                             ->|w| phi(u_0).

Replacing v_+ by the actual first velocity V_r costs exactly the
Stieltjes error in CMF14. The replaced coefficient is
sign(V-V')(V-V')=|V-V'|, proving CMF2 for compact smooth tests.

For total mass, the exact identities for eta=1 and eta(v)=v give

    K_W=integral_tau^(tau+h) V_r dR_r
                    -[A(tau+h,R_(tau+h))-A(tau,R_tau)].

Freeze V by CMF14 with eta=1 and use the linear chart expansion
Delta A/d_h ->u_0. This proves K_W/Delta_h ->|w|. Positivity now
removes a compact velocity cutoff equal to one near the bounded
incoming u_0, and uniform approximation proves the bounded
continuous-test version of CMF2.

## CMF6. What changed and what remains

CMF replaces CSP2/CSP5's finite-variation-times-count payment by an
adapted martingale estimate. Therefore the critical-source weighted
partner trace is available at every stable order in the existing
proper CIE/PRC classes. CSP's linear absolute commutator remains a
separate valid estimate in its narrower sigma<1 scope; no statement
there is retracted.

CMF1 itself is all-row geometry in the stated moment scope. The
weighted trace still needs the actual BV partner clocks. It gives
no arbitrary-row BV rank theorem and no critical-source unweighted
count trace. In particular it does not identify the ordinary velocity
at a later receiving pressure point, or turn TEC's source-conditioned
restriction into a positive normal current.

## Supporting arguments

- CSP3--4 and SIE3: source inverse differentiation, sign and scale.
- MEC: physical convex Minty inverse and firm nonexpansiveness.
- PPA14: compact entropy Lipschitz potentials.
- PRC/CIE and PSP5: actual adapted continuous-BV partner identities.
- The running-maximum martingale normalization CMF7--10 is proved
  directly here and uses only the actual predictable bracket bound.
