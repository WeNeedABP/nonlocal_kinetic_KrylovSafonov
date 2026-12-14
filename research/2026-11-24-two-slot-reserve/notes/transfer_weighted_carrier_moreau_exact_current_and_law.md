# A bounded Moreau objective on the native color carrier

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **WCM38**.
Status: exact variational, current and endpoint lemma; fixed-stage,
finite-annulus actual-law adaptation proved below. Independent audit
requested. The amplitude/decision cross and complete rough-row/copy
comparison remain open. No target regularity claim is made.

## 1. Existing weighted-base work and the specific change

The weighted-carrier representation is not new to this repository.
The following complete sources were checked before this calculation:

- FBO37, potential_filtered_brier_overlap_complete_current_and_endpoints.md,
  blob 166b2fe9a732d3364fcf53deaa3ccc0375588b5e; its matching audit is
  ee5e61683cc9106571fe60f153240ece1652e315. Its full product current
  retains precisely the kind of feature/decision cross relevant here.
- FSL37, potential_filtered_overlap_actual_slo_law.md,
  blob 836c321104cd17a642b13a2b1773b20de99a2913; matching audit
  a9dc3842eee1e6ca0a8eb9264ef28cce6adf56ce. Its positive-mass passage
  is the model for the separate actual-law construction below.
- WPM37, repair_weighted_base_posterior_pair_source_marginals.md,
  blob fe7024df5f550e3b5042f0cbb17171daac6beb1f. Its literal
  posterior/source marginals do not turn a carrier into a physical law.
- QRC37, repair_quadratic_risk_complete_weighted_current.md,
  blob 6087ed009d4a9b09f7e37628c709143ababd3f6b. Its receiving-product
  and full-tail cautions remain applicable.
- QSE37, potential_quadratic_source_envelope_relative_gap_and_current.md,
  blob ffc8eb9089f566b50757e9585d72eb0c371b3139, and QSL37,
  repair_quadratic_source_envelope_actual_law.md,
  blob 6a6785bc7c7751d3f270abc2f932e53d56fc5a68. These supply the
  joint Moreau variational formula and fixed-positive-band continuity
  interface used here.

All these paths are in research/2026-11-23-selected-repair/notes/,
except their explicitly named matching audits. SLO35 was also read
in full at blob 4ffe43a1adbaaf37816e643bd8aa0240c35c258b, with audit
21e5fcde59d9c83bca164248e8b13dd51f7f8cb8. Its generic bounded-test
law construction is used only in its declared finite-annulus scope.

The specific new choice is to apply QSE's Moreau regularization to
EXACT one-hot colors on the weighted carrier v_i^2 mu. Thus a small
native amplitude changes a carrier mass, not a power-feature height
against the full uncolored prior. This is a different objective from
QSE, FBO and the mixed-power gray completion. Its law must be built
for its own raw Euler test. Root independently derived the raw test
and the receiving-weight completion in Section 4.

## 2. Variational definition and bounded insertion influences

Fix a finite original prior mu of mass M, one positive Gaussian
K=K_Gamma, native fields 0<=v_i<=1 with v_0 v_1=0, and

    a_i=v_i^2, a=a_0+a_1<=1,
    nu_i=a_i mu, nu=nu_0+nu_1, U=nu(1).

Here nu can equivalently be represented on phase times {0,1}, with
nu_i on tag i. The observation kernel ignores this auxiliary tag.
This is a variational representation, not an additional physical law.
For now assume both nu_i have positive mass. Fix

    0<p<=1/4, m=2/p, k>=1, c=(k+1)/k.

The one-hot target on carrier tag i is e_i. In the optimum every
off-target source slot is zero. Write t_i(z) for its active source
value, so that the functional is exactly

    Q_car=c inf_(t_0,t_1>=0) sum_i {
       int P^(1-p)[K(a_i t_i^m mu)]^p
                          +k int a_i(1-t_i)^2 dmu},
    P=K(a mu),    Z_car=Q_car-U.                       (W1)

One may restrict 0<=t_i<=1. The infimum is that of QSE on the
finite tagged carrier with the constant one-hot targets. It has
a deterministic minimizer unique nu_i-almost everywhere: the
relaxed-graph compactness, conditional Jensen, and strictly convex
quadratic argument of QSL apply unchanged. A nonzero carrier color
has a nonzero optimized colored mass, by the small constant trial.

Put, at this optimum,

    A_i=K(a_i t_i^m mu), R_i=A_i/P,
    B_i=K(R_i^(p-1)), J_i^obs=K(R_i^p),
    C_i=t_i^m B_i=k t_i(1-t_i),
    t_i+(B_i/k)t_i^(m-1)=1.                           (W2)

The last equation gives the canonical t_i at EVERY phase, including
where a_i=0. This extension is needed when differentiating an
insertion of carrier color i at that phase. Positive colored mass
and the Gaussian give finite B_i and smooth canonical values on
compact source sets, exactly as in QSL. No small-p uniform derivative
bound is inferred from this fixed-band assertion.

The derivative with respect to inserting carrier color i is

    Phi_i=c[(1-p)(J_0^obs+J_1^obs)+p C_i+k(1-t_i)^2]. (W3)

In particular the original-mu raw test and original-field derivative
are

    Psi=sum_i a_i Phi_i,
    d_(v_i) Q_car=2v_i Phi_i.                         (W4)

To verify W3, the base variation is (1-p) times the sum of both
observed powers, the color-i variation is p t_i^m B_i, and the
fidelity variation is k(1-t_i)^2. Variations of both optimized
source and output decisions vanish by their variational equations.
Equivalently the joint loss at source tag i is

    c[(1-p)sum_j f_j(y)^2
                  +p t_i(z)^m f_i(y)^(2-m)+k(1-t_i(z))^2],

integrated against K(y-z)nu_i(dz)dy and minimized in t,f. It is
linear in the carrier measures before these infima. This also proves
concavity and degree-one homogeneity in the carrier measures.

The insertion influences satisfy a useful two-sided bound:

    1<=Phi_i<=C_k:=c(2+k)<=6k.                        (W5)

Indeed pointwise Young gives
(1-p)J_i^obs+p t_i^m B_i>=t_i^2, while the other J term is
nonnegative. Minimizing t_i^2+k(1-t_i)^2 gives 1/c. For the upper
bound, J_j^obs<=1 and

    p C_i+k(1-t_i)^2
       =k(1-t_i)[p t_i+1-t_i]<=k.

Define h_i=Phi_i-1>=0. Direct Fubini in W3, or homogeneity, gives

    Q_car=int sum_i a_i Phi_i dmu,
    Z_car=int sum_i a_i h_i dmu>=0,
    d_(v_i) Z_car=2v_i h_i>=0.                       (W6)

The last sign is specific and useful. Subtracting the true native
baseline does not create a signed material price in this formulation.
It does not make the complete physical current nonnegative.

## 3. The literal covariance derivative

At fixed mu and native fields, define

    V=sum_i p(1-p) int P R_i^p
                            |L^T grad log R_i|^2 dy.

The actual optimized covariance derivative is

    d/ds Q_car(Gamma+2sLL^T)|_(s=0)=c V.              (W7)

This is the ordinary power covariance identity on the SAME carrier
and its actual optimized t_i. Source-minimizer variations cancel;
U has no covariance derivative. For Gamma'=-gamma(t)LL^T the copy
in the Z_car derivative is exactly -c gamma(t)V/2. No second copy
is created by carrier weighting or by the source minimization.

In particular one may insert a declared deterministic QPW covariance
rule into W7. Neither its chosen p k scale nor its payment is assumed
in the present lemma. A different finite-variance or corrected-kernel
observer requires its own literal copy formula; W7 does not replace
it by a common convolution.

## 4. Complete native current and the first unpaid carrier cross

Use the original actual row and generator

    A=Y+L_q, a_floor<=q(z,w)<=b_floor, q(z,w)=q(z,-w),
    Gamma_q(v)=int q(z,w)|v(z+L_t w)-v(z)|^2 nu_sigma(dw),
    A(v^2)=2v A v+Gamma_q(v).

Every integral below uses the oriented stable convention in the
last display. Evenness is at the sending source only. Write primes
for the true receiver z+L_t w and Delta for its increment. The exact
completed physical current of Q_car is

    P_Q=Delta Psi-sum_i 2v_i Phi_i Delta v_i
       =sum_i [a_i' Delta Phi_i+Phi_i(Delta v_i)^2].   (W8)

The receiving weight a_i' in W8 cannot be changed to a_i. This is
the earliest place where declaring nu_i to be a passive physical
population would change the original current.

For the actual gap Z_car, its raw test is Psi-a and its material
gradient is the one in W6. Hence

    P_Z=sum_i [a_i' Delta Phi_i+h_i(Delta v_i)^2]
       =sum_i [a_i Delta Phi_i
                 +2v_i Delta v_i Delta Phi_i
                 +h_i'(Delta v_i)^2].                (W9)

Thus, at a fixed classical stage and positive covariance band,

    dZ_car/dt=int q P_Z dmu dnu_sigma
                 +int sum_i 2v_i h_i A v_i dmu+Copy.  (W10)

The equality follows either from the variational derivative and
the original law's weak equation, or by expanding
Delta(a_i h_i)-2v_i h_i Delta v_i. No time evolution is assigned
to t_i or to the carrier. The source decision is canceled by the
envelope equation, not differentiated as a new native field.

For precision, the first line of W9 is also

    sum_i a_i Delta Phi_i
      +sum_i Delta a_i Delta Phi_i+sum_i h_i(Delta v_i)^2.

Moving its Delta v_i squared part into the last term yields the
second line of W9. Accordingly the first unpaid amplitude/decision
cross, in the decomposition with a nonnegative receiving square, is

    C_amp=2 int q sum_i v_i Delta v_i Delta Phi_i
                                                   dmu dnu_sigma. (W11)

Both W9 and W11 retain every receiving tail. For small marks the
cross is O(|w|^2) at the fixed stage and positive band; its large
marks are bounded by W5 and the native field bounds. It is therefore
an honest full-tail integral. The single source-carrier term
int q sum_i a_i Delta Phi_i is interpreted with the same even
principal-value pairing as the generator. The matched original raw
test has compact support from a_i, so the fixed-stage Dynkin and
localization argument has no noncompact source-test difficulty.

At each fixed time, the source-carrier expression is mathematically
the current of QSE's one-hot targets on nu, transported without
changing the auxiliary tag. Its constant-floor part therefore has
QSE's exact power relaxation, receiving Bregman surplus, and Moreau
square on this finite carrier. For example a declared constant row
a_0>0 retains the BRH lower bound

    c_1 a_0 p^(sigma/2) kappa^(sigma-2) V
                 -C_1 a_0 p^(1+sigma/2) kappa^sigma U. (W12)

All extra receiving squares can be retained. This is a fixed-prior
algebraic application; it does not supply a carrier Markov history.
For the remaining nonconstant row the original reassignment
covariance remains, and W11 remains in the actual native current.
Neither may be discarded when W12 is compared with W7.

## 5. Native sources have a favorable sign; color changes are safe

Assume the SAME original native source inequalities as QSL/GEL:

    A v_i>=-F(t)+delta J_i^src+rho B_i^chain,
    F>=0, J_i^src>=0, B_i^chain>=0.                   (W13)

The observed J_i^obs in W2 is unrelated to J_i^src. By W5-W6 and
v_0+v_1<=1, the full material term in W10 obeys

    int sum_i 2v_i h_i A v_i dmu
       >=-2(C_k-1)M F(t)
          +2delta int sum_i v_i h_i J_i^src dmu
          +2rho int sum_i v_i h_i B_i^chain dmu.       (W14)

The original full curvature and chain-birth terms are retained with
their actual sending weights. In particular the integrated forcing
debit is O(k D), D=M int F, without using a transported posterior
action or paying an auxiliary gray source. The positive source
terms in W14 have not been allocated to W11 or to the copy.

There is also an exact pointwise sign for every native color change.
If the old and receiving active colors differ, write
v=r e_i and v'=r' e_j with i!=j; r=0 or r'=0 is allowed. W9 gives

    P_Z=r^2 h_i(z)+r'^2 h_j(z')>=0.                  (W15)

This also covers departure to, or arrival from, an uncolored source.
Thus a potentially adverse actual completed mark must preserve one
native active color. For such a mark, if its old and new amplitudes
are r and r', its exact scalar expression is

    P_Z=r'^2 h_i'-2r r' h_i+r^2 h_i.                 (W16)

Its sign is not automatic. The elementary fact h_i,h_i'>=0 does
not control the amplitude/decision cross in W11. In particular the
bare bound Phi_i<=C_k has no small-mark factor and cannot be
integrated against the infinite stable mass near zero.

## 6. Coarse and fine endpoints of this exact functional

Jensen gives Q_car>=U. Testing the source with the constant active
value t_i=1/c, exactly as QSE, yields

    0<=Z_car<=[k/(k+1)](N_bin-U),
    N_bin=int P[(B_0/P)^p+(B_1/P)^p],
    B_i=K(a_i mu), P=B_0+B_1.                        (W17)

The notation B_i in W17 is an endpoint array only; it is not the
negative-power backprojection B_i of W2. Define the literal carrier
Brier overlap

    F_car=int B_0 B_1/(B_0+B_1).

For r in [0,1], with t=min(r,1-r),
r^p+(1-r)^p-1<=t^p<=[2r(1-r)]^p. Holder therefore proves

    Z_car<=2^p[k/(k+1)] U^(1-p) F_car^p.             (W18)

This has no additive gray-mass floor. Any genuine native separation
estimate for the literal carrier posterior transfers through W18.
For example, if the applicable native geometry on this same law
proves F_car<=C U exp(-D_age), then

    Z_car<=2^p C^p U exp(-p D_age).                   (W19)

The exponent p in W19 must be retained when selecting a fine age.
FBO's proof supplies its separation mechanism when the positive
supports lie below its declared native height level; that level
cannot be silently replaced by a smaller cutoff for the present
full native v_i. W18 is unconditional; a numerical native fine age
requires the matching original support/height hypotheses.

At a literal two-atom native entrance with each carrier color on
its own atom, let its masses be eta_i>0, U=eta_0+eta_1, and set

    A_i^ent=int P^(1-p)(eta_i K_i)^p,
    eta_i<=A_i^ent<=U.

There is one active source scalar per color, so direct minimization
gives

    t_i=k eta_i/(A_i^ent+k eta_i),
    Z_car=sum_i [k eta_i/(A_i^ent+k eta_i)]
                                      (A_i^ent-eta_i). (W20)

If eta_i>=w_* U, the bracket is at least
k w_*/(1+k w_*). A genuine native coarse Gaussian binary gap
therefore transfers at a structural factor. W20 is an entrance
calculation only; no evolved cohort is replaced by two atoms.

Finally, if only one carrier color is present globally, Q_car=U
exactly: its constant source trial attains Jensen's lower bound.
Uncolored physical mass does not appear in P in W1. This explains
why a small one-color amplitude against uncolored background no
longer creates the isolated rare/common power-feature mechanism.
It is a statement about this changed functional, not a comparison
that can be differentiated on a previously chosen QSE law.

## 7. A genuine actual law for its own raw test

Fix the native classical stage, a finite controlled symmetric
annulus E, the original full stable background, source slack and
strict feasible reference of QSL/SLO, and a closed positive Gaussian
age band [t0,t1]. All parameters are fixed before constructing the
law. Assume the actual entrance satisfies

    int v_i(t0)^2 dmu_t0>=u_* M>0,
    2M int_t0^t1 F(t)dt<=u_* M/2.                    (W21)

These can instead be supplied by the inherited genuine two-cohort
ledger on its declared band. For EVERY feasible original law,
the chain rule and W13 give

    A(v_i^2)>=-2F(t)+Gamma_q(v_i),
    int v_i(t)^2 dmu_t>=u_* M/2.                     (W22)

Thus positive carrier color masses follow from original source
feasibility, independently of the objective or observer.

There is a real trial-prior issue at U=0; positivity on actual
histories alone does not solve it. Here is an explicit regularization
that uses no altered physical population. For 0<zeta<=1 define
auxiliary VARIATIONAL carrier weights

    a_i^zeta=v_i^2+zeta,
    nu_i^zeta=a_i^zeta mu,

and apply W1 to these two tagged carrier measures. The physical law
and original TWO source inequalities are unchanged. These are not
new native fields subject to constraints. Each tagged feature mass
is at least zeta M on every trial prior, and total carrier mass is
at most 3M. The target on each tag is still exactly one-hot. Form
its canonical Phi_i^zeta by W2-W3. The original-mu raw test is

    Psi_zeta=sum_i (v_i^2+zeta)Phi_i^zeta,
    0<=Psi_zeta<=3 C_k.                               (W23)

At fixed zeta>0 QSL's relaxed-graph uniqueness and Gaussian-tail
argument applies to weakly varying tagged carrier measures. The
map mu -> (v_i^2+zeta)mu is weakly continuous on the fixed classical
band. Varying total carrier mass causes no difficulty: it lies in
[2zeta M,3M], and homogeneity reduces locally to fixed mass. Both
tagged colors have positive optimized source mass, so the canonical
backprojections and Phi_i^zeta converge locally on source compacts.
The bound W23 pays occupation tails. Thus delta_w^2 Psi_zeta is
bounded and jointly locally continuous in SLO's required parameters.

SLO consequently constructs a genuine common tag-blind physical law
whose row optimizes THIS regularized raw objective on E, subject
to the original native constraints. Complete the inner lag and
control-regularization limits separately for each zeta. Every such
law satisfies W22. At the fixed stage the fields v_i^2 are globally
uniformly continuous in time; current-time fields evaluated on a
lagged marginal lose at most C_stage times the mesh. Thus the actual
positive band also holds on sufficiently fine lagged priors.

Now let zeta decrease to zero. The unchanged full stable background
and bounded annular proposals give SLO's objective-independent
tightness, one common weak time modulus and control-occupation
compactness. Any limit still satisfies W22 at every time. The same
relaxed-graph argument and uniqueness on this positive band show

    Psi_(zeta_n)(t_n,z_n;mu_n) -> Psi_0(t,z;mu)

whenever these parameters converge and the original two carrier
masses remain at least u_* M/4. Positive limiting colored mass
gives the local Gaussian domination for W2. For example the
constant trial in slot i has improvement at least

    k^2 nu_i(1)^2/[nu(1)+k nu_i(1)]

over its zero source; at the actual optimum this is at most
2k int t_i dnu_i. This supplies a quantitative positive optimized
source mass at fixed p,k on the band, as in QSL. Tightness and W23
upgrade the displayed compact convergence to the occupation/value
convergence required below.

Pass the RAW value gap, not an unregularized selector. At a fixed
source the maximum over the same feasible box changes by at most
Q int_E |delta^2 Psi_zeta-delta^2 Psi_0| dm, where dm=nu_sigma/2
on E and Q is the residual row width. The nonnegative unregularized
value gap of the regularized optimizer is at most twice this bound.
Its occupation integral tends to zero on compact source sets by
the preceding continuity; outside, W23 and physical tightness apply.
The constraints pass through the same occupation limit. Its Borel
even Radon--Nikodym row is therefore feasible and raw-optimal almost
everywhere on its OWN limiting marginal. Replace it by the original
strict reference on the occupation-null exceptional set.

Finally SLO's fixed-row bounded-perturbation uniqueness identifies
that limiting marginal with the ordinary conservative Markov law
of the reconstructed row. Thus a new actual common law for W1 exists
on this declared finite-stage, finite-annulus, positive-age band.
The auxiliary zeta weights disappear. Its current is W10, its
source budget is W14, and all full background receiving tails remain.

The construction optimizes Q_car's raw test Psi. It does not claim
that this same row optimizes Z_car's different raw test Psi-a.
One could separately apply the construction to that bounded test,
but that would specify another objective. No singular-age, zero-slack
or uniform-classical-stage optimizer limit is supplied here.

## 8. What this fallback has and has not achieved

The weighted Moreau choice has bounded native material prices,
a nonnegative gap and material price after subtracting its exact
baseline, a literal fine bound with no gray additive floor, and its
own actual-law construction. Every mark that changes native color
has nonnegative completed current. Isolated uncolored backgrounds
no longer act as common source mass for a tiny colored feature.

The remaining same-color expression W16 is not signed. The first
unpaid algebraic term is W11; the source-carrier rough-row
reassignment covariance is also still present. Applying BRH to the
source-carrier floor pays neither term, and its natural p reserve
has not been upgraded to the desired enhanced scale. A valid next
action is to analyze W16 using the literal W2 response and the
positive same-law sources in W14, while retaining W7 once. Replacing
the receiving carrier by its sending weight would erase the very
term that this note isolates and would invalidate a claimed closure.
