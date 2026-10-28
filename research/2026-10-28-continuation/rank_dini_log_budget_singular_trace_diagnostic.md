# Even the full logarithmic coupling budget does not itself give a rank trace

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: exact free-transport diagnostic; NOT an admissible stable-kernel
counterexample. This isolates the need for positive stable jump
production after the new LDB Dini label-uncertainty theorem.

## DLT1. A thin Cantor free law

Let r=1/8 and let

    C = {sum_(n>=1) (1-r) e_n r^(n-1): e_n in {0,1}} subset [0,1].

Let eta be its equiprobable Bernoulli Cantor measure. It has no atoms.
Take independent A~eta and I~Bernoulli(1/2), and put, on 0<=t<=1,

    V_t=I,       X_t=A+tI.

Thus X'=V, V is a bounded cadlag martingale, and each fixed-time spatial
law is nonatomic. The tagged supports are C and C+t. Put K=C-C.

At level n, C is covered by 2^n intervals of length r^n, so K is covered
by at most 4^n intervals of length 2r^n. Writing

    beta = 2 log(2)/log(8) = 2/3 < 1,

this implies, for 0<epsilon<1,

    Leb({t in [0,1]: dist(t,K)<epsilon})
                                          <= C epsilon^(1-beta). (DLT1.1)

Indeed choose n with r^n comparable to epsilon and enlarge the indicated
4^n intervals by epsilon. In particular K is a compact null set.

For t outside K the tagged supports are disjoint. The Borel field

    chi(t,x)=1 if x-t belongs to C and x does not belong to C,
             0 otherwise

therefore satisfies I=chi(t,X_t) for dt x P almost every (t,omega).
No claim is made at the null set of exceptional times K.

## DLT2. The strongest spatial logarithmic budget still holds

For x in C and y in C+t,

    |x-y| >= d(t) := dist(t,K).

Hence EVERY same-time subcoupling gamma of the unnormalized tagged
occupations satisfies

    int log_+(1/|x-y|) dgamma
       <= (1/2) int_0^1 log_+(1/d(t)) dt < infinity.          (DLT2.1)

The last integral equals the integral over u>=0 of the measure of
{d(t)<e^(-u)}, up to irrelevant endpoints, and is finite by (DLT1.1).
Subcouplings restricted or weighted by any factor at most one satisfy
the same estimate. In particular the precise velocity weight W(V) of
SCL2 causes no problem.

Every opposite-tag pair has velocity difference of magnitude one, so
its phase clearance |Delta V|+|Delta X|^(1/(1+sigma)) is at least one,
for every sigma>0 and for EVERY coupling of the tagged path laws.
There is at most one spatial crossing, and every crossing is transverse.
Thus finite crossing counts, the strongest possible phase-separation
bound, and the full all-subcouplings logarithmic spatial budget coexist.

By LDB and LDN, this example also has finite Dini Bayes risk and posterior
label variance after Gaussian or stable spatial blur. This invocation
uses only (DLT2.1), not the original stable kinetic equation.

## DLT3. The opposite-tag CDF rank nevertheless has singular variation

Let F(a)=eta((−infinity,a]). The tag-one spatial CDF is

    H_1(t,x) = (1/2) F(x-t).

Along any tag-zero path with A=a,

    H_1(t,X_t) = (1/2) F(a-t).                              (DLT3.1)

This is continuous and monotone. Its Stieltjes variation is supported
on a-C, hence on K because a belongs to C. Consequently its derivative
is zero for Lebesgue almost every t. Nevertheless its total variation
on [0,1] is F(a)/2, since F(a-1)=0 for eta-almost every a. The probability
integral transform for the continuous CDF F gives F(A)>0 almost surely.
Thus (DLT3.1) is nonconstant and has nonzero singular continuous
variation for almost every tag-zero path. It is not absolutely
continuous and does not have the Lusin N property.

The law has no velocity jumps and fails the strictly positive stable
kernel lower bound. It also lacks full tagged phase support. It is
therefore NOT a counterexample to the research target, to RFJ/RLD, or
to any theorem retaining those hypotheses. Its precise conclusion is
that the new Dini blur budget, even combined with nonatomic spatial
marginals, a bounded velocity martingale, finite transverse crossings,
and uniform phase clearance, cannot alone be promoted to a rank-trace
theorem. Any successful next argument must use additional actual
failure-law structure, such as the positive stable jump source.
