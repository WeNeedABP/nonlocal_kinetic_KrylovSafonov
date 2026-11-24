# Independent audit of the reconstructed rotating-screen history proof

Date: 24 November 2026 UTC. Auditor: /root/current_transfer.
Audit target: RSH38-R, reconstruction version 1,
notes/challenge_rotating_screen_native_fidelity_reconstructed.md,
exact blob **2c19d04923f4320dacfaf4cee553544b259d17f2**.
Verdict: **NO_GAP_FOUND** in the explicitly declared conditional-history
and proposal-realization scope. This is a NEW audit of the NEW source.
It does not recreate or certify the unrecovered original file's bytes.

## 1. Provenance and the precise theorem audited

The entire reconstructed source was read. It explicitly distinguishes
its new proof from the unrecovered original RSH38 source
05fec1305fd6a28c0be26d8963bd4a61f4a6e362 and the unrecovered old audit
5efe14b7cd92d2ae53567d49f08b1709e5d38785. Neither old object is cited
as available proof evidence. The separate RSE source and its recovered
audit retain their own exact hashes and are not overwritten.

The theorem uses an actual bounded increment-even proposal law over
[-theta,0], original rare mass w at (0,2), a structural common mass
at (0,0), a valid global source inequality A_qv_i>=-F, and the TRUE
terminal zero collars in its (7). It concludes

    B_native>=c min(w,epsilon w^(1/(sigma+1)))

for small epsilon,rho, with constants depending on the declared
structural data. It does not assert that arbitrary Gaussian screens
or localized phase patches possess those collar hypotheses.

## 2. Exact kinetic whitening and activity

The covariance in the free coordinates (x-t0 v,v) has entries

    eta A tau0^m times
    [2tau0^2/(m(m+1)(m+2)), tau0/(m(m+1));
     tau0/(m(m+1)),         1/m], m=2/sigma.

These follow directly from the three beta integrals for j=0,1,2.
Writing a=(m+2)/(2tau0), b=sqrt(m(m+2))/(2tau0), the variance of
V-aX is 1/[2(m+1)] times eta A tau0^m; the variance of bX is the
same, and their cross covariance is zero. Thus the stated Q transform
has exactly p0 I covariance, p0=eta A tau0^m/[2(m+1)].

A physical velocity mark at time t0+tau0 u has free direction
(tau0 u,1). Applying Q, dividing by r_v=sqrt(p0/p), and setting
w=r_v h gives precisely

    l(u)=(1-(m+2)u/2,sqrt(m(m+2))u/2).

No time direction is frozen. For eta=pk,
r_v=sqrt[Ak/(2(m+1))]tau0^(1/sigma), and stable scaling yields

    epsilon=tau0 r_v^(-sigma)
            =[2(m+1)/A]^(sigma/2)k^(-sigma/2).

The tau0 cancellation is exact. For eta=p, epsilon is a structural
positive constant. These normalizations and all factors in (1)--(2)
are correct.

## 3. The conditional small-noise argument

At a symmetric cutoff r, the original exogenous proposals with
|h|>=r form a finite Poisson process of intensity C epsilon r^(-sigma).
The small proposal measure is independent of that large proposal
measure. In the declared predictable proposal realization, fixing a
large PROPOSAL path leaves the small acceptance coefficient predictable
in the small past, even in h and bounded by q_max. Its compensated
integral therefore has conditional second moment at most

    C epsilon int_(|h|<r)|h|^2 nu_sigma(dh)
                           =C epsilon r^(2-sigma).

Sending-source evenness removes the symmetric compensation. This is
valid for every 0<sigma<2, including when the unpaired small-mark
first moment does not exist. The argument uses the compensated L2
martingale, not an absolutely convergent first-moment integral.

Conditioning on the accepted large path would generally be invalid;
the target explicitly conditions on the exogenous proposals instead.
The base submarks a<=q_min are accepted without consulting the state.
Thus the event of exactly one large proposal in a chosen base window W
has probability exactly its intensity times exp(-Lambda_r). The
conditional small-noise estimate is uniform over that entire event.

For the repository's actual-law application, this argument is directly
available on the declared finite controlled-annulus realizations with
full stable background. The endpoint events below have a strict landing
margin inside the zero collars. Bounded continuous terminal minorants
then pass the resulting lower bounds through the legal weak limits.
No conditional assertion on an adaptively accepted path is needed
in that passage.

## 4. Large-width regime: both original labels contribute

On J=[-theta,-theta/2], |l_y| is bounded above and below by positive
constants, and |l_x/l_y| is bounded. For
rho>=C0 epsilon^(1/sigma), choose r=c_r rho below the lower edge
of the rare forced-mark annulus. After c_r is fixed, C0 can be chosen
large enough that both the no-other-large-proposal probability and
the conditional probability of |M_r|<=rho/4 have fixed positive lower
bounds. There is no conflicting parameter requirement.

For a rare particle, the window -l_y h in [4rho,5rho] has physical
stable intensity comparable to rho^(-sigma). Its guaranteed accepted
jump plus small noise puts |Y-2| between 15rho/4 and 21rho/4. For
small rho this is inside the TRUE v0 zero annulus. The tangential
landing is O(rho), inside the declared collar. The resulting loss is
at least c w epsilon rho^(-sigma).

For a common particle, l_y h in [2-rho/4,2+rho/4] is a window of
width comparable to rho inside a fixed physical mark annulus bounded
away from zero. Its intensity is comparable to rho. Its tangential
landing lies in a fixed structural range, which the stated R_* covers.
Adding |M_r|<=rho/4 leaves |Y-2|<=rho/2, strictly inside the TRUE
v1 zero strip. This gives loss at least c epsilon rho, since the
original common mass is bounded below.

The losses are separate labeled expectations and can be added; the
events need not occur simultaneously. Original Dynkin fidelity gives

    B_native>=c epsilon[w rho^(-sigma)+rho].

Every tail outside the displayed events stays part of the original law;
no fake receiver or posterior weighting was introduced.

## 5. Small-width regime and the combined bound

If rho<C0 epsilon^(1/sigma), choose the fixed large R>C0 and use
r_*=R epsilon^(1/sigma) in the rare jump window. Its total proposal
activity is C R^(-sigma), and its base-window intensity is a positive
constant comparable to R^(-sigma). Choose R large to make the
conditional small-noise failure probability at most 1/4.

The final displacement is larger than 2rho. For sufficiently small
epsilon it is smaller than d_* and remains inside the tangential
collar. Thus the rare loss is at least c w. The constants can be
small but are independent of rho,w,k.

For the other regime, minimization over positive rho gives
w rho^(-sigma)+rho>=c_sigma w^(1/(sigma+1)). Combining the two
cases proves exactly the stated minimum. The proof requires only the
specified terminal collars, not persistence of a particular narrow
profile at every earlier time.

## 6. Native source ledger and the consequences

The source inequality on the SAME law gives, for each original label,
its terminal own defect at most its initial defect plus its own mass
times int F. Summing gives the exact B_native of the target. Other
original mass has nonnegative defect and does not weaken the lower
bound. No observer-reweighted source resource is used.

With w=1/k and epsilon=C_*k^(-sigma/2), the exponent is
sigma/2+1/(sigma+1). Its difference from one is
sigma(sigma-1)/[2(sigma+1)]. Hence the lower bound is c/k for
sigma<=1, and c k^[-sigma/2-1/(sigma+1)] for sigma>1. The stated
necessary restrictions on H/k and H=k^h follow. They are necessary
only for this specified slab geometry.

A localized two-dimensional phase patch has a different common-hit
window and can have a smaller history cost. The source explicitly
recognizes that distinction and makes no contradiction claim against
RPH/RPF or the later selected microscopic patch constructions.

## 7. Natural-observer calibration

For fixed positive epsilon_*, choose a fixed normal forced-jump range
[d0,2d0] strictly inside the declared zero collar, with its tangential
landing also inside that collar. Then choose the small proposal cutoff
r below this mark window and sufficiently small that
C epsilon_* r^(2-sigma)<<d0^2. This is possible for every sigma<2.

The no-other-large-proposal probability exp(-C epsilon_*r^(-sigma))
may be extremely small, but is a fixed positive structural constant.
Conditional small noise is at most d0/4 with a fixed positive probability.
For sufficiently small rho the final displacement lies between 2rho
and d_*. Therefore B_native>=c w at the natural clock for every
0<sigma<2. No small-epsilon assumption is imported into this separate
calibration.

No correction is requested. This new audit certifies the complete new
reconstruction in its declared conditional-history scope. It does not
restore the missing original source/audit objects or establish the
unrestricted kinetic regularity target.
