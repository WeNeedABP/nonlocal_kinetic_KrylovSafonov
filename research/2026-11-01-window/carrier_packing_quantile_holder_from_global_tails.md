# Polynomial spatial lower balls and Holder spatial quantiles

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete auxiliary candidate; the count/maximal argument was
independently reconstructed by `/root/direct_route` before writeup.
This is a positive quantile regularity consequence of GLOBAL stable
lower tails. It does not prove a density or exclude arbitrary carriers.

## QHG1. Hypotheses and conclusion

Let (X,V) be an actual conservative kinetic semimartingale in R^d with
X'=V, no continuous velocity martingale, zero symmetric-truncation drift,
and an increment-even predictable row satisfying globally

    lambda |w|^(-d-sigma)<=K_t(w)<=Lambda |w|^(-d-sigma),
    0<sigma<2.

The row may depend on the full actual past. Fix a finite horizon T_* and
a positive time buffer t_*>0. For every finite target radius R there
are c>0 and r_0>0 such that

    P(|X_T-x|<r)>=c r^(d+sigma)                       (QHG1)

for t_*<=T<=T_*, |x|<=R, and 0<r<=r_0. Constants may depend on a
positive-probability bounded phase patch of this fixed law, as specified
below. Bounded initial data gives structural control of that patch via
the usual stable upper maximal estimate.

In d=1, combine QHG1 with the inherited PTC non-atomicity of X_T. Its
spatial quantile Q(T,m), 0<m<1, is locally uniformly Holder in mass:
for each 0<m_*<1/2,

    |Q(T,m)-Q(T,n)|<=C |m-n|^(1/(1+sigma))           (QHG2)

uniformly for T in the buffered strip and m,n in [m_*,1-m_*]. This
regularity is for the inverse spatial distribution itself; no derivative
in mass or time is inferred from it.

## QHG2. A uniformly positive bounded-state source patch

Since V is cadlag and conservative and X is continuous, their sample
paths are bounded on the finite horizon. Choose B<infinity and p>0
such that

    P(sup_(u<=T_*) (|X_u|+|V_u|)<=B)>=p.

It follows that at every deterministic u in the horizon the predictable
state (X_u,V_(u-)) lies in the B patch with probability at least p.
In particular every deterministic interval J has expected B-patch
occupation at least p |J|. The full-path event is used only to prove
this marginal lower bound; it is NOT inserted into a compensator.

Fix T,x,r. Put

    h=a r^(sigma/(1+sigma)),

where the small constant a>0 will be chosen structurally, and reduce
r_0 so that 2h<t_* and h<=1. Candidate source times lie in
J=[T-2h,T-h].

## QHG3. Predictable target marks and both intensity bounds

At a candidate time u in J and incoming B-patch state, define the
ballistic target increment

    z_u=(x-X_u)/(T-u)-V_(u-).

Choose a Borel unit vector e(z), equal to z/|z| when z!=0 and a fixed
unit vector when z=0. Put d_r=r/(16h), and let the candidate mark ball be

    I_u=B(z_u+2 d_r e(z_u), d_r/2).

Then every w in I_u satisfies

    |w-z_u|<=5 d_r/2,
    |w|>=3 d_r/2,
    |w|<=C_(B,R)/h.

The first bound implies that the postjump ballistic terminal position
lies within 5r/16 of x, because T-u<=2h. The ball has volume comparable
to (r/h)^d and stays a positive multiple of r/h away from zero.
Consequently the predictable candidate intensity lambda_u satisfies

    lambda_u>=c_(B,R) r^d h^sigma  on the B patch,
    lambda_u<=L:=C h^sigma r^(-sigma) everywhere.      (QHG3)

For the first inequality use the GLOBAL stable lower bound and the
upper estimate |w|<=C/h. For the second use the distance from zero.
Outside the B patch set the candidate intensity to zero. This is a
legal predictable mark selection; no future target event is used to
select the source.

Let N count candidate jumps in J. Compensation and QHG2 give

    E N>=c p r^d h^(1+sigma).                        (QHG4)

The bounded intensity also gives

    E N^2=E N+2 E integral_J N_(u-)lambda_u du
          <=(1+2Lh) E N.                            (QHG5)

Here N_(u-) is the accumulated candidate count within J. This use of
compensation is predictable. In particular it does not put a future
successful-count event into the compensator.

## QHG4. Every actual candidate has a uniformly likely successful future

The stable upper row and evenness give the stopping-time maximal bound

    P(sup_(tau<=u<=tau+b)|V_u-V_tau|>q | F_tau)
                        <=C b q^(-sigma)            (QHG6)

for every bounded stopping time tau, deterministic b>0, and q>0, with
stopping at the finite horizon if necessary. One proof separates marks
larger than q/2, whose conditional expected count is O(b q^(-sigma)),
from the compensated smaller marks, whose conditional L2 bracket is
O(b q^(2-sigma)). Evenness removes the annular truncation drift; Doob's
inequality handles the smaller martingale. No Markov property is used.

Enumerate the candidate times tau_k, which are stopping times. After
such a jump the ballistic terminal position is already within 5r/16
of x. On the future event

    sup_(tau_k<=u<=T)|V_u-V_(tau_k)|<=r/(8h),

the remaining position error is at most r/4, so X_T lies in B(x,r).
By QHG6 the conditional probability of this success is at least

    1-C h^(1+sigma)r^(-sigma)=1-C a^(1+sigma).

Choose a so small that this is at least 3/4 and also Lh is bounded by
a fixed constant. Since each candidate time is a stopping time,

    E[N 1_(X_T in B(x,r))]>= (3/4) E N.              (QHG7)

This follows by summing the conditional endpoint-success probability
at each candidate; it is not a future-dependent compensation step.
Cauchy--Schwarz, QHG5, and QHG7 imply

    P(X_T in B(x,r))
        >=(9/16) (E N)^2/E N^2
        >=c E N
        >=c r^d h^(1+sigma)
        =c a^(1+sigma) r^(d+sigma).

This proves QHG1 with all postjump control responses still actual.

## QHG5. Quantile regularity and exact limitation

In d=1, PTC makes each buffered position distribution non-atomic.
QHG1 makes its distribution function strictly increasing. Hence the
quantile is a continuous inverse. Fixed-law pathwise compactness also
places all quantiles with m in [m_*,1-m_*] in a single bounded spatial
interval uniformly in T.

Let x=Q(T,m)<y=Q(T,n). For small y-x, apply QHG1 to the interval
centered at (x+y)/2 with radius (y-x)/2. Non-atomicity gives

    n-m>=c (y-x)^(1+sigma).

This is QHG2. For larger separations the same conclusion follows by
increasing the constant on the fixed mass/space buffers.

The estimate is a genuine positive regularity statement about Q, but
it is compatible with singular full-support position measures. A
strictly increasing Holder quantile may have zero derivative on a
positive or full mass set. Nor does Holder regularity of Q transfer to
its time derivative, the quantile velocity, without an additional
argument. The mass-coordinate critical set in MAP therefore remains.

The GLOBAL lower-tail premise is essential to this proof: the target
increment is generally of order 1/h. After the GMS no-large-jump change
of law, those marks are absent, and QHG1--2 cannot simply be transferred
to that bounded-jump law. This distinction must be kept when combining
the result with finite-moment convex-potential arguments. No density,
current/source overlap, or arbitrary-carrier exclusion is claimed here.
