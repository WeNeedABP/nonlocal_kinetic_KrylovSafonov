# Persistent stable dynamics force a critical exponential tail in separation potentials

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: new auxiliary necessary condition; independent audit requested.
The logarithmic potentials remain possible. This note locates an exact
stronger integrability threshold that actual source dynamics forbid.

Inputs checked in full:
- rank_logarithmic_separation_potentials.md (LSPT), current local source;
- research/2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md
  (TFS), remote blob 4485189182ba4780faeb435e6d169f94bf32ab90 at main
  334618b78943dc99502a3a640645c4ce9b95ac32, specifically TFS1.2;
- the actual even stable characteristics used throughout LSP.

## SPT1. Statement

Let two initially tagged laws in d=1 have positive tag probabilities p_i,
actual predictable increment-even jump densities between
lambda |w|^(-1-sigma) and Lambda |w|^(-1-sigma), 0<sigma<2, zero
symmetric-truncation velocity drift, no continuous velocity martingale,
and continuous adapted X with X'=V and cadlag V. Let

    nu_i(dt,dx)=E[1_{I=i} W(V_t) delta_(X_t)(dx)]dt,
    W(v)=(1+|v|)^(-1-sigma).

Suppose nonnegative extended Borel potentials satisfy, for almost every
physical t and ALL x,y,

    log_+(1/|x-y|) <= Phi_0(t,x)+Phi_1(t,y).          (SPT1.1)

For EVERY nonempty open rectangle O compactly contained in the interior
time interval times R, there are constants c_O>0 and R_O<infinity with

    B_O(R):=sum_i integral_O 1_{Phi_i>R} dnu_i
                  >=c_O exp(-2R),  R>=R_O.          (SPT1.2)

Consequently

    sum_i integral_O exp(2 Phi_i) dnu_i = infinity.  (SPT1.3)

No density of nu_i is assumed. Full phase support of both tagged laws,
used below, is supplied by the actual-law theorem TFS1.2. The constants
need not be uniform over all laws or all rectangles.

In particular LSPT's finite first potential moment cannot be upgraded to
a locally finite critical exponential-square moment for the sharp failure
law. The terminology here means exp(2 Phi), not exp(Phi^2).

## SPT2. A short original-law velocity tube

Let s be deterministic and eta>0 fixed. For h sufficiently small, the
stable upper bound and evenness give, conditionally on F_s,

    P(sup_(s<=t<=s+h)|V_t-V_s|>eta | F_s)
                                      <=C h eta^(-sigma).    (SPT2.1)

To reconstruct it, split original jumps at radius r=eta/2. The probability
of a jump larger than r is at most C Lambda h r^(-sigma), by the counting
compensator. The compensated jumps of magnitude at most r form a
square-integrable martingale with conditional quadratic expectation at
most C Lambda h r^(2-sigma). Doob bounds its supremum above eta by
C Lambda h r^(2-sigma)eta^(-2). On absence of large jumps this martingale
is exactly V_t-V_s: evenness makes every finite annular compensation zero.
Adding the two errors proves (SPT2.1), for every sigma in (0,2), without a
first absolute moment of large jumps or any residual independence claim.

## SPT3. A positive-probability transverse pair crossing inside every rectangle

Write O=(a,b) times U. Choose s in (a,b), x_* in U, and h>0 so small that
[s,s+h] lies in (a,b), (x_*-2h,x_*+2h) lies in U, and the sum of the two
conditional error bounds (SPT2.1) at eta=1/8 is at most 1/2.

Let Q_i be the original law conditioned on its initial tag i. Its actual
compensator is unchanged. Take independent copies under Q_0 tensor Q_1.
By TFS1.2 each of the following initial phase boxes at time s has positive
probability:

    |X^0_s-(x_*-h/4)|<h/16,   |V^0_s-1|<1/8,
    |X^1_s-(x_*+h/4)|<h/16,   |V^1_s+1|<1/8.         (SPT3.1)

Conditional on the product past, both velocity changes stay at most 1/8
through [s,s+h] with probability at least 1/2. This uses a union bound
for (SPT2.1); it does not subtract a noise error from a rare initial event.
Thus an event G of positive product probability q>0 has both initial
boxes and both velocity tubes. On G,

    3/4<=V^0_t<=5/4,   -5/4<=V^1_t<=-3/4,
    3/2<=d(X^0_t-X^1_t)/dt<=5/2,                    (SPT3.2)
    -5h/8<X^0_s-X^1_s<-3h/8.

The relative position has exactly one zero tau in this interval, and

    s+3h/20 <=tau<=s+5h/12.                         (SPT3.3)

Both paths stay within x_* plus or minus 2h, so their positions remain in
U. Their individual velocity magnitudes remain at most B=5/4. In
particular tau is separated from both interval endpoints by at least h/8.
This is a positive-probability event of actual original trajectories; no
future-conditioned martingale or changed source has been introduced.

## SPT4. Every such crossing forces the potential tail

On G, for |t-tau|<h/8,

    |X^0_t-X^1_t| <= (5/2)|t-tau|.

For R sufficiently large that epsilon_R=(2/5)exp(-2R)<h/8, the interval
(tau-epsilon_R,tau+epsilon_R) lies inside [s,s+h]. Except for the
irrelevant common null set of physical times in (SPT1.1), it satisfies

    Phi_0(t,X^0_t)+Phi_1(t,X^1_t)>2R.

At least one potential therefore exceeds R. The interval length is
(4/5)exp(-2R), so

    E_(Q0 tensor Q1)[1_G integral_s^(s+h)
             (1_{Phi_0(t,X^0_t)>R}+1_{Phi_1(t,X^1_t)>R})dt]
                         >=(4q/5)exp(-2R).          (SPT4.1)

On G both velocities have magnitude at most B and both positions lie
in O. Dropping G in each nonnegative term and integrating out the other
independent coordinate bounds the left side above by

    sum_i E_Qi integral_s^(s+h)
       1_{(t,X_t) in O}1_{|V_t|<=B}1_{Phi_i(t,X_t)>R}dt.

On |V|<=B, W(V)>=(1+B)^(-1-sigma). Multiplication by
min(p_0,p_1)(1+B)^(-1-sigma) proves (SPT1.2), for instance with

    c_O=(4q/5) min(p_0,p_1)(9/4)^(-1-sigma).

Layer cake then gives

    sum_i integral_O exp(2Phi_i)dnu_i
       >=integral_(R_O)^infinity 2 exp(2R) B_O(R)dR
       >=integral_(R_O)^infinity 2c_O dR=infinity.

This proves (SPT1.3). The proof uses all-time actual stable dynamics only
to obtain the positive transverse crossing event and support; it never
asserts a conditional crossing-time density.

## SPT5. Consequence for LSPT and precise limitation

LSPT supplies potentials with sum_i integral Phi_i dnu_i finite and
B(R) integrable over R. SPT says that on every open interior rectangle
that tail must nevertheless be at least c_O exp(-2R) at all large R.
The two statements are compatible: an exponential tail is integrable.
No contradiction to LSPT is obtained.

For the explicit LSPT potentials

    Phi_i=log(2) P_i+(1/2)log(12),

where P_i counts minority dyadic charges, the consequence is

    sum_i integral_O 4^(P_i) dnu_i=infinity,

although sum_i integral P_i dnu_i is finite globally. This is an actual
source constraint on the distribution of the cumulative minority charge.

A sufficient stronger estimate that WOULD close this route is local
integrability of exp(2Phi_0) and exp(2Phi_1) on one common open rectangle.
It is explicitly not supplied by Dini label risk, by LSPT, or by existing
quadratic source bounds. Nor is a universal such estimate possible for
arbitrary potentials chosen larger than necessary; an attempted positive
proof would have to construct a particular separating pair with that
integrability. The theorem says no such pair can coexist with the actual
sharp failure law.

## SPT6. Why the exponent cannot be improved by crossing geometry alone

Consider only two deterministic paths X^0_t=t and X^1_t=-t on (-1,1).
At their occupied points, set

    Phi_0(t,t)=Phi_1(t,-t)=(1/2)log_+(1/(2|t|)),

and set each potential to infinity at every other spatial point; define
both as infinity at t=0. Then the pointwise separation inequality holds
for all x,y. Along the two paths each exp(qPhi_i) is time integrable for
q<2 and fails at q=2. This finite-variation example is not a stable law,
has atomic marginals, and is not offered as a target counterexample. It
only shows that the exponent 2 is sharp for the isolated transverse-
crossing/potential-sum argument without another source-sensitive input.
