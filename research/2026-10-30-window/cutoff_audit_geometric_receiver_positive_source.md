# Independent audit of geometric receiver weights

Date: 2026-10-30. Reviewer: /root/fixed_cutoff.
Reviewed source: `scalar_geometric_receiver_positive_source.md` (GRS),
exact blob `a875de766c2b54cf2ec9c53c52ba01395f8d87fc`.
Result: NO_GAP_FOUND in the stated same-law auxiliary construction,
conditional on the explicitly cited NCF/SSN actual-law and optional
field budgets. No new communication or limiting common-row theorem
is included in this audit.

## GAR1. The receiver and weighted product formula

For v' in the fixed receiving ball,
|v'-v|<=C sqrt(1+|v|^2). The global lower stable density therefore
dominates q h(v)r_rec(v') for a sufficiently small fixed q. This
defines a literal finite thinning of original jumps; its bounded
rate is qh(v)<=q. It is not a new path law.

At a selected point W=2^(-N) changes from W_pre to W_pre/2. Relative
to the usual W_pre times physical jump increment, the product W phi
has the additional increment

    -(W_pre/2) phi(t,X_t,V_t),

evaluated at the received velocity. Compensation gives the negative
receiving source in the W-weighted equation, and subtraction from the
unweighted equation gives the positive source in beta=rho-rho^W.
The initial data agree because N_0=0. The common deterministic
prelimit phase row is exactly what licenses the same operator in
both equations before taking alpha to zero.

## GAR2. Count-free stopping and future estimates

For every j, the nonnegative stopped deficit at tau_j on {tau_j<=T}
is bounded in expectation by the optional estimate at tau_j wedge T.
The coefficients 2^(-(j-1)) are deterministic and sum to two. Thus
the infinite weighted receiver sum has the claimed O(alpha) bound
without conditioning on a rare count event or multiplying by N_T.

The identity

    sum_(tau_j<=t) W_(tau_j-)/2=1-W_t

is pathwise. Tonelli pays all nonnegative future occupation rates,
and the same argument pays the continuous source-variation measure.
For a future jump variation or quadratic variation, excluding the
birth jump uses 1-W_(t-) instead of 1-W_t, still bounded by one;
the receiving deficit is separately paid. No normalized bound for
each conditional future is required or inferred.

The confined path submeasure in GRS3 is used only for domination and
positive mass. The source correctly warns that conditioning on that
future event does not preserve actual characteristics.

## GAR3. The source-prior classifier and passage of its bit

Binary linearity gives
int r_rec |B-i|=|int r_rec B-i| for i=0,1. The common receiving mean
therefore inherits both the source deficit and the same sharp spatial
modulus. With epsilon=alpha s/[16(1+sigma)] and alpha s<=1+sigma,
the proper low/high level sets are separated by at least
exp(-C-s/4). At noise radius exp(-s), a first Gaussian moment gives
the stated exp(-3s/4) tail. The wrong-level mass is O(1/s). The
source total mass has a uniform positive lower bound before any
normalization, so no hidden small denominator occurs.

At a fixed positive noise radius, the marked path/control limit
retains the bounded weight W_t h(V_t) at almost every time. Gaussian
translation continuity and convergence of total weighted masses give
the stated L1 convergence of smoothed tagged priors. Fixed s first,
then s to infinity, yields a spatial bit for the limiting source.
Since both W_t and h(V_t) are strictly positive at every finite
count/state, its tagged spatial null sets agree with those of the
full original occupation. This is a qualitative equivalence, not
an unproved transfer of the uniform 1/s rate.

## GAR4. Marked-limit bookkeeping and the preserved caveat

For a compact smooth test psi(n,z), the marked generator may be
written exactly as

    G_full[psi(n,.)](z)
      +int J_z(dv')[psi(n+1,x,v')-psi(n,x,v')].

The extra finite term is a continuous phase operator on such tests.
This formulation retains the original full even generator and its
truncation convention. The residual obtained by subtracting the
receiving channel is generally not even; treating it independently
as a zero-drift even law would be wrong. GRS does not make that
replacement.

Finally, a common deterministic prelimit row does not imply that
the limiting conditional row is the same under the W and 1-W
weights. GRS7 explicitly retains the marked control or actual
conditional futures until that product is identified. That caveat
is necessary and has not been weakened by the positive-source
identity. The unresolved original-law analytic obligation remains
exactly as stated in GRS7.

## GAR5. Review of the added GRS8--11

The additions were independently reconstructed at final source blob
`9ee7b331758372578ba86a324288350bd8b23164`. Result: NO_GAP_FOUND in
their stated scopes. One wording issue was corrected during review:
the OU variant of GRS9 must also stop the position in a compact set
to bound V-kappa X. The ordinary X'=V statement required no repair.

GRS8's squared receiving budget uses a subprobability sum with the
deterministic coefficients a_j=2^(-j), so Jensen and the stopped
square deficit give O(alpha). Compensation adds a martingale whose
bracket is paid by the same squared receiving sum. The positive
compensator L2 inequality and NCF's source L2 budget give the stated
continuous BV version. The born future source is pathwise bounded
by the original total source variation, including its square.

GRS9's current retains f(V_birth) as a frozen birth label. Before
its velocity exit, the current is bounded; the geometric sum pays
its unnormalized occupation, and its divergence consists of the
birth and stopped endpoint measures. Right continuity at a birth
strictly inside the receiving ball gives positive exit age, so
dominated convergence proves the vector-valued receiving trace.
Neither the 1/epsilon density bound nor divergence bound is uniform
as epsilon decreases to zero. The colored source errors alpha/epsilon
and sqrt(alpha)/epsilon are distinct from that uncolored debit.

GRS10 first retains a bounded PAST count at the subinterval start,
then uses conditional Poisson domination for FUTURE count increments.
Intersecting this future count event with UTM's good flight by a
union bound preserves positive probability without independence.
The resulting lower density erases time exactly as stated.

GRS11's Gaussian polynomial-weight bound dominates the global
receiver by the stable lower kernel. For independently marked
jumps of one fixed actual law, every actual nonzero jump has a
strictly positive marking probability. The stable lower bound
rules out a jump-free positive interval. Conditional independence
of the marking uniforms gives the displayed product, whose value
is strictly below one. Thus beta and rho have the same phase null
sets for positive times. The source appropriately refuses to pass
that equivalence through weak convergence without retaining the
marking representation or a separate visible-jump argument.

These additions strengthen same-law source bookkeeping, its square
budget, and qualitative phase equivalence. They still supply no
uniform recent-age compression estimate or singular-base tangent
trace, which are the precise missing inferences relevant here.
