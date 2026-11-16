# Independent audit of the scalar anchor Osgood obstruction

Date: 2026-11-16 UTC. Reviewer: /root/fourier_contrast.

CANDIDATE_VERSION:
research/2026-11-16-evening-continuation/notes/
native_scalar_anchor_weights_cannot_supply_an_osgood_trace_bound.md,
SAO version 2, Git blob 558319b8c7a2717d6a96528aabb255342328ba8a.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
A separate worker reconstructed all displayed identities and the limiting
argument from the frozen note and the relevant LBE/CSL definitions.
The reviewer did not author SAO. During review of version 1 the reviewer
identified that its example w(y)=y^p, 0<p<1, did not satisfy the stated
C1([0,1]) premise. The author explicitly broadened the premise to an
absolutely continuous nondecreasing profile with integrable derivative.
This audit also checks that extension. It is a written mathematical
review, not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked: the fixed-slice observation construction for every admissible
scalar weight, its entropy/anchor-score estimates, approximation by smooth
spatial and shear densities, the true-anchor exit-score identity, the
Osgood integral obstruction, and the additional monotone-hazard optimum.
Not checked or claimed: realization by the full native Bellman system,
any vanishing native-work sequence, a target classical solution, or
failure of the native LBE15 estimate under all of its dynamic premises.

VERDICT: NO_GAP_FOUND within the stated auxiliary-obstruction scope.

ISSUES:
The version-1 power example lay outside its C1 scope. Version 2 repairs
that scope transparently. No remaining material gap was found. In the
hazard subsection, "h is nonincreasing" is naturally read as possessing
a nonincreasing almost-everywhere representative; selecting such a
representative makes the value h(a) in the proof unambiguous up to the
usual left/right choice, which does not affect any integral.

## 1. Entropy and scores reconstructed

Write p=z_0/(z_0+z_1), phi(p)=H(eta+(1-2eta)p)-H(eta). Then

    gamma_0=phi+(1-p)phi',
    gamma_1=phi-p phi',
    gamma_0'=(1-p)phi''<=0,
    gamma_1'=-p phi''>=0.

The endpoint values are
gamma_0(1)=gamma_1(0)=0 and
gamma_0(0)=gamma_1(1)
 =(1-2eta)log((1-eta)/eta)=C_eta.
At p=1/2 both scores equal c_eta=log(2)-H(eta)>0.
Thus every score is between zero and C_eta, and the score of the
minority color is at least c_eta. Euler homogeneity gives
Phi(z)=z_0 gamma_0+z_1 gamma_1. The supporting plane at the color-zero
axis gives Phi(z)<=C_eta z_1. These identities verify both inequalities
in SAO8 without an unclipped logarithm at a pure posterior.

The definitions match LBE2--4 at source
be9aeab9a924aa015c31f7709c6ef603f539b709.

## 2. Convolution geometry and the debit

For mu_0=delta_0, direct substitution of tau=-y gives
g_0=w(1+y) on (-1,0). For mu_1=delta_(1-a), substitution of
tau=1-a-y gives g_1=w(a+y) on (-a,1-a).
Their overlap is exactly (-a,0). With u=y+a,

    g_0=w(1-a+u)>=w(u)=g_1, 0<u<a.

The inequality uses monotonicity and 1-a>=0. Outside this overlap
Phi vanishes. Integrating the entropy inequalities from Section 1
therefore gives c_eta W(a)<=R_eta<=C_eta W(a).

On the overlap K_1=w'(u)>=0 almost everywhere. All other K_i and scores
are nonnegative, so

    A_eta>=c_eta int_0^a w'(u)du=c_eta w(a).

Absolute continuity is exactly what is needed for the last equality.
No boundedness or continuity of w' at zero is needed. Both K kernels
are L1, because int_0^1 w'=w(1)<infinity.

This reconstruction also checks that K is the derivative of the
actual cap profile. It is not a freely chosen death hazard.

## 3. Smooth realization and exit-score identity

The initial two color atoms are separated by 1-a>=1/2. Convolving
them with a compact nonnegative smooth approximate identity of
sufficiently small radius keeps their supports disjoint. The same
convolution acts on g_i and K_i, and their L1 convergence follows
from approximate-identity convergence for the compact L1 kernels.

The perspective entropy has globally bounded coordinate scores on
the positive cone, hence is globally Lipschitz in l1. Thus its integrated
entropy converges. For the cap score, use the explicit decomposition

    |int K_i^eps gamma_i(p^eps)-int K_i gamma_i(p)|
      <=C_eta ||K_i^eps-K_i||_1
        +int K_i |gamma_i(p^eps)-gamma_i(p)|.

At almost every point where g_0+g_1>0 the scores converge. On its zero
set K_0+K_1=0 almost everywhere: in the explicit formulas each K
is supported in the interior of the corresponding g support, where
w is positive. Dominated convergence therefore pays the second term.
This proves SAO10, including for merely AC weights.

For the kernel k(y)=w(1+y)1_(-1,0)(y), distributional differentiation
gives

    Dk=w'(1+y)1_(-1,0)(y)-w(1)delta_0,

since w(0)=0 eliminates the lower boundary. After convolution with
a smooth compact density this is the ordinary identity
partial_y g_i=K_i-l_i, l_i=w(1)mu_i.
All functions are compactly supported and g has L1 derivative.
The Lipschitz perspective chain rule then gives
int sum gamma_i partial_y g_i=0. On the zero cone the derivative of
each nonnegative smooth component is zero almost everywhere; any
score convention there gives the same chain identity. Consequently

    A_eta=sum_i int l_i gamma_i(p_live).

Since the l_i have disjoint spatial supports, their own entropy is
zero. Concavity/homogeneity identifies the right side as the
nonnegative exit-versus-live Bregman defect. This is a true-anchor
identity, not an evaluation at a positive remaining age.

For each fixed a, take the spatial mollification narrow enough to
preserve the lower anchor score and the upper entropy bound up to,
say, a factor two. Since W(a)<=a w(a), the resulting smooth ratio
A_eta/R_eta tends to infinity as a decreases to zero.

Attaching a common compact smooth velocity density multiplies both
colors by the same factor at deterministic e=1, preserving all
integrated scores by homogeneity. Concentration of a smooth shear
density near e=1 yields L1 convergence by continuity of translations
and dilations on these fixed compact L1 kernels. The same score
argument then applies. Disjointness of the true exit spatial supports
is unchanged by shear, because the spatial offset is exactly zero
there. The note correctly retains the nonzero conditional-shear flux
at a nonconstant shear and sends it to zero only in the concentration
limit; it does not assert its exact disappearance.

## 4. The Osgood contradiction

Suppose a nondecreasing continuous Psi with Psi(0)=0 controlled
A_eta by Psi(R_eta) for every smooth realization. The preceding
limits and continuity give the same bound on the atomic observation.
Because R_eta<=C_eta W(a),

    Psi(C_eta W(a))>=A_eta>=c_eta w(a).

Here W is C1 and strictly increasing for a>0 even when w is only AC:
w is continuous and positive there. The exact change of variables
u=C_eta W(a) is legitimate, and gives

    int_0^(C_eta W(a0)) du/Psi(u)
       <=(C_eta/c_eta)int_0^a0 da<infinity.

This contradicts the required divergent Osgood integral. The argument
does not require a power-law asymptotic, differentiability of Psi,
or a monotone hazard. Fixed multiplicative constants in the
hypothetical bound do not alter integrability.

## 5. Sharp scalar optimization and examples

When h=w'/w has a nonincreasing representative, any S in [0,1]
with weighted mass m=W(a) satisfies

    int w'S-int_0^a w'
       =int (h-h(a))(S-1_(0,a))w dy<=0.

The sign is nonpositive separately on each side of a. The integrals
are finite because w' is nonnegative and integrable. Equality is
attained by the indicated initial segment. Therefore the exact
scalar modulus is w(W^(-1)(m)), and its reciprocal integral to W(a0)
equals a0.

For w(y)=y^p, p>0, AC holds and W(a)=a^(p+1)/(p+1), giving the
displayed power. For w(y)=exp(-y^(-b)), extended by zero at the
origin, direct differentiation of a^(b+1)w(a)/b shows its derivative
is asymptotic to w(a), so W(a) has the displayed asymptotic.
Taking logarithms then gives the stated
b m[log(1/m)]^(1+1/b) scalar modulus. This remains non-Osgood.

## 6. Scope and strongest surviving conclusion

The construction is compatible with exact zero own exit entropy,
smooth full-phase color densities, smooth compact shear
approximations, and the actual cap-derived K. Therefore neither
those properties nor the scalar anchor geometry alone can supply
an Osgood payment of the anchor debit.

The example has not been subjected to the original native physical
forward dynamics, source chronology, full-mark Bellman work budget,
or the prescribed vanishing native limits. A conclusion about those
additional constraints would require a separate argument. The note
explicitly retains them as the next mathematical obligation.

The relevant CSL15--21 identities were inspected at source
11ad258fdecac3be69c822fb36ec92fced6251de. They locate the cap score in
the native ledger but are not used to assert that this fixed-slice
example is itself a native solution.
