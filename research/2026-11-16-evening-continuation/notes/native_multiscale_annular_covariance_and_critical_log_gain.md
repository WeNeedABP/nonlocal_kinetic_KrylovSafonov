# Multiscale physical annuli: every-output covariance and the critical logarithmic gain

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **MAL26**, version 2.
Status: complete candidate proof; independent audit requested.
The unrestricted Holder target and native two-color communication remain OPEN.

This strengthens the already frozen KCS26 last-mark estimate. It sums
DISJOINT actual one-annular-jump events, and controls their missing
large-jump portions using the SAME affine loss. The resulting floor
holds at every raw-position-noise output, with no bad-output set.

## 1. Exact setting and theorem

Use exactly KCS26 v2, blob
0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9:
the constructed smooth actual conservative natural law, with

    X'=V,
    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    g(v)=c<v>^(-d-sigma),   0<sigma<2,
    lambda<=q<=Lambda,      q(t,x,v,w)=q(t,x,v,-w).

Q is a multiplier relative to nu_d(dw)=|w|^(-d-sigma)dw.
The canonical ground drift and all physical receiving tails remain.
Assume finite actual second velocity moments, uniformly on a fixed
strip for integrated conclusions. The ordinary law may start from
any actual initial distribution for which these conditions hold.

Observe

    Y=X_t+epsilon Z,
    k_epsilon(z)=c_b epsilon^(-d)<z/epsilon>^(-b),  b>d fixed,

with independent Student noise. Write m(t,y) for its density and
Sigma(t,y)=Cov(V_t|Y=y). Keep a fixed positive elapsed-time buffer
from the actual initial/birth edge. Define, for small epsilon,

    Phi_sigma(epsilon)=
       epsilon,                         0<sigma<1;
       epsilon log(1/epsilon),           sigma=1;
       epsilon^(2/(1+sigma)),            1<sigma<2.    (MAL1)

Then there are structural c,C,epsilon_*>0, depending also on the
fixed buffer, such that

    BOX: Sigma(t,y)>=c Phi_sigma(epsilon) Id
                     at EVERY output y,             (MAL2)

whenever 0<epsilon<epsilon_*. Consequently

    int m(t,y)tr(Sigma(t,y)^(-1))dy
                         <=C/Phi_sigma(epsilon).     (MAL3)

No covariance ridge, stopping in velocity, future-event conditioning,
or replacement of the actual prior is used.

## 2. The generalized single-window inputs from KCS

KCS's small-process and last-large-mark proof only uses two scale
inequalities. For any r<=1/4 and h>0 satisfying

    h r^(-sigma)<=c_t,
    h r/epsilon<=c_t,                               (MAL4)

let m_0,r(y) be the exact output density of paths with no physical
mark >r in [t-h,t], and let m_big,r=m-m_0,r be the complementary
last->r component.

The small process has canonical drift O(r^(2-sigma)), jump size
at most r, and quadratic rate at most C r^(2-sigma). Its scaled
velocity supremum has uniform moments of every fixed finite order
over h; the probability of leaving a delta r velocity tube is at
most C c_t/delta^2, after c_t is chosen sufficiently small.
The exact no-large killing lies between exp(-C c_t) and one.
These are precisely KCS4--11, with the first inequality in MAL4
paying small-process time and the second paying Student ratios.

The exterior-hole receiving argument KCS12--15 therefore gives, for
EVERY xi in R^d and b_0 in R,

    L_big,r(y;xi,b_0)
       :=E[1_(a >r mark in [t-h,t])
                 (xi dot V_t-b_0)^2 k_epsilon(y-X_t)]
       >=c r^2|xi|^2 m_big,r(y).                     (MAL5)

Indeed the receiving baseline is
J_r(s,x,v;du) k_epsilon(y-x-(t-s)u); its exterior-hole ball shifts
are of size at most r and change the likelihood by a bounded factor
by MAL4. The killed small suffix preserves its affine-variance floor.

For precision in this last transfer, on the good suffix use the
NONNEGATIVE inequality

    (xi dot V_t-b_0)^2
      >= (|xi dot u-b_0|-delta r|xi|)_+^2

before replacing kernel and killing weights by lower bounds.
Then apply (|z|-e)_+^2>=z^2/2-e^2. Choose delta first from the
receiving variance constant and then choose c_t from the small
process maximal bound. This also clarifies the equivalent step
in KCS without altering its result.

Put

    L(y;xi,b_0)
       =E[(xi dot V_t-b_0)^2 k_epsilon(y-X_t)].

Since the event in MAL5 is a subset of the full law, for xi!=0,

    m_big,r(y)<=C L(y;xi,b_0)/(r^2|xi|^2).            (MAL6)

The SAME arbitrary b_0 is retained in this estimate. That feature
will permit pointwise summation across scales.

## 3. A separate annular affine-loss estimate

The full exterior-hole lemma is not silently restricted to an
annulus. We prove the needed annular assertion directly.

Start from any actual parent (x,v) at t-h, with MAL4. Let E_r be the
event with exactly one physical >r mark in that window, its time s
in the middle third, its size r<|w|<2r, and good small prefix and
suffix (each velocity deviation at most delta r from its own initial
velocity). This is the exact positive Duhamel submeasure

    S_r(t-h,s) J_(r,2r)(s) S_r(s,t)

integrated over that middle third, with the two good-path restrictions.
Both S_r factors include the actual state-dependent no-large killing.

Put K_free=k_epsilon(y-x-hv). On E_r the exact kinetic identity gives

    |X_t-(x+hv)|<=C h r<=C c_t epsilon.              (MAL7)

This is KCS16; the possibly unbounded initial velocity cancels.
Thus the terminal Student likelihood is comparable to K_free at
EVERY output y, both above and below. The annular jump multiplier
q g(v_s+w)/g(v_s) is bounded above and below uniformly, since
|w|<=2r<=1/2. The killed prefix has good mass bounded below, and
from every actual receiver the killed good suffix has probability
bounded below. These constants are uniform in the random prefix
state, in y, and in the actual row derivatives.

Let n_r,parent(y) be the output mass of E_r. The preceding facts give

    c h r^(-sigma) K_free
          <=n_r,parent(y)<=C h r^(-sigma) K_free.    (MAL8)

For its affine loss, condition on the entire good prefix. Its terminal
velocity v_s is arbitrary. On the good suffix use the positive-part
square from Section 2. Because that square is nonnegative, lower
bounds on the annular multiplier, the terminal kernel and the
killed good-suffix probability can be applied without a sign error.

For the radial annulus, every b_0 and v_s obey

    int_(r<|w|<2r)
          (xi dot (v_s+w)-b_0)^2 nu_d(dw)
       >=c r^(2-sigma)|xi|^2,                       (MAL9)

whereas int_ann nu_d=C r^(-sigma). This follows by reflection
symmetry and the strictly positive second moment of the fixed unit
annulus. Therefore the positive-part inequality gives

    int_ann (|xi dot (v_s+w)-b_0|-delta r|xi|)_+^2 nu_d
       >=c r^(2-sigma)|xi|^2

once delta is sufficiently small. Integrating the good prefix and
the middle-third jump time proves

    L_r,parent(y;xi,b_0)
       >=c h r^(2-sigma)|xi|^2 K_free.              (MAL10)

No assumption on the affine center b_0, parent velocity, or row
symmetry in receiving variables was used.

The no->r output from the same parent is at most C K_free, by the
small-process Student upper bound. Integrate MAL10 over the SAME
actual law mu_(t-h), and write L_r for the resulting E_r affine
loss. Then

    L_r(y;xi,b_0)
       >=c h r^(2-sigma)|xi|^2 m_0,r(y).             (MAL11)

This is a genuine submeasure of the full actual law. In particular,
the parent at t-h is not replaced by a recent product law or by
the full law at the random middle-third time.

## 4. Geometric time windows give disjoint events

Fix r_* in (0,1/8]. For small epsilon put

    r_min=epsilon^(1/(1+sigma)),
    r_j=8^j r_min,           j=0,...,J-1,
    J=1+floor(log_8(r_*/r_min)),
    h_j=c_t epsilon/r_j.                            (MAL12)

Thus r_*/8<r_(J-1)<=r_*. Both inequalities MAL4 hold for every j,
because epsilon r_j^(-1-sigma)<=1. The largest window is

    h_0=c_t epsilon^(sigma/(1+sigma)),

which lies after the actual initial/birth time when epsilon is
small relative to the fixed buffer.

Let E_j be EXACTLY the event E_r from Section 3 for r=r_j,h=h_j,
and let L_j be its output-weighted affine loss.

These events are pairwise disjoint. To see this, suppose j<k.
Then h_k<=h_j/8. The middle-third E_j jump lies no later than
t-h_j/3, whereas the middle-third E_k jump lies no earlier than
t-2h_k/3>=t-h_j/12. They are distinct times, both in the longer
window [t-h_j,t]. The E_k mark has size >r_k>=8r_j, so it supplies
a second >r_j mark in that window, forbidden by E_j. The good-path
restrictions can only reduce these disjoint events.

Consequently

    sum_j L_j(y;xi,b_0)<=L(y;xi,b_0).                (MAL13)

This statement uses actual path events, not a sum of unrelated
resampled laws or independent window probabilities.

## 5. Pointwise absorption of all missing large components

Apply MAL11 with h_j=c_t epsilon/r_j, absorbing fixed c_t into
constants. Since m_0,j=m-m_big,j, MAL13 yields

    L >=c epsilon |xi|^2
              sum_j r_j^(1-sigma)[m-m_big,j].       (MAL14)

Use MAL6 at each scale, retaining the SAME L, xi and b_0. This gives

    (1+C epsilon sum_j r_j^(-1-sigma)) L
       >=c epsilon |xi|^2 m sum_j r_j^(1-sigma).     (MAL15)

The coefficient on the left is bounded uniformly:

    epsilon sum_j r_j^(-1-sigma)
      <=epsilon r_min^(-1-sigma)/(1-8^(-1-sigma))
      =1/(1-8^(-1-sigma)).                         (MAL16)

There is no smallness assumption hidden here: a finite nonnegative
multiple of L is simply moved to the left.

The other geometric sum has the exact orders

    epsilon sum_j r_j^(1-sigma) comparable to
       epsilon,                       0<sigma<1;
       epsilon log(1/epsilon),         sigma=1;
       epsilon^(2/(1+sigma)),          1<sigma<2.     (MAL17)

For sigma<1 use the largest r_j in (r_*/8,r_*]; for sigma>1 use
the first term and the convergent geometric ratio. At sigma=1
the sum is J, comparable to log(1/epsilon). Constants may depend
on the fixed sigma and r_*, as permitted.

It follows that for EVERY xi and b_0,

    L(y;xi,b_0)>=c Phi_sigma(epsilon)|xi|^2 m(y).     (MAL18)

At positive epsilon, m(y)>0 and the actual finite second moment
makes the conditional affine squares finite. Minimize over b_0,
then divide by m(y). This proves MAL2 and hence MAL3.

For sigma<1 a single fixed annulus already suffices: MAL11 gives
L>=c epsilon|xi|^2 m_0,r_* and MAL6 controls m_big,r_* by L/r_*^2.
The unified proof records all three order regimes with one formula.

## 6. Positive determinant budget and spatial concentration

On a fixed elapsed-time-buffered physical strip I, assume the actual
ordinary endpoint and moment hypotheses of NPB26. Its UNRIDGED full
natural moment-matrix budget is

    int_I int m_epsilon^(1+1/d)
                         det(Sigma_epsilon)^(1/d)<=C.

No recent-population 1/h source is introduced. MAL2 therefore gives

    int_I int m_epsilon^(1+1/d)
                            <=C/Phi_sigma(epsilon).  (MAL19)

For an actual spatial ball B_epsilon(x_0), the independent Student
noise has fixed positive probability of moving its points into
B_(2epsilon)(x_0). Holder on I times that latter ball implies

    mu(I times B_epsilon(x_0))
       <=C [epsilon/Phi_sigma(epsilon)]^(d/(d+1)).   (MAL20)

In particular, at sigma=1,

    mu(I times B_epsilon(x_0))
       <=C [log(1/epsilon)]^(-d/(d+1)).              (MAL21)

This is a logarithmically decaying spatial concentration estimate
for time-retaining actual occupation. For sigma>1 it reproduces
KCS's positive power
d(sigma-1)/((d+1)(sigma+1)). For sigma<1 the determinant interpolation
is critical and gives no decaying modulus by itself.

MAL19 is a regularized strong L^(1+1/d) bound with a diverging
constant, not an unsmoothed density theorem. MAL20--21 do not imply
same-time overlap, a signed source bound, or the target Holder
estimate. The covariance gain at sigma=1 nevertheless improves
epsilon int m tr(Sigma^(-1)) from a bounded quantity to
O(1/log(1/epsilon)).

## 7. Original colors, exact law and provenance

The proof is homogeneous in initial mass. Thus MAL2 holds separately
for every ORIGINAL birth-measurable immutable color sublaw following
the same full actual row, provided the same positive elapsed-time
buffer is available. No lower color mass is required. It does not
apply to conditioning on a future reward event.

Consequently KCS23's immutable Brier-weighted velocity covariance
inherits the strengthened floor. Explicitly, if
p=P(I=1|Y=y), color means u_i and color covariances Sigma_i, the
normalized (I-p)^2-weighted mixture has covariance

    p Sigma_0+(1-p)Sigma_1
       +p(1-p)(u_0-u_1) tensor (u_0-u_1)
       >=c Phi_sigma(epsilon) Id.                  (MAL22)

At p=0 or 1 its weighted mass is zero. No live-field replacement or
source-sign conclusion is asserted.

KCS26 v2 is the exact single-window dependency. Its full proof and
NGB reconciliation were read. NGB, blob
4c9f15064d9f5327c4c54b5ef6d42d48163d9508, already establishes the
intrinsic scale for original-row arbitrary observed hyperplanes,
plus stopped noisy spatial concentration. Neither that scale nor
the mere sigma>1 positive-power phenomenon is new here.

The COMPLETE TPD26 note,
notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md,
6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630, was also read before v2.
TPD Section 4 and the older PTC source
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca already give a positive
all-contrast scalar spatial concentration power on a buffered strip.
For the native cohorts to which the bounded original-to-natural
ground likelihood applies, that scalar power transfers to the actual
natural law. Accordingly MAL21 is only a consequence of this
determinant route; it is NOT the best known scalar ball modulus.
The material improvement here is the EVERY-OUTPUT conditional
covariance floor and, at sigma=1, its logarithmic inverse-pressure
gain. Scalar concentration does not itself supply either assertion.

The present additional argument is the disjoint multiscale annular
sum and SAME-affine-loss remainder closure. It improves the full
natural EVERY-OUTPUT floor at sigma<=1, including the critical
logarithm, and leaves KCS's sigma>1 order unchanged. Root TRP26,
fc5e1223aa0cfe5aa211609131fdb15df498462e, gives an integrated
C/epsilon inverse-pressure bound by a different true-reset proof;
MAL2 is pointwise and improves that rate logarithmically at sigma=1.

NPB26 v1, 1aff6da9550216b94bb85c7d022890844f31ba98, supplies the
positive determinant budget used only in Section 6. NML v2,
4e3c82f3e99140dcb5623cce6f500514d923e758, supplies actual moments
and, if needed, the fixed-dimensional rebuild. Such a lift is fixed
before the native defect limit and rebuilds the complete transformed
law; no posterior or ground-transformed law is projected for free.

The author, root, Fourier and challenge_geometry independently
discussed the sigma=1 annular summation and then the stronger
pointwise affine-loss closure before this freeze. The separate
annulus variance argument and the ratio-8 event disjointness are
included explicitly for independent reconstruction. No blind-review
claim is made.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

Version 2 preserves v1 and adds only the exact TPD/PTC provenance
paragraph. All theorem statements, hypotheses and proofs are unchanged.
