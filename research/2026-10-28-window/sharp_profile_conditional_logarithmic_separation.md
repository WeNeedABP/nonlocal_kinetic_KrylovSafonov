# Conditional logarithmic separation retained by a sharp failure family

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: auxiliary extension and conditional-budget derivation; independent
reconstruction requested.
This retains information from the finite-alpha profile that is stronger
than merely recording the limiting Borel spatial label. It does not
close the crossing-time trace or the unrestricted Holder target.

Inputs read in full: LSP, `limiting_spatial_label_partition_20261027a.md`,
PCR, `label_rigidity_conditional_parent_renewal.md`, STE,
`sharp_temporal_extension_of_same_time_profiles_20261027a.md`, and LNM,
`logarithmic_near_meeting_budget_20261027a.md`, frozen
`984b9a4fe173fcb33546a62e9c9fc709963c1ac1` (fetched from the repository).
LNM already proves the finite-alpha logarithmic budget for EVERY
same-time subcoupling and its fixed-mass transport consequence. SCL1
below is an application of that inherited argument, not a new logarithmic
mechanism. The additional items are its global weighted formulation on
the LSP limit, the explicit conditional supermartingale budget, and the
uniform phase-path consequence. In particular,
the one fixed globally positive testing channel and the one common
absolute-velocity receiver mean below are exactly those of LSP2.

## SCL1. The receiver defect pays every same-time spatial subcoupling

Write p=1+sigma, a=alpha_n, and work on the actual residual law Q_n of
LSP. Its unchanged initial binary label is I, its clipped deterministic
sharp field is b_a(t,x,v), and

    m_a(t,x)=|B_1|^(-1) int_(B_1) b_a(t,x,u) du.

Use the bounded continuous weight

    W(v)=(1+|v|)^(-d-sigma).

Because J(u-v)>=c W(v) for |u|<=1, the discounted receiver identity
in LSP2 gives directly, without optimizing a velocity cutoff,

    E_Q int_0^T W(V_t)|m_a(t,X_t)-I| dt <= C a.       (SCL1.1)

The two defects at a spatial point are
delta_0=m_a and delta_1=1-m_a. Sharpness gives, for |x-y|<1,

    1-delta_0(t,x)-delta_1(t,y)
       <= exp(C_1 a) |x-y|^(a/p).

Put L(x,y)=log_+(1/|x-y|), taking L(x,x)=infinity, and

    F_a(L)=(1-exp(-a L/p))/a,   F_a(infinity)=1/a.

For a in a fixed bounded interval the preceding inequality implies

    F_a(L(x,y)) <= C + [delta_0(t,x)+delta_1(t,y)]/a.  (SCL1.2)

For |x-y|>=1 the left side is zero, so the same statement holds there.
The constant comes from (exp(C_1 a)-1)/a, which stays bounded.

Define the unnormalized weighted tagged spatial occupations

    nu_(a,i)(dt,dx)=E_Q[1_(I=i) W(V_t) delta_(X_t)(dx)]dt.

A same-time subcoupling is any nonnegative measure gamma_a(dt,dx,dy)
whose (t,x) marginal is at most nu_(a,0) and whose (t,y) marginal is at
most nu_(a,1). The two marginals necessarily have the same time marginal,
but need not exhaust either tagged occupation. Integrating SCL1.2 and
using SCL1.1 gives

    int F_a(L(x,y)) dgamma_a <= C.                    (SCL1.3)

This is uniform over ALL such subcouplings, including couplings chosen
after examining the two measures. It is stronger than a bound for the
independent opposite-tag pair alone. No independence or Markov property
is used. Restricting velocities to a fixed bounded set gives the analogous
unweighted subcoupling statement with a constant depending on that set.

## SCL2. Passage to the actual limiting law

Let Q be the LSP tagged path limit, and define

    nu_i(dt,dx)=E_Q[1_(I=i) W(V_t) delta_(X_t)(dx)]dt.

At every deterministic time the velocity law has no fixed jump: this
follows from its absolutely continuous jump compensator and absence of
a continuous discontinuity. Therefore tagged state convergence holds at
each fixed time, and the weighted spatial marginals converge weakly
there. This is the additional time-sensitive input used below; arbitrary
weak convergence of time-integrated occupations would not suffice.

Every same-time subcoupling gamma of nu_0,nu_1 can be approximated weakly
by same-time subcouplings gamma_a of nu_(a,0),nu_(a,1). Here is an explicit
way to justify this familiar coupling lift while retaining time. First
restrict x,y to a compact set and divide it into finitely many small cells
whose boundaries have zero integrated mass for both limiting occupations.
For almost every t the tagged cell masses converge, and their convergence
is in L1(dt) by boundedness. The restriction of gamma gives a finite
nonnegative matrix g_kl(t) with row and column sums bounded by these
limiting cell masses. Multiply each entry by the minimum of one and
the corresponding prelimit-to-limit row and column mass ratios; zero
rows or columns carry no entry. The resulting matrix has admissible
prelimit row and column sums and converges almost everywhere to g_kl.
Inside each pair of cells use the product of the normalized prelimit
restricted marginals with this matrix mass. Refine the cells and exhaust
space by a diagonal choice. Continuous test functions and their uniform
continuity on compact sets prove the desired weak convergence. This
construction does not smooth or erase physical time.

For fixed N, the bounded function min(L,N) is continuous in (x,y),
including at x=y with value N. Moreover F_a(min(L,N)) converges
uniformly to min(L,N)/p as a decreases to zero. Since F_a is increasing,
SCL1.3 bounds its integral against gamma_a. Passing to the limit, then
letting N increase, proves

    sup_gamma int log_+(1/|x-y|) dgamma <= C,           (SCL2.1)

where the supremum is over all same-time subcouplings of the actual
weighted limiting tagged occupations. In particular no such subcoupling
can charge the spatial diagonal. The latter fact was already implied by
the Borel label; the finite uniform logarithmic cost is extra information.

## SCL3. An exact conditional future budget before the alpha limit

The conditional version uses the LIVE defect, not an unjustified
semimartingale formula for the receiver mean m_a(t,X_t). Let

    D_t=|b_a(t,Z_t)-I|,
    A_t=int J(w)|b_a(t,X_t,V_t+w)-I|dw.

Under the residual law, the finite-channel removal identity is

    dD_t=dM_t+dB_t^I + (q D_t-A_t)dt,
    B^I=(1-2I)B,   q=int J.

Here B is the original live continuous finite-variation source under
the residual law, with E TV(B)<=C a. Define

    S_t=exp(-qt)D_t
          + E[int_(t,T] exp(-qu) d|B|_u | F_t].        (SCL3.1)

An adapted cadlag version exists from the martingale representation of
the conditional remaining variation. Subtracting its compensating
variation from the discounted defect equation shows that S is a
nonnegative supermartingale and, for every bounded stopping time tau,

    E[int_tau^T exp(-qu) A_u du | F_tau] <= S_tau,
    E S_tau <= E S_0 <= C a.                          (SCL3.2)

Indeed its drift is exp(-qt)(dB^I-d|B|)-exp(-qt)A_tdt,
which is a nonpositive measure. All terms are integrable; localization
followed by the nonnegative-supermartingale limit justifies optional
sampling. Also exp(-qt)D_t<=S_t.

Fix now a DETERMINISTIC restart time s and two conditional pasts with
respective tags zero and one. Let nu_i^(s,omega_i) be their conditional
future W-weighted spatial occupation on (s,T). Since A>=c W delta_I,
SCL3.2 yields

    int delta_i dnu_i^(s,omega_i) <= C S_s(omega_i).

For every same-time subcoupling gamma of these two conditional future
measures, the same pointwise sharpness inequality therefore gives

    int F_a(L(x,y)) dgamma
       <= C + C [S_s(omega_0)+S_s(omega_1)]/a.          (SCL3.3)

Conditional path measures exist on the canonical Polish path space;
the assertion holds outside the conditional-budget exceptional set.
It is a pointwise assertion for every subcoupling of those conditional
measures, so no measurable selection of an optimizer is needed.

The random conditional cost S_s/a has a uniform first-moment bound.
It is NOT bounded uniformly over all histories or rare F_s events.
For a positive event E in F_s its conditional mean is paid exactly by
E[1_E S_s]/(a P(E)). No bound independent of this denominator has been
proved. Nor is a conditional limiting theorem asserted without retaining
and compactifying these extra random budgets.

## SCL4. A uniform pathwise phase-separation consequence

The same live supermartingale gives one further precise consequence.
Take any coupling of the two tagged Q_n path laws; no coadaptedness of
that coupling is required. The marginal maximal inequalities give

    P(max_t D_t^i > a R) <= C/R,   i=0,1.             (SCL4.1)

The sharp same-time PHASE modulus implies that if
rho(Z_t^0,Z_t^1)<exp(-R), where
rho=|v-v'|+|x-x'|^(1/p), then

    D_t^0+D_t^1 >= 1-exp(C_1 a-a R).

For R larger than a structural constant and aR<=1, the right side is
at least c aR. The union bound and SCL4.1 thus give, uniformly over
all path couplings,

    P(inf_(0<=t<=T) rho(Z_t^0,Z_t^1)<exp(-R)) <= C/R. (SCL4.2)

The constants absorb conditioning on the tags, whose masses stay
bounded below. In the limiting tagged laws the corresponding statement
holds for the infimum over rational times and the fixed terminal time.
To see this, lift any limiting path coupling to convergent prelimit
couplings in the product of the two Skorokhod path spaces. Each finite
set of deterministic evaluations is a continuity set almost surely,
because neither marginal has a deterministic jump. Apply SCL4.2 to
that finite set and then exhaust the rational times. Right continuity
shows that a simultaneous phase intersection anywhere before T forces
zero rational-time infimum; the terminal time was included separately.
Thus opposite-tag limiting paths have no phase intersection under any
coupling with the prescribed marginal path laws.

This is a phase statement. It does not prohibit transverse spatial
crossings with different velocities, and it must not be silently
replaced by a statement about inf_t |X_t^0-X_t^1|.

## SCL5. Exact remaining trace problem

The receiver estimate controls delta_i(t,X_t) against dt times actual
occupation, and SCL3 controls its future conditional integral. The live
defect D has a supermartingale structure; the spatial receiver mean
does not inherit that structure merely by averaging over absolute
receiving velocities. In particular none of the displayed inequalities
licenses evaluating the spatial defect at a pair-crossing time or
against a singular crossing current.

The new usable inputs are the uniform same-time logarithmic transport
cost SCL2.1 and the conditional random budget SCL3.3. To obtain an actual
rank trace from them one would still need either a stable-law estimate
making the relevant crossing current absolutely continuous with a
controlled density relative to these weighted occupations, or a direct
argument that transports the conditional cost through a selected-jump
restart without losing its bound on rare histories. No such estimate
is established here. The source does not claim that generic pair
Frostman regularity, finite Rice mass, or the qualitative spatial label
alone pays this missing trace.
