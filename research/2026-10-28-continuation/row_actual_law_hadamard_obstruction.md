# Actual stable evolution can retain arbitrarily large radial factor complexity

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete dynamic obstruction candidate; separate audit requested.
This extends the root's balanced-Hadamard algebra HCO to an explicitly
constructed actual kinetic law with ONE fixed smooth compact initial
density. It is not a sharp-failure law and not a target counterexample.

## DHO1. Statement and exact scope

Fix d>=1, 0<sigma<2 and 0<lambda<Lambda. Put

    a0=(lambda+Lambda)/2, c=(Lambda-lambda)/2,
    omega=|S^(d-1)|.

There are fixed smooth compactly supported probability densities for
X0 and V0, independent of N, and explicit conservative stable kinetic
laws P_N from that SAME product initial density, with the following
property. Let N range over powers of two, m=2N, and let tau_N>0 be a
structural constant times 1/m. For ANY finite log length L_N>0 the
coefficient can be chosen so that, for almost every 0<t<tau_N,

    E_N integral_(exp(-L_N)<|w|<1) |e_t(w)|^2 dmu_log(w)
       >= beta0 omega L_N (c-R/sqrt(N))_+^2,          (DHO1.1)

where beta0>0 is independent of N,L_N,R and

    e_t(w)=k_t(w)-A_t(w/|w|)-d(t,w)-<b_t,C(t,w)>_H.   (DHO1.2)

The approximation is allowed ANY bounded angular field A_t jointly
predictable/measurable in the path, time and direction variables,
ANY bounded deterministic jointly measurable time/increment field d(t,w),
and ANY real
separable Hilbert space with strongly predictable b_t and deterministic
strongly measurable C(t,w), satisfying

    ||b_t||<=M_b, ||C(t,w)||<=M_C, R=M_b M_C.

No bound on A or d is charged in DHO1.1. The angular field and b may
depend on the entire actual past, not merely the current phase. They
may change with N and with the chosen window. The shared increment
factor remains deterministic in physical time, exactly as in AWH/EAD.

Consequently

    E_N integral_0^1 integral_(|w|<1)|e_t(w)|^2 dmu_log dt
       >= beta0 omega tau_N L_N (c-R/sqrt(N))_+^2.     (DHO1.3)

For fixed R, choosing L_N=tau_N^(-2) makes the right side tend to
infinity. This refutes a uniform actual-occupation square-Dini budget
at fixed factor complexity from stable characteristics, uniform initial
moments and a fixed smooth initial density alone. The whole phase law
has a density at every positive deterministic time for each N.

It does NOT refute the possibility of such an approximation for the
special near-binary, sharp-contact laws in LSP. Their nontrivial color
and contact information is not supplied by this construction.

## DHO2. Fixed initial density and spatial rows

Choose a fixed a>0 small enough that [-2a,2a]^d lies inside B_(1/4).
Choose a smooth compactly supported X0 density in that cube whose first
coordinate marginal p_1 obeys

    p_1(x1)>=q_*>0 on [-a,a].

Choose independently one fixed smooth V0 density supported in B_(1/8).
These densities, all their sup norms, and all initial moments are fixed
independently of N. Their particular derivatives play no role.

Partition [-a,a] into m equal half-open intervals I_i, length
ell_N=2a/m. Let I_i^mid be its central half interval. Then

    P(X0^1 in I_i^mid)>=q_* ell_N/2=p_*/m,
    p_*=q_* a>0.                                     (DHO2.1)

The current row i is the event X_t^1 in I_i. These row slabs do not
restrict the other position coordinates or the velocity. This avoids
any changing phase-volume normalization.

## DHO3. Exact coefficient and explicit actual law

Take HCO's balanced matrix S_N of size m by m:

    S_N=[[H_N,-H_N],[-H_N,H_N]],

where H_N is the Sylvester Hadamard matrix. Every row and column sum
is zero, ||S_N||_F=m, and ||S_N||_op=2sqrt(N).
Partition J_N=[-L_N,0) into m equal half-open log intervals J_j.
Set the time-independent whole-space multiplier

    k_N(x,v,w)=a0+c(S_N)_(ij)
          if x1 in I_i and log|w| in J_j;
    k_N(x,v,w)=lambda if |w|<exp(-L_N);
    k_N(x,v,w)=a0 otherwise.                          (DHO3.1)

Endpoint assignments are immaterial and may be fixed in either adjacent
interval. This is Borel, increment-even, and lies in [lambda,Lambda].
Its dependence on v is trivial; there is no assumption of smoothness
in x or w. It obeys the exact target coefficient bounds in its region.

Let delta_N=exp(-L_N). Construct the actual process with additive
lambda-stable velocity jumps below delta_N, independent finite Lambda
proposals above delta_N, acceptance k_N(X,w)/Lambda, and X'=V. This is
TBI's literal finite recursion. It is conservative and has the stated
compensator, zero symmetric drift, and no continuous velocity martingale.
The proposal rate may be enormous but is finite for every N,L_N.

TBI gives phase absolute continuity at every positive deterministic
time. No uniform density norm as N or L_N grows is asserted or used.
For every beta<min(1,sigma), the stable upper bound gives

    sup_N E_N sup_(t<=1)(|X_t|+|V_t|)^beta <infinity.  (DHO3.2)

These moment constants do not depend on the microscopic cutoff or its
finite proposal rate.

## DHO4. Actual row masses stay uniformly comparable for a short interval

Uniformly over all initial states and the actual predictable controls,

    P(sup_(t<=tau)|V_t-V0|>1 | F0)<=C0 tau           (DHO4.1)

for 0<tau<=1. To verify it, split jumps at a fixed size smaller than
one. The larger-jump count has conditional expectation at most C tau.
The remaining compensated small jumps form a martingale whose conditional
maximal L2 estimate is at most C tau, because
integral_(|w|<1)|w|^2 nu(dw)<infinity. Evenness cancels annular drift.
The conditional estimate follows by multiplying the compensated identities
by every F0 event; no independence of future controls is required.

Choose a structural theta>0 so small that theta<=1/16 and
C0 theta(2a)<=1/4, and put tau_N=theta ell_N. On the event in DHO4.1's
complement, |V_t|<=|V0|+1<2 and

    sup_(t<=tau_N)|X_t-X0|<=2tau_N<=ell_N/8.

Thus, starting with X0^1 in I_i^mid, the trajectory remains in I_i
throughout [0,tau_N] with conditional probability at least 3/4.
Using DHO2.1 gives, simultaneously for every deterministic t in that
interval,

    w_i(t):=P_N(X_t^1 in I_i)>=beta0/m,
    beta0=3p_*/4>0.                                  (DHO4.2)

The same initial law is used for every N. The smallness of tau_N comes
only from the row width. Choosing L_N later does not change this estimate,
because DHO4.1 depends only on the full stable upper bound.

## DHO5. Matrix obstruction under the ACTUAL conditional row laws

Fix a good deterministic t in (0,tau_N) for the candidate decomposition
DHO1.2. If its expected squared error is infinite, DHO1.1 is automatic.
Otherwise average the identity over the ACTUAL conditional law given
X_t^1 in I_i, and over the j-th radial cell times the sphere, using
normalized log-polar measure. Conditional expectations of b_t are Bochner
averages in H. They have norm at most M_b even when b_t depends on the
whole history. The averaged increment factor C_j(t) has norm at most M_C.

The angular term becomes a row constant a_i(t); the deterministic d
becomes a column constant d_j(t). Thus the exact identity is

    a0+c S_ij=a_i+d_j+<b_i,C_j>+E_ij.                 (DHO5.1)

This uses the coefficient's EXACT current-row value, not an approximation
of the future law by an initial or frozen prior.

Put W_N=omega L_N and

    D_t=E_N integral_(log|w| in J_N)|e_t(w)|^2 dmu_log(w).

Jensen on each row/cell product gives

    |E_ij|^2
       <= [m/(w_i W_N)]
          E_N[1_(X_t^1 in I_i) integral_(log|w| in J_j)|e_t|^2 dmu_log].

Summing and using w_i>=beta0/m yields

    ||E||_F^2 <= m^2 D_t/(beta0 W_N).                (DHO5.2)

Now apply the algebra from HCO3. Pair DHO5.1 with S. The balanced row
and column sums remove a0,a_i,d_j. For Q_ij=<b_i,C_j>,

    ||Q||_*<=m R,
    c m^2=<S,Q>+<S,E>
           <=2sqrt(N)mR+m||E||_F.

Divide by m^2=4N^2 and use DHO5.2:

    c<=R/sqrt(N)+sqrt(D_t/(beta0 W_N)).

This proves DHO1.1. Integrating over t proves DHO1.3. In particular,
for N>=4(R/c)^2 its right side is at least

    (beta0 omega c^2/4) tau_N L_N.

Selecting L_N=tau_N^(-2) proves the stated divergence at fixed R.
All approximations may adapt to physical time and the actual history;
the one essential shared feature is that C(t,w) does not depend on
that history or current phase.

## DHO6. What this says about the sharp-failure route

The obstruction survives a genuine original-coefficient kinetic evolution,
positive-time phase densities, a fixed smooth compact initial density,
uniform moments, and arbitrary predictable angular/physical factor
labels. Hence those properties cannot alone turn arbitrary radial
complexity into a uniformly finite actual square-Dini remainder.

LSP additionally has two sharp anchors, a deterministic continuous color
field with its exact same-time modulus, O(alpha) full color energy and
source, and an asymptotically nontrivial conserved tag. DHO does not
provide that package and makes no assertion that it can coexist with
the matrix complexity. To prove failure-law-weighted approximation, one
must exploit those particular color/contact constraints or find a weaker
posterior criterion; ordinary moments and mere phase absolute continuity
are insufficient. No bounded classical solution violating Holder
regularity is constructed here.

Sources: row_balanced_hadamard_complexity_obstruction.md (HCO1--3);
truncated_baseline_interlacing_density.md (TBI); the stable moment and
stopping-time jump estimates used in MRP/RWC.
