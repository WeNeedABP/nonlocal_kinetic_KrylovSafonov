# One universal label for all fixed-cost limits of a sharp profile sequence

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved classifier compactness lemma and fixed-cost uniform smooth
approximation, subject to independent audit. This does not bound the
costs of FPS as its probe family varies.

Inputs: the corrected GVR/GCV actual-law families and OLU2--4. The
original deterministic clipped profile b_alpha and its receiver average
m_alpha(t,x) are common to every law. For a fixed observation parameter
s, OLU's nearest-level-set classifier is constructed ONLY from m_alpha
and epsilon=alpha s/[16(1+sigma)]. It does not depend on a law, its
recorded jump count, its velocity cutoff, or its cost constant.

## ULC1. The common deterministic classifier and quantitative input

Fix a horizon T and a sequence alpha_n decreasing to zero. Let
beta_(n,s)(t,y) in {0,1} be the deterministic OLU spatial classifier
for Gaussian observation radius r=exp(-s). Choose a Borel convention
when a level set is empty or distances tie.

For each fixed C<infinity consider all actual laws at alpha_n whose
GVR receiver cost, or GCV enriched cost, is at most C alpha_n. They
have the common initial tagged phase law and structural moment bounds.
The SAME beta_(n,s) has averaged classification error at most

    K(C) f(s), s>=S(C), alpha_n s<=1+sigma,              (ULC1)

where f(s)=[ell(s)^2/s]^theta may be used for both constructions.
For the stronger GCV cost the square on ell can be omitted, but is
unnecessary here. The function f tends to zero and theta>0 is fixed
by the structural moment exponent. The proof of OLU's bound used
count and velocity cutoffs to ESTIMATE this classifier; those cutoffs
do not enter its definition. Therefore varying C does not change it.

## ULC2. Extract classifiers before choosing any optimizing laws

Choose s_j tending to infinity so sum_j f(s_j)<infinity, for example
s_j=2^j, and set r_j=exp(-s_j). The unit ball of
L_infinity((0,T) times R^d) is weak-star sequentially compact because
its L1 predual is separable. By a diagonal subsequence of alpha_n,

    beta_(n,s_j) converges weak-star to beta_j in [0,1]

for EVERY j. This extraction uses only the deterministic sharp fields,
not a choice of laws or a countable list of payoffs. If a baseline
path-law subsequence has already converged, refine it; that baseline
limit is unchanged.

Let P be ANY path/control limit of ANY sequence (or subsequence) of
the above laws with cost at most C alpha_n for one fixed finite C.
For a fixed j, its tagged Gaussian densities

    p_(n,i)(t,y)=E_(P_n)[1_(I=i) gamma_(r_j)(y-X_t)]

converge in L1(dt dy) to the corresponding p_i under P, by OLU4's
continuous-position path convergence and Scheffe argument. Hence

    integral[beta_j p_0+(1-beta_j)p_1]dt dy / T
                                               <=K(C)f(s_j)      (ULC2)

for all sufficiently large j. Indeed the L1 density error is paid by
the uniform bound on beta, and the remaining fixed-density pairing
passes by weak-star convergence. This argument applies to EVERY such
P, including laws chosen only AFTER the extraction.

## ULC3. A single Borel position label for the entire finite-cost union

Define the spatially smoothed soft classifiers

    h_j(t,x)=integral gamma_(r_j)(y-x) beta_j(t,y)dy.

They are Borel, take values in [0,1], and are smooth in x. Since I is
binary, the error is linear in the soft classifier, so ULC2 is exactly

    E_P integral_0^T |h_j(t,X_t)-I|dt <=T K(C)f(s_j).    (ULC3)

Summability and Tonelli show h_j(t,X_t)->I for dt times P-almost
every point. Choose ONE globally Borel function

    chi(t,x)=1_(limsup_j h_j(t,x)>1/2).                  (ULC4)

It follows that I=chi(t,X_t) on occupation measure for EVERY limiting
law arising with ANY fixed finite cost bound C. Each law may have its
own null set; the Borel function itself is the same. No countable
mixture of a preselected list of laws was required.

The union over all finite C need not be weakly closed. For one fixed
C, its set of limit laws is compact: tightness is uniform, and a
diagonal selection from the prelimit sets shows that their limsup
limit set is closed. Uniform noisy classification also directly
preserves the readable bit through such fixed-C limits.

## ULC4. Smooth approximants with MATCHING-law error uniform at fixed cost

Fix an interior time band [a,b] in (0,T). Let rho_delta be a smooth
time mollifier supported in [-delta,delta], with
delta<min(a,T-b), and put

    h_(j,delta)(t,x)=integral rho_delta(u) h_j(t-u,x)du.

It is smooth in time and space and still takes values in [0,1]. The
Gaussian convolution bound gives

    |h_j(t,x)-h_j(t,y)|<=C min(1,|x-y|/r_j)
                       <=C r_j^(-beta)|x-y|^beta.

All actual limiting laws retain X'=V and a uniform maximal beta
moment. Thus E|X_t-X_(t-u)|^beta<=C|u|^beta. For EVERY limit law
with cost bound C, Jensen, the time shift, and ULC3 yield

    E integral_a^b |h_(j,delta)(t,X_t)-I|dt
       <=T K(C)f(s_j)+C_(T,a,b)(delta/r_j)^beta.         (ULC5)

For clarity, the time shift is along the SAME path: compare
h_j(t-u,X_t) with h_j(t-u,X_(t-u)), and then integrate the latter
error over a shifted subinterval of [0,T]. No time regularity of
chi or of beta_j is assumed.

Multiplying by a smooth spatial cutoff equal to one on B_R adds at
most C R^(-beta) to the occupation error; a time cutoff may be one
on [a,b]. Hence compact smooth functions of (t,x) approximate this
ONE chi in L1 uniformly over the fixed-C class, with explicit error

    C[K(C)f(s_j)+(delta/r_j)^beta+R^(-beta)].             (ULC6)

Choose delta_j no larger than r_j f(s_j)^(1/beta), and then R large,
to obtain a quantitative common approximation. Derivative norms grow
like powers of r_j^(-1), delta_j^(-1) and the spatial cutoff scale;
none is asserted uniformly bounded.

## ULC5. What this repairs and what it leaves open

The label can now be fixed BEFORE selecting a post-limit bounded
payoff or a global optimizer. GVR/GCV's bounded-payoff optimizers have
one fixed cost bound when the payoff norm is fixed, so all their
possible limiting laws share ULC4's same chi. Within that fixed cost
class, ULC6 gives matching-law smooth approximation without the
self-indexed error in CCL/CSI.

FPS's exact-zero laws have cost C_family alpha, and C_family depends
on the smooth probes. Applying ULC6 with C=C_family after choosing
those approximants is still a circular quantitative step. Its available
bound grows rapidly with derivatives and Gram conditioning. This note
does not turn the fixed-cost approximation into a countable scalar
closure and does not erase CBF's measurable occupation separator.

A remaining precise target is to select scalar-identity approximants
whose FPS costs stay in ONE fixed-C class, or to prove another uniform
integrability/entropy bound for their densities. Uniform finite relative
entropy with respect to the common baseline would retain absolute
continuity in a joint weak limit; a scalar limit with CBF's positive
overlap would then contradict its immutable bit. No such bound has
been obtained here.
