# Asynchronous intrinsic focal clocks cannot retain a regular-envelope Riesz bit

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new auxiliary theorem, author checked; independent reconstruction
requested. No classical counterexample and no unrestricted Holder theorem
are claimed. The exact target remains unresolved.

This tests a concrete full-mark counterexample mechanism: different radial
shells read different, rapidly resetting focal coordinates. Unlike a closed
single-focus cascade, its coefficient can read many incompatible phases at
once. Unlike the fixed sparse-mask refinement, its radial ratios can be one
fixed geometric factor. The theorem below excludes one specific Riesz-product
realization of that mechanism by a common regular envelope. It works on real
phase space, keeps the physical lift coordinates, permits asynchronous clocks,
and uses the ORIGINAL jump-energy budget rather than a Markov uniqueness
assertion.

Read supporting sources: `moving_resonance_riesz_reset_budget_20261026b.md`
(MRR, `1ce481fe745790989402bd066086f72cf08ea47b`),
`correlated_joint_riesz_code_reset_obstruction_20261026b.md`
(JRC, `d857d21084d4e31646cac5f35e153e2a8e6352ae`),
`research/2026-10-28-window/counterexample_probe_temporal_shell_entropy_response.md`
(TSR, `8a3b85abace47cb09e57420bfe4725c7c62e374e`),
`research/2026-10-28-window/counterexample_probe_lacunary_actual_response_recursion.md`
(LAR, `99ad31d83f15277288aac5291f0271171cd9bf5d`), and
`research/2026-10-28-continuation/counter_sparse_focal_refinement_limit.md`
(SDF, `553e52cf552fd509c455ee812d2e5f63303f319e`).
The original-reset idea is inherited from JRC/MRR. The real-envelope Fourier
calculation and digitwise asynchronous clock estimate are proved here.

## AFR1. A fixed-contrast candidate that still needs an actual realization

Work in d=1 and fix 0<sigma<2 and 0<lambda<Lambda. Choose

    Q>=max(8,2^(1/sigma)),  M_j=M_1 Q^(j-1),
    T_j=M_j^(-sigma),      n_j=M_j/T_j=M_j^(1+sigma).

Take M_1 sufficiently large that T_1<=T, for a fixed physical horizon T.
For arbitrary deterministic offsets tau_j define the right-continuous
sawtooth clock c_j with period T_j by

    c_j(t)=T_j-((t-tau_j) mod T_j),
    m_j(t)=n_j c_j(t).

Thus m_j has slope -n_j between resets and jumps from zero to M_j at each
reset. Its value at the countable reset times is immaterial below.
The free kinetic derivative of x+c_j(t)v is zero between resets.

For finite N consider, for example,

    k_N(t,x,v,w)=a_0+
      epsilon sum_(j=1)^N cos(n_j x+m_j(t)v) 1_(E_j)(w),
    E_j={M_j^(-1)<|w|<2M_j^(-1)},
    a_0=(lambda+Lambda)/2, 0<epsilon<=(Lambda-lambda)/2.       (AFR1.1)

The shells are disjoint. These are actual admissible increment-even
multipliers with the SAME d,sigma,lambda,Lambda for every N. Finite N has
an additive stable baseline plus finitely many bounded-rate proposals,
so an actual time-inhomogeneous kinetic law exists. No equality to a Riesz
density is asserted. The cosine can be replaced by an arbitrary bounded
function of the displayed focal phase without changing the simple
coefficient admissibility statement.

Each shell is active on its intrinsic time T_j. Its physical velocity
frequency sweeps from M_j to zero and resets independently of the other
shells. The number of resets at the top digit grows like T M_N^sigma.
The finite-refresh bound in MRR cannot simply regard that number as fixed.
SDF's asymptotic separation of one fixed source mask is also not an
assumption of (AFR1.1). These observations identify a legitimate candidate
architecture, not an evasion of any proved theorem or a failure of Holder.

We now test the proposed nonlinear mechanism that its two label populations
carry a persistent Riesz code in those focal phases.

## AFR2. Real-phase product model and exact normalization

The theorem allows more general clock data than AFR1. Assume

    T_1<=T,  T_(j+1)<=T_j/2,
    n_1>4B,  n_j>4 sum_(i<j)n_i,
    M_j=n_j T_j>=M_1 Q_0^(j-1),
    Q_0>1+eta^2/2,  0<eta<=1/4, B>0.                       (AFR2.1)

Every n_j is a positive REAL number; integer torus frequencies are not
required. Let m_j(t) be the above sawtooth with slope -n_j, amplitude M_j,
period T_j, and arbitrary offset. Let phi_j(t) be arbitrary measurable
real phases.

At almost every time let g_t be a nonnegative probability density on R^2
such that, for fixed finite L and M,

    supp Fourier(g_t) subset [-B,B]^2,
    ||g_t||_2<=L,
    integral (x^2+v^2)g_t(x,v) dx dv<=M.                       (AFR2.2)

The envelope may vary measurably with time; its Fourier support, L2 bound
and second-moment bound are uniform. Such envelopes exist. For example,
after normalization and rescaling, products of sufficiently high even
powers of sinc have compact Fourier support and a finite second moment.
Zeros of an envelope cause no difficulty.

Define the paired finite products

    p_±(t,x,v)=g_t(x,v) product_(j=1)^N
         [1±eta cos(n_j x+m_j(t)v+phi_j(t))].                 (AFR2.3)

These are positive-measure probability densities. To check this directly,
expand in epsilon=(epsilon_1,...,epsilon_N) in {-1,0,1}^N. Write

    n_epsilon=sum_j epsilon_j n_j,
    m_epsilon(t)=sum_j epsilon_j m_j(t),
    c_epsilon=(eta/2)^(#{j:epsilon_j!=0}).

For any nonzero epsilon whose largest active index is j,

    |n_epsilon|>=n_j-sum_(i<j)n_i>3n_j/4>B.

Every nonconstant term integrates to zero against g_t by its Fourier
support. The zero term integrates to one. Moreover, for distinct epsilon
and epsilon', their spatial frequencies differ by more than 2B: at their
largest different index the leading coefficient has magnitude at least
one, and the smaller coefficients have magnitude at most two. Hence

    |n_epsilon-n_epsilon'|>=n_j-2sum_(i<j)n_i>n_j/2>2B.     (AFR2.4)

Thus all translated Fourier supports in the product expansion are disjoint
already in the spatial-frequency coordinate, regardless of the velocity
frequencies or their resets.

The products have exactly the same second moments as g_t. Indeed the
finite second moment makes Fourier(g_t) twice differentiable, and its
second derivatives vanish in a neighborhood of every nonzero spatial
frequency n_epsilon outside [-B,B]. Differentiating the Fourier transform
there shows that the integral of (x^2+v^2) times each nonconstant exponential
term is zero. Therefore

    integral (x^2+v^2)p_±=integral (x^2+v^2)g_t<=M.          (AFR2.5)

The usual code really is informative before a reset. The statistic

    S_N=sum_j cos(n_j x+m_j(t)v+phi_j(t))

has means ±eta N/2 and variance N(1/2-eta^2/4) under p_±. Expand the first
and second moments; dissociation in the spatial frequencies kills every
nonconstant term, including the frequencies of coefficients at most three
which occur within one digit. Different digits have the product of their
means. Consequently sign(S_N) has error at most 2/(eta^2 N), and

    TV(p_+ dx dv,p_- dx dv)>=1-4/(eta^2 N).                  (AFR2.6)

Only the explicitly stated product architecture is used in these facts.

## AFR3. A digitwise clock estimate independent of all reset counts

Fix R>0 and let F_R(y)=(1+R^2 y^2)^(-1). For any nonzero epsilon with
largest active index j,

    (1/T) integral_0^T F_R(m_epsilon(t))dt
                         <= C/(R M_j).                      (AFR3.1)

Here C is numerical and independent of j,N, all offsets and all phases.
Partition [0,T] at the reset times of every active clock with index at
most j. Clock i contributes at most T/T_i+2 partition points. Since
T_(i+1)<=T_i/2 and T_1<=T,

    sum_(i<=j)(T/T_i+2)+1<=C T/T_j.

On every remaining open interval m_epsilon is affine with slope
-n_epsilon. AFR2.1 gives |n_epsilon|>3n_j/4, so on such an interval

    integral F_R(m_epsilon(t))dt
        <=4/(3n_j) integral_R F_R(y)dy
        =4pi/(3R n_j).

Summing at most C T/T_j intervals proves AFR3.1 because n_j T_j=M_j.
Reset values and discontinuities occupy zero time measure. This argument
retains ALL smaller-digit resets; it does not require simultaneous clocks
or treat their number as a fixed parameter.

## AFR4. One fixed original velocity channel erases the entire code on average

Let R_R be convolution in velocity by the symmetric uniform probability
on [R,2R] union [-2R,-R]. Its Fourier multiplier obeys

    |Fourier(R_R)(z)|<=min(1,2/(R|z|)).

For |u|<=B there is C_BR<infinity such that

    |Fourier(R_R)(u+y)|^2<=C_BR F_R(y).                      (AFR4.1)

This follows by separating |y|<=2B+2/R, where the right side can be made
at least one, from its complement, where |u+y|>=|y|/2.

Apply Plancherel to R_R(p_+-p_-). The Fourier translates are disjoint by
AFR2.4. Terms with an even number of active digits cancel; bounding the
remaining coefficient difference by 2c_epsilon gives

    ||R_R(p_+-p_-)||_2^2
      <=C_BR L^2 sum_(epsilon!=0) c_epsilon^2
                                        F_R(m_epsilon(t)).    (AFR4.2)

For largest active index j the sum of c_epsilon^2 is exactly

    (eta^2/2)(1+eta^2/2)^(j-1).

AFR3.1 and the geometric growth of M_j now yield

    (1/T) integral_0^T ||R_R(p_+-p_-)||_2^2dt
       <= C_BR,Q0 L^2 eta^2/(R M_1).                        (AFR4.3)

This is uniform in N, in the number of temporal refreshes, and in arbitrary
measurable phases phi_j(t). It is an estimate of the FULL real-phase
population difference after the same physical velocity channel.

To pass to total variation, let f=R_R(p_+-p_-). By AFR2.5 and the centered
reset, the two positive reset laws have second moments at most M+4R^2.
For A>0, Cauchy--Schwarz inside a phase ball and the moment bound outside
give

    ||f||_1<=C A||f||_2+2(M+4R^2)A^(-2).

Optimizing A and then applying Jensen in time proves

    (1/T) integral_0^T TV(R_R p_+,R_R p_-)dt
      <= C_BR,Q0 [(1+M+R^2)L^2 eta^2/(R M_1)]^(1/3)
      =:q_*.                                                (AFR4.4)

The harmless one makes the displayed constant uniformly meaningful.
In particular q_* tends to zero as M_1 tends to infinity with the other
model parameters fixed. This does not impose a uniform L2 bound on the
unsmoothed products: their L2 norms may grow exponentially in N.

## AFR5. Direct contradiction with an original nearbinary martingale field

Let (I,X,V) be ANY actual conservative kinetic law on [0,T], with
P(I=0)=P(I=1)=1/2, and I measurable initially. No Markov uniqueness is
assumed. Suppose its ORIGINAL jump compensator dominates

    q_R 1_[R,2R]union[-2R,-R](w)dw dt,
    q_R=lambda(2R)^(-1-sigma),
    gamma=2R q_R.                                          (AFR5.1)

Stable lower ellipticity gives this component. Only a finite original
channel is singled out; all other microscopic jumps remain present.
Let mu_i(t) be the actual conditional phase law given I=i. Suppose

    delta_bar=(1/T) integral_0^T
        [TV(mu_0(t),p_-(t))+TV(mu_1(t),p_+(t))]dt.            (AFR5.2)

Reset contraction and AFR4.4 imply that the mean post-reset tagged distance
D_R(t)=TV(mu_0(t)R_R,mu_1(t)R_R) is at most delta_bar+q_*.

Take ANY Borel b(t,x,v) in [0,1]. Put

    E_pre=E integral_0^T |I-b(t,X_t,V_t)|^2dt,
    E_jump=E integral_0^T integral
       |b(t,X_t,V_(t-)+w)-b(t,X_t,V_(t-))|^2 k_t(w)nu(dw)dt.

The actual coefficient may depend on the full past. For a deterministic
time draw an independent reset mark and denote the resulting phase by Z'.
For equally likely binary labels, every predictor of I from Z' has mean
square error at least (1-D_R(t))/4. Indeed the optimal posterior variance
is at least one half the optimal classification error, and that error is
(1-D_R(t))/2. On the other hand,

    E|I-b(t,Z')|^2
       <=2E|I-b(t,Z)|^2+2E|b(t,Z')-b(t,Z)|^2.

Thus every destination version of b obeys

    E|b(t,Z')-b(t,Z)|^2
                    >=(1-D_R(t))/8-E|I-b(t,Z)|^2.

Integrating this finite channel inside the ORIGINAL energy gives

    E_jump >= gamma{T[1-delta_bar-q_*]/8-E_pre}.              (AFR5.3)

All quantities involve the same law. The use of V_- rather than V at
deterministic observation times changes no dt-integral, since the actual
jump compensator has no time atoms.

Consequently fix d=1,sigma,lambda,Lambda,T,R,B,L,M,eta,Q0 and choose M_1
large enough that q_*<=1/4. There is NO sequence alpha_l down to zero
of actual laws and original fields b_l satisfying simultaneously

    E_pre,l<=C alpha_l,  E_jump,l<=C alpha_l,
    delta_bar,l<=1/4,                                    (AFR5.4)

with these same structural/model constants, arbitrary finite N_l and
arbitrary asynchronous clock offsets and measurable phases. Formula
AFR5.3 would give E_jump,l>=gamma T/16-o(1). This is the exact fixed-
parameter alpha->0 exclusion. It applies in particular if delta_bar,l->0.

The code size N_l need not enter the contradiction because the nearbinary
field already gives its own tag accuracy. If one wants the Riesz model
itself to supply almost perfect decoding, take N_l->infinity and use
AFR2.6. No unproved identification of that decoder with the solution-
selected field is needed in AFR5.3: it holds for every b.

## AFR6. What has and has not been ruled out

The explicit shell/focus coefficient AFR1.1 is admissible at every finite
stage, but no proof was found that its actual populations have the product
form AFR2.3. The theorem says that a successful nearbinary realization
CANNOT retain that regular common-envelope product description on average.
It does not prove Holder for all coefficients AFR1.1 or rule out a more
complicated correlated density generated by the same coefficients.

The restriction is materially different from merely assuming a phase torus:
real x,v and all their lift-cell information remain in the two model laws.
It also differs from MRR's refresh-count bound: independent fast clocks are
paid digit by digit through their slopes and periods before summing the
Fourier mass. A large number of fine-scale refreshes alone does not defeat
this reset estimate.

A remaining counterexample would need, for example, a common envelope with
uncontrolled phase-frequency/second-moment concentration, correlations not
described by these products, clock data violating the quantified resonance
occupation estimate, or a different mechanism. Any such construction must
still produce one common admissible kernel and the original classical
sharp-family/energy interface; a singular terminal law alone does not do so.
No admissible classical failure has been obtained in this note.
