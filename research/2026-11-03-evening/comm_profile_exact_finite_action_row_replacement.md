# Exact profile-preserving replacement by a pointwise finite-action row

Date: 3 November 2026. Author: `/root/communication`.
Status: written auxiliary proof; independent reconstruction requested.

The exact target is unchanged in `../../launch_message.txt`. This note gives
a coefficient reduction, not a Hölder theorem. Every supplied bounded
classical profile can be represented by a row that is exactly additive below
a positive source-dependent mark radius, while preserving both its collision
operator and its pointwise jump energy. The ellipticity interval is enlarged
once by a fixed amount. There is no uniform lower bound for the radius and no
uniform path-action budget.

The distinction matters for QAR/QAC: pointwise finite quadratic discrepancy
is not the deterministic or Kato path bound used in those theorems. The new
row is constructed from the supplied profile. It does not claim that the
original row itself has finite action, or that its law is unchanged.

## PFRR1. A finite-dimensional response lemma

Let `(W,nu)` be a sigma-finite measure space, with measurable sets `E_n`
increasing to W, each of finite nu measure. Let

    G:W -> R^m,                  G in L1(nu) intersect L2(nu),
    d = integral q0(w)G(w)nu(dw), |q0| <= c,

where `0<=c<a<infinity`. Then there exist a finite index n and a measurable
q supported in E_n such that

    |q|<=a,       integral qG dnu=d,       integral q^2 dnu<infinity.  (1)

If all input data depend jointly measurably on a parameter z, q and n can
be chosen jointly measurably in z, in the same input sigma-algebra. For Borel
input data on standard Borel spaces the output is Borel. If W has a measure-preserving
involution and G,q0,E_n are invariant, q can be chosen invariant too.

Here and below all vector integrals are ordinary absolutely convergent
integrals. No principal value or distributional response is hidden in (1).

### Proof of existence of one cutoff

Let E be the linear span of the essential range of G; directions in E^
perp annihilate both G and d. If E={0}, set q=0 and n=1. Otherwise

    N(zeta)=integral |zeta.G|dnu

is a norm on E. Its minimum m0 on the Euclidean unit sphere of E is
strictly positive, by finite-dimensional compactness and the inequality
`|N(zeta)-N(xi)|<=|zeta-xi| integral|G|dnu`.

Fix `a'` strictly between c and a. The same bound and monotone convergence
give, uniformly over this unit sphere,

    N_n(zeta)=integral_(E_n)|zeta.G|dnu -> N(zeta).

Consequently, for all sufficiently large n,

    |zeta.d|<=c N(zeta)<=a' N_n(zeta)     for every zeta in R^m.  (2)

Indeed the missing integral is at most `integral_(W\E_n)|G|dnu`,
which can be made smaller than `(1-c/a')m0`. This also proves that the
restricted G still spans E. Thus the desired response lies strictly inside
the response range allowed by amplitude a, relative to E.

### A concrete bounded response and its variational characterization

Define the C1 convex function

    Phi_a(r) = r^2/2                    if |r|<=a,
             = a|r|-a^2/2              if |r|>=a.

On E consider

    J_n(zeta)=integral_(E_n) Phi_a(zeta.G)dnu-zeta.d.         (3)

It is finite, continuous and C1, with gradient

    grad J_n(zeta)=integral_(E_n) clip(zeta.G,-a,a)Gdnu-d.   (4)

The derivative is justified by domination by a|G|. Since
`Phi_a(r)>=a|r|-a^2/2`, (2) implies

    J_n(zeta)>=(a-a')N_n(zeta)-(a^2/2)nu(E_n).              (5)

The norm N_n is positive on E. Hence J_n is coercive on E and attains a
minimum. At any minimizer zeta_*, (4) vanishes on E, while both terms in
(4) already belong to E. Set

    q(w)=1_(E_n)(w) clip(zeta_*.G(w),-a,a).                 (6)

This proves (1), including the explicit action bound

    integral q^2 dnu <= a^2 nu(E_n).                       (7)

The same q is the unique minimum-L2-norm response subject to the box and
moment constraints on E_n. Pointwise convex duality gives

    1/2 q(w)^2 - (zeta_*.G(w))q(w)
       <= 1/2 r(w)^2 - (zeta_*.G(w))r(w)

for every |r(w)|<=a. Integrating and using the same response d cancels the
linear terms. Strict convexity of the square gives uniqueness of q, even
when zeta_* is not unique.

### Joint measurability, including changes in response rank

Choose n as the first index for which (2) holds for every rational vector
zeta. Each test in this countable list is measurable in the parameter.
Continuity in zeta makes rational testing equivalent to (2) for all real
zeta. Such an n exists by the preceding argument. If the selected restricted
span E_n is smaller than the full span, (2) still forces d to lie in E_n;
coercivity (5) holds on E_n and suffices. No measurable choice of a basis is
needed.

For every epsilon>0 the function

    J_n(zeta)+(epsilon/2)|zeta|^2

has a unique minimizer zeta_epsilon in the fixed space R^m. It depends
measurably on the parameter: enumerate rational vectors and choose the
first whose objective is within 1/j of its rational infimum; as j tends
to infinity these approximate minimizers converge to the unique minimizer.
Strong convexity justifies this convergence. The selected vectors are
measurable because all objective values are measurable.

As epsilon decreases to zero, zeta_epsilon converges to the minimum-Euclidean-
norm minimizer of J_n. To see this, compare its objective with that at the
minimum-norm minimizer zeta_0. Since J_n(zeta_epsilon)>=min J_n,
`|zeta_epsilon|<=|zeta_0|`. Every limit point minimizes J_n and has norm at
most |zeta_0|, hence equals zeta_0 by uniqueness of the minimum norm in a
closed convex set. Formula (6), with this limit, is therefore jointly
measurable. Rank loss causes no exceptional case: orthogonal null directions
are removed automatically by the minimum-norm choice.

If G and E_n are invariant under the stated involution, (6) is invariant
as well. The construction does not actually require q0 itself to be
available after d is formed; its amplitude bound is used only in (2).

## PFRR2. Exact kinetic application with two responses

Write `sigma=2s`, `nu(dw)=|w|^(-d-sigma)dw`, and

    k(z,w)=K(t,x,v,v+w), expressed as a multiplier of nu,
    z=(t,x,v) in Q,
    a0=(lambda+Lambda)/2,     c=(Lambda-lambda)/2.

For clarity, the first line means `K(t,x,v,v+w)=k(z,w)|w|^(-d-sigma)`.
Choose any fixed `0<epsilon<lambda` and put `a=c+epsilon`. The desired new
ellipticity interval will be

    [a0-a,a0+a]=[lambda-epsilon,Lambda+epsilon].             (8)

Let f be any bounded classical profile in the target domain. At each source
define the even two-vector

    G1(z,w)=[f(t,x,v+w)+f(t,x,v-w)-2f(t,x,v)]/2,
    G2(z,w)=[f(t,x,v+w)^2+f(t,x,v-w)^2-2f(t,x,v)^2]/2.     (9)

For each fixed source z, local C2 regularity in velocity implies `G=O_z(|w|^2)`
near zero. Boundedness gives a uniform-in-w bound for that fixed profile.
Thus `G(z,.) in L1(nu) intersect L2(nu)`. Joint measurability follows from
that of f. Set

    d_j(z)=integral [k(z,w)-a0] G_j(z,w)nu(dw),     j=1,2.  (10)

These responses are absolutely convergent and measurable. Apply PFRR1 with
`E_n={|w|>=2^(-n)}`. Its reference measure is finite on every E_n. Let
q(z,w) be the resulting jointly measurable even correction (Borel for Borel input) and `r(z)=2^(-n(z))`.
Define

    khat(z,w)=a0+q(z,w),
    Khat(t,x,v,v+w)=khat(z,w)|w|^(-d-sigma).                 (11)

Then, at EVERY source in Q,

    lambda-epsilon <= khat <= Lambda+epsilon,
    khat(z,w)=khat(z,-w),
    khat(z,w)=a0                       for |w|<r(z),        (12)
    L_Khat f(z)=L_K f(z),
    L_Khat(f^2)(z)=L_K(f^2)(z).                            (13)

The last two identities use evenness and the exact response matching in (1).
They preserve the original principal-value convention, since the symmetrized
responses are absolutely integrable. In particular, if f solves the original
equation with source h, it solves the SAME equation with Khat and the SAME h.
No time, transport or exterior value has been changed.

The pointwise carré du champ is preserved exactly:

    Gamma_Khat f(z)=integral [f(v+w)-f(v)]^2 khat(z,w)nu(dw)
                  =L_Khat(f^2)(z)-2f(z)L_Khat f(z)
                  =Gamma_K f(z).                         (14)

This is a pointwise identity. It is not equality of integrals taken against
different future path laws.

The new quadratic discrepancy from the SINGLE deterministic additive row a0
is finite at every source, with explicit bound

    b_hat(z)=integral |khat(z,w)-a0|^2nu(dw)
             <= a^2 (|S^(d-1)|/sigma) r(z)^(-sigma)<infinity. (15)

The correction is supported away from zero at each source. Its support can
approach zero arbitrarily rapidly as the source varies. This is not a fixed-
cutoff row and does not imply that b_hat is locally bounded or integrable.

## PFRR3. What the reduction says about the exact target

Take epsilon=lambda/2. If the desired structural Hölder estimate were proved
uniformly for all rows with bounds `[lambda/2,Lambda+lambda/2]` that are
additive below some positive measurable source-dependent radius, then applying it
to (11) would prove the original estimate for `[lambda,Lambda]`. The profile,
its forcing, its domain, its exterior values and its Hölder norm are exactly
unchanged. Only a once-enlarged structural ellipticity tuple is used.

Consequently the all-tuples version of the original target is equivalent to
its restriction to these pointwise finite-cutoff rows. One direction is
inclusion; the other is the construction above. In particular the much weaker
statement `b(z)<infinity for every source` cannot be treated as a quantitative
regularizing hypothesis sufficient for a structural estimate unless the full
target is simultaneously proved. The quantitative budget in QAR/RHT remains
essential to those existing proofs.

The result can preserve any FIXED FINITE list of bounded classical response
profiles, including products needed for a finite matrix of jump brackets:
replace the two-vector in (9) by their even second differences and repeat
PFRR1. Constants in the ellipticity interval do not depend on the number of
responses. The selected cutoff and its action do depend on their response
geometry. No assertion is made for an infinite family of profiles or for an
entire transition semigroup.

## PFRR4. Why finite response preservation supplies no action estimate

For any selected scalar response g, every finite-action correction q matching
`D=integral qg dnu` must satisfy

    integral q^2dnu >= D^2 / integral g^2dnu,               (16)

when the denominator is positive. This is Cauchy--Schwarz. Response profiles
of tiny amplitude on sets of very large nu measure can therefore require
large action even though their square response is small. The cutoff chosen
in PFRR1 is precisely where enough L1 response survives; an L2 energy budget
alone does not determine that scale.

For a completely explicit scalar calibration, let E have finite measure N,
take `g=epsilon 1_E` and `q0=c>0` on E. Then `D=c epsilon N`, and (16) gives
`integral q^2>=c^2 N`. Equality is attained by q=c on E. The square response
is epsilon^2 N, which can tend to zero while the least action tends to
infinity, e.g. epsilon=N^(-1). This is a response-space calibration, not an
actual kinetic profile construction. It does not by itself show that the
pointwise action of (11) diverges along any particular actual law.

The two-response correction does not alter this lower bound when its first
response already forces it. A new pathwise or profile-sensitive estimate is
still required before (15) can be inserted into the existing communication
theorems. The construction neither assumes nor proves existence/uniqueness
of a new rough martingale problem; its exact PDE coefficient reduction and
pointwise identities do not need that assertion.

## Verification and dependencies

The convex argument, measurable selection and kinetic substitution are proved
above. The only standard facts used are finite-dimensional compactness,
Cauchy--Schwarz, dominated convergence and elementary convex minimization.
The authoritative problem and the repository procedure were read in full.
QAR/CRB/RRO were read to identify the distinction between a pointwise cutoff
and a uniform actual-law action budget; none is a premise of this proof.
This is not a complete resolution and has not been formally verified.
