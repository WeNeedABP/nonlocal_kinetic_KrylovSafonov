# Independent audit: natural-scale Palm carrier return

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.

## Candidate version and scope

Current audited `direct_palm_carrier_return.md`: Git blob
`da1e9915be666aedbea3053933f3f0b5339200d4` (9,579 bytes; SHA-256
`68baf2bcf9fbb0fee8594d2944776547b1739a7af9753e9c6ad86b020bda1010`).
Its final PCR6/PCR9 diagonal corollary is covered by the addendum below.
Removing that appended section exactly reproduces the previously audited
candidate.

The preceding audit covered Git blob
`9df37ee460d904da99030525ce7f36874fe21479` (7,874 bytes; SHA-256
`d66ace4fd7a8350174496a3a046864470c6ca16dc49a07348eb94285d634185a`).
The digest was calculated directly from the local candidate contents. Initial
reconstruction used blob `aa2f4798598f58e5f9a8015dba9a0321889e8acc`;
the sole subsequent addition is PCR2a and its derivation, which were
independently reconstructed in step 7 below. Removing that exact addition
reproduces the initial candidate's blob digest.

Dependencies used:

- `carrier_packing_dynamic_roughness.md`, blob
  `a65d3428db8f15d79d22bf1f7a71acc778d20b2e`: trigger construction, two-sided
  expected count bounds, incoming compensated trace, and original-law
  conditional stable maximal estimate.
- `direct_carrier_occupation_clock.md`, blob
  `d990ab8d3a02ae4d1b579035d2968f5393db38c5`: only for the final comparison
  with its roughness occupation clock R and its low-noise identity OCK6.
  Its current blob is `2c715b668e0abf08ef4c7c0d30a0ceaf0dd04465`.
  The sole addition is a historical postscript in OCK5 pointing to PCR;
  removing that paragraph reproduces the previously audited blob. None of
  OCK's mathematical claims OCK1--OCK9 changed.

Scope: all compensation and conditioning in PCR; the exact trigger/endpoint
normalization; deterministic-window count moments; domination of both
marginals by one fixed occupation measure; diagonal concentration; extension
to fixed bounded Borel observables; and the carrier-return conclusion.
This audit does not address unrestricted kinetic Holder regularity, a uniform
family of laws, or a quantitative moving-threshold modulus.

## Verdict

**PASS as a new conditional auxiliary lemma. No material gap found.**
The additional argument supplies the normalized carrier return-mass conclusion
that did not follow from OCK's event identities alone. It obtains the endpoint
marginal by pathwise counting and disintegration, not by inserting a future
observable into an incoming compensator identity.

For the one fixed law, carrier, B, and a>0 in the candidate, the normalized
Palm mean fraction of the following window spent on S tends to one. Both
marginals are uniformly integrable against the same finite measure rho; this
is precisely the extra fact that permits fixed Borel approximation under the
changing Palm measures.

The candidate correctly retains the qualifications that the law, carrier,
observable, and a are fixed during the j-limit. It provides no rate usable
at the shrinking plane-distance threshold r_j/8 and no target resolution.

## Fragile-step reconstruction

### 1. Define the scaled coupling and check its mass

Let W_t=(t,X_t,V_t), W_tau^-=(tau,X_tau,V_(tau-)), and define the finite
coupling gamma_j on pairs of phase points by

    gamma_j(F) = r_j^sigma E sum_(tau a j-trigger)
                     (1/h_j) integral_0^(h_j)
                            F(W_tau^-,W_(tau+u)) du.

Its first marginal is beta_j. Its second marginal is nu_j because

    r_j^sigma/h_j = 1/a,

and pathwise summing the indicator that a trigger window covers t gives
C_j(t)=N_j(((t-h_j)^+,t]). A choice of inclusion at t-h_j or t changes the
formula only at finitely many times for each fixed shell and path; those
times have zero dt-measure. Each trigger is based in E inside
[eta,T-eta], and h_j<=eta, so no positive part of its following window is
lost at the horizon.

Therefore both marginals have the common mass

    m_j = r_j^sigma K_j,
    a_0 M_B <= m_j <= a_1 M_B.

In particular m_j is bounded away from zero because the fixed M_B is positive.
The candidate's probability E_Palm,j is exactly gamma_j/m_j. Its normalization
does not need m_j to converge, only the displayed two-sided bounds.

### 2. Incoming compensation is predictable and gives beta_j<=C rho

Write lambda_j(s) for the j-trigger intensity. Its defining pre-jump tests
are predictable, and its annular angular mark integral gives

    0<=lambda_j(s)<=a_1 r_j^(-sigma).

For a nonnegative bounded Borel phi on phase spacetime,
phi(s,X_s,V_(s-)) is predictable. Consequently ordinary compensation gives

    beta_j(phi)
       =r_j^sigma E integral_0^T
                 phi(s,X_s,V_(s-)) lambda_j(s) ds
       <=a_1 E integral_0^T phi(s,X_s,V_(s-)) ds
       =a_1 rho(phi).

The last equality follows pathwise because V_s=V_(s-) outside the countable
jump set of a cadlag path. Monotone extension handles all nonnegative Borel
phi. This proves PCR4. No endpoint or other future value appears in this
compensator identity.

### 3. Bounded-rate counts have uniform recent-window moments

For deterministic s<=t with t-s<=h_j and theta>0, the compensated counting
exponential, started at s, is a nonnegative local martingale and hence a
supermartingale:

    L_u = exp(theta (N_j(u)-N_j(s))
                 -(exp(theta)-1) integral_s^u lambda_j(v)dv),
    s<=u<=t.

This is the exponential for the simple counting process of actual triggers.
Localizing, using its nonnegativity, and then applying conditional Fatou gives
E[L_t | F_s]<=1; no true-martingale equality is needed. Since the compensator
increment is bounded pathwise by a_1 r_j^(-sigma)h_j=a_1 a,

    E[exp(theta(N_j(t)-N_j(s))) | F_s]
          <=exp(a_1 a(exp(theta)-1)).

Take s=(t-h_j)^+. This proves the recent-count exponential bound uniformly
in t and j. Since x^p<=C_(p,theta) exp(theta x) for x>=0, every finite p>1
has a uniform moment bound E C_j(t)^p<=C_(p,a). The rate and count can be
fully adaptive; this calculation requires neither independence nor a Poisson
law conditional on the carrier or on the final count.

### 4. Endpoint domination uses the fixed phase occupation measure

On the finite measure space ([0,T] times Omega, dt dP), the map
(t,omega) -> W_t(omega) pushes the measure forward to rho. The endpoint
measure is the pushforward of C_j(t)/a times dt dP. Hence nu_j is absolutely
continuous with respect to rho. Its density is represented, in the usual
rho-almost-everywhere sense, by

    f_j(W_t) = (1/a) E_dt_dP[C_j(t) | W_t].

The time coordinate is included in W_t. One can normalize dt dP by T to
interpret the conditional expectation on a probability space; its value is
unchanged. Conditional Jensen therefore yields

    integral f_j^p d rho
        <=a^(-p) integral_0^T E C_j(t)^p dt
        <=C_(p,a,T).

This proves PCR6. Dependence of recent trigger counts on the present endpoint
does not cause a problem: conditional expectation can increase the density
on some phase sets, but Jensen bounds its Lp norm. General underlying sample
spaces also cause no difficulty; conditional expectation and the
Radon--Nikodym derivative suffice without pointwise conditional path laws.

Together with beta_j<=a_1 rho, this proves uniform integrability of both
marginals against the very same finite measure rho. The endpoint constant
can diverge as a decreases to zero; PCR keeps a fixed as required.

### 5. Diagonal concentration survives the trigger Palm normalization

At a j-trigger tau, the incoming speed is at most B and the jump is at most
2r_j. The actual-law maximal estimate after tau gives, for fixed sufficiently
small epsilon>0,

    P(sup_(0<=u<=h_j)|V_(tau+u)-V_tau|>epsilon | F_tau)
                                  <=C h_j epsilon^(-sigma).

Only arbitrarily small fixed epsilon are needed for the limiting argument.
Enumerate the finite-rate j-triggers as stopping times, multiply by their
F_tau-measurable existence indicators, and use the tower property. Summing
and dividing by K_j gives the identical bound for a trigger selected by the
normalized Palm average. This does not assume independence of the trigger
and its future row. Uniform sampling of u cannot increase the probability of
the supremum failure event.

On the complementary event,

    |V_(tau+u)-V_(tau-)| <= 2r_j+epsilon,
    |X_(tau+u)-X_tau| <= h_j(B+2r_j+epsilon),
    |(tau+u)-tau| <= h_j.

The position estimate follows from X'=V on the same actual path. For a
bounded uniformly continuous g, its modulus applied to these distances,
plus 2||g||_infinity times the failure probability, gives exactly the bound
in PCR3. Let j tend to infinity first, then epsilon tend to zero. Thus the
mean difference vanishes for every g in C_c, and the coupling concentrates
on the diagonal in probability.

### 6. The Borel approximation step is uniform in j

Fix p>1 and q=p/(p-1). The finite Borel measure rho on Euclidean phase
spacetime is Radon, so each bounded Borel g admits g_m in C_c with
||g-g_m||_(L^q(rho))->0. If needed, clip g_m to the bound of g; clipping
preserves continuity and compact support because it fixes zero. Finite mass
then also gives L1 convergence.

For every j, the marginal error in the scaled coupling is bounded by

    gamma_j(|g-g_m|(first)+|g-g_m|(second))
      <=a_1 ||g-g_m||_(L1(rho))
          +sup_j ||f_j||_(Lp(rho)) ||g-g_m||_(Lq(rho)).

Dividing by m_j>=a_0 M_B gives one approximation-error bound uniform in j
for E_Palm,j. The triangle inequality, convergence for the fixed continuous
approximant g_m, and then m->infinity prove PCR1 for the original fixed
bounded Borel g. The order of limits is valid precisely because this error
bound is uniform in j. Diagonal concentration alone would not justify the
Borel extension; both dominated marginals supply the missing ingredient.

### 7. The carrier conclusion and the relationship to OCK

The set S in PCR1 is Borel, since E,n,c are Borel. CPK's compensated incoming
trace and the trigger definition give W_tau^- in S almost surely at every
actual trigger. Apply PCR1 with g=1_S. Its incoming value is identically one,
so the mean absolute difference equals

    1-Pi_j[(1/h_j) integral_tau^(tau+h_j) 1_S(t,X_t,V_t)dt].

This proves PCR2. The other two indicated carrier tests are supersets of S
with values at most one, so their return fractions also tend to one. Markov's
inequality applied to the nonnegative deficit proves the stated convergence
in Palm probability for every fixed epsilon>0.

The normalized roughness clock of OCK satisfies R/h_j<=1. On the low-noise
event G, OCK6 identifies it with the bounded-velocity E return fraction.
Consequently PCR also gives the concrete combined estimate

    liminf_j Pi_j(R_(tau,j)/h_j) >= 1-C_0 a.

Indeed its difference from the full carrier fraction is at most 1_(G^c),
whose Palm expectation is at most C_0 a. This normalized lower bound comes
from PCR's additional argument, not from OCK's event equalities alone, so it
does not invalidate the earlier OCK audit's statement about what OCK supplied.

## Remaining limits and verification status

The proof is valid for every fixed bounded Borel observable. It does not give
a uniform rate as that observable varies with j, as the law varies, or as
a tends to zero along j. In particular, approximation of the fixed normal
and center only controls their unnormalized change. It cannot supply a bound
for change divided by r_j or the event that the change exceeds r_j/8.
The simultaneous carrier-return and scale-significant plane-roughness
conclusions are therefore compatible.

An independent delegated reconstruction of the count-moment, incoming
domination, endpoint Lp, and Borel approximation steps reached the same
PASS verdict. No candidate or dependency was edited. This is a written
mathematical audit, not formal verification or a proof of the target theorem.

## Addendum: PCR6/PCR9 qualitative diagonal corollary

**PASS.** The new corollary is valid and introduces no uniform-in-a estimate.
The candidate version for this addendum is
`da1e9915be666aedbea3053933f3f0b5339200d4`; all preceding proof text is
unchanged. The phrase "decreasing to zero" here means nonincreasing, as
specified by the explicit constant-on-blocks construction.

To reconstruct the selection, choose any positive admissible constants
b_m decreasing to zero. For each m, fixed-a PCR2 supplies a deterministic
threshold L_m such that the mean carrier deficit at a=b_m is at most 1/m
for every j>=L_m. Set J_1>=L_1, also large enough to retain the whole
trigger window, and recursively choose an integer

    J_(m+1) >= max(L_(m+1), J_m+1,
                         J_m+ceil(1/b_m)).

Put a_j=b_m for J_m<=j<J_(m+1), and assign any compatible positive values
to the finitely many earlier indices. Every j in block m then satisfies
the deficit bound for b_m. Since J_m increases without bound, the block
index tends to infinity as j tends to infinity. Thus the mean carrier
deficit tends to zero. Also a_j tends to zero, and each complete block
contributes at least one to sum_j a_j, so that series diverges. Increasing
the next threshold only lengthens an already valid block and cannot spoil
its fixed-a estimate.

For this deterministic sequence, CPK's actual-law maximal estimate applies
separately at each shell with h_j=a_j r_j^sigma, giving Palm low-noise
failure at most C_0 a_j. OCK6's pathwise triangle argument is valid for
each such deterministic window; it did not require one constant a across
shells. With A_j denoting the bounded-velocity E return fraction and U_j
the rough-plane return fraction displayed in PCR9, it gives

    0<=U_j<=1,       U_j=A_j on G_j,
    Pi_j(U_j) >= Pi_j(A_j)-Pi_j(G_j^c)
              >= 1-1/m-C_0 b_m

on block m. The incoming graph carrier S is contained in the bounded-velocity
E carrier, so PCR2's deficit bound supplies the stated lower bound for A_j.
Using V_t rather than V_(t-) changes no time integral. This proves the second
PCR9 limit, while the first follows directly from the block construction.
Finally h_j/r_j^sigma=a_j tends to zero, exactly as asserted.

This is an existence statement for a sequence selected using the fixed law
and carrier. It permits no prescribed decrease speed, provides no uniform
control across laws or carriers, and does not control moving Borel tests.
It is compatible with the earlier warning that the endpoint Lp constants
need not remain bounded when a decreases. No source/current estimate or
contradiction at the moving plane-distance threshold is obtained.
