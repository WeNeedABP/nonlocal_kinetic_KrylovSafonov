# DMT35 — Dynamic moment targets retain a genuine residual kinetic current

20 November 2026. Author: `/root/envelope`.
**New auxiliary construction and conditional current theorem; independent
audit requested.** This is not a target Holder proof. The exact original-row
version requires an actual solution of the displayed controlled system.
A separately described closed-certificate relaxation constructs compatible
rows, not necessarily the originally supplied pointwise row.

The new mechanism is a quadratic penalty on genuine contact moments whose
target follows their actual original kinetic generator. A fixed synchronous
baseline moves the WHOLE contact probability, so the center ellipticity
does not deteriorate with the number of features or atoms. The moment
multipliers cancel from the source ledger. Truncating only the transported
QUADRATIC's collision calculation is legitimate because all original far
receiving F values remain a positive debit.

Exact current inputs read: LSP35
`8b6facc10880fe5961a009ff10333741f638b430`;
HNU35 `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`;
JMR35 v2 `631e8d6e33868325e2956ddf919b298034d8af0b`;
GAC35 `f6bed0013f753cdfe13d079e06053c5cbff3d3c6`.
The dynamic target mechanism below is not inferred from their static
mean-label results.

The NUP common-profile route was checked against its complete proof
`research/2026-11-05-native-overlap/notes/native_overlap_union_profile_energy_ledger.md`,
`41c531a50b51b66026e944c381dbc97957c41284`, and complete audit
`9a7ecb8f389895ca7628a176b19af053d4b9cd0f`. Exact copies are in
`../provenance/envelope_sources/`. NUP retains ordinary-time birth and
fresh-center Bregman work but leaves a selected-winner switching trace.
Here an entire genuine probability is tracked through its moments.
That change does not itself establish native spatial communication.

## D1. Original source and the positive far-receiver term

Use the convention

    D=partial_t+Bz dot grad_z,       Bz=(v,0),
    L_k F=(1/2)integral delta_w^2 F k(t,z,w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2,
    lambda<=k(t,z,w)=k(t,z,-w)<=Lambda.                 (D1)

The fixed opposite reflection is identical after changing B consistently.
The literal original field is nonnegative and satisfies, at every legal
source,

    (D+L_k)F<=A-B_0,       B_0>=0.                      (D2)

Assume the finite-stage regularity and full sub-sigma receiving integrability
needed for these expressions. A globally bounded continuous cutoff input
is allowed if the original receiver correction is explicitly restored as
in HNU. A merely Borel exterior is not silently treated as smooth.

Fix an ORIGINAL velocity-mark radius R>0. Define

    T_R F(a)=integral_(|w|>R) F(a+(0,w))k(a,w)nu(dw),
    c_R(a)=integral_(|w|>R) k(a,w)nu(dw)
                                      <=C Lambda R^(-sigma).

The full original inequality is exactly equivalent to the upper bound

    D F+L_(k,<R)F+T_R F<=A-B_0+c_R(a)F(a).              (D3)

In particular T_R F is a nonnegative FULL far-receiver debit. It has
not been removed by imposing a zero exterior value. Only q and the
moment-current dynamics below use the fixed truncated mark range.

## D2. Quadratic phase cost and a finite or Hilbert moment family

Let A_t=A_0 exp(-tB), Q_t=A_t^T A_t>0. Fix a>0 and r>0, and put

    q(t,z)=(a/2)|A_t z|^2,
    q^r(t,z)=a|A_t z|^2/[2(1+ar)].                      (D4)

Thus Dq=Dq^r=0. Unlike a full-tail one-atom construction, the present
bounded-mark calculation permits this GLOBAL quadratic cost.

Let Psi(t,z) take values in E=R^m or a separable Hilbert space. It is
bounded and continuous, with bounded first phase derivatives, bounded
D_v^2 Psi, and bounded D Psi on each needed source compact. For an
infinite fixed feature family, choose weights so that these norms
have square-summable tails; a countable collection of compact smooth
scalar tests can be so weighted. Such a family separates probabilities
on every compact phase set. One component may instead be the finite-stage
native label ell; its uniform source and energy estimates will be
paid separately, not by a fictitious uniform bound on its derivatives.

For a probability mu with second moment, write

    y=integral a dmu(a),       b=integral Psi(t,a)dmu(a).

For kappa>=1 define

    V_kappa(t,z,H)=inf_mu {
       integral[q(t,a)+F(t,a)]dmu(a)
       +|A_t(y-z)|^2/(2r)+(kappa/2)||b-H||_E^2 },
    K_kappa=V_kappa-q^r(t,z).                           (D5)

The value is jointly convex in (z,H). Its minimizing pair (y,b) is unique,
and the same joint Moreau argument as JMR proves

    0<=Hess_(z,H)V_kappa<=diag(Q_t/r,kappa I_E),
    p:=grad_z V_kappa=Q_t(z-y)/r,
    grad_H V_kappa=-eta,       eta=kappa(b-H).           (D6)

In the Hilbert case these are the corresponding quadratic-form and
Frechet gradient statements, proved by the monotonicity calculation
in the Hilbert inner product.

Quadratic coercivity gives attainment. Indeed a bounded minimizing
sequence has a bounded second moment, so its first moments are uniformly
integrable. Weak convergence preserves the phase mean and bounded
continuous feature moments, while the quadratic cost is lower
semicontinuous. For a Hilbert feature family the uniform feature-tail
bound reduces norm convergence of its moments to finitely many coordinates.
The feature penalty is strictly convex in b. Thus, if Psi separates
probabilities, the ENTIRE optimizing probability mu is unique.

For finitely many features an optimizer with at most 2d+m+1 atoms may
be chosen. No estimate below uses that count: the synchronous baseline
works for arbitrary optimizing probabilities, including nonatomic ones.

The elementary nonnegative identities are

    K_kappa>=integral F dmu,
    (kappa/2)||b-H||^2<=K_kappa,
    integral q dmu<=V_kappa=K_kappa+q^r(t,z).            (D7)

To prove the first two, use Jensen for q and
q(y)+|A_t(y-z)|^2/(2r)>=q^r(z). In particular, on a center compact
and a K-height stop, D7 gives a UNIFORM SECOND-MOMENT bound for the
genuine contact probability, independently of kappa and the feature
dimension.

This is weighted tightness, not uniform compactness of every atom.

## D3. Genuine support points and their exact receiving gap

Optimality under replacing a small amount of mass by a point mass gives

    q(t,a)+F(t,a)+<eta,Psi(t,a)>-p dot a>=c
                                      for EVERY a,    (D8)

with equality mu-almost everywhere. Here c is the mu average of the
left side. Thus the optimizer is supported on genuine minima of one
effective original obstacle. For a support point and an original mark,
define

    S(a,w)=q(a+(0,w))+F(a+(0,w))
                  +<eta,Psi(a+(0,w))>-p dot(a+(0,w))-c.
                                                               (D9)

Then S>=0, and at mu-almost every source this is precisely the full
one-sided increment of q+F+eta.Psi-p.a. Both signs of w are included.
No receiving value of F or Psi is replaced by an envelope value.

At a fixed finite kappa, bounded (t,z,H) and bounded K give bounded
p, |eta|<=sqrt(2kappa K), and a bounded support level c. Since q is
quadratic and Psi bounded, D8 confines every actual support point
to a finite ball. More specifically, on K<=M and a center compact,

    |a|<=C_(M,r,a,Psi)[1+kappa^(1/4)]                  (D10)

after harmless changes of constants. The estimate follows from
q(a)-|p||a|-|eta|sup||Psi||<=c, where
|c|<=C+|eta|sup||Psi||. It is independent of a finite-stage global
height bound for F because F>=0.

The radius in D10 GROWS with kappa. It is not HNU's uniform all-atom
compactness. For a native application the original classical source
box must be chosen after this finite kappa radius. D7, rather than
D10, is the uniform tail estimate for a subsequent measure limit.

## D4. The fixed synchronous center process and dynamic target

Set lambda_0=lambda/2. Let N(dt,dw) be a Poisson random measure with
intensity

    lambda_0 1_(|w|<R)nu(dw)dt.

Its compensated integral defines the fixed center law

    dV_t=integral_(|w|<R) w [N-dt lambda_0 nu],
    dX_t=V_t dt.                                       (D11)

This is a kinetic truncated-stable law independent of kappa, the
number of features, the native index, and the contact choices.
Symmetric compensation is used at every stable order; no absolute
first-moment assertion is needed when sigma>=1.

At an active probability mu_t for the current state (t,Z_t,H_t),
put

    d_t(w)=integral[Psi(t,a+(0,w))-Psi(t,a)]dmu_t(a),
    A_Psi(t)=integral[D Psi+L_(k,<R)Psi](t,a)dmu_t(a).

The dynamic target is prescribed by

    dH_t=A_Psi(t)dt
          +integral_(|w|<R)d_t(w)[N-dt lambda_0 nu].     (D12)

The SAME actual center jump w therefore moves every candidate atom
by (0,w) and changes the target by its exact candidate moment increment.
In particular the squared moment penalty is unchanged on that
candidate. There is no kappa-times-feature-source debit.

At the level of characteristics D12 can also be written as original
kinetic transport plus residual diffusion k-lambda_0 and the shared
synchronous jumps. The compensated form D12 is the definition; an
uncompensated first-difference formula is not used at sigma>=1.

The actual existence/calculus requirements are stated in D8 below.
D11 alone does not automatically solve the coupled feedback equation
D12 when the originally supplied row is only measurable.

## D5. Exact source identity: all moment multipliers cancel

For fixed H, the free-flow competitor calculation gives at genuine
material differentiability points

    D_z K_kappa=integral[D F+<eta,D Psi>]dmu.             (D13)

The transported q and phase-proximal terms have zero material derivative.

For a shared mark w, translate the whole probability:
mu^w=(a -> a+(0,w))_# mu. Its new mean is y+(0,w), and its feature
mean is b+d(w). The new center and target are z+(0,w), H+d(w),
so BOTH quadratic mismatch penalties are unchanged. Let G_syn(w)
be this candidate's full objective minus
V_kappa(t,z+(0,w),H+d(w)). Then G_syn>=0 and

    Delta_(w,d(w)) K_kappa
       =integral Delta_w(q+F)dmu-Delta_w q^r(z)-G_syn(w).
                                                               (D14)

The compensated joint increment is consequently

    Delta K-grad_z K dot(0,w)-<grad_H K,d(w)>
       =integral S(a,w)dmu
                -[Delta_w q^r-grad q^r dot(0,w)]
                -G_syn(w).                             (D15)

The target drift in D12 cancels the feature material term:

    D_z K+<grad_H K,A_Psi>
                  =integral D F dmu-<eta,integral L_(k,<R)Psi dmu>.

Since k-lambda_0>=lambda/2, define the nonnegative residual original
receiving work

    D_res=integral mu(da) integral_(|w|<R)
                              S(a,w)[k(t,a,w)-lambda_0]nu(dw). (D16)

Pairing opposite marks makes all linear p.w terms vanish. Substituting
D15 and D16 into the actual joint generator gives the EXACT identity

    G_ext K
       =integral(D+L_(k,<R))F dmu
          +P_q-D_res-lambda_0 integral_(|w|<R)G_syn(w)nu(dw),
    P_q=integral L_(k,<R)q dmu-L_(lambda_0,<R)q^r(z).    (D17)

Every eta term has cancelled. This cancellation is the central
difference from static penalties on unrelated smooth features.

There is no divergent full-tail q operator in D17. Quadratic q gives

    P_q<=C_(d,sigma) Lambda
                  sup_t||(Hess q)_vv|| R^(2-sigma).    (D18)

The subtracted q^r collision is nonnegative. The bound is independent
of kappa, the number of atoms/features, and the heights of the original
finite-stage field.

Combining D3, D7, and D17 gives

    G_ext K<=A_R+C_R K-Cost,
    A_R=A+C_q Lambda R^(2-sigma),
    C_R=C_(d,sigma)Lambda R^(-sigma),
    Cost=integral[B_0+T_R F]dmu+D_res
                        +lambda_0 integral_(|w|<R)G_syn nu. (D19)

All terms of Cost are nonnegative and retained on the SAME actual
center/target/contact experiment.

## D6. Height, full receiving work, and moment reselection

Whenever the displayed actual-law calculus is valid, the discounted
stopped source inequality yields, for every bounded honest stop tau<=T,

    E K_tau+E integral_0^tau Cost dt
          <=exp(C_R T)[E K_0+A_R T]=:Q_R.               (D20)

The terminal value is the true post-jump value if a jump exits.
The same conditional form gives the usual maximal height bound
P(sup_(t<=tau)K_t>M)<=C Q_R/M. Source-domain and center stops are
declared independently; D20 does not authorize an equation after exit.

A point-mass initial candidate at an original anchor z_0, with
H_0=Psi(0,z_0), gives

    K_0<=F(0,z_0)+q(0,z_0)-q^r(0,z_0).                 (D21)

The second term is the explicit O(r) proximal entrance error at fixed
anchor and curvature. It is not silently called zero.

Strong convexity of the two mismatch penalties gives the exact
synchronous gap lower bound

    G_syn(w)>=
        (kappa/2)||b_post-[b+d(w)]||^2
        +|A_t[y_post-(y+(0,w))]|^2/(2r).                (D22)

Thus D20 pays the ACTUAL jump reselection of the tracked moment error:

    E sum_(s<=tau)||Delta(b-H)_s||^2<=2Q_R/kappa,
    E sum_(s<=tau)|Delta y_s-(0,Delta V_s)|^2<=C r Q_R. (D23)

The second statement is again about the phase mean. It is not an
internal-variance estimate.

At every live state D7 also yields

    ||b-H||^2<=2K/kappa,
    integral |a|^2 dmu<=C_U(K+1).                       (D24)

The second bound gives uniform integrability of first moments:
integral_(|a|>L)|a|dmu<=C_U(K+1)/L. It prevents small escaping masses
from carrying a fixed unrecorded barycentric displacement.

## D7. Native label retention does not require a kappa-alpha debit

Suppose one feature is the same bounded original native label ell,
and the compatible source row also satisfies

    |(D+L_k)ell|<=a_label+epsilon B_0,
    Gamma_k(ell)<=epsilon B_0+e.                        (D25)

Use the actual prescribed full original row for this statement, or
a separately constructed compatible row preserving these inequalities.
Do not infer D25 merely from D2.

The truncated label drift in D12 differs from the full source only
by its true >R label tail. Cauchy--Schwarz gives

    |L_(k,>R)ell|
       <=C R^(-sigma/2) sqrt(epsilon B_0+e).            (D26)

The quadratic variation of its shared-jump martingale satisfies

    lambda_0 integral_(|w|<R)|integral Delta_w ell dmu|^2nu
       <=C integral Gamma_k(ell)dmu
       <=C[epsilon integral B_0 dmu+e].                (D27)

Jensen justifies the first step. From D20, the expected total variation
of the label target drift is therefore at most

    a_label T+epsilon Q_R
       +C R^(-sigma/2) sqrt[T(epsilon Q_R+eT)].          (D28)

Its martingale has expected squared supremum at most
C(epsilon Q_R+eT). These are genuine estimates on the same target
component H^ell, including its shared compensated jumps.

Starting from H_0^ell=i in {0,1}, D24 and D28 imply label retention
in probability as

    epsilon,a_label,e ->0,       kappa ->infinity,       (D29)

with the source and localization constants kept in their declared
order. There is NO term kappa epsilon or kappa a_label in D19 or
D28. Native growth of the finite contact radius still requires
the original classical box and source errors to be chosen afterward.

Because 0<=ell<=1, convergence of the actual contact mean
integral ell dmu to i forces the genuine probability to be pure in
that label in the limiting sense. No arbitrary decoder is inserted.

## D8. Actual-law hypotheses and a compatible relaxed construction

There are two distinct scopes.

**Exact original-row scope.** If an actual adapted solution of D11--12
exists with its active probabilities, full receiving compensators,
and valid envelope chain rule, then D17--29 hold on that ORIGINAL row.
A generic Lebesgue-a.e. derivative is not, by itself, that chain rule.
For a full separating Hilbert family the optimizer is unique, and
compact active graphs give the genuine time derivative by the same
fixed-competitor argument as GAC; the joint Moreau bound pays the
small-mark generator passage.

**Closed compatible-row scope.** At a fixed globally continuous
classical cutoff stage, define at each source the compact set of even
rows in [lambda,Lambda] satisfying D2 and, when needed, D25, with
continuous B_0 and the declared constants. The originally given row
makes this set nonempty. These inequalities have a closed graph in
source and weak-star row coordinates: paired increments of the fixed
classical fields converge in L1(nu), including the common receiving
tail majorant. The squared label increments have the same property.
All original receiving values of these fields remain literal.

One may then use a relaxed measurable choice from this closed
certificate set instead of insisting on the originally supplied
pointwise row. This is an explicitly CHANGED compatible row, not an
assertion of original-row continuity. At finite feature dimension,
finite center/source/height localizations and fixed kappa, the
following standard frozen-step construction has no unpriced source:

1. Truncate shared and residual marks away from zero and choose an
   active probability and admissible row at each left endpoint.
2. Advance the fixed center process and its target using these frozen
   coefficients. A synchronized candidate translation proves D14;
   the residual receiving inequality D8 supplies its nonnegative work.
   Finite-stage Taylor errors vanish with the time mesh.
3. Retain the control occupation measures. Compact active graphs and
   the closed certificate graph put every limit control on genuine
   optimizing probabilities and admissible source rows. Convex
   relaxation of rows preserves the same inequalities.
4. Let the inner mark cutoff decrease. The uniform bounds
   ||d(w)||<=C min(|w|,1) and the paired original feature estimates
   give tightness and convergence of all smooth joint generators.
   Nonnegative residual and far-receiver costs pass by truncation
   and lower semicontinuity. The resulting supermartingale inequality
   is D19--20, derived before the limit rather than by assigning an
   exceptional time derivative afterward.

At FINITE feature dimension the relaxed law must retain the control
index in its synchronous jump marks. More precisely, if Pi_t is its
predictable probability over active probabilities mu and certificate
rows, the center jump still has intensity lambda_0 nu, but its target
increment is d_mu(w) drawn with that SAME control index. The target
drift is the Pi_t average of A_Psi(mu,k). Its joint jump generator is

    lambda_0 integral nu(dw) integral Pi_t(dmu,dk)
       [phi(z+(0,w),H+d_mu(w))-phi(z,H)
                  -grad_z phi dot(0,w)-grad_H phi dot d_mu(w)].

It is generally NOT the generator obtained by replacing d_mu by the
increment of the averaged probability. Distinct finite-feature
optimizers share y and b but need not share their receiving moments.
Every cost in D19--23 is then averaged over the same control index.
The conditional ledger remains valid with this convention. This
construction does not assert an unrelaxed realization of D12 for an
arbitrary finite chattering limit or for the exact prescribed Borel row.

For a full separating Hilbert family the optimizing probability is
unique, so this particular jump-control ambiguity disappears; compatible
row relaxation may remain in its drift. A finite-coordinate passage
to that conclusion requires the stated feature-tail tightness AND
identification of the optimizing probability by all limiting moments.
Without that passage only the finite-feature controlled ledger is
asserted.

For native Borel exteriors, first use the continuous cutoff fields.
HNU's explicit full-receiver correction restores the literal exterior
with its vanishing stagewise tail price. The closed-graph assertion
above is not applied directly to an arbitrary discontinuous exterior.

## D9. What a complete moment limit would give

Assume a common subsequence has tight target paths, tight genuine
probabilities with the uniform first-moment integrability in D24,
and convergent original/compatible source-row occupation measures.
For a separating countable family, D24 makes its moment limit equal
to the target limit. All probabilities in a limiting active-control
mixture then have those same full moments and hence coincide. At each
fixed physical mark their translated feature moments also coincide.
The bound ||d_mu(w)||<=C min(|w|,1), with the declared uniform feature
tails, gives convergence of the joint increments in L2(nu) after a
small-mark split. This is the required collapse of the control-indexed
jump law; averaging finite-feature increments before this identification
would not prove it. Under these explicit identifications, passing D12
on every coordinate gives the
genuine stochastic kinetic measure equation

    d<mu_t,psi>
       =<mu_t,D psi+L_(k_t,<R)psi>dt
          +integral_(|w|<R)<mu_(t-),Delta_w psi>
                                      [N-dt lambda_0 nu]. (D30)

The row k_t(a,w) remains an actual elliptic source-row kernel in the
limit occupation/disintegration sense. In uncompensated notation
D30 has residual generator k_t-lambda_0>=lambda/2 plus the common
synchronous translation jumps. The compensated equation is the
precise meaning.

This conclusion is about the GENUINE contact-image probability,
not just its barycenter. It requires the full separating family;
a finite list of moment equations does not establish D30 for all
physical tests.

With a Dirac initial probability, cutoff approximation of linear
phase tests and the finite truncated second moments show that its
phase mean follows the same kinetic center process D11. Thus y_t=Z_t
in this complete limit. This does not imply mu_t=delta_(Z_t):
the positive residual kinetic diffusion can spread it.

The native colour conclusion D29 and the original height/receiving
budget survive only when their actual source constants and stage
order are included in this passage. The construction does not supply
uniform compactness of every atom, a common density of the genuine
colour images, or the missing spatial communication.

## D10. Why uniform all-atom compactness is not a free consequence

The parent pointed out the following useful diagnostic. Suppose a
fixed compact were claimed to contain every support point uniformly
in kappa. Choose a smooth nonnegative velocity feature psi which
vanishes on that compact and is positive on an outside annulus
reachable by residual marks <R (enlarge the compact test only within
the declared source strip). Then b_psi=0 on the alleged support.
The positive residual row can give <mu,L_res psi>>0, so the target
moment immediately leaves zero. The quadratic mismatch would grow
like kappa unless support is allowed to move.

D10 allows that motion, and D24 pays it by weighted quadratic
tightness. Replacing this weighted conclusion by HNU's endpoint
all-atom compactness would be an error. In particular the complete
limit can be a diffuse genuine measure; its residual diffusion is
not a contradiction to finite-dimensional Caratheodory counts.

The next executable task is to audit D17 and the actual relaxed-law
passage, then test a quantitative relation between the genuine
current D30, its own-height killing, and the common explicit center
law. That relation, rather than another mean-only identity, is the
remaining potential use of this construction.
