# RTM35 — Relative moment penalties retain the full original stable tail

20 November 2026. Author: `/root`.
**Auxiliary full-tail source construction; independent audit requested.**
The unrestricted target remains open. A complete native limiting current
still requires the explicitly stated construction and ordering hypotheses.

Input: DMT35 v2, `envelope_dynamic_moment_targets_and_synchronous_residual_current.md`,
`79fd02a2ca2385fb08a6f745c8c6ab1846f75d01`, read completely with its
matched finite-ledger and relaxed-construction reviews. The current source
index and notes were searched for this relative-cost modification.

DMT uses a quadratic phase cost and a phase-mean proximal constraint.
Its full far original F receivers are paid, but the actual moment dynamics
uses a fixed mark cutoff. Here the phase-mean constraint is removed.
A smooth coercive cost of growth p<sigma is measured RELATIVE to the
shared center. It need not be convex in physical phase. Synchronous
translation leaves that relative cost unchanged, and the residual q
operator is absolutely integrable on the full stable tail. This gives
a full-row dynamic source budget at every order 0<sigma<2.

The price of the change is explicit: no finite-stage phase barycenter
constraint or joint center C1,1 theorem is asserted. Uniform p-moment
tightness replaces those features. The quadratic penalty still gives
convex Moreau regularity in the auxiliary moment TARGET.

## R1. Data and the relative coercive cost

Fix a finite time strip, `0<sigma<2`, `0<p<sigma`, and `lambda<=Lambda`.
Let `B(x,v)=(v,0)` and choose invertible transported matrices
`A_t=A_0 exp(-tB)`, uniformly bounded with bounded inverses on the strip.
For a>0 put

    q(t,u)=a[(1+|A_t u|^2)^(p/2)-1]>=0.                 (R1)

The two-point material derivative is exactly zero:

    (partial_t+(Bz).grad_z+(Bzeta).grad_zeta)
                                       q(t,zeta-z)=0.  (R2)

The q in R1 is convex when p>=1, but that property is NOT needed here.
For all 0<p<2 its Hessian is uniformly bounded in absolute value.
Its paired increment has the uniform bound

    |q(t,u+(0,w))+q(t,u-(0,w))-2q(t,u)|
                  <=C a min(|w|^2,|w|^p).              (R3)

For |w|<=1 use the bounded Hessian. For |w|>1, p<=1 follows from
the global p-Hölder bound for the smooth p-power norm; for 1<p<2,
integrate the global (p-1)-Hölder bound of its gradient along the two
opposite segments. The constants include the fixed matrix bounds.
Thus every even row bounded by Lambda has

    |L_k q(t,u)|<=C_(p,sigma,d,A) Lambda a,              (R4)

uniformly in u. In particular the full tail is finite because p<sigma.
There is no quadratic tail integral hidden in this estimate.

Let F>=0 be the ORIGINAL finite-stage classical height, with its actual
full receiving extension and sub-sigma growth/majorant as required for
the original generator. At every declared legal source assume

    (D+L_k)F<=A-B_0,       D=partial_t+v.grad_x,
    B_0>=0,       lambda<=k(t,z,w)=k(t,z,-w)<=Lambda.    (R5)

Use a bounded continuous classical cutoff stage for a closed-control
construction when needed; the original receiver correction must then
be restored with its actual error. A Borel exterior is not differentiated.

Let Psi(t,z) be a bounded smooth finite-dimensional or separable-Hilbert
feature map. On required compacts its material derivative and first two
velocity derivatives are bounded. For a countable family, choose uniform
summable derivative tails as in DMT. A separating family distinguishes
probability measures on all compact phase sets. Compact smooth scalar
tests with rapidly decreasing weights suffice. A native plateau label
may be included, keeping its genuine source estimates separate.

## R2. Value, contacts, and regularity actually available

For kappa>=1 and a moment target H define

    V(t,z,H)=inf_(mu probability) {
       integral [F(t,zeta)+q(t,zeta-z)]dmu(zeta)
         +(kappa/2)||integral Psi(t,zeta)dmu-H||^2}.      (R6)

No condition on the phase mean is imposed. The infimum ranges over
probabilities with finite displayed cost. Coercivity of q gives
tightness of minimizing sequences; bounded continuous feature moments
pass under weak convergence, with their stated uniform Hilbert tails.
Nonnegativity and lower semicontinuity give attainment.

All minimizers have the same feature mean b. With a separating full
family this determines the ENTIRE probability uniquely. For finitely
many features, a minimizer supported on at most m+1 atoms can be chosen;
none of the estimates uses that count.

The moment-target value satisfies

    0<=Hess_H V<=kappa I,
    grad_H V=-eta,        eta=kappa(b-H).                (R7)

Indeed the objective is jointly convex in (mu,H), and subtracting
`kappa||H||^2/2` makes it affine in H before taking the infimum.
As a function of the full pair (z,H), V is semiconcave with upper
quadratic bound `diag(Ca I,kappa I)`, since each fixed-mu objective
has that bound. A LOWER center Hessian bound is not asserted.
The center derivative at a unique-kernel point is

    grad_z V=-integral grad_u q(t,zeta-z)dmu(zeta).      (R8)

At each finite localized stage, this follows by the same two competitor
inequalities as Danskin's formula; nearby active measures are compact.
For p>1 the required gradient integrability follows from the q moment.

The nonnegative identities are

    integral F dmu<=V,
    integral q(t,zeta-z)dmu<=V,
    (kappa/2)||b-H||^2<=V.                              (R9)

In particular on a height stop V<=M,

    mu{|zeta-z|>L}<=C M/(a L^p),       L>=L_0,          (R10)

uniformly in kappa. This is relative p-moment tightness, not a
uniform compact support or a phase-mean estimate.

The first variation with respect to probability mass gives the genuine
effective obstacle condition

    F(t,zeta)+q(t,zeta-z)+<eta,Psi(t,zeta)>=c
                    for every zeta,                    (R11)

with equality mu-almost everywhere. Thus every selected source is a
true global minimum of this original effective obstacle. Let

    S(zeta,w)=F(t,zeta+(0,w))+q(t,zeta+(0,w)-z)
                         +<eta,Psi(t,zeta+(0,w))>-c.    (R12)

Then S>=0 on EVERY original receiver. At a classical support point
the gradient of the effective obstacle is zero, so S has a quadratic
small-mark bound at each finite localized stage.

The bound `|eta|<=sqrt(2kappa V)` and R11 give a finite all-support
radius at fixed kappa. On a center compact and V<=M one may take

    |zeta-z|<=C_(M,a,p,Psi)[1+kappa^(1/(2p))].           (R13)

Here use `|c|<=M+|eta|sup||Psi||` and F>=0. This radius GROWS
with kappa. The original classical source box must be chosen after it.

## R3. The actual full stable center and target dynamics

Put lambda_0=lambda/2. The common center is the FULL symmetric stable
kinetic process with Lévy measure `lambda_0 nu(dw)`, using compensated
marks at |w|<=1 and ordinary marks at |w|>1, and `dX=V dt`.
It is fixed independently of kappa, the number of features and the
contact selection. At order sigma<=1 no first velocity moment of this
center is asserted.

For an active probability mu set

    d_mu(w)=integral[Psi(t,zeta+(0,w))-Psi(t,zeta)]dmu,
    A_Psi(mu,k)=integral(D+L_k)Psi(t,zeta)dmu.            (R14)

Prescribe the target equation

    dH=A_Psi(mu,k)dt+integral d_mu(w)[N-lambda_0 nu dt]. (R15)

The target's bounded large-mark increments are compensated even though
the CENTER'S large velocity marks are not. This is legitimate since
`integral_|w|>1 ||d_mu(w)||nu<infinity`. The shared small-mark integral
is square-integrable by `||d_mu(w)||<=C|w|`. This compensation convention
is essential at sigma<=1.

At a shared mark w, translate the ENTIRE candidate probability by (0,w).
The center also changes by (0,w) and the target by d_mu(w). The relative
cost q is exactly unchanged, as is the squared moment mismatch. If
G_syn(w) is this candidate cost minus the new optimum, then G_syn>=0 and

    V(t,z+(0,w),H+d_mu(w))-V(t,z,H)
                            =integral Delta_w F dmu-G_syn(w). (R16)

Strong convexity in the feature moment gives

    G_syn(w)>=(kappa/2)||b_post-(b+d_mu(w))||^2.          (R17)

There is no claimed phase-mean gap in this variant.

## R4. Exact full-row source cancellation

At a genuine material differentiability point, the transported
competitor and R2 give

    D_z V=integral[D F+<eta,D Psi>]dmu.                  (R18)

Together with `grad_H V=-eta`, the target drift in R15 leaves
`integral D F dmu-<eta,integral L_k Psi dmu>`.

For the joint jumps subtract the center's small-mark linear compensation
and the target's full compensation. On symmetric finite mark annuli,
R8, R12 and R16 give the compensated relation

    lambda_0 integral joint_increment(V) nu
       =lambda_0 integral integral S(zeta,w)dmu nu
            -lambda_0 integral L q(t,zeta-z)dmu
            -lambda_0 integral G_syn(w)nu.             (R19)

Every linear velocity term cancels on its symmetric annulus. R3 and
the original full tail ensure that the COMBINED identity has a genuine
limit. At large marks no nonintegrable first absolute moment is used.

Define the nonnegative FULL residual original receiving work

    D_res=integral dmu(zeta) integral S(zeta,w)
                                     [k(t,zeta,w)-lambda_0]nu(dw). (R20)

Because the effective obstacle is at a true minimum, both source
gradients and the paired linear terms vanish. Combining R18--R20
therefore yields the exact identity

    G_ext V=integral(D+L_k)F dmu+P_rel
                          -D_res-lambda_0 integral G_syn nu,
    P_rel=integral L_(k-lambda_0) q(t,zeta-z)dmu.         (R21)

The q in P_rel need not be convex; its upper bound is sufficient.
By R4, `P_rel<=C Lambda a`, uniformly in all selected atoms and kappa.
Thus

    G_ext V<=A+C Lambda a-Cost,
    Cost=integral B_0 dmu+D_res+lambda_0 integral G_syn nu. (R22)

Every receiving mark is retained. There is NO far-mark cutoff, NO
`R^(-sigma)V` source term, and NO exponential-in-that-term Gronwall
factor. The source comparison and all gaps use the same original rows
at the same selected atoms, subject to the realization scope below.

## R5. Actual-law calculus and the construction scope

R21 is first an exact identity on symmetric finite mark annuli, at
genuine material differentiability points. The needed estimate is the
UPPER inequality R22. R7 does not give a joint C1,1 bound, and a
singular concavity defect must not be silently discarded.

**A given actual controlled law.** Assume R15 is realized with its
active probabilities and original source rows. In a finite dimensional
state where the optimizer is unique, its compact active graph and the
smooth finite-stage atom fields give continuous time and center
derivatives by the two competitor inequalities. The H gradient is R7.
Thus V is C1 with the stated joint upper semiconcavity bound.
Smooth semiconcave approximations preserve that upper bound. Their
positive small-mark remainders are bounded by
`C(a+kappa C_Psi^2)|w|^2`; negative remainders are retained. Upper
Fatou passes the smooth stopped jump formula as an UPPER inequality
for V, with a possible favorable nonpositive concavity defect.

The large tail has an integrable bound. A fixed finite-height atom
zeta_* is a competitor, giving, on bounded H sets,
`V(t,z,H)<=C(1+|z|^p)+C_kappa`. The center's true overshoot has finite
p moment because p<sigma. The target's large jumps are bounded and
have finite rate. Hence terminal and large-generator convergence do
not need a first moment when sigma<=1.

One may first retain only `epsilon<|w|<L` in Cost. At this finite
classical stage the original F, q and feature small-mark terms are
integrable, and unretained gaps have the favorable sign. Pass the
upper inequality, then exhaust the nonnegative costs monotonically.
Their integrability follows from the resulting budget. The full
Hilbert version requires a finite-coordinate or equivalent semiconcave
approximation with the declared feature-tail control; uniqueness alone
does not replace that passage.

**A compatible controlled construction.** At a fixed continuous
classical cutoff stage, the original row witnesses nonemptiness of
the closed set of even elliptic rows satisfying R5 and the required
label certificates. On the support compacts R13, paired increment
maps are continuous in L1(nu). DMT's weak-star closed-certificate
construction therefore applies with its row change explicit. First
cut marks away from zero and infinity, use the optimizer at each
left endpoint, and apply the literal transport/synchronous competitors.
Their discrete source identity is R21. Remove the mesh at fixed
cutoffs, then remove the cutoffs using R3--R4, the original receiving
majorant and positive cost truncations. The source budget is obtained
BEFORE passing to the potentially nonsmooth limiting value.

As in DMT v2, a finite-feature relaxed limit must keep its control
index in d_mu(w) at a shared jump. Replacing it by d of averaged mu
changes the joint jump generator. All source and gap costs are
averaged with that SAME index. A full separating-moment limit can
collapse this ambiguity only after actual moment identification and
translated-moment convergence have been proved.

This does not assert existence for an arbitrarily prescribed Borel
feedback row. Continuous approximate compatible rows are another
possible finite-stage construction, provided their true source errors
and receiving fields are retained. No argument moves the rough
original coefficient to a weakly converging source.

## R6. Full-tail height, label, and reselection estimates

On either valid experiment above, for an honest bounded stop tau<=T
before the declared source boundary, R22 gives

    E V_tau+E integral_0^tau Cost dt
             <=E V_0+(A+C Lambda a)T=:Q.                (R23)

The exit value is the true post-jump optimum. Nonnegativity gives
the maximal height estimate `P(sup V>M)<=C Q/M`, with its stopped
conditional form. The fixed center law does not change with M.

For the point entrance `H_0=Psi(0,z_0)`, q(0)=0 gives

    V_0<=F(0,z_0).                                      (R24)

There is no proximal entrance error. For a general initial native
witness retain its exact original F plus relative q cost instead.

The gap R17 pays

    E sum_(s<=tau)||Delta(b-H)_s||^2<=2Q/kappa,
    E ||b_tau-H_tau||^2<=2Q/kappa.                       (R25)

R9--R10 give uniform relative p-moment tightness. Individual contact
atoms need not stay in a kappa-independent compact.

Suppose one feature is the SAME native label `0<=ell<=1`, and the
chosen original/compatible row satisfies the full certificates

    |(D+L_k)ell|<=a_ell+epsilon B_0,
    Gamma_k(ell)<=epsilon B_0+e.                        (R26)

The target drift already uses the FULL generator. Its expected total
variation and martingale supremum therefore obey

    E total_variation(H^ell drift)<=a_ell T+epsilon Q,
    E sup|H^ell martingale|^2<=C(epsilon Q+eT).          (R27)

For the second bound use Jensen on the genuine receiving increments
and the lower original row bound. There is no truncated-tail
`R^(-sigma/2)` correction. From label entrance i in {0,1},

    sup_(live t)|<mu_t,ell>-i| ->0 in probability        (R28)

as `a_ell,epsilon,e ->0`, `kappa ->infinity`, if Q and all source and
localization constants are controlled in that order. The maximal V
estimate controls the supremum mismatch in R9. No kappa epsilon or
kappa a_ell appears in the full-row source inequality.

## R7. Conditional complete current and its precise limits

Assume a common subsequence has the target-path tightness, relative
p-moment tightness, source-row occupation convergence and uniform
feature tails needed to identify every separating moment. The fixed
center is tight on finite time intervals. R25 identifies the limiting
probability's moments with H. Every probability in a relaxed control
fibre has those same complete moments and hence coincides.

For each fixed mark, translated feature moments pass by weak
probability convergence. On small marks use the uniform quadratic
L2 majorant; on large marks use bounded features and the finite
stable mass. Thus the actual synchronous joint jump law passes,
not merely its averaged drift. Under these identifications the full
genuine current is

    d<mu_t,psi>
      =<mu_t,(D+L_(k_t))psi>dt
          +integral <mu_(t-),Delta_w psi>
                                [N-lambda_0 nu dt]      (R29)

for compact smooth physical tests. Its residual row is
`k_t-lambda_0>=lambda/2` on EVERY mark. The full original stable tail
is present in both the current and the receiving-gap budget.

For sigma>1 one may choose `1<p<sigma`, obtaining uniform first-moment
integrability. With a point entrance, linear-test cutoff in R29 then
identifies the phase mean with the common center. No such mean claim
is made for sigma<=1. Full second/fourth moments are generally absent,
so HCV35's truncated-current covariance theorem cannot be used here
without a separate truncation/localization calculation.

The native use still has to make the growing source radii, classical
index, source constants and complete-moment limit compatible. The full
current may represent an ordinary original/compatible law conditioned
on the shared noise. Moment tracking does not itself create a density.
A closing argument must retain an additional resource, such as R20's
true nonnegative effective-obstacle work, instead of forgetting the
variational origin after passage.

The next test is whether that FULL receiving work yields finite
physical-feature multipliers or conditional velocity-fibre regularity
on a native positive mass. No unrestricted Hölder exponent or target
counterexample is asserted.

