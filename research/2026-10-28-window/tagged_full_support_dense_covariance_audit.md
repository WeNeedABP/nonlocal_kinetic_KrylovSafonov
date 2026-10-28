# Independent audit of tagged support and dense essential covariance degeneration

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `tagged_full_support_dense_covariance_degeneracy.md`
(TFS1--TFS7), Git blob `4485189182ba4780faeb435e6d169f94bf32ab90`.
This includes the final same-observation-position anchor and canonical
fixed-time-moment clarifications, inspected by the reviewer.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the actual
marked-law suppression, full-skeleton enlargement, two-mark control event,
uniform constants, CAO implication and exact smoothed color-current error.
The author was contacted about the fixed-time versions and Gaussian anchor
location; both clarifications were incorporated before this freeze.
No formal verifier or outside independent peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: phase full support and the stated uniform
small-ball lower bound for every existing predictable stable kinetic law
with the displayed even characteristics; dense occupation-essential
covariance degeneration conditional on an exact LSP label; and the exact
smoothed coefficient discrepancy. No endpoint density, Borel overlap,
uniform unsmoothed covariance lower bound or target resolution is proved.

VERDICT: NO_GAP_FOUND in this scope.

ISSUES: none requiring repair. The final clarifications prevent two potential
misreadings: disintegrated fields at exceptional times must be replaced by
canonical actual-moment versions, and the quantitative Gaussian estimate
uses phase balls at the observation position x, not a distant fixed position.
The latter avoids an unjustified exp(-c/r^2) loss when beta<2.

MOST_FRAGILE_STEP_RECONSTRUCTED: after suppressing only residual large jumps,
the selected finite channel still has its deterministic compensator. The
small residual martingale estimate holds CONDITIONALLY on the entire selected
skeleton and initial data, so its failure probability is paid before the
rare two-jump steering event is integrated.

SOURCE_AND_HYPOTHESIS_CHECKS: OJS source
`35fb61390dc56057e8aaf2f48556d44e4186c103` and CAO source
`8239f5ca07a37993f6f6de34bf1954e6c64848a8` are unchanged from this reviewer's
separate complete reconstructions. Their precise interfaces are reconstructed
again below. LSP was read in full; WVP is not needed to prove TFS1--TFS6.
The present audit imports no theorem asserting uniqueness for a Borel
generator or independence of an adaptive residual process.

## 1. The marked suppression law preserves the steering channel exactly

Reveal independent uniforms at the original jumps and select the fixed
finite even density J. The selected and residual compensators are J and
K-J, respectively; their jumps are disjoint. Because supp J is outside
the epsilon ball, the three categories are selected, small residual, and
large residual, with no simultaneous jumps between categories.

For the large-residual count A and its bounded predictable rate ell,

    D_s=exp(integral_0^s ell_u du) 1_(A_s=0)

satisfies `dD=-D_- (dA-ell ds)`. It is bounded by
`exp(C Lambda T epsilon^(-sigma))` on the horizon, so this local stochastic
exponential is a true mean-one martingale. In particular
`E[D_t|F_0]=1`; the entire initial law and every initial tag are preserved.

A compensated selected integral or small-residual integral has zero jump
covariation with D. Integration by parts therefore preserves its martingale
identity under Q. One may first use bounded tests and finite annuli, then
complete the small velocity martingale in L2. The large-residual count is
identically zero Q-almost surely and has zero Q-compensator. Thus the new
total density really is

    K_s(w)1_(|w|<=epsilon)+J(w),

including the selected marks rather than accidentally killing them.

Under the usual vector truncation the drift correction from the removed
density is its first moment on `epsilon<|w|<=1`. That integral is finite
and zero by evenness of `(K-J)1_(|w|>epsilon)`. Larger jumps remain raw
finite sums; no first moment at infinity is invoked. The same reasoning
gives the exact velocity and integrated-position decomposition in TFS2.4.
The residual M starts at zero and has finite second moment regardless of
any initial velocity moment. The selected finite sum is meaningful pathwise
even if a general finite J has an infinite first moment at infinity.

The measure change is only absolutely continuous. Its loss of stable lower
ellipticity outside the epsilon ball is acknowledged and is not used in a
later elliptic theorem under Q.

## 2. Full-skeleton conditioning gives a uniform conditional Doob bound

Under Q the selected compensator is still deterministic. Finite-intensity
exponential test martingales give the Poisson Laplace functional of its
future increments conditional on the full original past. Thus the selected
skeleton N is Poisson relative to this filtration and independent of F_0.

For bounded H depending on the full skeleton on [0,t], its conditional
projection `Z_s=E_Q[H|F_s]` depends only on the selected past and has jumps
only at selected times. Every square-integrable compensated small-residual
martingale L has `[L,Z]=0`. The product martingale identity implies

    E_Q[G(L_b-L_a)H]=0       (G bounded and F_a-measurable).

Products G H generate the enlarged past sigma-algebra, proving that L
remains a martingale after N is revealed at time zero. This is the precise
OJS interface. It does not say that L is independent of N.

The residual bracket satisfies the deterministic trace bound

    integral_0^t integral_(|w|<=epsilon) |w|^2 K_s(w)dw ds
       <=C_(d,sigma) Lambda T epsilon^(2-sigma).

The compensated quadratic identities are preserved as well, by bounded-jump
fourth-moment integrability or localization followed by the uniform moment
bound. Conditional isometry and the conditional martingale maximal estimate
in the enlarged filtration yield exactly TFS2.5, almost surely for N,F_0.
Its exceptional conditional laws are irrelevant when integrating any
positive-probability skeleton event.

## 3. Two finite original marks steer every open phase target

The reference endpoint equations at s_1=t/3 and s_2=2t/3 are

    w_1+w_2=Delta v,
    (2t/3)w_1+(t/3)w_2=Delta x.

Solving gives precisely the two vectors in TFS3.1. A sufficiently small
positive-probability initial box inside A_0 replaces random initial data by
one fixed center with a controllable endpoint error. If a solved mark is
zero, a small position perturbation within the open target changes w_1 and
w_2 in opposite directions. Along a fixed line each has at most one forbidden
zero value, so both can be made nonzero.

Choose mark balls away from zero and short disjoint time windows around
s_1,s_2. The even union with the reflected mark balls defines a deterministic
finite J dominated by the original lower bound. Overlap among mark balls or
their reflections causes no difficulty: they are unioned in J, while the
two time windows are disjoint. The selected Poisson formula is

    Q(E)=exp(-qt)|I_1||I_2|
                   (integral_(B_1)J)(integral_(B_2)J)>0.

The localized initial event A and E are independent under Q. Uniformly on
each E-skeleton, choose the residual tolerance a and epsilon so that
`Q(sup|M|<=a |N,F_0)>=1/2`. The error in V is at most a and that in X at
most ta. All reference errors and these residual errors can be made smaller
than the remaining strict target tolerances. Therefore

    Q(A, endpoint in target)>=P(A)Q(E)/2.

Since D_t<=L_epsilon, the original probability is at least this quantity
divided by L_epsilon. This proves positivity without subtracting a noise
error from a rare-event probability. Compact exhaustion of A_0 handles
arbitrary initial laws and no initial moment is required outside A.

## 4. The stretched-exponential bound has the stated exponent

On A_0 the initial states lie in a fixed 2d-dimensional compact region.
An O(r)-diameter cover has at most C r^(-2d) members, so one localized event
has probability at least `c p r^(2d)`. Its effect on a time-t ballistic
endpoint is O((1+T)r); choose its diameter constant accordingly.

The two solved marks stay bounded uniformly for t>=t_0. Under the three
position perturbations indexed by k=-1,0,1, consecutive values of either
mark differ by `3r/(16t)` in one coordinate. If gamma<3/(64T), at most one
of the three values of each mark can lie in the gamma r ball about zero.
The union of the two forbidden index sets has size at most two. The remaining
choice therefore satisfies `gamma r<=|w_1|,|w_2|<=C`.

Mark-ball radii c_1 r and time-window lengths c_2 r can now be chosen with
uniform constants. They remain away from zero, inside a fixed velocity ball,
disjoint in time and inside (0,t). Consequently

    q<=C r^(-sigma),
    integral_(B_j)J>=c r^d,
    Q(E)>=c r^(2d+2) exp(-C r^(-sigma)).

Choose `a=c_3 r/(1+T)` and `epsilon=c_4 r^(2/(2-sigma))`. The conditional
Doob bound becomes a fixed multiple of c_4^(2-sigma)/c_3^2 and is at most
one half for sufficiently small structural c_4. Because 2/(2-sigma)>1,
the same c_4 keeps epsilon below the mark-ball support for all r<=1.
The likelihood cost is

    L_epsilon<=exp(C r^(-beta)),
    beta=2sigma/(2-sigma)>sigma.

Combining the initial box, skeleton and likelihood factors gives TFS4.5.
For 0<r<=1, r^(-sigma)<=r^(-beta), and log(1/r) is bounded by a constant
times r^(-beta). Absorbing the polynomial factor proves TFS1.3 with constants
depending only on the listed parameters and the explicit factor p. The
channel and changed law can vary with the target; the resulting inequality
always concerns the original law.

## 5. Full support plus CAO forces occupation-essential degeneration

Apply the support theorem to each initial tag at every t in an open time
interval and to a spatial ball inside an open spacetime set. Each measurable
tagged probability is strictly positive; its integral over that interval is
strictly positive. Thus both tagged occupations charge every nonempty open
spacetime set in the physical-time interior.

For an exact LSP label the two tagged measures are mutually singular and
solve the SAME full current system `Div(A mu_i)=G mu_i`, as established in
CAO. If an interior connected ball admitted `A>=kappa I` mu-almost everywhere,
CAO would force one tagged measure to vanish there, contrary to the preceding
support consequence. Hence every kappa>0 has

    mu(B intersect {lambda_min(A)<kappa})>0.

The structural upper eigenvalue bound converts this equivalently into
essential infimum zero of det A. The conclusion is about the combined
occupation measure. It neither makes det A zero almost everywhere nor
quantifies the mass of its small-value level sets. In particular it is
stronger than a single isolated separating degeneracy interface, but remains
compatible with pointwise positive determinants and very small exceptional
mass in every ball.

## 6. Fixed observation noise gives positive matrices with a valid scale cost

At each deterministic t use the actual-moment versions

    p(t,x)=E gamma_r(x-X_t),
    M(t,x)=E[w(V_t)a(V_t) tensor a(V_t) gamma_r(x-X_t)].

They agree almost everywhere in t with the disintegrated convolutions. The
Gaussian makes p strictly positive. For any nonzero vector xi in R^(d+1),
the function `xi.a(v)` is nonzero on some velocity open set; phase full
support and the positive Gaussian imply `xi.M.xi>0`. Because the process
has no fixed-time jumps, bounded continuous phase tests have continuous
expectations in t. Together with uniform spatial smoothness for fixed r,
this gives joint continuity of p,M and A_r=M/p. Compact subsets of t>0
therefore have a positive minimum eigenvalue at each fixed r.

For the quantitative bound choose the fixed velocity anchors 0,e_1,...,e_d.
For each unit xi at least one anchor has `|xi.a(v_j)|>=c_d`. A fixed small
delta ensures the same lower bound up to a factor two throughout its
delta r velocity ball, for r<=1. Apply TFS1.3 at spatial center x itself
and that anchor velocity, both with radius delta r. On this event

    gamma_r(x-X_t)>=c r^(-d),
    w(V_t)>=c,                 |xi.a(V_t)|>=c.

Thus `xi.M.xi>=c r^(-d) exp(-C r^(-beta))`, with the fixed initial-event
mass incorporated in c. Since `p<=C r^(-d)`, this proves TFS6.3 uniformly
on the stated compact regions. No exp(-c/r^2) spatial separation cost is
introduced. This detail is essential when sigma<1 and hence beta<2.

## 7. The smoothed color-current defect is exact and linear in Bayes risk

Spatial convolution commutes with the full distributional current equation;
the observation scale is fixed and no physical diffusion has been added.
Using `M_i=h_i M+C_i` and `H_i=h_i H+R_i`, direct substitution gives

    Div(A_r p_i)=Div(h_i M)
        =H_i-Div C_i
        =G_r p_i+R_i-Div C_i.

The sign and location of the divergence term are correct. No derivative
of a merely Borel h_i or chi is taken separately.

Condition on the observation (t,X_t+rG). The matrix B=w(V)a(V) tensor a(V)
is bounded, and the actual generator-source vector is also bounded by the
stable even upper characteristic estimate. Their covariance with a binary
tag has the exact form

    Cov(1_(I=i),B)
       =h_i(1-h_i)[E(B|I=i)-E(B|I!=i)].

The formula holds with arbitrary conditional versions on zero-probability
tag branches. Multiplication by p and integration therefore bounds each
current/source discrepancy by a constant times
`integral p h_0 h_1`, with no square-root loss. Conditioning the true
generator source, which may retain history, is valid; no Markov coefficient
replacement is made.

The divergence of C_i remains uncontrolled by its L1 size. Its time component
is particularly important because time was not smoothed. Moreover spatial
observation also removes exact mutual singularity of the two colors. Any
approximate use of CAO would have to pay both the current error and the
vanishing-noise limit, with ellipticity constants allowed to decay as above.
Neither the linear Bayes-risk bound nor dense essential degeneration alone
provides those estimates.

## 8. Exact remaining obligation

TFS gives a genuine unconditional support theorem and a new necessary
degeneration property of every hypothetical LSP failure law. To contradict
that degeneration one still needs quantitative information about its
occupation mass or geometry, or a paid estimate for the exact covariance
current in Section 7. Positive averaged variance and fixed-noise positive
definiteness do not supply that missing information by themselves.
