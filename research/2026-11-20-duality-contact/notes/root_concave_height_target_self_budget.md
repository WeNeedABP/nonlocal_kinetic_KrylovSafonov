# CHT35 — Near-positivity of dynamic height targets pays their own source deficit

20 November 2026. Author: `/root`.
**Finite-stage auxiliary theorem; independent audit requested.**
The source/receiving and optional-time scopes below are part of the statement.
An augmented individual particle law is not asserted here.

Exact inputs: RTM35 v4 `5969621aa0537aa79c0c861e09593b4d25d8e413`;
SCR35 v2 `0c6c2769d3110a56bbf0b83ef4a869b6320e3755`;
FMC35 v2 `1d723af2330db2f5f3102094df25ec09816c494b`;
HNU35 `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`.
The current notes/index were checked for dynamic concave-height coordinates;
the existing RHT concave truncation is on a given original law. The new
point is that near-positivity of a TARGET itself closes the stopped estimate
before an individual original-height path has been constructed.

## H1. Actual experiment and the added bounded height coordinates

Use an actual finite-stage RTM-type compatible experiment. The selected
probability mu_t consists of genuine original source points for a
nonnegative classical height F, with its full receiving extension. Let

    P=D+L_k,   D=partial_t+v.grad_x,
    PF<=A-B,       A>=0 constant, B>=0,
    lambda<=k(t,a,w)=k(t,a,-w)<=Lambda.                 (H1)

The compatible source/cutoff errors, if any, are included in A and B.
All source points are in the declared legal classical box until the honest
stop. Original receiving values are retained or restored with their actual
ordered errors; an arbitrary Borel exterior is not differentiated.

For R>0 define the bounded increasing concave height coordinate

    phi_R(h)=R h/(R+h),                 h>=0.           (H2)

Include w_R phi_R(F(t,a)) in the same dynamic moment penalty as the fixed
physical features, with a fixed positive weight w_R. Write Y_R for its
UNWEIGHTED target and b_R=E_mu phi_R(F). The ordinary moment-target
cancellation in RTM does not require uniform derivatives of this coordinate
across native stages. At each fixed classical stage it is a bounded smooth
coordinate, and its original source is exactly used in its target equation:

    dY_R=a_R dt+integral d_R^target(w)[N-lambda_0 nu dt],
    a_R=E_mu P phi_R(F),
    d_R^target(w)=E_mu Delta_w phi_R(F),
    lambda_0=lambda/2.                                (H3)

The same actual optimizer and source rows occur in all three expressions.
Every target mark, including large marks, is compensated. Bounded phi_R
makes this large-mark compensation integrable.

Assume the actual RTM source estimate supplies a nonnegative state U
(V in the nonnegative construction) such that for every honest bounded
stop theta up to T, with its TRUE post-jump value,

    E U_theta<=Q,
    |b_R-Y_R|^2<=2U/(kappa w_R^2).                     (H4)

The original base height expectation and relative cost are paid by U as
in RTM. The initial target is its declared entrance value; for a native
zero-height point entrance Y_R(0)=0. A finite list of height coordinates
can be added first; a countable weighted family requires the stated
finite-stage feature-tail conditions and the later compactness argument.

## H2. Exact full receiving remainder

For h,h'>=0 put

    D_R(h,h')=phi_R'(h)(h'-h)-[phi_R(h')-phi_R(h)]
             =R^2(h'-h)^2/[(R+h)^2(R+h')] >=0.          (H5)

Also

    |phi_R(h')-phi_R(h)|^2
                  =[R^2/(R+h')]D_R(h,h')<=R D_R(h,h'). (H6)

These are exact algebraic identities, not local Taylor surrogates.
Let

    calD_R(t,a)=integral D_R(F(t,a),F(t,a+(0,w)))k nu.

The full generator composition identity gives

    P phi_R(F)=phi_R'(F) PF-calD_R,
    S_R:=A-P phi_R(F)
        =A(1-phi_R')+phi_R'(A-PF)+calD_R
        >=phi_R'(F) B+calD_R>=0,                      (H7)
    Gamma_k(phi_R(F))<=R calD_R.                       (H8)

Here phi_R' lies in [0,1]. Every original receiving velocity appears.
There is no source-receiver symmetry assumption. Small marks are legal
at each classical stage, and the large receiving terms are justified by
the actual original integrability of F. H6 then bounds the target bracket:

    d<M_R>_t/dt
      =lambda_0 integral |E_mu Delta_w phi_R(F)|^2nu
      <=(lambda_0/lambda)R E_mu calD_R
      <=C R E_mu S_R.                                 (H9)

Jensen is taken in the SAME probability mu, and the lower original row
bound supplies the comparison with its actual receiving work.

## H3. The target's near-positivity closes the source estimate

Since b_R>=0, H4 gives at every honest stop

    E Y_R(theta)>=-sqrt(2Q/kappa)/w_R.                 (H10)

Set epsilon_(kappa,R)=sqrt(2Q/kappa)/w_R. Rewrite H3 as

    Y_R(t)=Y_R(0)+At-C_R(t)+M_R(t),
    C_R(t)=integral_0^t E_mu S_R ds,       C_R increasing. (H11)

This C_R is a source-deficit process, unrelated to the earlier far-tail
rate notation. Localize at a finite bound on C_R, the target martingale
and the legal source region. H9 makes the localized martingale square
integrable. Taking expectations, then using H10, gives

    E C_R(theta)<=Y_R(0)+A E theta+epsilon_(kappa,R).   (H12)

Let the source-deficit localization increase. Monotone convergence
retains its nonnegative integral; H9 supplies the resulting martingale
integrability. This proves, for every honest bounded stop,

    E integral_0^theta E_mu[calD_R+phi_R'(F)B]dt
       <=Y_R(0)+A E theta+epsilon_(kappa,R),            (H13)
    E<M_R>_theta
       <=C R[Y_R(0)+A E theta+epsilon_(kappa,R)].       (H14)

The whole source deficit, not just calD_R, is bounded by H12. Consequently

    E integral_0^theta |a_R(t)|dt
       <=Y_R(0)+2A E theta+epsilon_(kappa,R).           (H15)

The estimate is proved BEFORE identifying an individual height process.
It uses positivity of the selected mean, the actual target equation and
the original stopped source estimate. It does not assume an unproved
Dynkin formula for F on the final physical-current law.

At a zero-height entrance the leading right side in H12--H13 is AT,
independently of R. For each fixed positive w_R the penalty error tends
to zero. A countable-family limit takes kappa to infinity at each fixed
coordinate before any unbounded R exhaustion.

The true exit target is included in H10. Replacing it by a clipped or
prejump value is unnecessary and would change the proof.

## H4. Original receiving height on bounded-height sender sets

Fix M>0 and suppose h<=M and h'>=2 max(M,R). Then H5 gives

    D_R(h,h')>= [R^2/(6(R+M)^2)] h'.                   (H16)

Indeed h'-h>=h'/2 and R+h'<=3h'/2. In particular, taking R=M gives

    D_M(h,h')>=h'/24,              h<=M, h'>=2M.       (H17)

Thus H13 controls a TRUE first original receiving-height moment at
low-height senders:

    E integral_0^theta integral_(F(source)<=M) mu_t(da)
       integral_(F(receiver)>=2M) F(receiver)k nu dt
          <=24[Y_M(0)+A E theta+epsilon_(kappa,M)].    (H18)

A chosen rational/integer R comparable with M gives the same conclusion
with a changed fixed constant. Every original mark is included in H18.
On a finite annulus J, the lower receiver heights add at most
2M Lambda nu(J)T. Therefore the genuine receiving measures restricted
to source F<=M have tight height tails with a first-moment bound.

A bounded first moment gives an O(1/L) receiver-mass tail. It does NOT
by itself give uniform integrability of the receiving first moment.
Nor is H18 a global bound at all sender heights: its restriction F<=M
is essential. The original source-height expectation paid by U can
be used separately to control the mass of high senders.

These are actual original receivers. If a finite-stage continuous
height feature is a NONNEGATIVE lower cutoff of phi_R(F), agrees at
legal sources, and its full original operator error has the stated sign,
its deficit A-P(phi_R cutoff) is at least S_R; H12 then still pays the
original calD_R. Nonnegativity is required also at the TRUE exit to
justify H10; for example, a cutoff chi phi_R(F) with 0<=chi<=1 has this
property. A cutoff with a negative exterior floor must retain that floor
in the optional estimate instead. Otherwise the actual signed source/
receiver correction must be inserted explicitly. Merely asserting continuity of a Borel exterior
would not justify this transfer.

## H5. Mixed physical-height coordinates are paid as well

Let psi(a) be a fixed bounded smooth compact physical test. Its full
original Ppsi and Gamma_k psi have uniform bounds depending on psi
and the ellipticity parameters. The exact product identity is

    P[psi phi_R(F)]
       =phi_R(F)Ppsi+psi Pphi_R(F)
                          +Gamma_k(psi,phi_R(F)).      (H19)

By pointwise S_R>=0,

    E_mu |Pphi_R(F)|<=A+E_mu S_R.

Cauchy--Schwarz for the ORIGINAL receiving measure and H8 therefore give

    |E_mu P[psi phi_R(F)]|
        <=C_(psi,R)(1+E_mu S_R),
    E_mu Gamma_k(psi phi_R(F))
        <=C_(psi,R)(1+E_mu S_R).                       (H20)

The linear bound absorbs the square root in the cross term. Thus the
corresponding actual dynamic targets have uniformly bounded expected
total drift variation and quadratic variation, by H12. All source
normalizations and the same physical/height receiver pair are retained.

The family of mixed coordinates can be made separating. Resolvents
1/(R+h), with R rational in [1,2], separate heights and their products
are linear combinations or limits of such resolvents. Together with
constants their uniform closure on each compact height interval is an
algebra separating points. The physical compact smooth family and these
resolvents therefore determine a probability on (phase,height), after
its actual height/phase tightness is supplied. This does not require
polynomial height moments of all orders.

## H6. What compactness and optional conclusions are NOT yet proved here

H12/H20 control total variation and bracket in expectation. They do not
supply a physical-time Aldous modulus: a bounded negative drift budget
can concentrate near a time, and original small physical marks can
carry nonvanishing height fluctuations as their physical size tends to
zero. An extra height-only martingale defect is possible. It is false
to identify all limiting height noise with the shared physical Poisson
integral without a separate argument.

A quasimartingale/Meyer--Zheng or an explicit activity-clock passage is
therefore needed for the augmented current. Even an adapted global
MEAN activity clock does not automatically make limiting concentrated
height characteristics absolutely continuous with respect to the joint
probability occupation. State-activity occupations and possible zero-
physical-speed vertical pieces must be retained if that occurs.

The estimates in this note hold at stopping times of the ACTUAL finite-
stage center/target filtration. They do not yet prove a nonnegative
height supermartingale along an individual physical particle chosen
from the limiting measure current, or a bound at its first height-exit
stop. A full augmented superposition/trace theorem would be needed for
that stronger conclusion.

The concrete next action is to build that augmented current using the
mixed coordinates and H18's receiver tightness, retaining every vertical
concentration defect and distinguishing mean-height optional estimates
from individual particle-height estimates. This is the missing interface
which the new self-budget makes accessible; it is not declared solved.
