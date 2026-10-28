# What sharp two-anchor geometry does and does not say about channel complexity

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: proved projection diagnostic and an explicit INITIAL-law test;
not a counterexample to an actual sharp failure family. The missing
positive-time PDE implication is stated separately below.

Inputs read: the complete DSC same-time contact reduction, the actual
L1 replacement obstruction LRO, RCH7's channel lower bound, and the new
CWH/UCE entropy closure. This note addresses the remaining structural
hypothesis, not another geometric closure issue.

## TAC1. An occupation-specific necessary channel-complexity test

Let mu be any probability on the base variables, possibly including a
binary tag I. Fix disjoint unit-length log-radius intervals I_j, j=1..N,
and real orthonormal functions R_j in L2(mu), each of mean zero. In d=1
write k_q(z)=k(z,exp(q)) using increment evenness. Define

    K_N(mu,k;R,I)=sum_(j=1)^N int_(I_j)
                                      |E_mu[R_j k_q]|^2 dq. (TAC1.1)

Suppose k is approximated under this SAME prior by one deterministic
radial-channel reference of RCH, with bounded labels |A_z(s)|<=M,
total channel cost C_tot, and an arbitrary deterministic increment
correction d(q). Put

    E_N=sum_j int_(I_j) E_mu|k_q-int A_z(s)pi_(exp(q))(ds)-d(q)|^2 dq.

Then

    (sqrt(K_N)-sqrt(E_N))_+^2<=C_sigma M^2 C_tot.        (TAC1.2)

Indeed a_j(s)=E_mu[R_j A_z(s)] satisfies sum_j|a_j(s)|^2<=M^2 by
Bessel. The deterministic correction has zero R_j projection. Jensen
in pi_r, followed by the channel disintegration, bounds the squared
reference projection on block j by

    int |a_j(s)|^2 [int_(exp(I_j)) r^sigma kappa_s(dr)]mu_S(ds).

The bracket is at most C_sigma C_s because the interval has fixed log
length one. Sum j and use Bessel to obtain C_sigma M^2 C_tot. Projection
contracts the remainder L2 norm, and the triangle inequality gives
(TAC1.2). This is RCH7 with arbitrary projected signals instead of fixed
Rademacher signals.

The same statement can be integrated in physical time. At each time
choose a measurable orthonormal family for the actual marginal mu_t.
Then

    (sqrt(int_0^tau K_N(mu_t,k_t)dt)-sqrt(E_N,time))_+^2
                                  <=C_sigma M^2 C_tot tau. (TAC1.3)

It also holds under any fixed deterministic conditional restart, using
that conditional law throughout. These are NECESSARY tests for a cheap
reference, not sufficient factorization theorems. Bounded K_N alone has
not been shown to produce any positive radial-channel representation.

## TAC2. The sharp color budgets control a different projection

For an actual sharp near-binary family, let U_t be the raw or clipped
profile evaluated at current phase, with initial immutable tag I. The
MRP/LSP budgets imply, on the relevant fixed time interval,

    E|U_t-I|^2<=C alpha

(or the integrated version with the same order). Choose R_j in the
subspace centered within each tag, E[R_j|I]=0. Bessel gives

    sum_j |E[R_j U_t]|^2
       =sum_j |E[R_j(U_t-I)]|^2<=E|U_t-I|^2<=C alpha.   (TAC2.1)

The channel test (TAC1.1), however, uses E[R_j k_w], not E[R_j U_t].
No algebraic inequality turns (TAC2.1), or the jump energy of U, into
an estimate of those coefficient projections. The following example
shows this already at the exact sharp two-anchor geometry, not only
for a one-color field.

## TAC3. Exact two anchors with arbitrarily large INITIAL channel complexity

Fix d=1, p=1+sigma and 0<alpha<1. Put beta=alpha/p and

    U_alpha(x,v)=(|x|^beta-|x-1|^beta+1)/2.             (TAC3.1)

This function is independent of v, takes values in [0,1], and satisfies

    U_alpha(0,v)=0,     U_alpha(1,v)=1 for every v,
    |U_alpha(x,v)-U_alpha(y,w)|<=|x-y|^beta
                       <=(|v-w|^8+|x-y|^(8/p))^(alpha/8). (TAC3.2)

The first range statement follows from
`||x|^beta-|x-1|^beta|<=1`; the Holder bound follows by applying the
beta-power difference inequality to the two terms and averaging.
Thus it has the exact unit-separated same-time anchors and the sharp
constant-one spatial/velocity modulus of DSC1. Its two receiving fibers
are EXACTLY pure, stronger than the O(alpha) DSC3 conclusion. Since it
is independent of v, every velocity increment of U vanishes and
Gamma_k U is identically zero for every admissible kernel.

Let I be fair, X_0=I, and let V_0 have the common diffuse probability
rho on one fixed receiving annulus, independently of I. Choose N
independent centered Rademacher functions R_j(V_0) on that diffuse
probability space, extended as bounded Borel functions to all velocities.
Choose disjoint unit-log blocks I_j and an interior a0 in [lambda,Lambda].
For fixed small epsilon>0 define one common kernel

    k(v,w)=a0+epsilon R_j(v) when log|w| belongs to I_j,
           a0                         otherwise.     (TAC3.3)

It is Borel, increment even and stable comparable. For finite N all
perturbed marks lie in a finite annulus, so a fixed additive stable
component plus finite proposals constructs an actual conservative kinetic
law from the specified compact tagged initial data. Only its initial
snapshot is used in the conclusions below.

Under that actual initial probability, the R_j(V_0) are orthonormal and
centered within BOTH tags, while

    U_alpha(X_0,V_0)=I,
    E[R_j U_alpha(X_0,V_0)]=0,
    E[R_j k(V_0,exp(q))]=epsilon on block I_j.          (TAC3.4)

Therefore K_N=epsilon^2 N, and (TAC1.2) forces linear channel complexity
unless the prior-averaged approximation error itself grows linearly.
The exact two anchors, exact initial fiber purity and zero velocity
energy do not prevent this coefficient complexity.

This is expressly NOT an actual sharp-profile counterexample. U_alpha
is not classical at its anchors and, more fundamentally, its spatial
transport v partial_x U_alpha is not cancelled by L_k U_alpha, which
is zero. It does not solve the ancient kinetic equation or have the
required small actual source on a fixed positive time interval. Those
are precisely the additional obligations that an unrestricted closing
estimate must exploit. The construction only rules out deriving cheap
channel complexity from the stated geometric and instantaneous color
facts alone.

## TAC4. Full coefficient complexity can be invisible to the label current

The same initial snapshot separates full phase entropy from label
entropy. Observe

    O=(X_0+r G_x, V_0+eta G_v),   r,eta>0,

with independent Gaussian noises, also independent of (I,V_0). The pair
(I,X_0+rG_x) is independent of (V_0,V_0+eta G_v). Since the coefficient
in (TAC3.3) depends on V_0 alone, conditional independence gives EXACTLY

    Cov(I,k(V_0,w)|O)=0 for every w, almost surely.     (TAC4.1)

Both tags have positive observation posterior probabilities when r>0,
so this is not a zero-risk artifact. Their conditional mark intensities
are equal at every observation. The observed tag posterior depends only
on the spatial observation, hence is also unchanged by a vertical mark.
All instantaneous coefficient/tag covariance terms in the saved passive
current and centered Shannon identities consequently vanish, although
K_N=epsilon^2 N can be arbitrarily large.

Thus a strategy that bounds FULL coefficient entropy in order to mix
this label may demand information unrelated to the label. CWH supplies
one sufficient structural route, but TAC3--4 identify why its coefficient
complexity condition need not follow from sharp color geometry alone.
This does not show that the all-time label route fails; it isolates the
extra cancellation a label-specific proof would have to retain.

## TAC5. The exact next executable failure-law test

For the ACTUAL fixed-alpha sharp-profile laws, on one fixed macroscopic
normalized time interval and after the same deterministic compact
restarts used by RCE, consider two distinct quantities:

1. The occupation coefficient projections K_N in (TAC1.1)--(TAC1.3),
   with R_j centered within the initial tag. A proposed CWH-based
   unrestricted closure must at least control these projections with
   constants compatible with the reference budget. It must use the
   exact global profile equation and fixed-time evolution; TAC3 shows
   anchors and purity alone cannot do so.

2. The LABEL-relevant actual posterior covariances

       c_(h,w)(o)=Cov(I,k_t(w)|O_h=o),

   together with the posterior displacement
   m_h(o+(0,w))-m_h(o). The exact finite-band passive current is the
   saved combination

       int p_h(o) int_band [2 c_(h,w)(o) Delta_w m_h(o)
                           -a_(h,w)(o)(Delta_w m_h(o))^2]nu(dw)do,

   where a_(h,w)=E[k_t(w)|O_h]. Any useful estimate must retain its
   signed pairing and the actual transport/source balance, rather than
   replacing it by the full coefficient complexity in (1). TAC4 gives
   a concrete case where (1) is large and (2) is zero.

The next mathematical action is to use the exact raw martingale equation
for U_alpha and the sharp opposite anchor to derive a time-integrated
bound on this signed conditional current, or a quantitative gain in the
source-penalized selector residual of WSB. The existing source/energy-only
replacement estimate is false by LRO, and the instantaneous pure-energy
current estimate is false by the earlier covariance obstruction. What
remains untested is the additional global two-anchor equation on a FIXED
positive time interval. No estimate for that obligation is claimed here.

All laws, priors and projections in this note are specified explicitly.
No static construction is promoted to a fixed-time failure family, and
no uniform conditional entropy premise is inferred from coefficient
complexity that the color does not observe.

## TAC6. Global Bessel orthogonality does not survive posterior conditioning

The following exact construction was proposed by `/root` and reconstructed
here. Let B,xi_1,...,xi_N be independent fair signs. Define A_j=B xi_j.
Then the A_j are globally orthonormal, Cov(B,A_j)=0, and Var(B)=1.
However, with G=sigma(xi_1,...,xi_N),

    Cov(B,A_j|G)=xi_j,
    sum_j |Cov(B,A_j|G)|^2=N,
    Var(B|G)=1.                                        (TAC6.1)

Thus no universal instantaneous conditional Bessel estimate can bound
this sum by a constant times the remaining tag variance. Conditioning
changes the Gram matrix: given G, all A_j are signed copies of B.
Their global orthogonality is not conditional orthogonality.

This can be realized by the actual posterior from a smooth observation
of ONE compact scalar phase variable, so it is not merely an arbitrary
sigma-field example. Let J encode the xi vector, choose 2^N distinct
coarse points z_J in [0,1] with minimum spacing d>0, and set

    Z=z_J+delta B,    Y=Z+eta G_0,

where G_0 is an independent standard Gaussian. At delta=0, B is
independent of Y and

    Cov(B,B xi_j|Y)=E[xi_j|Y].                          (TAC6.2)

As eta tends to zero, the observation identifies the finite coarse index
J with probability tending to one. Hence the sum of expected squared
covariances in (TAC6.2) tends to N. Fix a sufficiently small positive
eta. The finite Gaussian-mixture posterior formulas are continuous as
delta tends to zero; their ratios are bounded, and the mixture densities
converge in L1. Therefore their integrated bounded covariance and variance
functionals converge as well. Choose a sufficiently small POSITIVE
0<delta<d/4. Then every atom z_J+delta B is distinct, so B and all A_j
are Borel functions of Z itself, while

    sum_j E|Cov(B,A_j|Y)|^2>=N/2,
    E Var(B|Y)>=1/2.                                   (TAC6.3)

The global orthogonality remains exact for every delta. Mapping B to a
binary tag I=(B+1)/2 merely changes fixed factors in the inequalities.

The SAME construction also works for the actual triangular smoother
S_h, not only a Gaussian observation. Place the coarse atoms in one
velocity coordinate and perturb that coordinate by delta B. At delta=0
B is independent of the entire smoothed phase observation. As h tends
to zero, its velocity marginal is an approximate identity and identifies
the finite coarse index with probability tending to one. At any fixed
h>0 the triangular density is strictly positive and continuous, and its
translations are continuous in L1. The finite-mixture posterior argument
above therefore applies as delta tends to zero. It gives (TAC6.3) for
that smoother at a suitable positive h as well.

One cannot repair the proposed bound by integrating these covariances
ALONE against dh/h. For any prescribed finite logarithmic length D>0, choose h_high small
enough to recover the coarse bits and set h_low=h_high exp(-D).
At delta=0 the conditional squared norms of their posteriors increase
as h decreases, by the auxiliary convolution/variance ordering. They
therefore remain close to one throughout that interval. The finite-mixture convergence holds at every fixed h, and the squared
covariances are bounded by a constant. Dominated convergence against the
finite measure dh/h on this interval therefore permits choosing delta>0
so that the integrated sum is bounded below by a fixed multiple of
N log(h_high/h_low), which can be arbitrarily large. This statement does NOT concern the full centered current: it
omits the posterior displacement that is small when B remains hidden.

This is not the macroscopic two-spatial-anchor initial law of TAC3,
nor an actual positive-time PDE counterexample. It refutes the proposed
abstract inference from global coefficient-label orthogonality to cheap
posterior covariance. A valid tag-specific argument must exploit the
joint increment displacement, the smoothing scale and the actual global
profile equation; conditional covariance or orthogonality alone is not
enough. TAC5's signed-current test retains exactly those missing factors.
