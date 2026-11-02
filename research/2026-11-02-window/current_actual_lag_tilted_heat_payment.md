# Actual lag transfer pays the adverse tilted heat correction

Date: 2026-11-02. Author: /root/signed_current.
Status: exact physical-cohort chronology, a signed averaged tilted-heat
bound, and a signed physical-current comparison; independent audit
requested. The main fine Student current is not bounded here.

The proof uses the actual same-source populations, the independent
future observation clock of PWT/DPT, and BOTH lag endpoints. It does
not use the false observation contraction disproved in OBL.

## TLH1. Physical cohorts and the fixed observation order

Fix h, H=log(1/h), ell=h^theta, and the actual source of LAM/ASI.
Assume 0<ell<=1/4 and (3/2)ell(1/h-1)>=log 2. For current physical
time s and lag l in J=[(3/2)ell,2ell], use the actual past cohort

    n_l(s)=sum_(r<=s) b_r k_h(s-r+l) delta_(Z_s),

with expectation understood, and the fixed physical coarse cohort

    q(s)=theta n_[ell](s),       b_l(s)=q(s)-n_l(s).

These are notation for the actual weighted phase measures, not a new
continuation law. ASI gives

    0<=b_l<=C n_l,
    mass(b_l)<=C/H,     b_l<=C m/(H ell),             (TLH1)

with bounded masses for m,n_l,q. At fixed s,

    partial_l n_l=-D_l,      partial_l b_l=D_l,
    D_l>=0,       mass(D_l)<=C/(H ell).              (TLH2)

Indeed D_l uses the same births with kernel -k_h'(u+l), and the
bounded actual accepted rate bounds its mass by C k_h(l).

Observe every cohort by one fixed full-phase Student kernel
A=diag(S^2 I,R^2 I), S,R>0, and by the retained independent future
Gaussian Gram on (s,s+l]. Keep A and the master upper-q cutoff fixed
during every lag derivative. The argument also works for the original
product spatial Gaussian / rational velocity observation. All clock
averages below use the prescribed physical prior and common observation.

## TLH2. The binary lag identity has a controlled positive transfer

Use the unnormalized binary entropy

    C0(n,b)=integral n log(n/(n+b))+b log(b/(n+b))<=0.

It differs from RHM's C only by constants depending on the two masses;
therefore their common-channel heat losses are identical. If N,B are
the masses, the entropy bound for a binary probability gives

    |C0(n,b)|<=N log(1+B/N)+B log(1+N/B)
                       <=C(1+log H)/H              (TLH3)

for the pairs in TLH1, uniformly under every common observation.

For a finite future clock first, let L_tilt,C(s,l) be its nonnegative
terminal-added Gaussian heat loss of C0, integrated against the
clock mark intensity. Adding a terminal clock point uses the tilted
direction (-l e,e). PWT's exact terminal observation differentiation,
now retaining TLH2's cohort dependence, gives

 partial_l E_clock C0(n_l,obs,b_l,obs)
     =E_clock integral D_l,obs log(b_l,obs/n_l,obs)
                                      -L_tilt,C(s,l).           (TLH4)

The sign of the transfer term is important. Since b_l<=C n_l,
preserved by observation, its POSITIVE part is at most

    log(max(C,1)) mass(D_l)<=C/(H ell).              (TLH5)

We do not bound its negative part by that expression or declare it
nonpositive. All ratios are legitimate at fixed h: FAC6 gives a
positive lower bound for b_l/n_l on the fixed finite source-age
horizon wherever n_l is nonzero. The zero pair contributes zero.

Integrating TLH4 keeps the two actual lag faces:

 int_J L_tilt,C(s,l) dl
   =int_J E integral D_l,obs log(b_l,obs/n_l,obs) dl
       +E C0 at l=(3/2)ell -E C0 at l=2ell
   <=C(1+log H)/H.                                 (TLH6)

In particular, if w_ell>=0 has integral one, is supported in J, and
is bounded by C_w/ell, then

 int_J w_ell(l) int_I chi(s)L_tilt,C(s,l) ds dl
        <=C_(I,chi,w)(1+log H)/(H ell)              (TLH7)

for every bounded nonnegative physical-time test chi. This is uniform
in the fine spatial observation S. Positivity of L_tilt,C permits
using the unweighted interval bound without differentiating w_ell.

At fixed positive S, exhaustion of the one master clock is legal.
Its finite first-q moment makes the increasing Gaussian covariance
converge almost surely on a compact time strip. Convolution with the
fixed positive observation kernel converges in L1. The homogeneous
binary entropy is continuous under this convergence, since
|C0|<=log(2)(n+b). Each fixed-mark common heat loss therefore converges;
Fatou and nonnegativity pass TLH6--7 to the full clock. No monotonicity
of the heat loss under an additional observation is used.

## TLH3. The signed tilted correction and the bounded vertical clock

Apply RHM7 at the exact observed triple (m,n_l,b_l). Since q=n_l+b_l,

    L_tilt,psi(m,n_l)-L_tilt,psi(m,q)
                                  <=L_tilt,C(n_l,b_l).          (TLH8)

Thus TLH7 is a uniform signed UPPER bound for the adverse past-minus-
coarse tilted heat term. It is an averaged chronological estimate,
not a pointwise comparison at an arbitrary frozen prior.

The current-velocity heat term is paid separately. The exact SMH
Fisher identity gives

    Delta J_e=I_e(b||m)-K_e(m+n,b),

while RHM1 improves its lower bound to -K_e(n,b). Every current
velocity score after the fixed Student/rational observation is bounded
by c_R, and remains so after further common Gaussian convolution.
Hence both the positive and negative Fisher increments have magnitude
at most 4c_R^2 B. Integrating heat and the bounded upper-q clock yields

    |L_v,psi(m,q)-L_v,psi(m,n_l)|<=C_R mass(b_l)
                                                    <=C_R/H.  (TLH9)

The finite first-q moment and fixed R are explicit. TLH9 does not
claim a full unbounded-variance-tail estimate.

## TLH4. The age DEATH kernels are ordered on this strip

The comparison needed below is stronger than q>=n_l:

    -partial_u[theta k_ell(u)]>=-k_h'(u+l), u>=0.    (TLH10)

Here is a direct proof. Put L0=1/ell and U0=1/h. Up to the factor H,
the two sides are respectively

    int_1^L0 a exp(-a u) da,
    int_1^U0 a exp(-a(u+l)) da.

Bound the second by its integral up to infinity. The difference of
their underlying signed densities is positive for 1<=a<=L0 and
negative for a>L0. Its total mass is nonnegative because

    (L0^2-1)/2 >=1/l^2
                      >=exp(-l)(1+l)/l^2,

where ell<=1/4 and l>=3ell/2 give the first inequality. Multiplication
by the decreasing function exp(-a u) preserves nonnegativity of this
single-sign-change integral: compare it with its value at a=L0.
This proves TLH10. In particular d=q-p is decreasing in u here.
Complete monotonicity of d is neither needed nor claimed.

The corresponding actual physical death measures satisfy D_q>=D_l
before and after any common positive observation. Consequently

    int D_l log(1+n_l/m)-int D_q log(1+q/m)<=0.      (TLH11)

This is the exact signed death comparison, not a replacement of a
mixed death measure by an average scalar rate.

## TLH5. Consequence for the signed physical Student current

Use the inherited actual upper-q setting of PWT/RCC. In that setting
each physical predictable-weight state contribution satisfies
|C_state(m,n)|<=C_R mass(n), uniformly in S and the future common
observation. One can check this bound directly: the velocity second
derivatives of the entropy tests log(1+r) and log(1+r)-r are bounded
respectively by C_R r/(1+r) and C_R r. Pull them through the common
observation, use its velocity shift moderation and the actual even
second-mark estimate of RDG4--6, and integrate against the respective
predictable weights. The resulting observed integrals are bounded by
mass(n). Thus this bound requires no phase Markov selection or
identification of conditional old and recent rows.

Write P(m,n;s,s+l) for the STUDENT (or fixed rational) part of the
actual physical current; the Gaussian moving-clock commutators are
the two heat terms already displayed. Along a fixed lag the exact
physical balance is

 d_s F(m,n)=P+C_state+L_v-L_tilt
       +k(0) int S_tr,obs log(1+n/m)
       -int D_n,obs log(1+n/m)
       +int S_all,obs[log(1+n/m)-n/m].               (TLH12)

For n_l use k(u)=k_h(u+l), D_n=D_l. For q use
k(u)=theta k_ell(u), with its exact D_q. All terms refer to the same
actual source and observation. The old whole-source term is decreasing
in n/m. On subtracting the q balance from the n_l balance and solving
for the current, its contribution is nonpositive, as is the death
difference by TLH11.

The remaining receiving-source difference is bounded above by

    q(0) int S_tr,obs log(1+q/m)
        <=C_R q(0) mass(q)<=C_R/(H ell),            (TLH13)

using the actual inherited domination S_tr,obs<=C_R m_obs. No fine
base limit or source-neighborhood assertion is used here.

The entropy value defect E=F(m,n_l)-F(m,q) is nonpositive and bounded
in absolute value by C, uniformly in observation, by LAM4 and TLH1.
Its physical-time derivative is retained as E(T)-E(0), or integrated
against -chi' for a compact time test. There is no division by ell
of this O(1) value defect. Combining TLH7--13 gives

 int_J w_ell(l) int_I chi(s)
        [P(m,n_l;s,s+l)-P(m,q;s,s+l)] ds dl
       <=C_(R,I,chi,w)[1+(1+log H)/(H ell)]          (TLH14)

for nonnegative smooth chi, with the explicit endpoint term if a
closed physical strip is used. If all recent populations start at
zero, E(0)=0 and E(T)<=0, so this endpoint term is favorable.

The improvement over an absolute C/ell comparison comes from the
ordered death kernels and the small binary lag faces. It would be
lost by taking absolute values of the two death terms or differentiating
only the O(1) value defect in the lag variable.

## TLH6. Attenuating the coarse current retains a signed upper bound

Let r=n_[ell]/m and V_theta=F(m,theta n_[ell])-theta F(m,n_[ell]).
Then theta mass(n_[ell])log(theta)<=V_theta<=0. Its perspective is
CONCAVE because

    d_r^2[psi(theta r)-theta psi(r)]
      =-theta(1-theta)/[(1+theta r)(1+r)]<0.

Hence its common tilted heat loss is nonpositive. The death difference
in its physical current equation is also nonpositive:
theta D_[ell][log(1+theta r)-log(1+r)]<=0. The old-source difference
has the favorable sign by concavity of log. The receiving-source debt
is at most theta |log theta| k_ell(0) mass(S_tr)<=C/(H ell), while
the state and bounded vertical-clock debts are O_R(1). Retaining the
physical-time endpoint of V_theta gives

 int_I chi(s)[P(m,theta n_[ell])-theta P(m,n_[ell])]ds
                            <=C_(R,I,chi)[1+1/(H ell)].         (TLH15)

This holds at every fixed lag with the same common observation.
Together with TLH14 it proves the signed actual-past comparison

 int_J w_ell(l) int_I chi(s)
      [P(m,n_l;s,s+l)-theta P(m,n_[ell];s,s+l)] ds dl
        <=C_(R,I,chi,w)[1+(1+log H)/(H ell)].         (TLH16)

The original physical source history and both kinds of endpoints are
explicit throughout.

## TLH7. What is still missing

The left side uses the ACTUAL PAST PART n_l of the terminal mixture.
It is not the fine physical cohort n_[h](s), and it omits the positive
future Doob source remainder. Those objects cannot be identified.
Nor is TLH16 an upper bound for either individual current.

The existing LSC/DPT actual remainder and Palm comparisons must still
be combined with any use of this lemma, retaining their source-history
conditioning and their stated costs. The main fine physical Student
covariance-shear bound, or a strict closing recursion with all its
faces paid, remains unresolved. TLH16 is a new signed chronological
comparison and an actual payment of its adverse tilted-heat correction;
it does not claim a solution of the target.
