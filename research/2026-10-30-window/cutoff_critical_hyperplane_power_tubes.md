# A power tube estimate at the exact critical hyperplane exponent

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete auxiliary candidate; independent audit requested.

The new estimate improves QCG's stretched logarithm to a positive power.
After a successful trial, decompose the remaining velocity excursion into
geometrically shorter blocks. A bad block has a small probability and
leaves a shorter actual continuation, to which the same tube estimate is
applied inductively. A finite backward induction closes a power barrier.
No rate of terminal martingale convergence or Markov property is used.

## CHP1. Actual-law statement and exact additional geometric premise

Use the actual conservative law of SHP1/QCG1 in any d>=1 and any
0<sigma<2. Thus X'=V, V is cadlag, its predictable stable jump component
is increment-even with density between lambda and Lambda times
|w|^(-d-sigma), its symmetric-truncation drift is zero, and it has no
continuous martingale part. Additional uncompensated receiving resets
may have arbitrary predictable marks and total rate at most one fixed
Q<infinity. There is no other continuous velocity drift. Coefficients
may depend on all retained past information. No initial moment, Markov
property or phase density is assumed.

Fix tau>0, B>=1, r_0>0 and H<infinity. At a deterministic terminal
time t>=tau, let E be a compact spatial carrier and let n:E->R^d,
c:E->R be continuous, with |n|=1. Assume for x,y in E, |x-y|<=r_0,

    B|n(x)-n(y)|+|c(x)-c(y)| <= H |x-y|^gamma,
    gamma=1/(1+sigma).                               (CHP1.1)

There are kappa>0 and C<infinity, depending only on
d,sigma,lambda,Lambda,tau,Q,H,r_0, such that

    P(X_t in E, |V_t|<=B,
                  |n(X_t).V_t-c(X_t)|<=epsilon)
          <= C epsilon^kappa,       0<epsilon<1.     (CHP1.2)

B enters through the combined bound in (CHP1.1). The constants do not
depend on the initial law, terminal time, carrier location/diameter,
absolute center size, or actual predictable row. One can choose the
power with the structural lower bound

    kappa >= c_(d,sigma,lambda,Lambda) (1+H)^(-(1+sigma)).
                                                            (CHP1.3)

The exponent can be independent of the fixed reset rate Q and positive
observation age; the multiplicative constant and admitted initial trial
scale generally depend on them. No uniform multiplicative bound as
Q tends to infinity is asserted.

Bounded nonclosed Borel carriers satisfying the same restricted modulus
are allowed by continuous extension to their compact closures and a
fixed adjustment of r_0. Arbitrary Borel dependence of the geometric
data on deterministic terminal time is permitted. Uniform quantitative
statements retain the same displayed parameters at every such time.

## CHP2. One fixed critical trial family

Put p=1+sigma and delta=1/100. The exact original-law one-jump trial
from SHP3 has a structural small-intensity threshold q_0 and a positive
conditional success constant. Decrease q_0 or that constant when needed
so all probabilities introduced below are at most 1/2.

Choose

    A=C_0(1+H)^(p/sigma),       q=A^(-sigma),          (CHP2.1)

where C_0 is a sufficiently large structural constant. Then

    q<=q_0,        H(2A)^gamma<=A/8.                 (CHP2.2)

Choose one h_0>0, independent of epsilon, satisfying

    h_0<tau,
    2A h_0^(p/sigma)<=r_0,
    R_0=A h_0^(1/sigma)<=1,
    Qh_0<=c_0 q/4,                                 (CHP2.3)

where c_0 q is a structural lower bound for the trial before resets.
The last condition is omitted if Q=0, and c_0 may be decreased to at
most one. All smaller h have R(h)=A h^(1/sigma) and satisfy the same
geometric and reset conditions.

For any fixed 0<theta<=1/16 and h<=h_0, the annulus
[t-h,t-theta h] has the SHP trial A_h: select the partial-carrier
reference and sign from the history at t-h, have one appropriate jump
near time t-h/2 and mark near the selected signed R(h)n_0, control the
smaller compensated martingale, and require no extra reset on this
annulus. There is a structural c_*>0 with

    P(A_h | F_(t-h))>=p_*:=c_* q>0.                (CHP2.4)

Take p_*<=1/2. The lower bound is uniform for theta<=1/16, since the
midpoint jump window remains strictly inside the annulus.

If the total actual velocity excursion after t-theta h is at most
delta R(h), SHP4 gives terminal hyperplane residual greater than R(h)/2
on X_t in E, |V_t|<=B. Indeed the critical freezing error is

    H(2hR(h))^gamma <= R(h)/8.                      (CHP2.5)

The partial reference is past measurable. If it does not exist, the
successful path lands strictly inside a ball disjoint from E. No normal
or center is evaluated outside E.

## CHP3. Decompose the future into summable velocity thresholds

Fix one trial scale h and abbreviate R=R(h). Its remaining future is
partitioned into deterministic blocks

    I_k=[t-h theta^(k+1), t-h theta^(k+2)],  k>=0.

Let D_k be the event that the actual velocity oscillation relative to
the left endpoint of I_k exceeds delta R w_k, where

    w_k=(1-theta^(1/(2sigma))) theta^(k/(2sigma)),
    sum_(k>=0) w_k=1.                              (CHP3.1)

If no D_k occurs, the sum of the blockwise velocity changes is at most
delta R. Cadlag paths have a left limit at t, and the absolutely
continuous stable and reset compensators imply no jump at this fixed
deterministic t. The same bound therefore holds over the entire future
[t-theta h,t], including its endpoint. Consequently, whenever R>=4epsilon,

    G_epsilon intersect A_h subset union_(k>=0) D_k,
    G_epsilon={X_t in E, |V_t|<=B,
                          |n(X_t).V_t-c(X_t)|<=epsilon}.
                                                            (CHP3.2)

This is only a union bound; no independence or disjointness is claimed.
Each D_k is measurable at the right endpoint of its own block.

The conditional maximal estimate for the stable component, plus the
probability of any extra reset, gives at the left endpoint of I_k

    P(D_k | F_(t-h theta^(k+1)))
      <= C h theta^(k+1) (delta R w_k)^(-sigma)
                                      +Qh theta^(k+1).

Since hR^(-sigma)=q, theta<=1/16 and sigma<2 imply
1-theta^(1/(2sigma))>=1/2. The reset choice in (CHP2.3) gives Qh<=q.
Thus a structural K<infinity satisfies

    P(D_k | F_(t-h theta^(k+1)))
       <=p_k:=K q theta^(1+k/2),       k>=0.         (CHP3.3)

The same bound holds under every retained initial history. It neither
removes the small feedback marks nor inserts a conditional noise-free
process. An upper bound larger than one would still be legitimate,
though the final choice of theta makes the relevant sum small.

## CHP4. The conditional recurrence

Set h_j=h_0 theta^j and R_j=A h_j^(1/sigma). All histories before
t-h_j may be retained. Suppose that for every admissible continuation,
under every such retained history, the terminal tube probability after
a remaining horizon h_l is bounded by a deterministic number U_l for
each l>j. These are induction hypotheses, not a Markov assumption.

For the trial A_j=A_(h_j), put

    a=P(A_j | F_(t-h_j)),       p_*<=a<=1.

Its complement is measurable by t-h_(j+1), so the first induction bound
gives, conditionally on F_(t-h_j),

    P(A_j^c intersect G_epsilon | F_(t-h_j))
                       <=(1-a) U_(j+1).             (CHP4.1)

For the future event D_k associated with this trial, its right endpoint
is t-h_(j+k+2). The event A_j intersect D_k is measurable there. The
induction hypothesis at that endpoint and then the conditional maximal
bound at the block's left endpoint give

    P(A_j intersect D_k intersect G_epsilon | F_(t-h_j))
       <=U_(j+k+2) P(A_j intersect D_k | F_(t-h_j))
       <=a p_k U_(j+k+2).                           (CHP4.2)

The second step is valid because A_j is already measurable at every
future block's left endpoint. No independence between A_j, D_k and
the terminal event is used. Summing (CHP4.2) and using (CHP3.2) yields
the exact induction estimate

    P(G_epsilon | F_(t-h_j))
       <= (1-a)U_(j+1)
                    +a sum_(k>=0) p_k U_(j+k+2),    (CHP4.3)

whenever R_j>=4epsilon. In contrast to the first-success-only estimate,
each future excursion pays both its own probability and the bound for
the genuine remaining terminal continuation.

## CHP5. A finite backward induction closes the power barrier

Choose theta>0 once and for all, depending only on the structural
constants, with

    theta<=1/16,       theta<=1/(16K q_0).           (CHP5.1)

Put r=1-p_*/4, so 7/8<=r<1. The geometric sum obeys

    S_r:=sum_(k>=0) p_k r^(-k-2)
        =K q theta r^(-2)/(1-sqrt(theta)/r)
        <=1/2.                                    (CHP5.2)

The constants in (CHP5.1) are deliberately nonsharp. In particular
sqrt(theta)/r<1, and the prefactor apart from Kqtheta is less than two.

For epsilon<R_0/4, let N be the first index for which R_N<4epsilon.
Define the deterministic barrier

    U_j=r^(N-j),       0<=j<N,
    U_j=1,            j>=N.                        (CHP5.3)

The estimates at j>=N are the trivial probability bound. Assume the
claim has been established for all l>j. For every k>=0,

    U_(j+1)<=U_j/r,
    U_(j+k+2)<=U_j r^(-k-2).

These inequalities remain true when an index crosses N, since the
uncapped exponential then exceeds one. By (CHP4.3),

    P(G_epsilon | F_(t-h_j))
       <=U_j[(1-a)/r+a S_r]
       <=U_j[(1-p_*)/r+p_*/2]
       <=U_j(1-p_*/4)
       <=U_j.                                     (CHP5.4)

The coefficient is decreasing in a because S_r<=1/2<1/r. The displayed
algebra uses (1-p_*)/(1-p_*/4)<=1-3p_*/4. This proves the induction
step for every conditional continuation simultaneously. Backward
induction from the finite boundary N therefore gives

    P(G_epsilon | F_(t-h_0))<=r^N.                  (CHP5.5)

There is no limiting assertion about a conditional terminal event.
Only the blockwise deterministic endpoint's lack of a fixed-time jump
was used in the future decomposition.

Writing L=log(R_0/(4epsilon)), the threshold condition gives

    N=floor(sigma L/log(1/theta))+1.

Consequently, with

    kappa=sigma log(1/r)/log(1/theta)>0,             (CHP5.6)

one has

    P(G_epsilon)<=r^N
                 <=(4epsilon/R_0)^kappa.           (CHP5.7)

For epsilon>=R_0/4 the same expression is at least one, so (CHP1.2)
follows for the whole stated range with C=(4/R_0)^kappa. Finally
log(1/r)>=p_*/4=c_*q/4 and (CHP2.1) give (CHP1.3).

## CHP6. Conditional covariance and projected power integrability

Use exactly the complete-stopped-occupation setup of QCG6/PWI. In
particular pre-exit velocities are bounded, the complete weighted
moment current has uniformly bounded divergence D_0 including its true
endpoint, and observation is restricted only afterwards to a fixed
strip [tau,T] and bounded spatial region.

On E_z={det C_v<z}, assume the conditional minimum-direction/mean-center
fields obey the SAME critical bound (CHP1.1), uniformly in z and over
the family. Their conditional variance is at most z^(1/d). This is an
additional geometric selection premise, not a consequence of PSH.
Conditional Chebyshev and (CHP1.2), integrated over physical time, give

    mu(E_z)<=C epsilon^kappa+T z^(1/d)epsilon^(-2).

Choose epsilon=z^(1/[d(kappa+2)]). Then

    mu(E_z)<=C z^delta_*,
    delta_*=kappa/[d(kappa+2)]>0.                  (CHP6.1)

PWI's bounded-velocity determinant comparison and exact split imply

    mu(A_set)<=C |A_set|^eta_*,
    eta_*=delta_*/[(d+1)delta_*+1]>0.              (CHP6.2)

The compensated-integrability theorem and the full stopped-current
divergence estimate remain the explicitly sourced inherited PWI inputs.
No spatial-cut boundary trace is added. This now reaches a positive
power projected-integrability modulus at the pure critical exponent,
under the same uniform normal-selection premise.

## CHP7. Inheritance, proper scope and remaining problem

Frozen inputs read/reconstructed in this run:

- SHP, cutoff_sparse_hyperplane_exclusion_all_dimensions.md,
  11169960ee326f45097f1dff5d8167f3aad8ee2a; independent scalar audit
  d3c20fbad635dd19e220edddb4f70904443b73f1.
- QCG, root_quantitative_critical_hyperplane_tubes.md,
  a15310896cf7bc4c89125095f8cec0cc35b46ea9; independent audit
  80899efd14dfb8015cc9b82d5d08c91c8e093868.
- RHE, regular_conditional_hyperplane_exclusion_20261027a.md,
  61166efc0d4d9666c7e2b7170fdff03200d849e3, supplies the inherited
  supercritical power-tube/covariance architecture.
- PWI, projected_weighted_compensated_integrability_20261027a.md,
  1d762b3b0f152ea96e8d4ef8a0125599f144223c, read in full for the exact
  determinant split and its sourced compensated-integrability theorem.

The new ingredient is the future-block conditional recurrence and its
finite power barrier. It strengthens the pure-critical QCG estimate;
QOG still treats general Osgood moduli that need not obey a fixed critical
power. No existing supercritical result is relabeled as new.

For a fixed scalar velocity graph, or varying hyperplanes with the
stated critical modulus, this is an unconditional actual-law estimate.
For conditional covariance fields it is a proper geometric criterion.
Nothing here constructs those fields with the required regularity from
arbitrary measurable rows, gives arbitrary Borel graph exclusion, or
resolves the unrestricted Holder target. CVR's bounded positive-age
spines fit the finite-reset scope for each fixed truncation; the constants
are not asserted uniform in an unbounded source-rate truncation.
