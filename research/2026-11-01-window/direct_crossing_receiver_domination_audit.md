# Independent audit of aged crossing receivers and an Orlicz refinement

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `carrier_packing_crossing_receiver_domination.md`, blob
`348aae6fe7a4a1aa9540e4e8bdacdd89c4e88ed2`.
The critical product input CPT, blob
`cdbcd4881298f109696a9eb5c22033c47f103713`, was independently checked.

Verdict: **PASS.** The moment induction correctly separates each
current crossing weight from its future remaining weight. The exact
receiver identity has the stated factor h, and the resulting Lq
density bound costs h^(-(1-1/q)). No crossing-source domination or
uniform zero-age limit is implied. A sharper explicit moment constant
and receiver modulus are derived below.

## 1. The crossing process and conditional potential are legitimate

For a fixed level, visits with speed at least epsilon are finite on
each compact time interval and can be enumerated by stopping times.
Their weighted sums are adapted. Decreasing epsilon includes every
positive-speed visit, and CPT gives integrable total weight. The
resulting cumulative atomic process A is adapted, increasing and
cadlag, and each jump is at most M=2B.

CPT's conditional estimate includes visits at the starting time and
excludes its upper endpoint. To obtain the version E[A_T-A_S|F_S]<=C,
one discards the nonnegative starting atom and adds the possible
terminal atom, which is bounded by M. Thus the candidate's endpoint
enlargement is valid. If an interval includes its left endpoint, that
atom is likewise bounded by M and is treated as a current weight,
rather than hidden inside a future conditional expectation.

## 2. Reconstruction of the moment induction

First keep finitely many speed-truncated visits. For their weights
a_i<=M in a deterministic interval I, let R_i be the sum after the
i-th visit. Reverse telescoping gives

    A(I)^q=sum_i[(a_i+R_i)^q-R_i^q]
           <=q sum_i a_i(a_i+R_i)^(q-1).

At its stopping time tau_i, a_i is known. The induction hypothesis
bounds the conditional lower moments of R_i under the full actual
history at tau_i. The interval cutoff is a known deterministic terminal
time, and restricting future crossings only lowers the conditional
potential. Thus conditioning term by term is valid. No future count
is inserted into a predictable jump integrand.

The same induction conditional on an earlier stopping time provides
the uniform conditional moments required at the next order. Its base
case is the stated conditional potential bound. Constants are uniform
in the number and speed truncation; monotone convergence then gives
E[A(I)^q]<=C_q E A(I). This also applies to the recent-time intervals
in the receiver argument, including intervals with an endpoint atom.

## 3. Exact receiver averaging and density normalization

For every retained crossing time tau<=T-h, its contribution to R_h(t)
is present precisely for tau<=t<=tau+h, up to endpoints of dt measure
zero. Therefore, pathwise,

    integral_0^T R_h(t)dt=h A([0,T-h]).

The source restriction is what makes this equality exact rather than
an inequality caused by truncating the future age window at T.
Tonelli with the actual continuation of the first particle proves
CRD4 for every Borel receiver set F.

Let g_h denote the density of the receiver measure with respect to
ordinary one-particle occupation rho. It is the conditional expectation
of R_h(t)/h under the joint dt dP measure, given (t,X_t,V_t). Conditional
Jensen and the moment bound give

    integral g_h^q d rho
       <=h^(-q) E integral R_h(t)^q dt
       <=C_q h^(1-q) E A([0,T-h]).

Holder proves exactly CRD6. In particular the denominator is an age
cost h, not a hidden time density assumption about the crossing measure.

## 4. The zero-age limit is correctly restricted

For a bounded continuous test of time and phase, the right-continuity
of V and continuity of X make its average along each actual responding
path converge to its post-visit source value. The integrable total
crossing weight dominates the sum and expectation. Sources at tau=T
are never retained, while every tau<T is eventually retained. Thus
the asserted weak limit is the source measure on tau<T.

The estimates deteriorate as h decreases, so neither the Lq bound nor
the existence of this weak limit proves absolute continuity of that
source measure. A Lusin compactum supplies no quantitative relation
between its bad occupation mass and the spatial/time scale on which
its continuous representative is nearly constant. The candidate's
warning about selecting h is therefore mathematically necessary, not
an omitted routine diagonalization. The upper-only FCS example already
precludes making this inference from the stated ingredients.

## 5. New explicit moment constant

The induction can be sharpened to an elementary closed bound. Put
D=C+M, where C bounds the conditional future weight strictly after
a stopping time and M bounds its current jump. Then for every q>=1,

    E[A(I)^q]<=q! D^(q-1) E A(I).                    (CRDA1)

The same assertion holds conditionally for intervals after a source
stopping time. To verify the induction, suppose R is future remaining
weight after one visit. At all orders k<q,

    E[R^k|F_tau]<=k! C D^(k-1),        k>=1.

For n=q-1, expand (M+R)^n. Writing x=M/D in [0,1], the resulting
bound, divided by n! D^n, is at most

    x^n/n!+(1-x) sum_(j=0)^(n-1) x^j/j! <=1.

For n>=1 the last expression equals one minus
sum_(j=2)^(n-1)(j-1)x^j/j! minus (n-1)x^n/n!, so the inequality is
explicit; n=0 is the base case. Therefore
E[(M+R)^(q-1)|F_tau]<=(q-1)!D^(q-1). Inserting this into the reverse
telescoping inequality proves CRDA1. The argument accommodates an
initial interval atom because that atom is at most M and is already
known when its future tail is conditioned.

For 0<=theta<D^(-1), summing CRDA1 yields

    E[exp(theta A(I))-1]
                   <=theta E A(I)/(1-theta D).        (CRDA2)

This refinement uses only the conditional potential and bounded
current crossing weights. It is separate from the all-parameter
exponential martingale bound for the continuous tube functional in
`direct_pair_crossing_conditional_moments.md`.

## 6. New near-linear receiver modulus with the same unavoidable age cost

Set a=E A([0,T-h]) and let m=rho(F). Apply conditional Jensen to the
receiver density and CRDA2 to R_h(t), then integrate in time:

    integral [exp(theta h g_h)-1]d rho
       <=theta h a/(1-theta D).

Taking theta=1/(2D) and applying Jensen on F gives

    m[exp(h nu_h(F)/(2D m))-1]<=h a/D.

Consequently, for m>0,

    nu_h(F)<=2D (m/h) log(1+h a/(D m)).               (CRDA3)

For m=0 the receiver mass is zero by CRD4. Formula CRDA3 gives a
near-linear logarithmic refinement of the fixed-q power bounds. The
same ratio m/h remains: it does not remove the zero-age obstruction
or provide crossing-source occupation domination.
