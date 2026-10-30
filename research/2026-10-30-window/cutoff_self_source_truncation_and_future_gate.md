# What bounded self-source truncation preserves on the actual born law

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact actual-cohort truncation and an explicit scalar amplification
diagnostic. No common Markov transition family or communication theorem
is asserted.

Use EBS, `cutoff_gaussian_equivalent_born_source_system.md`, frozen
`d48a276fb26ea453e4fd06cc84f6fb9f0cc9977e`. Its positive born phase
occupation beta has projected base m and source

    S(dt,dx,dv)=a(t,x)m(dt,dx)gamma(v)dv,
    0<a<infinity m-a.e.,       int a dm<infinity.

The two born colors have the same even phase row k_beta. The source
base equals a times m, but a has no integrable uniform upper envelope
from the initial time. The following calculations retain that fact.

## STG1. An actual first-source representation and a linear remainder

Keep the independently marked actual process used to construct EBS.
Its selected times are tau_j, and its pathwise birth weights are
c_j=2^(-j). For a bounded nonnegative phase test phi,

    int phi d beta(t)
       =E sum_(tau_j<=t) c_j phi(Z_t).              (STG1.1)

Each summand follows the ACTUAL conditional future of its full birth
record, including the receiving velocity and the retained history.
This formula needs neither uniqueness nor a Markov description after
conditioning only on the phase.

Choose a Borel version of a and define

    f_n(t,x)=min(1,n/a(t,x)),
    beta^n(t)=E sum_(tau_j<=t)c_j f_n(tau_j,X_(tau_j))delta_(Z_t).
                                                               (STG1.2)

Only a source-null exceptional set needs an arbitrary convention.
This is a fixed-law bounded selection at birth, retained unchanged
along that birth's future. Compensation gives its source exactly as

    S_n=(a wedge n)m tensor gamma.

The omitted source has total mass

    e_n=int (a-n)_+ dm ->0.                          (STG1.3)

All populations are nonnegative, and the original actual law is
conservative. Therefore

    0<=beta^n(t)<=beta(t),
    sup_(0<=t<=T)||beta(t)-beta^n(t)||_TV<=e_n,
    ||beta-beta^n||_(TV occupation)<=T e_n.          (STG1.4)

The terminal mass difference equals the omitted birth mass when all
births before T are retained in the convention. No factor exp(nT)
appears: each omitted birth is discarded once, and its total future
weight remains the same. The same estimates hold separately by color.
All original small field/source/energy budgets, when supplied on a
compatible prelimit, are inherited by this smaller actual population.

## STG2. What this representation does not keep fixed

Positive disintegration gives beta^n its own even phase row k_n in
the same stable interval. Because the exact bit remains a function
of (t,x), both colors inside beta^n share that k_n. In general one
cannot replace k_n by k_beta: selecting an old birth can change the
conditional distribution of retained histories at a later phase.
The fact that each summand is an actual future is not a Markov
property of the phase-disintegrated row.

There is a precise small-error identity. Put d^n=beta-beta^n and
let k_d be its positive conditional row. Collision-weighted measures
satisfy

    k_beta beta=k_n beta^n+k_d d^n.

Consequently

    (k_n-k_beta)beta^n=(k_beta-k_d)d^n.              (STG2.1)

The signed measure on the right is bounded in absolute value by
(B-b)d^n tensor nu_sigma. After weighting marks by min(1,|w|^2),
its total mass is at most C T e_n. Thus for every fixed bounded
C2 phase test in velocity,

    |int (L_(k_n)-L_(k_beta))phi d beta^n|
                    <=C ||phi||_(C_b^2 in v) T e_n. (STG2.2)

This is convergence in a bounded-test generator norm. It is not
total variation of an ordinary phase source; the unweighted stable
mark measure is infinite. For tests whose velocity derivatives blow
up at a smoothing scale, the corresponding scale cost remains.

At a prelimit with one deterministic state row q_alpha all birth
selections do use that same q_alpha. Passing to a relaxed phase row
can still create the conditioning difference in (STG2.1). Keeping
the full history avoids that difference, but does not provide a
phase Markov positivity theorem for arbitrary Borel receiving sets.

## STG3. The source is bounded relative to the old base, not the new one

Let m_n be the spatial projection of beta^n. One has m_n<=m, but
the retained source is (a wedge n)m, NOT (a wedge n)m_n. Where the
Radon--Nikodym ratio r_n=dm_n/dm is positive, its effective rate
relative to the new population is

    (a wedge n)/r_n.                                (STG3.1)

This may be unbounded even when n is fixed. If r_n vanishes on a
positive source set, that source is not even absolutely continuous
with respect to m_n there. No lower bound for r_n follows from
(STG1.4), which is an absolute mass estimate.

Thus the linear-remainder construction does not turn EBS into a
bounded-self-source equation with zero initial data. Such an equation,
if its total rate were at most n, would have zero total mass by
Gronwall. Its nonzero approximants must retain either the external
old-base source, an initial/entrance contribution, or a residual.

## STG4. A vanishing source tail can still create an order-one solution

The scalar example B(t)=t on [0,1] isolates this initial issue without
any generator ambiguity. It solves

    B'=a B,       a(t)=1/t,       B(0)=0.

The full source a B dt is simply dt. With a_n=min(n,1/t), the
external-source truncation in STG1 is

    B_n(t)=int_0^t a_n(s)B(s)ds
          =n t^2/2                 for t<=1/n,
          =t-1/(2n)                for t>=1/n.

Hence sup|B-B_n|=1/(2n), but the effective self-source coefficient
of B_n is 2/t for t<1/n, not bounded by n.

Alternatively retain the bounded potential a_n in the homogeneous
equation and regard the rest as a source:

    B'=a_n B+r_n,
    r_n(t)=(1-nt)1_(0<t<1/n),
    int_0^1 r_n(t)dt=1/(2n)->0.

The bounded-potential propagator from t<1/n to terminal time one is

    exp(int_t^1 a_n(s)ds)=n exp(1-nt).

Its action on the small residual is exactly

    int_0^(1/n) n exp(1-nt)(1-nt)dt=1.              (STG4.1)

Thus the residual has vanishing total mass while its propagated
contribution remains order one. The source-tail estimate alone gives
no uniform stability constant for this truncation. EBS6 has the same
mass-averaged 1/t entrance behavior. Conservative stable transport
does not change this total-mass algebra; a color-mixing argument
would need additional structure beyond that algebra.

This scalar calculation is not a kinetic counterexample. It tests
only the proposed inference from int_(a>n) a dm ->0 to negligible
propagated remainder through a bounded-self-source approximation.

## STG5. Exact remaining transition/ratio obligation

The fixed-law first-source decomposition supplies actual futures,
a bounded old-base source, and a linear mass remainder. To obtain
same-row Duhamel mixing from it, one still needs a justified common
phase transition family, or a product/renormalization argument that
controls (STG2.1) at the required shrinking observation scales.
Topological open-set reachability alone does not imply mixing of
the arbitrary Borel spatial color sets at the same physical time.

The two natural alternatives each have an explicit price: selecting
birth histories changes the conditional phase row, while multiplying
the current phase population by a Borel cutoff of a preserves the
conditional row but introduces an unproved transport derivative of
that cutoff. Neither operation can erase that price by calling the
source bounded. The full stable law and the common sharp field may
still supply the missing estimate; this note does not establish it.

## STG6. The omitted born population converges in a spatial norm

The actual representation gives more than the mass bound. Its omitted
birth weight

    D_t^n=sum_(tau_j<=t)c_j[1-f_n(tau_j,X_(tau_j))]

is nonnegative, nondecreasing, bounded by one, and
E D_T^n=e_n. Apply the off-slab current proof of BWT to this weight,
with a fixed zero-extended BV time envelope g, a bounded smooth
velocity factor b, and any scalar Galilean coordinate Y=e.X-c t.
Let lambda_n be the resulting time-erased omitted population.

Every expected weight variation and every expected weight value is
now bounded by e_n. Thus the off-slab current j_(n,r) has

    |D j_(n,r)|(R)<=C||b||_(C_b^2)A(g)e_n r^(-1-sigma).

Its approximation error is bounded in two ways:

    ||lambda_n-j_(n,r)||_TV
        <=C_T||b||_(C_b^2)A(g)min(e_n,r^theta).

The second estimate uses |D_t^n|<=1 and original PTC; the first uses
E D_t^n<=e_n. Put epsilon=theta/(theta+1+sigma), as in BWT. Taking
r=(e_n|z|)^(1/(theta+1+sigma)) gives

    ||translation_z lambda_n-lambda_n||_TV
       <=C_T||b||_(C_b^2)A(g)e_n^epsilon |z|^epsilon,
                    0<|z|<=1.                      (STG6.1)

For e_n=0 the population is zero and the statement is immediate.
The same current-density bound and set optimization give

    |lambda_n|(E)
       <=C_T||b||_(C_b^2)A(g)e_n^epsilon |E|^epsilon,
                    |E|<=1.                        (STG6.2)

Together with its L1 mass O(e_n), this is convergence in the SAME
time-erased spatial Besov norm and its weak-Lp set bound. It is
uniform in the Galilean slope. It does not assert regularity of a
joint physical spacetime density.

The omitted BIRTH SOURCE itself has an arbitrary Borel factor
1-f_n(t,x), rather than an adapted FV path weight, so (STG6.1) is
not asserted for that source. Its time-erased spatial density is
dominated by the full GRS source density from BWT and has L1 mass
e_n. If p=1+theta/(1+sigma), interpolation with the full source's
uniform weak-Lp bound does give, for every 1<r<p,

    ||time-erased omitted source density||_(Lr)
            <=C_r e_n^((p-r)/(r(p-1))) ->0.          (STG6.3)

This is an actual improvement for spatial source approximations. The
old-base/new-base distinction, conditional-row distinction, and
initial amplification in STG2--4 remain unchanged.

Additional source: BWT, `cutoff_time_erased_bv_weight_translation.md`,
frozen `da63e78f05fe42bc9ff150ccdb7eb21534c76419`; its actual FV-weight
proof, not a change of probability, is used in this section.
