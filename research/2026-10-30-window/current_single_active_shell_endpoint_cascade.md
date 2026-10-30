# A pure spatial endpoint with only one active shell at each time

Date: 2026-10-30. Author: `/root/sharp_current`.
Status: complete auxiliary construction; independent audit requested.

Pure spatial endpoints themselves are inherited. SEC
`research/2026-10-29-window/trace_smooth_shell_endpoint_cone_carrier.md`,
blob `368f441dc47a034c7d94047e6997b9e4fa907087`, and FGC
`research/2026-10-29-window/trace_fixed_gap_common_endpoint_carriers.md`,
blob `7b035ac8d2e782fd063bed02d6cd797f69751171`, already give common
null endpoint carriers for all earlier deterministic starts. KES,
blob `e614956199e10b0b369a82ebf634dc58bb693217`, even gives two disjoint
endpoint carriers for actual laws of a common Borel kernel with the
same smooth initial phase density, without a common Markov selection.
All three sources were read before the present construction.

The additional scope here is temporal separation: at every time only
one increment shell is perturbed. Consequently the GLOBAL logarithmic
row-square norm is uniformly finite, and can be arbitrarily small.
On each strict preterminal interval the actual path law is equivalent
to the scalar law. The proof builds directly on the exact single-burst
identity ETV4--5 in `cutoff_scalar_weak_limit_endpoint_tv_obstruction.md`.
It does not construct a spatial occupation tag or a classical Holder
counterexample.

## SAC1. Statement

Fix d>=1, 0<sigma<2, T>0 and strict stable bounds 0<lambda<Lambda.
There is a Borel, increment-even multiplier k in [lambda,Lambda],
smooth in phase and time on every compact subinterval of [0,T), with
the following properties. Put a0=(lambda+Lambda)/2. For an arbitrarily
small positive epsilon, subject only to an upper structural threshold,

    sup_(t,x,v) integral |k(t,x,v,w)-a0|^2 |w|^(-d)dw
                         <= C_rho epsilon^2.                (SAC1.1)

There is one Borel Lebesgue-null set A_T in R^d such that its actual
kinetic law, started at ANY deterministic time s<T and phase (x,v),
satisfies

    P_(s,x,v)(X_T in A_T)=1.                                (SAC1.2)

The same set works for every initial probability law at every such s.
The laws have literal transport dX=Vdt, no continuous velocity
martingale part and zero symmetric-truncation drift. They are
constructed by a unique recursive acceptance rule on each strict
preterminal interval, followed by an actual cadlag endpoint limit.

For every s<t<T their path laws on [s,t], conditional on any prescribed
initial law at s, are equivalent to the corresponding scalar a0-stable
kinetic path law. In particular, from any initial law their phase
marginal at t>s has a density, and the full preterminal phase occupation
is absolutely continuous. Terminal spatial singularity is the only
irregularity asserted here.

## SAC2. Disjoint terminal bursts and the actual law

Fix nonzero even rho in C_c^infinity({1/2<|z|<1}), 0<=rho<=1,
with positive mass off {z_1=0}, and nonzero theta in C_c^infinity((a,b))
with 0<a<b<1 and 0<=theta<=1. Define

    R_rho=integral rho(z)|z|^(-d-sigma)dz,
    B=R_rho integral theta(u)du>0.

Choose strictly increasing positive integers n_j, to be made sufficiently
sparse below, and set

    delta_j=n_j^(-1/(1+sigma)),  H_j=delta_j^sigma,
    h=T-t,  psi_j=n_j[x_1+h v_1],

    k(t,x,v,w)=a0+epsilon sum_j
       theta(h/H_j) cos(psi_j) rho(w/delta_j),    t<T.        (SAC2.1)

Set k=a0 at and after T. After K is fixed in SAC3, choose n_1 so
K H_1<T; thus even the first scalar comparison window starts after
time zero. Choose the ratios so bH_(j+1)<aH_j. The nonzero time supports
are then disjoint, and at each t<T the sum has at most one term.
On every compact preterminal time interval it is locally a finite
smooth sum. Formula (SAC1.1) follows by w=delta_j z, with

    C_rho=integral rho(z)^2 |z|^(-d)dz<infinity.

Here is a literal construction, including the accumulation at T.
Use the deterministic additive Levy density

    [a0-epsilon sum_j 1_(aH_j<h<bH_j) rho(w/delta_j)] nu(dw)dt,
    nu(dw)=|w|^(-d-sigma)dw,

and independent Poisson proposals on the j-th burst with density
2epsilon rho(w/delta_j)nu(dw)dt. Accept each proposal with probability

    [1+theta(h/H_j) cos(psi_j(t,X_(t-),V_(t-)))]/2.

Each burst has finite expected proposal count
2epsilon R_rho(b-a), uniformly in j. Only finitely many bursts occur
before any t<T, so chronological recursion defines the path there.
Choose additionally sum_j delta_j<infinity. Then

    E sum_(all proposals before T) |w|
        <=2epsilon R_rho(b-a) sum_j delta_j<infinity.

Thus the entire accepted proposal contribution has finite total
variation and an almost sure limit at T. The deterministic additive
Levy process has its usual cadlag endpoint. These facts give a finite
V_T, with V_(T-)=V_T, and continuous X_T=X_s+integral_s^T V_r dr.
There is no deterministic-time jump at T. Evenness of rho and of each
acceptance multiplier makes the compensated drift on every finite
annulus zero; the finite total first moment of the residual proposal
variation permits passage to the full residual. The additive part is
symmetric and has no continuous martingale part. Consequently the
resulting law has precisely the characteristics stated in SAC1.

For a compactly supported smooth kinetic test, both its generator and
its martingale compensator are uniformly bounded under the structural
stable bounds. The finite-prefix martingale identity therefore passes
to T by dominated convergence. Continuing with scalar independent
noise after T gives a conservative law on larger horizons if desired.

## SAC3. Exact one-burst conditional bias

Use the normalization

    integral [1-cos(eta.w)]nu(dw)=c_(d,sigma)|eta|^sigma,
    A0=a0 c_(d,sigma)/(1+sigma),
    J(u)=integral [1-cos(u z_1)]rho(z)|z|^(-d-sigma)dz,
    W(u)=theta(u) exp[-A0 u^(1+sigma)]J(u),
    A_*=integral W(u)du>0.

Choose epsilon small enough that

    a0-epsilon>=lambda, a0+epsilon<=Lambda,
    2epsilon B<=1/8.

Choose a finite K>b sufficiently large that

    exp[-A0 K^(1+sigma)]<=epsilon A_*/8,
    exp[-2^sigma A0(K^(1+sigma)-b^(1+sigma))]<=1/8.    (SAC3.1)

For the j-th burst put s_j=T-KH_j. Enforce
KH_j<aH_(j-1) for j>=2, so no earlier burst remains after s_j.
For any starting phase at s_j consider first the law containing
ONLY burst j. Its free backward test for exp(i n_j X_(T,1)) is

    u_j(t,x,v)=exp[-A0 n_j^sigma (T-t)^(1+sigma)]
                         exp(i n_j[x_1+(T-t)v_1]).

The exact ETV4 Dynkin calculation, now on [s_j,T], gives

    E exp(i n_j X_(T,1))
      =u_j(s_j,x,v)-epsilon A_*/2
       -(epsilon/2) integral W(u) E exp(2i psi_j(T-H_j u))du.
                                                               (SAC3.2)

For the scalar law starting at this same phase, its moving double-phase
characteristic function on the active burst has modulus at most the
second exponential in (SAC3.1). Couple the one-burst law to the scalar
law using the same lower additive process and the same proposals,
with scalar acceptance threshold 1/2. The expected number of discrepant
accepted jumps is at most epsilon B. Hence any bounded path test of
modulus at most one has an expectation difference at most 2epsilon B.
The remainder characteristic function in (SAC3.2) therefore has modulus
at most 1/4, uniformly in the incoming state and j. Taking real parts,

    E cos(n_j X_(T,1))
        <=epsilon A_*/8-3epsilon A_*/8
        =-epsilon A_*/4.                              (SAC3.3)

The estimates require no density or moment of the incoming state.
They also hold conditionally on the actual history at s_j: all future
additive noise and proposals are fresh, and the bounds are uniform in
the state supplied by that history.

## SAC4. All later bursts have a summable low-frequency effect

Couple the full cascade after s_j to the one-burst-j reference. They
agree through burst j. During each later burst m>j, give the reference
the constant acceptance threshold 1/2. The expected number of discrepant
accepted jumps there is at most epsilon B, even though the full
acceptance threshold uses its actual evolving state. A discrepancy has
size at most delta_m and occurs at distance at most H_m from T. Hence,
also conditionally on the history at s_j,

    E |X_T^full-X_T^one|<=epsilon B sum_(m>j) H_m delta_m
                       =epsilon B sum_(m>j) n_m^(-1).       (SAC4.1)

No later state dependence amplifies a previous discrepancy: the
reference is scalar after burst j, and all discrepant velocity
increments are counted explicitly. Impose

    n_j sum_(m>j) n_m^(-1)<=A_*/(8B)       for every j.       (SAC4.2)

Then the Lipschitz bound for cosine and (SAC3.3) imply

    E[cos(n_j X_(T,1)) | F_(s_j)]<=-c_* ,
    c_*=epsilon A_*/8>0.                                (SAC4.3)

This is a uniform conditional bias under ONE actual full cascade law.
It does not compare different weak limits or assume a factorization
of their terminal laws.

## SAC5. A common null carrier from adapted near-terminal probes

Make the sequence still sparser so that

    n_j K H_(j+1)<=2^(-j^2).                             (SAC5.1)

All requirements are compatible: at each step choose the next integer
arbitrarily large, with a fixed sufficiently large ratio ensuring
(SAC4.2), and the additional finite constraints (SAC3.1), temporal
separation, and (SAC5.1). A geometric upper bound on the future inverse
frequencies verifies (SAC4.2) simultaneously at every index.

Start at any one deterministic time s<T and phase. Discard finitely
many indices until s_j>s. For beta in (0,min(1,sigma)), the construction
has E sup_(s<=t<=T)|V_t|^beta<infinity. One can see this directly:
the additive small-jump part has bounded quadratic variation, its
large-jump part has finite beta moment by the stable upper bound, and
the residual proposals have finite expected total variation as in SAC2.

Set Y_j=cos(n_j X_(T,1)) and Z_j=cos(n_j X_(s_(j+1),1)). Then

    E|Y_j-Z_j|
      <=C_beta (n_j K H_(j+1))^beta
                         E sup_(s<=t<=T)|V_t|^beta.

These expectations are summable. Thus both sum_j|Y_j-Z_j| and
sum_j E[|Y_j-Z_j| | F_(s_j)] are finite almost surely. By (SAC4.3),

    E[Z_j | F_(s_j)]<=-c_*+e_j,   sum_j e_j<infinity a.s.

The bounded variables

    D_j=Z_j-E[Z_j | F_(s_j)]

are martingale differences for the filtration F_(s_j): Z_j is
F_(s_(j+1))-measurable. Their averages tend to zero almost surely.
For example, the martingale series sum_j D_j/j converges by its
summable second moments, and summation by parts gives the assertion.
Consequently

    limsup_(N->infinity) N^(-1) sum_(j=1)^N cos(n_j X_(T,1))
                                  <=-c_*  almost surely.     (SAC5.2)

Define the periodic Borel set

    A={y in R: limsup_(m->infinity)
          2^(-m) sum_(j=1)^(2^m) cos(n_j y)<=-c_*/2}.

The n_j are distinct positive integers. On [0,2pi], orthogonality
gives the normalized L2 squared norm of the displayed dyadic average
as 1/(2*2^m). The sum over m is finite, so these averages tend to zero
Lebesgue-almost everywhere. Therefore A is Lebesgue-null, while
(SAC5.2) gives P(X_(T,1) in A)=1. Put A_T=A x R^(d-1).

The construction of A used no starting time or phase. The proof applies
to each deterministic earlier start after a finite discarded prefix.
The recursively constructed transition laws are measurable in their
initial state; integrating them proves the same common-carrier claim
for arbitrary initial probabilities, with no moment assumption on
those probabilities.

## SAC6. Strict preterminal equivalence and the exact limitation

On any [s,t] with t<T, only finitely many perturbed shells are active.
Their union has finite Levy intensity, and k/a0 is bounded above and
away from zero. The finite-point-process likelihood comparing the two
acceptance rates is strictly positive and finite in both directions:
it is the exponential compensator times the finite product of the
positive jump-intensity ratios. The bounded finite rates make this
likelihood a true martingale in both directions. Thus the actual and
scalar path laws are equivalent on this strict preterminal interval,
preserving any prescribed common initial law.

At positive scalar kinetic age, the phase characteristic exponent is

    a0 c_(d,sigma) integral_0^(t-s) |eta+r xi|^sigma dr.

It is a strictly positive continuous homogeneous function on the
frequency unit sphere, hence bounds a positive multiple of
|(xi,eta)|^sigma below. The scalar phase law therefore has a density;
convolution permits arbitrary initial laws. Equivalence transfers
absolute continuity to the actual phase law at every s<t<T. Fubini
gives the preterminal occupation statement. The single terminal time
has zero occupation measure.

The global logarithmic square budget (SAC1.1) is stronger than the
sliding-window bound in ERH's inherited pure-endpoint example. Thus
even arbitrarily small such row budgets do not force spatial endpoint
absolute continuity. This is compatible with all established proper-
class classical Holder estimates and occupation rigidity theorems.

All starting states here share the SAME terminal null carrier. No
disjoint tag carriers are produced, and no immutable spatial label,
ancient sharp field, two-anchor structure, or actual independent-pair
meeting-time counterexample is claimed. The target's all-time mixed
current and graph/trace obligations remain separate.
