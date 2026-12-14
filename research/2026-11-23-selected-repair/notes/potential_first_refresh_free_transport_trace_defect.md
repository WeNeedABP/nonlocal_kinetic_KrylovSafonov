# An actual first-refresh trace and the exact free-transport defect

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **FRT37**.
Status: proved actual-law marked-channel reduction and conditional temporal
closing interface. The required small native transport defect is NOT proved.

Version 2. The first version, exact
`352e2613a88960a88bef5136a4d813ea6bfa1451`, is preserved at
`../versions/potential_first_refresh_free_transport_trace_defect_352e2613.md`.
The parent review identified an unjustified spatial C2 assumption in its
literal F15. Sections 1 and 6 now use a spatially mollified future test and
an exact fixed-stage endpoint limit. F1--F14 were independent of that
extra regularity and remain unchanged in scope.

## 1. Law, source budget, and what is being tested

Use the SAME actual common ordinary row and the two immutable entrance
cohorts of SOT37, `potential_actual_spatial_occupation_trace_and_transport_gate.md`,
exact `d418cd5798f6a1f0a6691f8da88c389fc3e86a41`. Its exact PGC35 and
DCC35 source/audit dependencies are retained. In particular, on I=[0,S],

    dX_t=V_t dt,       a<=q(t,z,w)=q(t,z,-w)<=b,
    0<=f_i<=H,         f_0+f_1>=H,
    A_q(f_i+u)+delta J_i<=-eta,                       (F1)

where every mark and true receiver is retained, u>=0, and the own
entrance expected heights are <=M_0. The actual source ledger gives

    sup_t E_i f_i(t,Z_t)<=M_0,
    E_i int_0^S J_i(t,Z_t)dt<=M_0/delta.              (F2)

Constants below depend on the declared FIXED a,b,S,delta,M_0 and bounded
entrance positions/velocities. There is no claim uniform in a changing
upper row bound b(H). The original classical fields are bounded and
continuous in x; no spatial C2 regularity is assumed. The full-mark
Dynkin test in section 6 is spatially mollified first. Its derivative
bounds may depend on the mollification scale and are never used as
uniform constants in F2 or in the trace reduction.

The goal of this test is an actual receiving-to-transport estimate. We
will keep the physical law unchanged, create a finite marked subset of
its jumps, and identify exactly what free transport of those records
would cost. Neither pathwise proximity nor weak convergence is upgraded
to a common physical occupation measure.

## 2. A uniform finite channel inside the actual jump records

Fix I_0=[0,S/4], I_1=[S/2,3S/4]. Let psi_R be the normalized centered
Student density from SOT, with R>=1. For |v|<=R,

    psi_R(v+w)<=C R^sigma |w|^(-d-sigma).             (F3)

Thus for a fixed

    0<j_R<=min(c a R^(-sigma),1/|I_0|),

one may mark an actual jump from v to v+w with predictable conditional
probability

    1_(|v|<=R) j_R psi_R(v+w)/(q(t,z,w)nu_density(w)). (F4)

Use independent auxiliary uniforms for this thinning. The resulting
finite marked channel has intensity

    1_(|V_(t-)|<=R) j_R psi_R(u)du dt,

where u is the TRUE postjump velocity. The selected channel need not be
increment-even. It is a subset of an unchanged even total jump system,
not a new physical generator and not a separately chosen future law.
The channel is finite even though the total jump activity is infinite.

Let tau be its first marked jump in I_0; write tau=infinity if no such
jump occurs. Its actual first-birth record has the exact product form

    beta_i(db,dx,du)=alpha_i(db,dx) psi_R(u)du,
    alpha_i(db,dx)=j_R E_i[1_(tau>=b)1_(|V_(b-)|<=R)
                                      delta_(X_b)(dx)]db.          (F5)

All record restrictions used below depend only on birth time and birth
position. In particular we do NOT condition on low postjump height:
that would generally destroy the product in F5.

For completeness, the usual maximal stable-tail argument gives, for
every 0<p<sigma,

    E_i sup_(t<=S)|V_t|^p + E_i sup_(t<=S)|X_t|^p<=C_p.             (F6)

Here is a proof that does not assume any transition density. Split the
velocity jumps at amplitude A/2. A jump above that size has probability
at most C b S A^(-sigma). The remaining compensated even-row martingale
has quadratic variation expectation at most C b S A^(2-sigma), so
Doob's L2 bound gives the same C b S A^(-sigma) maximal-tail estimate.
The possible truncation drift vanishes by the actual increment evenness.
Integrating the tail proves the velocity p-moment, and
sup|X|<=|X_0|+S sup|V| proves the spatial statement. Bounded entrances
only alter the constant. This proof also handles sigma<=1.

Choose a fixed R so the expected time outside |V|<=R in I_0 is at most
|I_0|/8. If p_i=P_i(tau<infinity), then the compensator identity yields

    p_i=j_R E_i int_(I_0)1_(tau>=b)1_(|V_b|<=R)db
       >=j_R |I_0|(7/8-p_i).

Since j_R|I_0|<=1, p_i>=7j_R|I_0|/16. Now choose a fixed M so the
expected time outside |X|<=M in I_0 is at most |I_0|/16. The birth mass
lost there is at most j_R|I_0|/16. Consequently

    alpha_i^M=1_(|x|<=M)alpha_i,
    m_i:=||alpha_i^M||>=m_*:=j_R|I_0|/4>0.            (F7)

These choices and m_* are uniform in the native cap stage for the
declared fixed row bounds.

## 3. Genuine descendants retain the original action ledger

Let E_i be the event tau in I_0 and |X_tau|<=M. For every later time t,

    E_i[1_(E_i) delta_(Z_t)]<=mu_i(t)                (F8)

as positive measures. This is simply a selected subpopulation of the
original paths. There is no branching multiplicity, density comparison,
or Markov uniqueness assumption in F8.

The genuine height at birth obeys E_i[1_(E_i)h_i(tau,Z_tau)]<=M_0
by nonnegative-supermartingale optional sampling. Conditional Dynkin
after this honest birth also pays the subsequent h_i/J_i budget.
For estimates on the later strip it is enough to use F8 and the
original unconditional F2. In particular an actual descendant is
never replaced by a free particle when applying a source estimate.

## 4. The free-flight shadow has a structural spatial overlap

Define a comparison measure, with no claim that it is physical:

    rho_i^free(t,dy)=int alpha_i^M(db,dx)
           (t-b)^(-d) psi_R((y-x)/(t-b))dy,     t in I_1.          (F9)

This is precisely the position law of the birth record after the
deterministic flight y=x+(t-b)u. The ages lie in [S/4,3S/4]. On the
fixed ball |y|<=1, compactness and the strict positivity of the Student
density give a fixed k_*>0 such that the density in F9 is >=m_*k_*.
Therefore

    int_(I_1)||rho_0^free(t) wedge rho_1^free(t)||dt
                   >=c_*:=|I_1||B_1|m_*k_*>0.       (F10)

This lower bound uses only the actual first-birth records, their
product velocity density, and deterministic free transport. It is
not a lower bound for the original physical spatial marginals.

## 5. Testing the native receiving height produces a linear defect

Choose a further fixed R'>=1 and define the future receiving test

    Phi_i(t,x)=int psi_(R')(v) f_i(t,x,v)dv.

Then 0<=Phi_i<=H and Phi_0+Phi_1>=H at every common (t,x). On the
physical velocity compact |V_t|<=R', SOT's complete receiving estimate
gives

    Phi_i(t,X_t)<=2f_i(t,Z_t)+C(R')^sigma J_i(t,Z_t).

Using F8, F2 and the tail estimate F6, the ACTUAL descendant tests obey

    int_(I_1)E_i[1_(E_i)Phi_i(t,X_t)]dt
          <=C M_0(1+(R')^sigma/delta)+H C_p(R')^(-p).             (F11)

There are no hidden derivative constants in this inequality. Choose
R' sufficiently large, AFTER the fixed c_* in F10, so that the sum of
the last terms for the two cohorts is at most c_*H/4. This fixes R'
once and for all, independently of H.

Define the exact chronological free-flight defect

    T_i(H)=int_(I_1) E_i[1_(E_i){
             Phi_i(t,X_tau+(t-tau)V_tau)-Phi_i(t,X_t)}]dt.        (F12)

The free terms are exactly the tests of rho_i^free. Since
Phi_0+Phi_1>=H, the common submeasure in F10 gives

    sum_i int_(I_1)int Phi_i(t,y)rho_i^free(t,dy)dt>=c_*H.

Subtract F11. There is a fixed C_*<infinity such that

    T_0(H)+T_1(H)>=c_*H/2-C_*.                     (F13)

Thus a hypothetical native failure sequence must have a positive
transport defect of order H on these actual first-birth histories.
This is a quantitative trace requirement, not merely an appeal to
possible microscopic carriers. Conversely, ANY proof on this same
native class that

    T_0(H)+T_1(H)=o(H) from above                    (F14)

would contradict F13 and close the corresponding spatial-segregation
route. A bound for the sum is enough; no separate absolute-value bound
is required. The same conclusion follows from any uniform upper bound
strictly smaller than the positive linear coefficient in F13.

## 6. Exact full-mark formula, with the required spatial smoothing

Fix a nonnegative smooth compactly supported spatial mollifier
rho_epsilon of total mass one, and set

    Phi_i^epsilon(t,x)=(rho_epsilon *_x Phi_i(t,.))(x).

It is bounded by H and has bounded spatial derivatives at every
fixed epsilon>0. Define T_i^epsilon by F12 with Phi_i^epsilon at BOTH
endpoints. At a fixed native stage, bounded continuity of Phi_i and
dominated convergence against the finite actual/free measures give

    lim_(epsilon down 0) T_i^epsilon(H)=T_i(H).                    (F15a)

This is a fixed-stage limit. No uniform modulus in the native stage
or H is used. In particular F11 is applied to the original Phi_i,
not silently to its mollification.

For fixed epsilon and t, use the backward free test

    B_(t,r)Phi_i^epsilon(x,v)=Phi_i^epsilon(t,x+(t-r)v).

Its material derivative is zero. Equivalently the actual forecast
X_r+(t-r)V_r has jump increment (t-r)w and its finite-variation
transport terms cancel before expectations are taken; no first
velocity moment is required. Apply actual Dynkin from tau to t,
multiply by the birth-measurable event E_i, and integrate in t. The
exact full-mark identity is

    T_i^epsilon(H)=-(1/2) int_(I_1) E_i[1_(E_i) int_tau^t int_ALL
         q(r,Z_(r-),w)
         delta^2_((t-r)w) Phi_i^epsilon(t,X_r+(t-r)V_(r-))
                                          nu(dw)dr]dt.           (F15b)

The second increment in F15b is SPATIAL, at the FUTURE test time t
and the actual current forecast X_r+(t-r)V_r. Every stable mark is
included. The minimum of the quadratic small-mark bound and the
bounded large-mark bound justifies full-mark Dynkin and Fubini at
each fixed epsilon. The endpoint r=t has zero increment.

Consequently F15a--F15b identify T_i as the LIMIT OF THESE SIGNED
INTEGRATED full-mark currents. They do not identify it with a
pointwise unmollified stable integral when that integral is not
known to exist. Original C_x^1 regularity alone is insufficient
for such a pointwise assertion at general sigma>=1. No convergence
of an absolute curvature integral is asserted.

For the mollified test write

    J_x Phi^epsilon(t,y)
                 =(1/2)int_ALL |delta_z^2 Phi^epsilon(t,y)|nu(dz).

The exact stable change of scale yields

    |T_i^epsilon(H)|<=b int_(I_1)E_i[1_(E_i) int_tau^t
       (t-r)^sigma J_x Phi_i^epsilon(t,X_r+(t-r)V_r)dr]dt.         (F16)

By F13 and F15a, the liminf as epsilon down 0 of the sum of the
right sides of F16 is at least c_*H/2-C_*. An upper bound o(H)
uniform as epsilon down 0 would therefore suffice for F14. The
current-time original vertical curvature J_i(r,Z_r), whose actual
time integral is O(1), is a different trace. Neither increment
evenness nor a change of variables identifies it with F15b or F16.

## 7. Scope and remaining task

The construction keeps the actual source law, all receiving tails,
true first-birth values, physical time, and actual descendants. Its
new conditional target is the signed full forecast-curvature trace
F15a--F15b. A free-flight coupling error in a Wasserstein metric cannot be
inserted into F12: the native Phi_i/H can vary at scales that are not
uniformly controlled along the cap/profile sequence.

The reduction is consistent with A03's older common-occupation gate
and CBO/CLC's receiving/observation budgets. It does not reclassify
them as positive communication theorems. In particular, fixed-prior
amplitude/covariance variation in AWC37 does not move Phi_i from
time r to time t and hence does not pay F15b. A new actual native
temporal estimate, or a source-feasible optimization that controls
this precise signed trace, remains required.
