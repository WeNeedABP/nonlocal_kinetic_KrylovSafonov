# Exact fixed finite-probe scalarization at sharp cost

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: new auxiliary theorem with complete reconstruction, subject to
independent audit. It resolves the finite-family coercivity obligation
in GVR/GCV. Constants depend on the FIXED probe family; no countable
scalar closure or unrestricted Holder theorem is claimed.

Inputs checked: corrected TRC
`geometry_tagged_raw_curvature_and_scalar_corrector.md`, blob
`afc999334f3c6f3c8ddb0922259e0e5ea9697632`; corrected GCV
`geometry_global_raw_curvature_value.md`, blob
`2af01da0698f0d405546c9bdc257bca86d396ebb`; corrected GVR
`geometry_global_receiver_value_and_scalar_duality.md`, blob
`47a4b69e4e73565da690647cb5b64b4820355a8b`. U_alpha is the CONTINUOUS
sharp profile. Every use of its source below is an ACTUAL enriched
semimartingale decomposition, not a classical profile equation.

## FPS1. Statement, normalization and null directions

Fix a physical horizon T>0. The prescribed initial joint laws mu_alpha
of (I,X0,V0) have the inherited uniform beta moment and both tag masses
at least p_*>0. Let P_alpha^b be TRC's full actual baseline, with even
row in [l,L]=[lambda/2,Lambda+lambda/2] and enriched GCV cost

    C_alpha(P_alpha^b)<=C_b alpha.

Fix finitely many smooth compact phase-time probes phi_j, with a tag
i_j in {0,1} for each. Smoothness is on a neighborhood of [0,T] and
the phase support is compact. Fix the scalar multiplier
m=(lambda+Lambda)/2, strictly inside [l,L]. Define

    B_j=2||phi_j||_infinity+T||A_m phi_j||_infinity,
    F_j=1_(I=i_j)[phi_j(T,Z_T)-phi_j(0,Z0)
                         -integral_0^T A_m phi_j(t,Z_t)dt]/B_j,
    R_j(P)=E_P F_j.                                      (FPS1)

Remove zero probes. Thus B_j>0 and |F_j|<=1. For every actual row q,
the smooth-test martingale problem gives the exact identity

    R_j(P)=(1/2)E_P integral_0^T integral
                  (q-m)1_(I=i_j)D_w phi_j/B_j nu(dw)dt.  (FPS2)

Within each tag, quotient out linear dependencies among phi_j/B_j
as functions on (0,T) times phase space. A dependence yields an
identically zero residual combination for EVERY actual row by FPS2,
so proving the theorem on a basis proves it for the original family.
Write n for the dimension of this independent tagged family.

Then there is a constant C_family<infinity, independent of alpha,
and an actual ENRICHED law Q_alpha with the SAME prescribed initial
joint law, structural row interval [l,L], and

    R_j(Q_alpha)=0 for all j,
    C_alpha(Q_alpha)<=C_family alpha.                    (FPS3)

In particular Q_alpha retains GCV's raw curvature, source L1/L2,
unclipped jump energy, optional deficits and original-field spatial
readability after passage to a subsequence.

More strongly, a fixed-radius ball around zero in this finite residual
space is attained by convex mixtures of finitely many actual enriched
laws, all with cost at most C_family alpha. This proves a uniformly
bounded dual maximizer for THIS fixed family.

## FPS2. Scalar kinetic transition lower bounds on compacts

We need only an absolutely continuous component bounded below, not a
global density theorem. For the scalar kinetic process, split its
Levy measure m nu into a fixed globally positive even finite density
J(w)dw and the nonnegative remainder. The two resulting Poisson/Lévy
noises are independent. On a fixed t in [tau,T], require exactly two
J jumps, with times r1 in [t/8,t/4] and r2 in [3t/4,7t/8]. Their
contribution to (X_t,V_t), conditional on the remainder, is

    ((t-r1)w1+(t-r2)w2, w1+w2).

The determinant of this linear map is |r2-r1|^d. The jump density
J is strictly positive on every compact. If the initial point and
target phase point range over fixed compacts, and the remainder's
kinetic increment is in a sufficiently large compact, the solved
w1,w2 remain in a fixed compact, uniformly in t in [tau,T]. The
remainder's structural beta moment gives probability at least one
half of that compact, uniformly in t. Integrating the displayed time
windows therefore proves

    P_m(Z_t in dz | Z0=z0) >=c_(K0,K,tau,T) 1_K(z)dz    (FPS4)

for z0 in K0, with a strictly positive constant. The same proof holds
with the reflected transport sign.

The initial moment and positive tag masses give a compact K0 with
mu_alpha(I=i,Z0 in K0)>=p_*/2 for each i, uniformly in alpha. Thus
the tagged scalar occupation measures dominate dt dz uniformly on
every fixed compact phase set and time strip [tau,T].

## FPS3. A uniformly nondegenerate finite scalar Gram matrix

Fix once a bounded open even annulus E0, for example 1<|w|<2. Put

    f_j(t,z,i,w)=1_(i=i_j)D_w phi_j(t,z)/B_j,
    G_alpha(j,k)=(1/2)E_(m,mu_alpha)
                           integral_0^T integral_E0 f_j f_k nu dt.

This is block diagonal by tag. Its smallest eigenvalue on the chosen
independent family is uniformly positive:

    G_alpha >=g_* Id,  g_*>0 independent of alpha.       (FPS5)

Here is the null-direction check. The f_j have compact phase support
uniformly in w in E0. If a tagged linear combination has zero squared
Lebesgue integral over (0,T), all phase points and E0, continuity
implies D_w psi_i(t,x,v)=0 for every w in E0 and every v, at every
interior time and x. Fix one nonzero w. Along the line v+n w the
sequence psi_i(t,x,v+n w) has zero discrete second difference, hence
is affine in n. Boundedness and compact velocity support force it
to be zero. Thus psi_i=0, the excluded dependence.

The finite-dimensional Lebesgue Gram form is consequently positive
definite. Restricting time to [tau,T] retains that property for some
sufficiently small fixed tau>0: its matrices converge in norm to the
full-time matrix as tau decreases to zero. Apply FPS4 on the compact
support to obtain the uniform lower bound FPS5. This handles probes
which are time dependent or nonzero at the initial time; no pointwise
initial density is required.

## FPS4. Fixed scalar perturbations surround zero in residual space

For a small vector c define the tag-dependent state row

    q^c(t,z,i,w)=m+1_E0(w)sum_k c_k f_k(t,z,i,w).          (FPS6)

Choose a fixed small ball of c values so these rows stay in [l,L].
They are even, globally Lipschitz in phase, and coincide with the
scalar row outside E0. Their actual laws from mu_alpha exist and are
unique: run the scalar process with E0 removed and interlace the
finite-rate E0 proposals with state-dependent acceptance. A common
dominating rate is finite. Uniqueness also follows from the bounded
finite-jump perturbation/Duhamel series: successive terms have norms
bounded by (C T)^k/k!, so the one-time transition equation is unique;
conditional versions give uniqueness of the martingale problem.
This construction is Feller in its initial state and parameters.

By FPS2 their residual vector satisfies the EXACT relation

    R_alpha(c)=G_alpha(c)c,
    G_alpha(c)_(jk)=(1/2)E_(q^c,mu_alpha)
                               integral_0^T integral_E0 f_j f_k nu dt.

Couple q^c and the scalar row using the same outside-E0 noise and
the same finite dominating E0 proposals. Until the first different
acceptance their paths agree; its probability is at most C|c|, with
constants independent of the initial law. Since the integrated Gram
entries are bounded, this proves

    ||G_alpha(c)-G_alpha||<=C_family |c|.                (FPS7)

Use the 2n FIXED target rows q^(+j)=q^(epsilon e_j) and
q^(-j)=q^(-epsilon e_j), for a sufficiently small fixed epsilon>0.
Their residual vertices are

    R_alpha^(+j)= epsilon G_alpha e_j+O_family(epsilon^2),
    R_alpha^(-j)=-epsilon G_alpha e_j+O_family(epsilon^2),

uniformly in alpha. The convex hull of the unperturbed vertices
contains the Euclidean ball of radius epsilon g_*/sqrt(n).
Take epsilon small enough that all displayed errors are at most one
quarter of that radius. Then the actual target residual vertices
surround a ball B(0,r), with r>0 fixed independently of alpha. The
same 2n coefficient fields q^(+/-j) work for every alpha; only their
initial laws vary.

## FPS5. Uniform annular approximation from the TRC baseline

Let E(delta,R)={delta<|w|<R} contain E0. On the actual TRC reference
space change its row to one target q^a on E(delta,R), leaving the
reference row outside. The finite positive likelihood has expectation
one, conditionally on the initial sigma field. This gives an actual
law P_alpha^(a,delta,R) from the SAME initial joint law. It need not
yet have finite enriched cost, since this likelihood is not bounded.

For each fixed target, as delta decreases to zero and R increases to
infinity, its residuals converge to those of the target law UNIFORMLY
over alpha. There are two useful verifications.

First, the smooth generator discrepancy outside E(delta,R) is at
most C_phi(delta^(2-sigma)+R^(-sigma)), uniformly in state, history
and alpha. The uniform initial moment and structural row bounds give
path tightness. Any sequence violating uniform residual convergence
has a subsequence of initial laws converging weakly. Every corresponding
path limit solves the fixed target martingale problem, whose uniqueness
was proved in FPS4. Its Feller dependence on initial data identifies
the same target limit. The bounded endpoint/integrated payoffs FPS1
pass because there are no fixed-time jumps. This is a contradiction.

Second, a quantitative coupling is available. On E(delta,R) outside
E0 the changed law has the deterministic scalar compensator. Use
these jumps in both processes. On E0 augment the changed process to
a common constant-rate proposal measure: assign actual jumps uniform
acceptance coordinates below q^a/L, and add rejected proposals above
that threshold. The total predictable compensator is deterministic,
so its exponential formula identifies a Poisson proposal measure.
Jointly with the other deterministic mark channels these are the
usual independent Poisson components. Attach an independent scalar
small-jump noise to the target. Its large jumps outside R can also
be supplied independently. This construction preserves the given
changed law; it does not presume its small future noise is independent
of the common proposals.

Before the first differing E0 acceptance or a jump larger than R,
the path difference is just the difference of two small-jump
martingales and its transport integral. The shared even-row upper
bound and Doob's inequality give

    E sup|Delta V|+E sup|Delta X|<=C_T delta^(1-sigma/2)

up to that comparison stop. The target's E0 acceptance rate is
globally Lipschitz in phase, so the probability of a differing E0
acceptance is at most C_T Lip(q^a) delta^(1-sigma/2). The probability
of a large jump in either process is at most C_T R^(-sigma).

The payoff F_j is Lipschitz in the uniform phase-path metric, with
constant bounded by

    L_j=[Lip(phi_j)+T Lip(A_m phi_j)]/B_j;

the initial term cancels in this coupling. These constants are finite
for smooth compact probes. Therefore, with a finite family constant D,

    |R(P_alpha^(a,delta,R))-R(target_alpha^a)|
       <=D[delta^(1-sigma/2)+R^(-sigma)]                 (FPS8)

in Euclidean norm, uniformly in alpha and over the 2n targets.
Only fixed-probe derivative norms enter D. The qualitative first
argument suffices for the theorem if this explicit coupling is not used.

Choose fixed delta,R so the error is at most r/4. This choice is
independent of alpha, despite arbitrary microscopic behavior of U_alpha.

## FPS6. Stop the likelihood, preserving both approximation and sharp cost

Fix the annulus just chosen. Let Z_t be the likelihood on the TRC
reference space for one of the unstopped target changes, and let Q
denote that changed law. Ratios of old and new intensities on this
finite annulus are bounded above/below by structural constants. In
particular

    E_reference Z_T^2 <=exp(C_str T nu(E))=:H_E.           (FPS9)

This follows directly by applying the jump product rule to Z^2:
its drift is Z^2 int_E(q_new-q_old)^2/q_old nu, bounded by
C_str nu(E) Z^2. The estimate is uniform in alpha, the reference
history and the initial law.

Stop the likelihood at its first exit tau_B from [B^(-1),B], B>1,
and use the reference row after that exit. Its density Z_(T wedge
tau_B) remains between (rho B)^(-1) and rho B, where rho is a
structural one-jump likelihood-ratio bound. The stopped law Q^B is
actual, equivalent to the reference, and has the same initial law.

On the upper exit event, optional sampling of the original likelihood
and its square gives

    Q(upper exit)<=H_E/B.

On the lower exit event, Z_tau<=B^(-1), so Q(lower exit)<=B^(-1).
Here Q(event)=E_reference[Z_tau 1_event] for the stopped event, by
the likelihood's martingale property. Thus

    Q(tau_B<=T)<=(H_E+1)/B.                              (FPS10)

The two path densities agree on no exit, and the exit has the same
probability under Q and Q^B. For any |F|<=1,

    |E_Q F-E_(Q^B)F|<=2(H_E+1)/B.                       (FPS11)

Choose a fixed B large enough that the vector residual error is at
most r/4. This is again uniform in alpha.

Now use the ENRICHED decomposition, not an arbitrary-law profile Ito
formula. The stopped finite-annulus change transforms the actual
source to

    S_new=S_ref+(1/2)integral_0^(. wedge tau_B) integral_E
                                      (q^a-q_ref)D_w U_alpha nu dt.

Hence TV(S_new)<=TV(S_ref)+C_str K_alpha. Bounded density by rho B
and the GCV source/curvature cost imply

    C_alpha(Q_alpha^(a,B))<=C_str rho B C_b alpha.        (FPS12)

The new martingale is square-integrable by the same range and source
L2 argument as GCV. Its possible continuous part is retained. Thus
every stopped vertex law belongs to the enriched class and has sharp
cost with ONE fixed family constant.

## FPS7. Finite mixing gives exact zero and dual coercivity

The target residual vertices surrounded B(0,r). FPS8 and FPS11
move each by at most r/2. Their stopped residual vertices therefore
surround B(0,r/2): every supporting unit functional still has maximum
at least r/2 and minimum at most -r/2. By finite-dimensional convex
separation, zero belongs to their convex hull.

Choose the resulting finite weights, allowed to depend on alpha,
and mix these ACTUAL laws with an initial independent coin. Each
component has the same prescribed initial tagged phase law. The
mixture is actual and enriched, its residual is exactly zero, and
its cost is bounded by the maximum in FPS12. This proves FPS3.

The same construction realizes the entire ball B(0,r/2) at cost
at most C_family alpha. Consequently the GCV finite dual satisfies

    V_alpha(c)<=alpha[C_family-(r/2)|c|],                (FPS13)

in Euclidean coordinates on the independent probe space. Since
V_alpha(0)>=0 and V_alpha is continuous and concave, its global
maximum is attained in a ball of radius at most 2C_family/r+1,
uniformly in alpha. The bounded-amplitude finite-family obstruction
in GVR/GCV is therefore removed by this additional construction.

## FPS8. Explicit size of the available constants

Uniformity in alpha does not mean uniformity in probe complexity.
Besides structural data and initial moments, constants use n, the
smallest positive Gram eigenvalue g_*, probe normalizations B_j,
and fixed-probe derivative bounds including Lip(A_m phi_j). A lower
Gram eigenvalue cannot be inferred from upper derivative bounds and
linear independence alone: nearly dependent probes are ill-conditioned.

For the quantitative route, choose for example

    delta =c min(1,(r/D)^(1/(1-sigma/2))),
    R =C max(1,(D/r)^(1/sigma)),

also enforcing E0 contained in E(delta,R). Since nu(E)<=C delta^(-sigma),
FPS9--11 permit a barrier of the rough size

    B <=C sqrt(n) r^(-1)
          exp{C_T max(1,(D/r)^(2sigma/(2-sigma)))}.       (FPS14)

One can simply CHOOSE B equal to the right side with sufficiently
large constants; no optimality of this bound is claimed. The cost
bound C_family is proportional to this B up to fixed structural and
baseline factors. These can grow very quickly with finer probes.

## FPS9. Common-baseline equivalence and the still-open countable step

Each stopped vertex density and its finite mixture lie between
(rho B)^(-1) and rho B relative to the SAME P_alpha^b. Along a joint
subsequence their physical path laws therefore retain both measure
inequalities relative to the baseline limit. Thus every FIXED-family
limit is equivalent to that one baseline, with bounded density in
both directions. In particular it shares the baseline's spatial bit
chi and every baseline-good deterministic terminal time.

The constant B depends on the family. Increasing the number/frequency
of probes gives no uniform integrability or entropy bound for the
resulting densities, and equivalence is not weakly closed without
such control. The scalar limit of an escaping family may lose the
readable bit. CSI's self-indexed issue is not resolved merely by
proving every fixed finite family feasible.

The next question is therefore concrete: can one choose a SINGLE
finite smooth tagged family, using the common baseline label, whose
scalar identities contradict that label without an approximation
error measured under a different or increasingly concentrated law?
Alternatively one needs a countable passage with uniformly controlled
density/cost, beyond FPS14. No such passage is asserted here.
