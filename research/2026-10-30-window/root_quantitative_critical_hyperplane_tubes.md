# A quantitative stretched-log tube bound at the exact critical hyperplane exponent

Date: 2026-10-30. Author: /root.
Status: complete auxiliary theorem and conditional covariance consequence;
independent audit requested.

The new step is to sum over the FIRST successful late annulus. Those
events are disjoint, so the future-return error is paid once rather than
once per scale. Choosing the ratio of the annuli as a function of the
terminal tube width gives a quantitative estimate at the exact critical
exponent. No rate of terminal martingale convergence is assumed.

## QCG1. Actual-law statement and all extra regularity assumptions

Use SHP1's existing actual conservative kinetic law in any dimension
and at any order 0<sigma<2. It has X'=V, cadlag velocity, an increment-even
predictable stable component between lambda and Lambda, zero symmetric-
truncation drift and no continuous velocity martingale. It may also have
additional uncompensated receiving resets with predictable total rate
bounded by a fixed Q<infinity and no other continuous velocity drift.
Past-dependent coefficients, reset marks and arbitrary initial laws are
permitted. No Markov property or initial moment is assumed.

Fix tau>0 and a terminal velocity bound B>=1. Let t>=tau. Let E be any
compact spatial set, n:E->R^d a continuous unit normal and c:E->R a
continuous center. Assume, for all x,y in E at distance at most r_0,

    B|n(x)-n(y)|+|c(x)-c(y)|
                       <=H |x-y|^gamma,
    gamma=1/(1+sigma),       r_0>0,       H<infinity.       (QCG1.1)

Then, for 0<epsilon<1,

    P(X_t in E, |V_t|<=B,
                    |n(X_t).V_t-c(X_t)|<=epsilon)
       <=C exp[-c_* sqrt(log(e/epsilon))].               (QCG1.2)

The positive constants depend only on d,sigma,lambda,Lambda,tau,Q,H,r_0
(and on B through the stated combined bound). They are independent of
the initial law, row, terminal time, carrier location/diameter, and the
absolute size of the center. The latter is never estimated in the proof.

Bounded Borel carriers satisfying the same restricted estimate are
permitted by continuous extension to their compact closure, with a fixed
radius adjustment. Countable exhaustion gives qualitative local versions.
Uniform quantitative statements require the displayed parameters to stay
uniform. Arbitrary Borel time dependence of E,n,c is allowed: apply the
estimate at each deterministic time before integrating time.

A fixed unit normal gives the corresponding scalar velocity-graph tube
bound. There is no unrestricted measurable-hyperplane claim.

## QCG2. Uniform trial parameters at the critical exponent

Write p=1+sigma. Fix delta=1/100, and take the structural small q_0 and
rare-event constant c_1 from SPG/SHP. Choose A>=1, depending only on H
and the structural constants, so large that

    q:=A^(-sigma)<=q_0,
    H (2A)^gamma <= A/8.                              (QCG2.1)

The second condition is possible because gamma<1. Choose h_0>0 small
enough that

    h_0<tau,
    2A h_0^(p/sigma)<=r_0,
    R_0:=A h_0^(1/sigma)<=1,
    Q h_0 <= (c_1/4)q.                               (QCG2.2)

The last condition is omitted when Q=0. This is one fixed h_0, independent
of epsilon and of the annulus ratio below. Decreasing the success constant
if necessary, denote by p_*=c_2 q>0 a uniform conditional trial probability
valid after the bounded-reset loss. Constants can be chosen with p_*<1.

For any 0<theta<=1/4 and integers j>=0 put

    h_j=h_0 theta^j,
    R_j=A h_j^(1/sigma),
    h_j R_j^(-sigma)=q.                               (QCG2.3)

The local freezing error is uniformly small:

    Omega_B(2h_j R_j)
      <=H (2A)^gamma h_j^(1/sigma)<=R_j/8.            (QCG2.4)

All spatial arguments lie inside the admitted radius r_0.

## QCG3. The finite trial and return estimates

On the annulus [t-h_j,t-h_(j+1)], select the reference normal and the
sign as in SHP2, entirely inside E near the past ballistic center. Use
its actual one-jump trial A_j. The direction is past-measurable, and
normal/center values outside E are never used. Require no added reset
on the annulus. SHP3 gives

    A_j in F_(t-h_(j+1)),
    P(A_j | F_(t-h_j))>=p_*.                          (QCG3.1)

The lower bound is uniform in theta<=1/4 because the desired midpoint
jump window remains strictly inside the annulus. The original-count,
small-martingale and bounded-reset losses are those of SHP3; Qh_j is
at most Qh_0 and is already paid in (QCG2.2).

Let B_j be a velocity excursion larger than delta R_j on the remaining
interval [t-h_(j+1),t]. The conditional upper bound is

    P(B_j | F_(t-h_(j+1)))
       <=C delta^(-sigma)h_(j+1)R_j^(-sigma)+Qh_(j+1)
       <=D theta,
    D:=C delta^(-sigma)q+Qh_0.                        (QCG3.2)

No independence of the original noise and the reset history is needed.
On A_j intersect B_j^c, SHP4 gives a terminal hyperplane residual at
least

    (1-3delta-1/8)R_j > R_j/2

whenever X_t belongs to E and |V_t|<=B. Consequently, if R_j>=4epsilon
and G_epsilon denotes the tube event in (QCG1.2), then

    G_epsilon intersect A_j subset B_j.               (QCG3.3)

Unlike exact graph exclusion, this is a FINITE collection of trials;
no appeal to an eventual terminal martingale limit is made.

## QCG4. First-success summation removes the number-of-scales loss

Retain N trials j=0,...,N-1 with R_j>=4epsilon. Define

    F_j=A_j intersect intersection_(k<j) A_k^c.

The events F_j are disjoint, and F_j belongs to F_(t-h_(j+1)). Earlier
annuli end before that time, so the past failures are measurable there.
By (QCG3.2)--(QCG3.3),

    P(G_epsilon intersect F_j)
       <=E[1_(F_j) P(B_j | F_(t-h_(j+1)))]
       <=D theta P(F_j).

Therefore

    sum_(j=0)^(N-1) P(G_epsilon intersect F_j)<=D theta. (QCG4.1)

This is the decisive disjointness estimate. Summing P(B_j) directly
would insert a spurious factor N.

Iterating the conditional success lower bound gives

    P(intersection_(j=0)^(N-1) A_j^c)
       <=(1-p_*)^N<=exp(-p_* N).

Splitting according to no success or the first success proves

    P(G_epsilon)<=exp(-p_* N)+D theta.                (QCG4.2)

All inequalities hold under the one original actual law.

## QCG5. Optimize the ratio and obtain the explicit tube modulus

For epsilon<R_0/4 put

    L=log(R_0/(4epsilon)),
    u=log(1/theta)>=log4,
    N=floor(sigma L/u)+1.

Since R_j=R_0 exp(-j u/sigma), every retained R_j is at least 4epsilon,
including the endpoint case of equality. Moreover N>=sigma L/u.
Equation (QCG4.2) gives

    P(G_epsilon)<=exp(-p_* sigma L/u)+D exp(-u).       (QCG5.1)

When L is large enough, take

    u=sqrt(p_* sigma L),
    theta=exp(-u)<=1/4.

Both terms then have the same stretched-log exponent:

    P(G_epsilon)<=(1+D)
                        exp[-sqrt(p_* sigma L)].      (QCG5.2)

For the remaining epsilon range use the trivial probability bound one
and enlarge the constant. Since R_0 is fixed by the displayed data,
this is exactly (QCG1.2), with c_*>0 and finite C depending only on those
data. No hidden epsilon dependence enters A, q, h_0 or p_*.

This estimate need not be optimal. In particular it proves neither a
power tube rate at the critical exponent nor a universal estimate for
arbitrary Borel normals. It is a strictly quantitative improvement over
CEG/SHP's use of terminal-event martingale convergence.

## QCG6. Conditional covariance tail at the EXACT critical exponent

Here is the same proper geometric application as RHE4/CHE3, now at the
pure critical power. Consider a family of actual stopped occupations
whose pre-exit velocities satisfy |V|<=B, with uniformly bounded full
PSH/PWI divergence budget D_0 and fixed finite observation strip
[tau,T] x B_B, tau>0. Apply PWI to the COMPLETE stopped occupation before
restricting its estimate to that observation strip. No new normal trace
for a spatially cut current is assumed.

Let C_v(t,x) be the conditional ordinary velocity covariance, and put
E_kappa={det C_v<kappa}. Assume that, for every family member and kappa,
there are Borel unit normal/center fields on E_kappa with

    c_kappa=E[n_kappa.V | t,x],
    E[|n_kappa.V-c_kappa|^2 | t,x]<=kappa^(1/d),        (QCG6.1)

and their restrictions to EACH fixed-time spatial section obey the SAME
critical bound (QCG1.1), with uniform H,r_0. These are EXTRA hypotheses;
a merely measurable minimum-eigenvalue choice does not supply them.
The fields may be defined only on E_kappa. Restricted critical continuity
and closure permit QCG to be applied without a global normal extension.

Conditional Chebyshev and the full-law tube estimate, followed by physical
time integration, give

    mu(E_kappa)
       <=C exp[-c_* sqrt(log(e/epsilon))]
                                       +T kappa^(1/d)epsilon^(-2). (QCG6.2)

The stopped observation is a submeasure of that full-law tube event;
we never replace the stopped characteristics after exit by a uniformly
elliptic law. Set epsilon=kappa^(1/(4d)). The second term is
T kappa^(1/(2d)), so for small kappa

    mu(E_kappa)<=C_1
                    exp[-c_1 sqrt(log(e/kappa))].       (QCG6.3)

This is a uniform conditional covariance-determinant tail at the critical
exponent, not just qualitative exclusion of its zero set.

PWI4a compares its weighted moment determinant to det C_v on the stopped
velocity box. Its exact split therefore gives, for a Borel spacetime
set A in the observation region and any kappa>0,

    mu(A)<=C_1 exp[-c_1 sqrt(log(e/kappa))]
                         +C_2 D_0 kappa^(-1/(d+1)) |A|^(1/(d+1)).

Taking kappa=|A|^(1/2), and paying the power term by the slower
stretched-log term, proves the projected uniform-integrability modulus

    mu(A)<=C_3 exp[-c_3 sqrt(log(e/|A|))],  0<|A|<1/2. (QCG6.4)

The exact critical normal/center selection is still an additional
geometric premise. Nothing in this argument derives it from the
repository's original ellipticity hypotheses, and the unrestricted
Holder target remains unresolved.

## Frozen inputs and inheritance

Read in full:

- SPG, root_sparse_critical_graph_piece_exclusion.md,
  ddea55e741093ff1d6380a98b889c14df1f03415; independent cutoff audit
  ffe8f224d763f699db041973fd0d3d775ace7c08.
- SHP, cutoff_sparse_hyperplane_exclusion_all_dimensions.md,
  11169960ee326f45097f1dff5d8167f3aad8ee2a. Its local-reference, finite
  reset and original-law trial interfaces are reconstructed above.
- RHE, regular_conditional_hyperplane_exclusion_20261027a.md,
  61166efc0d4d9666c7e2b7170fdff03200d849e3.
- CHE, critical_modulus_conditional_hyperplane_exclusion_20261027a.md,
  c2b937db0c4377900be9f8954382ca8ccc81aa7e; their independent audit
  87c64ee9a9b30f7edfa7b996bbc6c6f908787170.
- PWI, projected_weighted_compensated_integrability_20261027a.md,
  1d762b3b0f152ea96e8d4ef8a0125599f144223c. Its explicitly sourced
  compensated-integrability theorem and full stopped divergence budget
  are retained as inherited inputs to QCG6, not reproved here.

RHE handles strict supercritical Holder moduli; CHE handles little-
critical moduli and their logarithmic improvements. CEG/SHP close the
qualitative exact critical endpoint. QCG adds the first-success finite-
scale optimization and the displayed quantitative critical tube and
conditional projected-integrability bounds. No prior proper-class
result is relabeled as an unrestricted theorem.
