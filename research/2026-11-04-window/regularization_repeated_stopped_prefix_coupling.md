# Repeated coupling through genuine stopped prefixes

Date: 2026-11-04. Author: /root/kinetic_regularization.
Status: written auxiliary candidate; independent reconstruction requested.
Abbreviation: RSP. The exact unrestricted Hölder target remains unresolved.

This strengthens LCC's deterministic-endpoint coupling by using a joint
(time, phase) component inside each unit interval of log time. The construction
retains each complete original path law and its stopping-time supermartingales.
On failed trials the two candidate times may differ. No common continuous-time
two-path martingale filtration is asserted.

Sources inspected: root_log_time_completion_coupling.md, frozen
dddfdbce6a74941797bc3a91ced9b9736ed1ddc9; its independent reconstruction
regularization_audit_log_time_completion.md, frozen
a3ea0e17df53599c8994aa570e6cc8e92591b67f; SOC's actual completion and additive
two-mark component; TCO's stopped two-mark geometry. The quantitative stopped
OU component and alternating-prefix construction are written below.

## RSP1. Setup and statement

Use the actual original-plus-completion law of LCC. In normalized log time
q=log(1+t), its completed phase Z^r=(xi^r,eta^r) has drift

    xi'=eta-a xi,       eta'=-b eta,
    a=1+1/sigma,        b=1/sigma,

and predictable even stable multiplier Lambda on |w|<=r, with the old
multiplier between lambda and Lambda on |w|>r. Its deterministic baseline is

    a_0^r(w)=Lambda 1_(|w|<=r)+lambda 1_(|w|>r),

and its total coarse potential rate is

    M_r=(Lambda-lambda)nu{|w|>r} <= C r^(-sigma).

The old phase Z, immutable tag, full old readouts, and completion noise are
all retained. Work on standard Borel retained path spaces, as in the LCC audit.

For each compact K and each integer j there is a bounded stopping rule
rho_j in [j,j+3/4] and one common subprobability measure zeta_{r,j} on
(time, phase) such that every complete incoming history with Z^r_j in K obeys

    Law(rho_j,Z^r_(rho_j) | incoming history) >= zeta_{r,j},

with

    zeta_{r,j}(all) >= c_K (1+M_r)^(-1-2sigma).          (RSP1)

The measure is a deterministic translate in time of a fixed measure. Its
phase support has bounded spatial coordinate and velocity radius O(1/h),
where h=c_K/(1+M_r). No uniform compactness of the successful endpoint is
claimed.

For two original-plus-completion laws with bounded initial beta moments,
0<beta<min(1,sigma), there is a coupling and a common-on-success bounded
candidate time theta such that, for

    N <= C r^(-sigma-2sigma^2),

the probability of success before log time N is at least 1/2. On success
their completed phases and physical times coincide. The original normalized
phases satisfy

    E[1_success |Z^0_theta-Z^1_theta|]
      <= C[r^(1-sigma/2) sqrt(log(N+2))+r log(N+2)].      (RSP2)

Each old supermartingale, sampled at the alternating candidate/grid stages,
remains a supermartingale in the joint stage filtration. Consequently its
fidelity or source budget may be stopped at the first successful candidate,
provided the original process/readout is within the scope of that budget.

## RSP2. Completion error uniformly over continuous log time

The candidate stop in RSP1 need not lie on the integer grid. Here is the
needed strengthening of LCC2.

Let D_eta=eta^r-eta and D_xi=xi^r-xi. They solve

    dD_eta=-b D_eta dq+dN_q,
    dD_xi=(D_eta-a D_xi)dq,

where N has jumps at most r and predictable trace bracket rate at most
C r^(2-sigma). On the unit interval [j,j+1] define

    H_j(u)=integral_j^(j+u) exp(b(s-j))dN_s, 0<=u<=1.

Every component of H_j is a martingale, has jumps bounded by exp(b)r and
predictable bracket at most C_sigma r^(2-sigma). The compensated exponential
supermartingale and optional stopping at its first crossing give

    P(sup_(0<=u<=1)|H_j(u)|>z)
       <=C exp[-c min(z^2/r^(2-sigma),z/r)].            (RSP3)

This is a maximal martingale bound on an actual unit interval, not a claim
that the OU convolution is itself a martingale. The mild formula gives

    sup_[j,j+1]|D_eta|
        <=|D_eta(j)|+sup_[0,1]|H_j|,

and

    sup_[j,j+1]|D_xi|
        <=|D_xi(j)|+C sup_[j,j+1]|D_eta|.

Use LCC's fixed-grid Bernstein estimate for the initial values, union-bound
RSP3 over at most N+1 intervals and 2d components, and integrate the tail.
The result is

    E sup_(0<=q<=N)(|D_eta(q)|+|D_xi(q)|)
       <=C[r^(1-sigma/2)sqrt(log(N+2))+r log(N+2)].     (RSP4)

The same bound holds for any smaller random time selected by the eventual
coupling, since each entire marginal path law is retained. In particular
there is no inappropriate conditional-centering assertion at that time.

## RSP3. Literal drivers and the candidate stopping rule

LCC3's causal extension supplies independent deterministic baseline and
potential Poisson drivers while preserving the old-plus-completion law.
Further split from the deterministic baseline the selected channel

    j_h(dw)=(lambda/2) 1_(A_-/h<|w|<A_+/h) nu(dw).

The structural constants A_- and A_+ will be fixed after K and the common
target are chosen. Its rate mu_h is C_A h^sigma. The remaining baseline
still has an even upper stable bound. Its lower bound is not needed below.

Choose h=c_K/(1+M_r), with c_K sufficiently small that h<1/32 and all
remainder estimates below hold. Starting at log time j, let S_1 be the
first selected-channel jump after j+1/4. If S_1>j+1/2, set rho_j=j+3/4.
Otherwise let S_2 be the next selected-channel jump and set

    rho_j=min(S_2,S_1+h,j+3/4).

This is a genuine bounded stopping time in the single path's augmented
causal filtration. The first selected jump is not chosen retrospectively.
The two candidate times will only be coupled after their stopped-prefix
laws have been formed.

## RSP4. A common joint time-phase component

Fix the absolute target-time interval

    J_j=[j+3/8,j+7/16].

For q in J_j integrate first-jump times u in [q-h,q-h/2].
All such u lie in (j+1/4,j+1/2). On the subevent described below,
rho_j=S_2=q and g=q-u lies in [h/2,h].

### Prefix mass before the first jump

The uniform conditional stable moment estimate from a compact starting
phase gives a larger compact K' such that

    P(Z^r_(u-) notin K' | incoming history)<=1/8

at every u in the first-jump window. Choosing h small also gives probability
at most 1/8 of any selected-channel jump in [j+1/4,u). Hence

    P(Z^r_(u-) in K', no earlier selected jump | incoming history)
        >=3/4.                                         (RSP5)

No independence of these two prefix events is asserted or needed. The
first selected jump has its literal deterministic compensator, so RSP5
may be integrated against its mark/time intensity. This avoids conditioning
the prefix on a future steering event.

### The short interval after the first jump

Require no coarse potential atom in (u,q), and no selected jump between
the first at u and the second at q. Their factors are

    exp(-M_r g) and exp(-mu_h g),

uniformly bounded below. Conditional on the actual first-jump history,
the remaining baseline is an independent additive OU noise. Its velocity
increment supremum is at most epsilon/h, and its integrated spatial
increment at most C epsilon, with probability at least 1/2, uniformly in
u,g and the first mark.

Indeed the upper stable maximal estimate on a time interval of length
g<=h gives failure probability at most C epsilon^(-sigma)h^(1+sigma).
The fixed OU coefficients change only the constant. Choose epsilon small
after the target margins, then c_K small enough. This good remainder is
independent of the two selected marks and their potential-quiet event.

### The endpoint map at the second selected jump

Put B(g)=exp(-bg)-exp(-ag), C(g)=exp(-bg). If z is the phase immediately
before the first selected jump, R=(R_x,R_v) is the remaining baseline
increment, and w_1,w_2 are the two selected marks, then

    xi_q = [exp(A g)z]_x+B(g)w_1+R_x,
    eta_q=[exp(A g)z]_v+C(g)w_1+w_2+R_v,              (RSP6)

where A is the triangular OU drift matrix. The second jump has remaining
age zero. The phase Jacobian with respect to (w_1,w_2) is exactly B(g)^d,
comparable to h^d.

Choose a large fixed A0, much larger than the compact K' and the good
spatial remainder bound. Use a common target rectangle

    D_h=B(A0 e_1,epsilon_0) times h^(-1)B(0,epsilon_0),

where epsilon_0 is a small structural constant. The first inverse mark
has size comparable to A0/h. The second is its negative up to the target
velocity, initial velocity, OU O(h) correction, and good velocity remainder.
Taking the mark annulus sufficiently wide makes BOTH inverse marks belong
to (A_-/h,A_+/h), uniformly in all allowed prefixes, gaps, and remainders.

Each selected mark density on this annulus is at least c h^(d+sigma).
Thus, for every q in J_j and z' in D_h, the joint stopped density is at least

    c h^(2d+2sigma) h^(-d)
          integral_(q-h)^(q-h/2) du
       =c h^(d+1+2sigma).

The prefix factor RSP5, good remainder probability and quiet factors are
already uniformly positive and included in c. Since |D_h|=c h^(-d),
integration over the fixed time interval J_j yields mass c h^(1+2sigma).
This proves RSP1. The conclusion is about the joint (q,Z^r_q) law, so
physical time has not been erased.

## RSP5. Alternating stopped prefixes and deterministic-grid continuations

At a deterministic grid j, retain both entire own histories up to j.
For each branch let P_i be its actual conditional law of the stopped
prefix through its own rho_{i,j}, including all old variables, completion
noise and the stopping record. If both completed starting phases are in K,
couple the outcomes (rho_{i,j},Z^{r,i}_{rho_{i,j}}) using the common
zeta_{r,j} part. Its common mass eta can be chosen independent of j and
the histories, with 0<eta<=1/2. Then disintegrate P_i over its own outcome
and sample its stopped prefix from its own conditional law.

At this CANDIDATE stage the two times can differ. On the common-component
event they agree, and so do the completed phases. The common-component
coin is part of the stage sigma-field.

Regardless of success or failure, extend branch i from its actual
stopped prefix at rho_{i,j} to j+1 using its OWN regular conditional future
law. Given the JOINT pair of stopped prefixes, this future law is chosen
to depend only on that branch's own stopped prefix. The other branch's
record is not used to tilt its future. This restores a common deterministic
grid for the next trial. One may still record the first success and ignore
later path extensions in the final stopping experiment.

Formally the stage times are

    T^i_(2j)=j,
    T^i_(2j+1)=rho_{i,j},
    T^i_(2j+2)=j+1.

For any retained old supermartingale Y^i, optional sampling on its own
single-path law gives

    E[Y^i_(T^i_(m+1)) | own retained stage history]
        <=Y^i_(T^i_m).

Because the coupled transition at EVERY stage has exactly that conditional
marginal given the joint stage past, the same inequality holds conditional
on the joint stage sigma-field. This is the required preservation.

The full marginal path laws are unchanged by the alternating construction.
There is no assertion that both old processes remain martingales in a
single common continuous physical-time filtration. Such an assertion is
unnecessary and does not follow from endpoint/prefix disintegration.

## RSP6. Repeated success and original-path fidelity

The uniform beta moment gives one compact K with

    P(either completed phase at integer j lies outside K)<=epsilon

at every deterministic j. With S_j the event of no prior success,

    P(S_(j+1)) <=(1-eta)P(S_j)+eta epsilon.

Thus P(no success by N)<=(1-eta)^N+epsilon. Take epsilon=1/4 and
N=ceil(log(4)/eta). RSP1 gives

    N <= C(1+M_r)^(1+2sigma) <= C r^(-sigma-2sigma^2).

The first successful candidate stage, capped by the final deterministic
grid, is a bounded stopping index for the joint STAGE filtration.
Each old supermartingale can therefore be sampled there. On success both
physical candidate times are equal; denote their common log time by theta.
Original phases differ by the two completion errors, so RSP4 gives RSP2.

For common deterministic readouts F_q:phase->[0,1] with global normalized
Lipschitz constant at most L, the same argument gives the explicit gate

    1/2 <= E|F_(theta_0)(Z^0_(theta_0))|
             +E|1-F_(theta_1)(Z^1_(theta_1))|
             +C L[r^(1-sigma/2)sqrt(log(N+2))+r log(N+2)].   (RSP7)

Here theta_i is that branch's candidate time at the first success, or the
common final grid on failure; on success theta_0=theta_1. The expectation
of each nonnegative error may include failure. Thus distinct failure
times cause no unrecorded time-identification step.

The success endpoint's velocity radius is O(1/h), and the stopping time
can select such rare large normalized velocities. Deterministic-grid
moment bounds do NOT imply a uniform moment bound at this success time.
Any application using bounded-velocity or compact-range decoder hypotheses
must separately pay this fact.

## RSP7. What improves and what remains open

The all-dimensional repeated-trial exponent is sigma+2sigma^2, replacing
LCC's 2sigma+2sigma^2. In d=1 the inherited one-jump deterministic-endpoint
component can improve the trial count further to
O(r^(-sigma(1+sigma))); that separate sharper one-dimensional component
is not required for RSP1--7.

The continuous-time maximal completion error still tends to zero over the
polynomial number of trials at every fixed sigma<2. The coupling uses
actual stopped prefixes, keeps old supermartingale fidelity, and matches
physical time on success. Those are the auxiliary conclusions established
here.

The known raw exponent-alpha modulus still pays a physical dilation of
order exp(alpha N/sigma), and its small completion scale has useful
logarithm only of order log(1/r). Reducing the power of N does not change
that ordering. Neither the old sharp profile nor a terminal Bayes posterior
has been shown to meet RSP7 with vanishing losses and an admissible L.
The target therefore remains unresolved; RSP supplies a stronger genuine
stopping experiment and a precise remaining decoder/source obligation.
