# An actual self-consistent height-constrained annular optimizer law

Date: 22 November 2026. Author: /root/original_communication.
Identifier: **SLO35**.
Status: proved existence and exact almost-everywhere row optimality on
a fixed positive observation band. Independent audit requested.
No propagation inequality for the optimized entropy is asserted.

## 1. Exact antecedent, fixed data and conclusion

The complete JCL35 source
contact_joint_convex_gray_loss_and_height_constrained_selector.md,
exact **c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58**, was read.
Its section 5 gives the correct raw-current linear program and its
strict-feasibility repair. This note supplies an ACTUAL law for that
program. It does not replace its objective by the source-completed
quantity A-d. The bounded-perturbation identification below was also
suggested by the root agent.

Fix a finite calendar strip [0,T], one finite classical DCC stage,
and its globally defined bounded caps

    0<=f_i<=H,  max(f_0,f_1)=H,  i=0,1.

The fields are continuously differentiable in calendar and position,
twice continuously differentiable in velocity, with the bounded
derivatives and common exterior plateau of that stage. Additional
classical smoothness may be assumed. Write

    Y=partial_t+v.grad_x,
    L_q f=(1/2)int delta_w^2 f q(t,z,w)nu(dw),
    J_i=(1/2)int |delta_w^2 f_i|nu(dw),
    nu(dw)=c_(d,sigma)|w|^(-d-sigma)dw,  0<sigma<2.

Let 0<a<b and 0<delta<=a. Fix a finite symmetric annulus

    E={epsilon<=|w|<=R},  0<epsilon<R<infinity,
    m=(1/2)nu restricted to E,  Q=b-a.

The row is a outside E. On E write it as a+theta, with theta even
and 0<=theta<=Q. ALL background small and large stable marks remain.
Let C(t,z)>=0 be bounded and continuous. A time-only C is sufficient
for the usual height ledger. Assume a Borel even reference theta_ref
on this SAME annulus satisfies, at every source,

    (Y+L_(a+theta_ref 1_E))f_i+delta J_i<=C(t,z),  i=0,1.       (S1)

Fix eta>0 and allow C+eta. This is a genuine uniform Slater margin.
One may first choose E large enough for the finite classical stage:
replacing a bounded full row by a outside E changes its action on
f_i by at most

    C_stage epsilon^(2-sigma)+C H R^(-sigma).

Thus a pre-existing full-row comparison with a smaller allotted
margin can also provide S1. No uniform annulus across classical
stages is claimed.

Fix ONE deterministic observation rule for the whole construction.
It may be a finite bundle of positive phase Gaussians, with continuous
covariances satisfying

    gamma_- I<=Gamma_l(t)<=gamma_+ I,  gamma_->0,                (S2)

and fixed finite coefficients. All entropy parameters are fixed on
this band. The rule is not retuned after choosing the law or a terminal
time. Let Psi_(t,mu)(z) be the first-variation test of the chosen
bounded-posterior functional, and put

    A(t,z,w;mu)=delta_w^2 Psi_(t,mu)(z).                        (S3)

For example the JSC gap uses

    Psi=sum_i g_i K^*T_i-H_p(g_0,g_1),  g_i=exp(-B f_i/H),

with the TOTAL Euler tests and its actual baseline. The JCL signed
gray gauge has the first variation given by its C_z(f(z)).
Section 2 verifies the needed continuity for these choices.

Given any fixed initial probability mu_0, there exist a deterministic
Borel even row q=a+theta 1_E and its ordinary conservative kinetic
Markov law mu_t such that

    (Y+L_q)f_i+delta J_i<=C+eta                                (S4)

at every source, after a harmless choice of q on a mu_t dt-null set,
and, for mu_t(dz)dt-almost every (t,z),

    theta(t,z,.) maximizes int_E theta(w)A(t,z,w;mu_t)m(dw)     (S5)

over all even theta in [0,Q] satisfying S4 at that source.
Adding the fixed constant a int_E A gives precisely JCL's raw
q-objective, so S5 is the same optimization problem.

The law is on the original calendar and includes all true receivers.
Its existence is nonlinear/self-consistent; uniqueness of this
nonlinear law is not claimed. For its reconstructed fixed row q,
ordinary forward-law uniqueness does hold.

## 2. The objective is continuous where the proof needs it

For bounded positive fields ell<=g_i<=1 and one positive Gaussian,
weak convergence mu_n=>mu of probability measures gives local uniform
convergence of a_i=K(g_i mu) and of P. At a fixed limiting probability
P is strictly positive on every output compact. Its minimum there is
positive. Hence the bounded-posterior total Euler tests converge
uniformly on output compacts. Their uniform global bound depends on
the fixed entropy parameters and ell, not on the source measure.

Convolving these bounded tests back to a compact source set gives
local uniform convergence of K^*T_i. Split the output integral into
a compact and its complement; the latter is uniformly small by the
Gaussian tail, uniformly over source points in that compact and over
the covariance band S2. The same argument applies to spatial
derivatives of the backprojection, although only continuity is needed
for the controlled finite annulus. The bounded classical factors g_i
and the source-only baseline introduce no new issue.

Consequently A is bounded uniformly over probability measures and is
jointly continuous in (t,z,w,mu), with weak topology in mu, on compact
(t,z,w)-sets. The uniform bound follows already from boundedness of
Psi and finite annular translations. The same assertions hold for
a fixed finite observation bundle.

No global positive lower density of mu, no compact support of mu,
and no uniform positive lower bound of P on the WHOLE output space
are assumed. The law itself will have full stable tails.

The theorem below in fact needs only this boundedness and joint local
continuity of A, not a particular entropy formula.

## 3. Feasible sets and a canonical regularized selector

For both indices, including the automatically inactive one, define

    d_i(t,z,w)=delta_w^2 f_i(t,z),
    c_i(t,z)=C(t,z)+eta-Yf_i-a L_1 f_i-delta J_i.              (S6)

Here L_1 is the FULL unit-row stable generator. The feasible residual
controls form the convex set

    F(t,z)={theta even: 0<=theta<=Q,
                         int_E theta d_i dm<=c_i, i=0,1}.     (S7)

The functions d_i are continuous into L^2(E,m), and c_i are continuous.
Continuity of the full stable terms follows from the uniform
small-mark quadratic bound and bounded full tail of this fixed stage.
At f_i=H its source condition is automatic because every paired
increment is nonpositive and delta<=a. Keeping both constraints in
S7 avoids choosing a discontinuous active index.

The box of even controls is weakly compact in the separable Hilbert
space L^2(E,m). The reference control has slack at least eta in BOTH
constraints. A reference at a fixed point remains strictly feasible
at all sufficiently nearby (t,z), since the constraint coefficients
are continuous. A globally continuous reference is unnecessary.

For kappa>0 maximize the strictly concave functional

    int_E theta A(t,z,w;mu)dm-kappa int_E theta^2 dm             (S8)

over F(t,z). Its unique maximizer theta_kappa exists.
It is strongly L^2-continuous in the parameters (t,z,mu).

Here is the continuity argument. For any convergent parameter sequence,
weak compactness gives subsequential limits of the maximizers; limits
are feasible by strong convergence of the constraint coefficients.
For any feasible control at the limiting point, first mix it by a
proportion gamma>0 with a strict reference there. This creates
gamma eta slack, so that fixed mixed control is feasible for all
sufficiently nearby parameters. Letting first the parameters and then
gamma tend to their limits proves lower semicontinuity of the maximum.
Weak upper semicontinuity of S8 gives the reverse bound. Strict
concavity identifies the only possible weak limit as the limiting
maximizer. Equality of the limiting values and of the linear terms
then gives convergence of L^2 norms, hence strong L^2 convergence.

A jointly Borel representative theta_kappa(t,z,mu,w) can be chosen.
For example take its dyadic conditional expectations in the finite
Lebesgue mark space, use their pointwise differentiation limit where
it exists, and set zero on the remaining mark set. For each parameter
this changes only an m-null set. Clip to [0,Q] and symmetrize in w.
This preserves its L^2 class and feasibility, and gives a legitimate
thinning probability at every parameter.

Let

    V(t,z,mu)=max_(theta in F(t,z)) int_E theta A(t,z,w;mu)dm.  (S9)

The same strict-reference mixing proof, without the norm penalty,
shows that V is continuous and bounded. In particular no continuity
of an unregularized argmax needs to be assumed. Also

    0<=V-int_E theta_kappa A dm<=kappa Q^2 m(E).               (S10)

This error is uniform over all parameters.

## 4. Finite genuine laws with a lagged deterministic marginal

Take mesh sizes h_n tending to zero and kappa_n tending to zero.
At the beginning t_j of a mesh interval the actual marginal
mu^n_(t_j) has already been constructed. On that entire next interval
use the deterministic feedback

    theta_n(t,z,w)
       =theta_(kappa_n)(t,z,mu^n_(t_j),w).                    (S11)

Only the OBSERVED MARGINAL is frozen. The height fields, source
constraints, covariance and calendar time are their ACTUAL current
values t,z. Thus S4 holds pointwise throughout the interval.

This is an ordinary nonautonomous Markov construction. Between the
points of a common Poisson proposal process of rate Q nu(E), run
the exact constant-a stable kinetic motion. At a proposal with mark
distributed as nu restricted to E, accept w with probability
theta_n(t,Z_(t-),w)/Q. Rejected proposals leave the state unchanged.
All the constant-a stable marks, including the complete tail, run
throughout. The construction is recursive over finitely many proposals
on every finite strip, so arbitrary Borel feedback causes no existence
problem and no nonlinear fixed point has been assumed at a mesh step.

One obtains a conservative actual law on [0,T], then proceeds to
the next mesh interval. A fixed finite mixture of initial cohorts may
be used; the same resulting feedback acts on every cohort.

## 5. Tightness and uniform weak continuity of the marginals

All these laws have the same constant stable background, bounded
annular excess intensity, and bounded excess marks. Thus they satisfy
uniform compact containment on [0,T]. For instance for an initial
finite p-th moment, choose 0<p<min(sigma,1). A stable maximal estimate,
the finite Poisson proposal count and |w|<=R give

    sup_n E sup_(t<=T)|V_t|^p <infinity,
    sup_(t<=T)|X_t|<=|X_0|+T sup_(t<=T)|V_t|.                (S12)

A general fixed initial probability is handled by first restricting
its initial state to a compact; the omitted initial probability is
uniform in n. Stable increments and the finite proposal bound also
give Aldous tightness for V, while the integral equation for X gives
tightness in continuous paths. In particular there are no fixed
deterministic-time jumps.

More directly, for bounded-Lipschitz tests the uniform increment bound
and compact containment give one common modulus

    d_BL(mu^n_t,mu^n_s)<=omega(|t-s|),  omega(r)->0.            (S13)

For the finite-p-moment version, velocity increments are bounded in
p-th moment by C|t-s|^(p/sigma)+C|t-s| and position increments by
C|t-s|^p. Truncation gives S13 for the general fixed initial law.

Extract a subsequence for which mu^n_t converges weakly to mu_t,
uniformly in t in the bounded-Lipschitz metric. The limit is a weakly
continuous probability curve with the same initial distribution.
The uniform tightness ensures no mass escapes to infinity.

The excess-row occupations

    rho_n(dt,dz,dw)=theta_n(t,z,w)mu^n_t(dz)dt m(dw)

are tight finite measures and satisfy 0<=rho_n<=Q mu^n_t dt m.
Extract another subsequence. Its limit rho satisfies

    0<=rho<=Q mu_t dt m,  rho even in w.                       (S14)

Let theta be its Borel Radon--Nikodym density. It can be taken even
and between zero and Q.

## 6. Exact feasibility and optimality survive the limit

Multiply the two inequalities S7 for theta_n by any nonnegative
continuous compactly supported function of (t,z), and integrate
against mu^n_t dt. Passing to the limit with the continuous d_i,c_i
shows

    int_E theta(t,z,w)d_i(t,z,w)dm<=c_i(t,z)

for mu_t dt-almost every (t,z). Thus the reconstructed row is feasible
on its actual occupation. On the Borel set where feasibility fails,
or on an irrelevant choice of Radon--Nikodym representative, replace
it by the reference theta_ref. This gives the everywhere-feasible
Borel row claimed in S4 without changing any actual occupation term.

It remains to prove that the limiting control is truly optimal for
the limiting ACTUAL marginal. By S13, the lagged marginal in S11
and mu^n_t have weak distance tending uniformly to zero. On any fixed
compact source set, joint continuity of A makes the change in A tend
uniformly to zero. The same is true of V, either by its continuity
or by its Lipschitz bound Q times the L^1 change of A at fixed t,z.
Outside this compact, boundedness of A,V and uniform tightness make
the integrated error arbitrarily small. Consequently S10 gives

    int_0^T int [V(t,z,mu^n_t)
           -int_E theta_n A(t,z,w;mu^n_t)dm] mu^n_t(dz)dt
                                                    ->0.     (S15)

Continuity on compacts and the same tail argument pass both terms
to the limit, the second through rho_n. The limiting integrand is
nonnegative because theta is feasible. Its integral is zero.
It vanishes mu_t dt-almost everywhere, proving S5.

This proof passes the VALUE gap. It does not assert convergence of
the discontinuous unregularized selectors.

## 7. Identification as the actual law of the reconstructed row

The weak forward equation of the finite genuine laws passes to
the limit against compact smooth tests. The constant stable generator
is unchanged and the excess term passes through rho. Hence

    partial_t mu=A_0^*mu+B_theta(t)^*mu,
    A_0=v.grad_x+a L_1,
    B_theta phi=int_E theta(t,z,w)[phi(z+(0,w))-phi(z)]nu(dw). (S16)

Evenness makes this exactly the paired annular residual above.
The operator B_theta is bounded on bounded Borel tests, with norm
at most 2Q nu(E).

For completeness, the weak measure equation in S16 has at most one
probability solution for a fixed Borel theta. The constant stable
kinetic semigroup P^0 is explicit. Testing the weak equation with
its backward free evolutions gives the variation-of-constants formula

    mu_t=P^0_t*mu_0+
             int_0^t P^0_(t-s)* B_theta(s)^*mu_s ds.           (S17)

One can justify this first for smooth compact tests and time cutoffs,
then use phase cutoffs with velocity radius L and position radius
L^2. Their transport cutoff error is O(1/L). The generator of the
cutoff itself is O(L^(-sigma)); its product commutator with a bounded
C^1 backward test is O(L^(-sigma)) for sigma<1, O(log(L)/L) for
sigma=1, and O(1/L) for sigma>1. These bounds follow by splitting
marks at radii 1 and L and using the bounded derivative of the backward
test. All tend to zero. Compact containment handles the remaining
tails. Thus no first velocity moment is required when sigma<=1. Equivalently S17 is the standard bounded forcing formula
for the explicit free transport-stable measure equation.

For two solutions, total variation in S17 gives

    ||mu_t-nu_t||_TV
       <=2Q nu(E) int_0^t ||mu_s-nu_s||_TV ds,

so Gronwall proves uniqueness. The fixed-row Poisson-thinning
construction of section 4, now using the reconstructed theta, supplies
an actual Markov solution. Its marginal equation is S16, so uniqueness
identifies its marginals with the limit mu_t. This supplies the
missing actual-law statement; a formal occupation solution has not
been substituted for a process.

The pointwise height inequalities therefore hold on this genuine
original-calendar law and have their usual stopped Dynkin consequences,
including all true terminal receiving values. They are not merely
tested on a separately chosen observer measure.

## 8. Exact scope and remaining research obligation

The self-consistent constrained maximizer exists for one fixed finite
classical stage, one finite controlled annulus, positive slack eta,
and one fixed positive Gaussian observation band or finite bundle.
Constants used for compactness may depend on that stage and annulus.
No smoothness of the final optimizing feedback, no uniqueness of the
nonlinear evolution, and no quantitative modulus uniform as Gamma
degenerates or eta tends to zero is asserted.

The raw actual q-current is optimized, while both full-tail height
sources remain feasible. The complete entropy calculation still
contains its fixed material term, all source-completion terms, and
its covariance copy. This result DOES NOT prove that the optimal value
dominates a positive copy reserve or a relative fine-face clock.
The unresolved weighted gate in JCL remains.

For terminal averaging, the law must be fixed once. A finite bundle
can be specified in advance and its fixed combined objective used
here. Optimizing separately for each terminal T produces different
laws and cannot be substituted into TAC's one-history argument.
A positive-band theorem also does not by itself define an optimizer
at a singular fine face; any exhaustion must retain its actual
occupation, source and compactness limits.

This source was written and preserved directly through the GitHub
blob API during the observed execution-environment outage. No local
save, branch update, or target resolution is claimed.
