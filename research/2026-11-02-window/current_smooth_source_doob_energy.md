# A fixed smooth actual source has uniform moving-terminal Doob energy

Date: 2026-11-02. Author: /root/signed_current.
Status: new retained-clock energy lemma; independent audit requested.
The source is SLA's ONE fixed smooth marked restriction of the original
A births. The actual process, flag W and whole old weight G are unchanged.
This pays the Palm and correlated state operators. It does not identify
the smooth-state source rate with a smooth density relative to G, and it
does not pay the fine physical Student transport current.

## SDE1. The exact clock and the cadlag source rate

Work in the actual RSG/PRV upper-q construction on [0,T]. Keep ONE full
B time/q clock C; physical B marks are not revealed until their actual
times. The remaining A/REST compensators retain the stated bounds under
this conditioning. The B mark at its scheduled point (r,q) has an even
conditional law with second moment at most C q. In particular this is
the original endpoint-conditioned physical mark law, not a replacement
Gaussian mark. The q clock has a fixed upper cutoff Q and

    integral_(0,Q] q nu_B(dq)<infinity.

Define its increasing clock

    A_C(t)=t+sum_(B r<=t) q_r.                         (SDE1)

Almost surely A_C(T)<infinity. Moreover all its moments are finite:
for every finite theta>0,

 E exp(theta sum q_r)
       =exp(T integral_(0,Q] (exp(theta q)-1)nu_B(dq))<infinity.

Indeed exp(theta q)-1<=theta exp(theta Q)q. Only the first two moments
of A_C(T) will be used below.

Let a(t,x,v) be SLA5's fixed smooth compactly supported rate factor and
write

    g_t=W_t a(t,X_t,V_t).                             (SDE2)

This is a bounded cadlag process. The actual predictable accepted birth
rate is g_(t-), up to the continuous time dependence of a; the two
versions agree dt dP-almost everywhere. Thus the same g can be used in
all Lebesgue-time future reward integrals. This notation does not set
W=G and does not claim E[g delta_Z] is a smooth multiple of m.

## SDE2. Conditional semimartingale decomposition with scheduled atoms

Let H_s^C contain the original/A history through s and the whole C.
Under almost every fixed C, the process g has the decomposition

    g_t=g_0+integral_(0,t] xi_u dA_C(u)+M_t,
    |xi_u|<=C_a,
    d<M>_u<=C_a dA_C(u),                            (SDE3)

where M is a square-integrable H^C martingale, and xi is predictable
for that filtration. Constants depend on the fixed function a and the
retained row/clock bounds, but not on the age kernel below.

Here is the local verification, including the clock atoms. At ordinary
times the transport derivative of a is bounded because its x derivatives
are supported in bounded v. The even REST row contributes a paired
second difference, bounded by

    C_a min(|w|^2,1).

Its integral against the stable upper row is finite. Squared increments
have the same upper bound. Finite A flag jumps contribute bounded drift
and bracket densities, including their true simultaneous state jump.
These are the dt part of SDE3.

At a scheduled B point r of mark parameter q_r, W does not jump. Set

 d_r=E[g_r-g_(r-)|H_(r-)^C].

The conditional mark law is even. Taylor's paired second difference
and the bounded second moment give |d_r|<=C_a q_r. Also

 E[|g_r-g_(r-)-d_r|^2|H_(r-)^C]<=C_a q_r.

Put xi_r=d_r/q_r at that atom. Its predictable part is the atom of
the integral in SDE3, and its centered part is the scheduled martingale
jump. This proves the atomic part. Finite annular clocks first give
the decomposition directly; the displayed drift and bracket bounds
allow exhaustion. The decomposition may include martingale information
from hidden controls; only its stated drift and bracket bounds are used.

In particular it is generally FALSE that conditional drift is bounded
by C_a dt after C is retained. Scheduled q atoms must be included.

## SDE3. An exact integrated-drift formula for every age kernel

Let k be any deterministic nonnegative locally integrable kernel on
[0,infinity) with integral at most one. It can depend on h. Set

    a_k(v)=integral_0^v k(u)du,       0<=a_k<=1.

For s<t define the actual future source reward

 R_s^{t,C}=E[integral_s^t k(t-r)g_r dr | H_s^C].

Compensation of the actual accepted A births gives precisely this
formula for their future weighted contribution. No new continuation
law is introduced. From SDE3 and conditional Fubini,

 R_s^{t,C}=a_k(t-s)g_s
     +E[integral_(s,t] a_k(t-u)xi_u dA_C(u)|H_s^C].  (SDE4)

To check the kernel, interchange s<u<=r<t in the integrated drift:
integral_u^t k(t-r)dr=a_k(t-u). The martingale increment of g has
zero conditional mean. Bounded xi and finite A_C(T) justify the
interchange. Thus, for each retained clock,

 |R_s^{t,C}-a_k(t-s)g_s|
       <=C_a [A_C(t)-A_C(s)].                       (SDE5)

After clock averaging, the right side has expectation at most C_a'(t-s)
for deterministic s,t. Its physical-time integral is at most C_a'Tl
when t=s+l. This is a quantitative O(l) statement; it does not omit
the pointwise clock sum.

For the logarithmic kernel k_h and l in [3ell/2,2ell], ell=h^theta,
0<theta<1 fixed, LAM/PAC's direct integral calculation gives

 a_k(l)=1-theta+O(1/H),      H=log(1/h).

Consequently

 integral E|R_s^{s+l,C}-(1-theta)g_s|ds
       <=C_a[T ell+T/H].                           (SDE6)

The principal future addition is order one. SDE6 improves its error,
not its principal mass. The same formula for the exponential kernel
has a_k(l)=1-exp(-l/h).

## SDE4. ONE drift martingale controls all moving terminals

For almost every C use the separable Hilbert space

    H_C=L2([0,T],dA_C).

The random predictable function xi_. is an H_C-valued square-integrable
variable with norm squared at most C_a^2 A_C(T). Let

    N_s=E[xi_. | H_s^C]

be its cadlag Hilbert-valued Doob martingale. Its total jump energy obeys

 E[sum_(s<=T)||Delta N_s||_(H_C)^2 | C]
                <=C_a^2 A_C(T).                    (SDE7)

This follows from scalar isometry on finite orthonormal projections
and monotone convergence, exactly as in PRV6. The Hilbert space depends
only on the retained clock, not on the later choice of terminal.

In terms of this one martingale, SDE4 is

 R_s^{t,C}=a_k(t-s)g_s
                   +integral_(s,t] a_k(t-u)N_s(u)dA_C(u).

Its jump at an actual time s, with t held fixed across the jump, is

 Delta R_s^{t,C}=a_k(t-s)Delta M_s
        +integral_(s,t] a_k(t-u)Delta N_s(u)dA_C(u). (SDE8)

In particular SDE8 is valid at a scheduled B time. The left-limit of
the integral contains its u=s atom, whereas the value at s does not.
Their difference is -a_k(t-s)xi_s Delta A_C(s). Since xi_s is
H_(s-)^C measurable, N has no jump in that coordinate. This boundary
term cancels the predictable atomic part of Delta g_s in SDE3, leaving
Delta M_s. At an unscheduled jump Delta A_C(s)=0. This is why one must
not simply use a continuous-drift formula under the retained clock.

All representations can first be checked with finite clocks and finite
orthonormal projections. Their L2 cadlag versions and the bounds above
give simultaneous actual-jump identities on exhaustion. Evaluation
at t=t(s) uses the same bounded linear functional for both sides of
that particular jump; it does not differentiate t(s).

For ANY deterministic measurable terminal selection s<t(s)<=T,
Cauchy--Schwarz and 0<=a_k<=1 now give, pathwise,

 |Delta R_s^{t(s),C}|^2
     <=2|Delta M_s|^2
              +2 A_C(T)||Delta N_s||_(H_C)^2.

Taking its sum and conditional expectation proves

 E[sum_(s<=T)|Delta R_s^{t(s),C}|^2 | C]
       <=C_a[A_C(T)+A_C(T)^2].                     (SDE9)

Finally average over C. Its moments in SDE1 give the uniform bound

    E sum |Delta R_s^{t(s),C}|^2<=C_(a,T,Q).         (SDE10)

This holds simultaneously for exponential ages, logarithmic mixtures
and other normalized nonnegative kernels. There is no factor 1/h,
1/(h H^2), or inverse observation covariance. It uses regularity of
one fixed actual source rate, not boundedness of an arbitrary family
of terminal martingales.

## SDE5. Exact consequences for the inherited current accounting

SLA's rule depends only on actual physical/A data and is invariant
under fresh B/REST tags. PRV2's exact reclassification therefore applies
without changing the source, posthistory or deleted-clock incoming
prior. Applying PRV's quadratic Bregman bound to SDE10 gives, at each
fixed moving lag l,

    integral B_Palm(s,s+l)ds<=C_(a,T,Q).             (SDE11)

The same bound covers deterministic variable l(s). It still concerns
the bare incoming Palm-prior defect, not an unrelated endpoint
posterior Bregman expression.

For the actual correlated state term, the rational-v score bound is
C_R and the upper-q row has finite physical second mark moment.
Cauchy--Schwarz on the actual jump measure, using SDE10, gives

 E sum |Delta R_s^{s+l,C}|
       |Delta[O^*log(1+r)](Z_s)|<=C_(a,R,T,Q).       (SDE12)

This also pays the scheduled state contribution through TSO8's exact
deleted-clock reclassification, or directly through TSO6's scheduled
martingale. Predictable even-row state terms remain paid by RCC.
The finite A event retains its exact current-birth factor k(l), so
the complete integrated state budget is

    integral |C_state(s,s+l)|ds<=C_(a,R,T,Q)[1+k(l)]. (SDE13)

For l comparable to ell=h^theta in the logarithmic family,
k_h(l)<=C/(H ell). The formerly generic energy terms 1/(h H^2)
and 1/(sqrt(h) H) are therefore replaced here by constants. Bounded
future entropy faces can still cost C/ell in a normalized lag strip;
the source birth term contributes C/(H ell). Neither is discarded.

The replacement is valid only with this ONE fixed smooth source and
the stated upper-q retained-clock construction. It does not restore
TSE's uniform-in-R zero-leak source estimates, which SLA5 explicitly
replaces. It does not make the future term small: SDE6 identifies its
order-one main part. Nor does it identify a smooth source-to-old ratio,
control a physical spatial derivative, exchange the required observation
limits, or close FPR10's young physical current debt. These are separate
mathematical obligations.
