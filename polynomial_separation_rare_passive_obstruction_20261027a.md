# Polynomial separation makes the rare hierarchy an exponent obstruction

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary candidate; independent reconstruction requested.

This note compresses ROR to 2(N+1) atoms and pays a polynomial separation
rate. It then converts its almost linear full signed current into a
lower bound for colors with a FIXED Holder seminorm and exponent tending
to zero. It concerns the frozen passive experiment, not a kinetic
solution or an actual-law overlap counterexample.

Inputs read in full: RGI,
`rare_gaussian_posterior_clock_identity_20261027a.md`
(`30e254819ea97df36bc50f3ab27a01ce6e23c41d`); ROR,
`rare_digit_full_signed_passive_obstruction_20261027a.md`
(`8045f81ecebbf48758af0989a47b5b847e717f70`); FNP
(`f73a9b9b7b5b3b6ed8beb73e7816122260453f3e`); HCB
(`bc174b5a3033ba93eb9518e4b328b75780dd1621`); and the copied inverse
and subcritical positive moment arguments in APB/SCM. The RGI/ROR
identities were separately reconstructed in
`rare_clock_identity_and_hierarchy_independent_audit_20261027a.md`
(`3eb7b71177ebbd953b21d7261eb47f3732cf0c26`).

## PSR1. Statement

Fix 0<sigma<2, put a=sigma/2 and gamma=1+1/sigma, and fix the strict
scalar map bounds 0<c_-<c_+. Use the physical current-clock normalization
and the compact positive amplitude interval of RGI4. There are structural
constants B>0, N_0, c>0, C<infinity such that, for every N>=N_0, one can
use the separation ratio

    r_N=N^(-B)

in a finite prior on exactly 2(N+1) distinct spatial phase points
(x,0) in a fixed compact interval, with canonical odd maps whose slopes
lie in [c_-,c_+], and colors in [0,1], for which the ENTIRE signed
passive budget satisfies

    J_N>=c N/[log(2N)]^a-C.                              (PSR1.1)

Every fixed-N budget is absolutely convergent. Each map has derivative
different from c_0 on at most one positive annulus, where
c_0^sigma=(c_-^sigma+c_+^sigma)/2.

Moreover, the colors extend to global [0,1]-valued functions with
kinetic Holder exponent

    eta_N=(1+sigma)/[(N+1) log(1/r_N)]

and seminorm at most e, independently of N. Consequently

    J_N>= c/[eta_N (log(1/eta_N))^(1+a)]-C                (PSR1.2)

for all sufficiently large N, after changing structural constants.
In particular, a prior-uniform full passive budget with fixed support,
fixed Holder seminorm, and a bound C eta^(-kappa) is impossible for
EVERY kappa<1. The power 1/eta in HCB is optimal at the level of powers,
though the logarithmic gap in (PSR1.2) is not removed here.

This does not conflict with the inverse-square-root bounds for Haar or
comparable-density frozen priors: the priors here are atomic and their
physical density comparison constants are absent.

## PSR2. Compressing the OR hierarchy to a first-hit index

Take p=1/(2N), epsilon=1/8, and a fixed positive delta satisfying ROR2.1.
Let K take values 1,...,N,infinity with probabilities

    P(K=n)=p(1-p)^(n-1),
    P(K=infinity)=(1-p)^N.

Let H be an independent fair sign. Define, with r^infinity=0,

    Y=r^K+r^(N+1)H,       V=0,
    F=1/2+epsilon H+delta 1_(K<infinity).                 (PSR2.1)

There are exactly M=2(N+1) atoms. For r<1/5 they are distinct; their
smallest separation is 2r^(N+1). Every individual atom has probability
at least

    p_*>=1/(8N),                                        (PSR2.2)

because (1-p)^N>=1/2. This replaces ROR's exponentially large list
of Bernoulli strings by the index of their first rare bit.

Use the annuli I_n and scales h_n,lambda_n,q_n of ROR3. At a state
(K,H), put slope c_H on I_n precisely when n<K, and slope c_0 otherwise;
use c_0 outside the union and extend the integrated map oddly.
Thus the exceptional annuli form one contiguous block, just as in ROR.

At scale n<=N, all K<n are resolved coarse groups; the active group is
K>=n, of probability (1-p)^(n-1). Conditional on it, K=n has probability
p, while all later indices collapse at the common location. The mean
color step is exactly

    delta_n=delta(1-p)^(N-n).

The local common map is c_H, the rare map is c_0, and averaging the
later indices gives exactly RGI5. At the final H scale the map is
additive c_0 and the one negative charge is -epsilon^2 B_* from ROR4.
Therefore the full sum of the ideal local budgets is the SAME finite
expression (ROR5.3), and is at least cN/log(2N)^a-C. The remaining work
is to justify that r=N^(-B) already approximates this sum uniformly.

## PSR3. A polynomial form of FNP

The FNP bound can be made explicit in the finite list parameters:

    E_copy integral nu(dq) integral db/b |T_pass(q,h,b)|
       <= [C sqrt(M/p_*)/h]
                          sum_(i<j) Theta(d_ij h^(-gamma)),            (PSR3.1)

where beta=min(a,1-a), Theta(s)=min(s^beta,s^(-sigma)) and d_ij is
half the spatial separation. The constant C is structural, independent
of M, p_*, and the distances.

Here is the probability dependence missing from the qualitative FNP
statement. An isolated pair has log prior odds ell with
|ell|<=log(1/p_*). In FNP3 its correct-sign logit has mean at least
D/2-|ell| and centered subGaussian variance
S=D+L^2 q zeta_v^2. If D>=8|ell|, splitting at a noise error of D/8
bounds its squared classification loss by C exp(-c D^2/S). If
D<8|ell|, use the trivial bound one and D^2/S<=D; enlarging the
prefactor to p_*^(-1) gives the same bound. Thus the pair estimate is

    E_pair |r(O+J)-r(O)|^2
           <= C p_*^(-1) exp[-c r^2/(B_cov+q)],

with structural c>0. The Lipschitz and unit bounds in FNP3 remain
unchanged. Taking the square root in the finite-pair comparison gives
at most C sqrt(M/p_*) per pair. The original small-current cancellation
still has its structural coefficient; the elementary minimum inequality
used in FNP4 permits pulling out the displayed factor, which is >=1.
FNP5's current integration and copied negative moments are then unchanged.
This proves (PSR3.1), including coincident-state latent limits.

For the compressed list, M<=4N and p_*>=1/(8N), so the coefficient
per pair is at most CN and there are at most CN^2 pairs. All positive
pair distances are within fixed factors of r^n for their first
separating level, including the final H level. Consequently, for
R>=2 and disjoint windows W_n(R)=(h_n/R,Rh_n),

    integral_(h outside union W_n(R)) (full absolute current) dh
                                 <=C N^3 R^(-gamma beta).             (PSR3.2)

The same bound, with ample slack, controls the sum of the ideal local
currents outside their normalized windows u in [1/R,R]. Each such
latent experiment has at most four states and minimum probability
at least c/N. No exponential-in-N domination constant is needed.

Choose once and for all

    R=N^K_R,       K_R=6/(gamma beta).                    (PSR3.3)

Both exterior contributions are then O(N^(-3)). The windows are
disjoint as soon as r^(1/gamma)R^2 tends to zero.

## PSR4. Polynomial current and copied-covariance cores

Normalize the nth window by h=h_n u, q=q_n k. The stable scaling
h_n q_n^(-a)=1 makes the full clock measure exactly du nu(dk), with
u in [1/R,R]. All normalized copies can be represented in law by

    C_u=u^(2/sigma)D_u C D_u,

using a unit-horizon copied matrix C; this is only a marginal identity
for each u. Let A_1 be its velocity Schur complement. The original
centered Gaussian bound, for either the actual or a latent experiment,
is structural and independent of the number of atoms:

    |T_pass(k,u)|<=C min(1,k u^(-1/a) A_1^(-1)).          (PSR4.1)

Choose P>0, depending only on the fixed parameters, so large that

    P(1-a)>6+K_R/a,
    Pa>6+K_R.

Delete normalized current sizes k<N^(-P) and k>N^P. Integrating
(PSR4.1), summing all N+1 windows, and averaging the finite copied
inverse moment shows that the total deleted absolute current is
O(N^(-4)). For the small end one can use
C N R^(1/a) N^(-P(1-a)); for the large end use C N R N^(-Pa).

Next put Q=N^(K_Q), with K_Q=32/a, and keep copied matrices satisfying

    lambda_min(C)>=Q^(-1),       ||C||<=Q.                (PSR4.2)

The full k integral of (PSR4.1) is C u^(-1) A_1^(-a). All inverse
moments exist. Also E||C||^(a/2)<infinity, since the copied stable
subordinator has every positive moment strictly below a. Therefore

    E[A_1^(-a) 1_(bad copy)]
          <= C(Q^(-1)+Q^(-a/4)).                         (PSR4.3)

For the lower-eigenvalue event use one additional inverse moment.
For the upper event apply Cauchy--Schwarz and Markov's inequality to
the a/2 positive moment. The contribution of bad copies on all windows
is at most C N log(R) times (PSR4.3), hence tends to zero faster than
N^(-4). This step never asks for a positive copied moment at index a.

On the retained copy and u range, the covariance Sigma_u=2b C_u and
its inverse have norms at most

    S_N=N^(K_S),
    K_S=K_Q+(2+2/sigma)K_R+1,                             (PSR4.4)

for sufficiently large N, uniformly over the compact b interval.
Represent the observation noise by Sigma_u^(1/2) times a standard
Gaussian and the current mark by sqrt(k) times a standard scalar
Gaussian. Keep these standard Gaussians within Euclidean norm N.
Their omitted probabilities are O(exp(-cN^2)). The full retained clock
measure over all windows is polynomial in N, at most

    N^(K_M),       K_M=2+K_R+aP.                          (PSR4.5)

Thus deleting those Gaussian tails costs o(1). On this core, all
observation noise and velocity mark displacements from a true cluster
center are bounded by

    A_N=N^(K_A),       K_A=2+max(K_S,P)/2.                 (PSR4.6)

All parameters introduced so far are powers of N with structural
exponents, and were selected before choosing the separation exponent B.

## PSR5. Quantitative posterior and map convergence on the core

Set theta=1/[2(1+sigma)]. At the nth normalized scale n<=N, use these
ideal spatial centers:

- for K<n, keep its center r^(K-n), but collapse the final H digit;
- for K=n, use center 1;
- for K>n, including infinity, use center 0.

Each actual point differs from its indicated ideal center by at most
2r. The distinct resolved coarse groups and the active cluster {0,1}
are separated from each other by at least c/r. At the final H scale,
keep each center r^(K-N-1) and the two visible offsets +/-1; distinct
K groups again have separation at least c/r, with no local position
approximation error.

For completeness the needed Gaussian posterior estimate is as follows.
Suppose covariance and inverse covariance have norms at most S_N, and
an observation is within A_N of the true group. If

    r^(-1)>=C S_N(A_N+2),

then the total posterior probability of all remote groups is at most

    C N exp[-c/(S_N r^2)].                               (PSR5.1)

To see this, the likelihood of a remote component is at most its
Gaussian normalizing factor times exp[-D^2/(8S_N)], D>=c/r. A component
in the true group has prior probability at least p_* and likelihood
at least the same factor times exp[-S_N(A_N+2)^2/2]. The displayed
separation condition absorbs this latter exponent, and 1/p_*<=8N.
Summing remote prior probabilities uses only that their sum is at most
one. This argument applies at both the pre- and the post-observation.

Inside one group, perturbing every mean by at most 2r changes its
Gaussian likelihood logarithm by at most C S_N(A_N+2)r. If this is
at most 1/10, normalized posterior color means change by at most that
quantity times a structural constant, independently of the number
or individual probabilities of its components: all its likelihoods
have the same multiplicative comparison. In the active cluster the
ideal posterior is precisely the two-location logistic readout with
step delta_n. Its observation Lipschitz constant is at most CS_N.
The resolved coarse readout is constant; at the final H scale the
within-group binary readout also has Lipschitz constant at most CS_N.

For normalized Gaussian input |b|<=N sqrt(N^P), the annular maps have

    |T_y(lambda_n b)/lambda_n-c_(n,y)b|<=C r^theta,        (PSR5.2)

provided r^(-theta)>2N sqrt(N^P). Here c_(n,y) is the appropriate
local c_H or c_0. The inner endpoint of I_n divided by lambda_n is
r^theta and its outer endpoint is r^(-theta); all sub-inner contributions
have bounded slope. At the final H scale the map is exactly c_0b
throughout this input core.

Couple the original and ideal observations with the same Gaussian
noise, and the current marks with the same scalar Gaussian. Equations
(PSR5.1)--(PSR5.2), the posterior comparison, and the ideal readout
Lipschitz bound show that the pointwise passive-current error on the
core is at most

    C S_N(A_N+2) r^theta
                 +C N exp[-c/(S_N r^2)].                 (PSR5.3)

The current is uniformly Lipschitz in its two readout values because
all colors and readouts lie in [0,1]. Later-index colors in the ideal
active group may be replaced by their exact conditional mean: the ideal
map depends only on the current rare/common branch and H, so the current
formula is linear in those remaining colors. This gives exactly the
RGI latent experiment, not an invented independent replacement mark.

## PSR6. Select one polynomial separation and sum every clock region

Choose the structural B so large that all of the following hold:

    B>gamma(2K_R+1),
    B>K_S+K_A+4,
    B theta>K_M+K_S+K_A+4,
    B theta>3+P/2.                                      (PSR6.1)

Set r=N^(-B). The first inequality makes the windows disjoint. The
second and fourth ensure the posterior separation and annular-input
conditions of PSR5. Multiplying (PSR5.3) by the polynomial core clock
mass (PSR4.5), the third gives an O(N^(-4)) first error; the remote
Gaussian term tends to zero faster than any fixed negative power.
The discarded Gaussian tails, copied matrices, and small/large current
sizes were already paid in PSR4.

Finally PSR3 pays both the actual exterior of all windows and the
exterior of the ideal local full budgets. Consequently

    |J_(N,N^(-B)) - [sum of all ideal local budgets]|
                                                        <=1          (PSR6.2)

for all sufficiently large structural N_0. This is a quantitative
comparison of absolutely convergent integrals, with every positive
current size and copied horizon accounted for. It proves (PSR1.1)
using the exact RGI/ROR lower bound for the ideal sum. No diagonal
choice r_N of unspecified speed remains.

## PSR7. Fixed Holder seminorm and the resulting exponent lower bound

The minimum spatial separation is 2r_N^(N+1). Put

    beta_N=1/[(N+1)log(1/r_N)],       eta_N=(1+sigma)beta_N.

For every two distinct support points,

    |Y_i-Y_j|^beta_N>=e^(-1).

The colors have oscillation below one, so their spatial C^beta_N
seminorm on the support is at most e. Extend by the McShane formula
for the snowflake metric |x-y|^beta_N and clip to [0,1]. The extension
remains C^beta_N with seminorm at most e; making it independent of v
gives exactly the equal-time kinetic C^eta_N modulus with constant e.
For N large eta_N is within HCB's allowed range.

Since r_N=N^(-B),

    eta_N=(1+sigma)/[B(N+1)log N],
    log(1/eta_N) comparable to log N.

Thus (PSR1.1) is equivalent up to fixed constants to (PSR1.2). For
any fixed kappa<1,

    eta_N^kappa J_N -> infinity.

This rules out a generic prior-uniform inverse-square-root exponent
bound and every other strict power improvement on HCB's 1/eta cost,
even for canonical maps with one exceptional positive annulus per atom.
The maps push the stable Levy law to genuine increment-even kernels
with the same physical ellipticity bounds as in ROR6; choosing c_-,c_+
sufficiently close puts them inside any prescribed strict contrast.

## PSR8. Actual-law boundary

The construction is frozen. Its largest cluster, K=infinity, has
probability at least 1/2 and lies in radius r_N^(N+1) around zero.
No assertion is made that an actual all-scale kinetic law can retain
such a cluster at a fixed physical scale over a fixed time interval.
In particular the saved SR time-integrated Fourier decay constrains
exactly such persistent concentration. Nor are these colors asserted
to solve the kinetic equation with a small source. The conclusion is
an optimal-power limitation on a prior-uniform passive-budget method,
not a failure of the exact mathematical regularity target.
