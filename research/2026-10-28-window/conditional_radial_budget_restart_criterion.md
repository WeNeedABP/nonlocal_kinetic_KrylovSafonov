# Conditional radial budgets: the exact restart cost and a uniform-integrability obstruction

Date: 2026-10-28. Author: `/root/entropy_approximation/square_dini_audit`.
Status: new auxiliary criterion and actual-law budget diagnostic; fresh
independent audit requested. No counterexample to label rigidity or the
classical target is claimed.

Inputs read in full: RCE
`entropy_approximation_restart_entropy_communication.md`, ARE
`entropy_approximation_angular_remainder_entropy.md`
(`80f27c89b8ba4381093aac254b18ec0273b12e6d`), and TBE
`label_rigidity_time_integrable_row_budget.md`. TBE already proves the
deterministic locally integrable time-envelope extension. We do not
reprove it. This note isolates the smaller conditional input used by
the same communication mechanism and tests two weaker substitutes.

## CRB1. The exact normalized remainder payment

Let an actual law have the stable bounds and conventions of ARE, with

    k_t(w)=A_t(w/|w|)+d(t,w)+r_t(w),

uniformly bounded angular reference and deterministic correction. The
same argument applies to the bounded predictable Hilbert reference of
RCE6. For a physical velocity scale r>0 define

    D_t^(r)=int |r_t(w)|^2 min(1,(r/|w|)^sigma)dmu_c(w),
    D_t=int |r_t(w)|^2 dmu_c(w),
    dmu_c(w)=|w|^(-d)dw.                                (CRB1.1)

Fix RCE's structural normalized horizon tau, a deterministic restart s,
and an event E in F_s of positive probability. Suppose the initial phase
after the kinetic rescaling of radius r lies in the fixed quarter box.
On the physical interval [s,s+tau r^sigma] the EXACT square-Dini payment
in the normalized ARE theorem is

    C(r,s,E)=r^(-sigma) E[ int_s^(s+tau r^sigma)
                                             D_t^(r)dt | E]. (CRB1.2)

Indeed put w=rw' and t=s+r^sigma u. The increment measure in ARE transforms as

    min(1,|w'|^sigma)nu(dw')
       =min(1,(r/|w|)^sigma)dmu_c(w),

while du=r^(-sigma)dt. This proves (CRB1.2), including the large-increment
weight. In particular C is bounded above by the normalized conditional
time integral of D, but the latter is not the exact payment and can be
strictly larger. The contribution of |w|>r to D_t^(r) is uniformly finite
for every bounded remainder. Small-increment logarithmic cost is the
genuine issue.

Conditional averaging given current phase can only reduce this payment.
ARE therefore gives, for the SAME rescaled conditional future law,

    int_0^tau int rho log_+rho <=H_r,
    H_r<=C_0(1+C(r,s,E)),                               (CRB1.3)

where C_0 is uniform over s,r,E with the stated normalized initial support
and fixed reference bounds. There is no factor P(E)^(-1) in C_0; all
rare-event amplification is explicitly inside C(r,s,E).

## CRB2. A focal sublogarithmic criterion

Suppose for contradiction that an initial nontrivial binary tag obeys
I=chi(t,X_t) dt times P-almost everywhere. Assume that some compactly
conditioned tag-one future law has finite ARE payment on a nonempty
interior time interval. Its actual phase occupation is then absolutely
continuous, so the tag-one set A_1={chi=1} has positive Lebesgue measure
there. Choose a kinetic density point (t_0,x_0,v_0) of A_1.

At scale r use RCE4's backward cylinder Q_r and deterministic start
s_r=t_0-tau r^sigma. Let Q be its normalized image and let

    delta_r=|Q minus rescaled A_1|.

Then delta_r tends to zero. The phase entrance event

    E_r={I=0, |X_(s_r)-x_r|<r^(1+sigma)/4,
                                      |V_(s_r)-v_0|<r/4}

has positive probability by TFS for every sufficiently small r. Under
this conditional law, stable confinement gives occupation at least
c=3tau/4 in Q. The immutable tag forces ALL that occupation into
D_r=Q minus rescaled A_1. If its normalized density is rho_r and
q_r=int_(D_r)rho_r, Jensen gives

    H_r>=int_(D_r)rho_r log rho_r
                       >=q_r log(q_r/delta_r).          (CRB2.1)

For small delta_r the last expression is increasing for q_r>=c, so it
is at least c log(c/delta_r). Thus a contradiction follows if along
some sequence r_n tending to zero, with finite costs,

    liminf_n C_0[1+C(r_n,s_(r_n),E_(r_n))]
                              /log(1/delta_(r_n)) < c.  (CRB2.2)

In particular the simpler sufficient condition is

    C(r_n,s_(r_n),E_(r_n))=o(log(1/delta_(r_n))).         (CRB2.3)

If delta_r=0 at a usable radius and its cost is finite, absolute continuity
alone already contradicts q_r>=c. Formula (CRB2.2) is only a sufficient
criterion for this entropy/confinement mechanism, not a necessary condition
for label rigidity.

Only ONE density point, ONE sequence of deterministic restart times, and
the corresponding actual tag-zero entrance events are used. Uniform
bounds over all histories or all conditioning events are stronger than
needed. A uniform bound for these focal costs is sufficient without any
differentiation rate; sublogarithmic growth also works. The density theorem
alone gives no rate for delta_r, so an arbitrary divergent cost cannot be
absorbed simply by choosing a smaller cylinder.

## CRB3. What all-event conditional control means

For a nonnegative integrable future random variable Y and a fixed s,

    sup_(E in F_s, P(E)>0) E[Y|E]
                              =||E[Y|F_s]||_(L_infinity). (CRB3.1)

The upper bound is conditional expectation. For the reverse bound take
events where E[Y|F_s] exceeds a level below its essential supremum.
If events are restricted to subsets of an entrance box G in F_s, the
right side is the essential supremum on G. RCE's actual E_r=G only needs
the average over that one G, which may be smaller.

Consequently a uniform sufficient budget condition at scale r is a
bound for

    r^(-sigma)||E[int_s^(s+tau r^sigma) D_t^(r)dt
                                            |F_s]||infinity. (CRB3.2)

By contrast finite E int D_t dt only yields the crude upper bound
r^(-sigma) E int D_t dt /P(E) for a given event. There is no lower bound
for the rare entrance probability in RCE. The quantitative TFS support
estimate may be exponentially small in a negative power of r, while
Lebesgue differentiation supplies no matching rate for delta_r.

Even the uniform unscaled conditional time-integrability condition

    sup_s sup_(E in F_s,P(E)>0) E[int_s^(s+h)D_t dt|E]
                                      <=omega(h),
    omega(h)->0,                                        (CRB3.3)

does not bound the normalized expression (CRB3.2). The following actual
stable-law example demonstrates this at essentially EVERY focal time.

## CRB4. Explicit actual stable law with conditional UI but divergent normalized costs

Assume lambda<Lambda and choose a_0 strictly between them and epsilon>0
with a_0+epsilon<=Lambda. At time zero sample an integer N>=8 with
positive probabilities p_n proportional to 2^(-n). Retain N in F_0.
Conditional on N=n define the deterministic time set

    P_n=union_(p in Z){t:|t-p/n|<2/n^2},

and the deterministic even multiplier

    k_t^(n)(w)=a_0+epsilon 1_(P_n)(t)
                                      1_(exp(-n)<|w|<1). (CRB4.1)

Use this as an additive time-inhomogeneous Levy velocity process and
set X_t=X_0+int_0^t V_s ds, with a common compact initial phase law.
The process is conservative, has the exact stable bounds, zero symmetric
truncation drift and no continuous velocity martingale. Mixing the laws
while retaining N gives an actual predictable kernel k_t^(N). Thus this
is an actual-law example, not merely a family of abstract random budgets.

Take the fixed reference A=a_0, deterministic correction zero, and
r_t=k_t^(N)-a_0. With c_epsilon=epsilon^2 |S^(d-1)|,

    D_t=c_epsilon N 1_(P_N)(t).                         (CRB4.2)

The unconditional bound E D_t<=c_epsilon sum_n p_n n is finite uniformly
in t. More strongly, for ANY interval J of length 0<h<=1 and any n>=8,

    int_J n 1_(P_n)(t)dt
           <=min(nh,4h+8/n)<=C sqrt(h).                (CRB4.3)

The second bound counts at most nh+2 pulse centers meeting J, each
pulse having length 4/n^2. The last bound splits n at h^(-1/2).
After averaging conditional on ANY event E in ANY F_s, (CRB4.3) still
holds, since it is a pointwise bound for every N. Thus (CRB3.3) holds
with omega(h)=C c_epsilon sqrt(h), independently of event rarity.

Nevertheless fix any irrational t_0 in the interior time interval.
There are infinitely many integers n and p such that
|t_0-p/n|<1/n^2. Here only the elementary Dirichlet argument is needed:
partition [0,1) into Q equal cells and compare the Q+1 fractional parts
of 0,t_0,...,Q t_0. Their difference gives a denominator n<=Q with
|t_0-p/n|<=1/(nQ)<=1/n^2. Irrationality forces these denominators to
be unbounded as Q tends to infinity.

For each such n put h_n=1/n^2 and s_n=t_0-h_n. The entire backward
interval [s_n,t_0] lies in P_n, up to irrelevant endpoints. The event
E_n={N=n} belongs to F_(s_n) and has positive probability. Hence

    h_n^(-1) E[int_(s_n)^(t_0)D_t dt | E_n]
                                             =c_epsilon n ->infinity.
                                                               (CRB4.4)

This divergence also holds for the EXACT scaled ARE payment, rather than
only its larger global-logarithmic upper bound. Set
r_n=(h_n/tau)^(1/sigma). For large n, exp(-n)<r_n<1. On the full pulse,

    D_t^(r_n)>=c_epsilon int_(exp(-n))^(r_n) dq/q
                            =c_epsilon(n+log r_n).

Therefore

    C(r_n,s_n,E_n)>=tau c_epsilon
              [n-(2/sigma)log n-(1/sigma)log tau] ->infinity. (CRB4.5)

The small physical increments below r_n alone give the divergence.
Thus unconditional finite expected occupation cost AND uniform conditional
time-integrability do not imply a finite normalized conditional budget,
even at almost every physical endpoint. No deterministic locally
integrable envelope dominates these D_t pointwise over all N: the same
Dirichlet argument makes sup_n n 1_(P_n)(t)=infinity at every irrational t.

## CRB5. Exact limitation and next obligation

The example refutes only a budget inference. It does NOT produce an
immutable spatial label, a failure of uniform actual entropy, or a
counterexample to the target. In fact conditional on N the coefficient
is additive and deterministic; a different conditional reference can
remove its displayed remainder. The events E_n used above are not asserted
to coincide with the phase entrance events E_r in CRB2. These distinctions
are essential.

For a fixed actual law with finite E int D, one even has
D_t^(r) decreasing to zero for almost every (t,omega). After taking
expectations, a diagonal Lebesgue-differentiation argument gives

    h^(-1) E int_(t_0-h)^(t_0) D_t^((h/tau)^(1/sigma))dt ->0

for almost every t_0: bound by D_t^(a) for each fixed a>0, differentiate
its integrable expectation, then let a decrease to zero. This useful
unconditional small-scale fact still does not survive division by the
vanishing probability of a rare phase entrance event.

A genuine extension of communication from mere finite expected budget
must therefore control that conditional ratio, exploit a more favorable
reference after conditioning, or replace the rare-entrance entropy step.
The exact sufficient quantity is (CRB1.2), and (CRB2.2) states how much
growth its current proof can tolerate. Neither its boundedness nor its
sublogarithmic comparison follows from the weaker budget hypotheses
tested here. The unrestricted radial class remains outside this argument.
