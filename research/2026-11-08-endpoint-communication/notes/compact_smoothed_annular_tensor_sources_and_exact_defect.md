# Compactly smoothed annular tensors: true sources and the exact operator defect

Date: 2026-11-09 UTC. Author: `/root/paired_trace`.
Abbreviation: CAT.
Status: **new auxiliary all-dimensional source and defect identities;
independent audit requested.** The unrestricted target is unresolved.

The compact mollifier in this note is essential to the summable defect
estimate. The resulting tensor is a sum of annular tensors smoothed at
different radii. It is neither the exact unsmoothed finite-core tensor
nor one fixed convolution of that tensor.

## 1. Precise inputs and the added interface

The complete relevant arguments in JSF, SSR, GSB, EAS, SLC and RIC were
read. Their frozen sources are listed at the end. GSB already gives an
all-dimensional smooth birth carrying the unsmoothed tensor as a bounded
latent matrix mark. EAS instead puts the scalar annular tensor itself in
the positive birth and pays its discrete annulus reveal. EAS's cusp
derivative argument does not apply to rough angular rows in higher
dimension. The present construction adds three different statements:

1. A compactly smoothed annular tensor, with a specified isotropic
   background, is a finite sum of true positive birth populations whose
   revealed direction and annulus labels have paid actual-law costs.
2. The complete revealed instantaneous birth has an integrated normalized
   curvature-current bound in every dimension and every order.
3. Replacing the exact core tensor by this annularly smoothed tensor
   leaves an explicit signed even stable-type operator. Its action on
   the original common field is paid by that field's original receiving
   curvature, without derivatives of any phase density. The copied
   information current contains a further receiver/posterior term,
   displayed below; it is not paid merely by this weak-action bound.

Fix `d>=1`, `0<sigma<2`, and an actual predictable increment-even row

    n_z(w)=k_z(w)|w|^(-d-sigma),     lambda_*<=k_z<=Lambda_*.

The incoming variable z may retain the whole physical history and its
immutable tag. Its phase projection is `(x,v)`. All prior measures below
may be singular. No new state-only coefficient or Markov uniqueness is
imposed. Let `p_s` be the additive isotropic stable probability density
and `g_tau` the same independent reflected kinetic copy as in GSB, of
fixed amplitude below `lambda_*`.

Choose once an even nonnegative smooth function `phi`, supported in
`B_1`, with integral one. Put `phi_a(y)=a^(-d)phi(y/a)` and
`M_a psi=phi_a*_v psi`. Constants may depend on this one fixed choice.

## 2. Annular tensor smoothing and a finite positive direction frame

For the original annulus `a/2<|w|<=a`, let

    B_a(z,r)=1_(0<|r|<a)|r|^(1-d)
       int_(max(a/2,|r|))^a (q-|r|)q^(-1-sigma)
                                   k_z(q r/|r|)dq,
    Bbold_a(z,r)=(r/|r|) tensor (r/|r|) B_a(z,r).
                                                               (CAT1)

This is exactly the difference of SSR's radii a and a/2. It is a finite
positive matrix kernel supported in `B_a`; its trace mass lies between
two structural positive multiples of `a^(2-sigma)`. Define

    K_a(z,r)=a^(sigma-2)(Bbold_a(z,.)*phi_a)(r).
                                                               (CAT2)

Then `K_a` is positive semidefinite, even, supported in `B_(2a)`, and

    ||D_r^m K_a(z,r)|| <= C_m a^(-m) p_(a^sigma)(r),  m=0,1,2.
                                                               (CAT3)

Indeed the L1 mass of `B_a` is `O(a^(2-sigma))`; differentiation falls
only on `phi_a`. Its derivative bound is `C a^(-d-m)` and its support
after convolution is `B_(2a)`, where `p_(a^sigma)>=c a^(-d)`.
There is no derivative of the original angular or incoming row.

Write `p=p_(a^sigma)` temporarily, and fix `C_0` such that every entry
of `K_a` has absolute value at most `C_0 p`. Choose

    M=C_0+1,        B=2M(d-1)+1.

Use the following N=`d^2` fixed unit rank-one projectors:

    P_i=e_i tensor e_i,
    P_(ij,+)=((e_i+e_j)/sqrt(2)) tensor ((e_i+e_j)/sqrt(2)),
    P_(ij,-)=((e_i-e_j)/sqrt(2)) tensor ((e_i-e_j)/sqrt(2)), i<j.

Define their coefficient densities by

    beta_i=(K_a)_(ii)+[B-2M(d-1)]p,
    beta_(ij,+)=2Mp+(K_a)_(ij),
    beta_(ij,-)=2Mp-(K_a)_(ij).

They obey, uniformly in the retained original history,

    c p<=beta_l<=C p,
    |D^m beta_l|<=C a^(-m)beta_l, m=1,2,
    sum_l beta_l P_l=K_a+Bp I.
                                                               (CAT4)

The last identity includes all diagonal contributions of both signs.
For each pair `(i,j)`, their diagonal contribution is `2Mp` at i and j,
and their off-diagonal contribution is exactly `(K_a)_(ij)`.

Put `pi_l=1/N`. Choose one structural `A_*` at least N times the
largest possible integral of any `beta_l`, and set

    h_(a,l)=N beta_l/A_*.
                                                               (CAT5)

Every h is a true positive even increment density of mass in a fixed
interval `[c_*,1]`, not separately normalized at each state. It satisfies

    h_(a,l) comparable with p_(a^sigma),
    |D^m h_(a,l)|<=C a^(-m)h_(a,l), m=1,2,
    h_(a,l)(z,r)<=C a^sigma |r|^(-d-sigma),
    sum_l pi_l h_(a,l)P_l=(K_a+Bp_(a^sigma)I)/A_*.
                                                               (CAT6)

This finite frame is optional if only the trace birth is wanted. It
allows every matrix component used here to be attached to a fixed
revealed projector whose positive population has its own scores. It
does not reveal an arbitrary continuously varying posterior matrix.

## 3. Arbitrary-prior instantaneous birth current

For any finite incoming colored history measures `mu_i`, define

    P_i^(a,l)(o)=int mu_i(dz) int h_(a,l)(z,r)
                                  g_tau(o-z-(0,r))dr.
                                                               (CAT7)

Differentiation in the observed velocity can fall on h or on the fixed
copy. Therefore its first and second relative scores have the scale

    rho=max(a,tau^(1/sigma)).

CAT6 also compares `P_i^(a,l)` componentwise, with structural constants,
to `(mu_i*_v p_(a^sigma))*g_tau`. Both statements remain valid for
singular priors, arbitrary tag proportions, and history-dependent rows:
the receiving kernel is differentiated with the incoming state fixed.

Attach any actual latent even future coefficient in the fixed
structural interval. Let `C_(a,l)(tau)` be CBR's nonnegative paired
curvature-current majorant and let `r_(a,l)` be the corresponding Bayes
risk. The same score proof as GSB14 gives

    C_(a,l)(tau)<=C r_(a,l)(tau)/(a^sigma+tau).
                                                               (CAT8)

For clarity, the posterior b has
`|D_v^2 b|<=C rho^(-2)b(1-b)` and comparable ambiguity over shifts of
size at most rho. The paired small-mark majorant is at most
`C b^2(1-b)^2 |w|^2/rho^2`; the completed-square bound for large marks
is `C b^2(1-b)^2`. Integration against the full stable measure gives
`C rho^(-sigma)r`. No regularity of the latent coefficient is used.

Fix R, write `gamma=2-sigma`, `a_j=R 2^(-j)` for `j>=0`, and put

    q_j=(1-2^(-gamma))2^(-j gamma).
                                                               (CAT9)

Reveal BOTH finite direction l and discrete annulus j. Then

    r_rev=sum_(j,l) q_j pi_l r_(a_j,l),
    C_rev=sum_(j,l) q_j pi_l C_(a_j,l),
    int_0^H C_rev(tau)/r_rev(tau)dtau
                  <=C[1+log(1+H/R^sigma)].
                                                               (CAT10)

Here and below an absent tag has zero current. To verify CAT10, the
reference risk after velocity convolution by `p_u` is nondecreasing
in u. CAT6 compares each direction's risk with that same reference
risk at `u=a_j^sigma`. This reference risk decreases in j, whereas
`1/(a_j^sigma+tau)` increases. The negative covariance/Chebyshev
inequality gives

    C_rev/r_rev<=C sum_j q_j/(a_j^sigma+tau).

Integrating and using `sum_j j q_j<infinity` proves CAT10. In particular
there is no fine-copy logarithm left. This argument is for the revealed
instantaneous birth, not a hidden posterior or positive-age descendant.

## 4. Genuine marked channels, paid labels, and exact tensor birth

Choose `kappa_R=c R^(-sigma)` with c sufficiently small and use actual
disjoint source channels

    kappa_R q_j pi_l h_(a_j,l)(Z_(t-),r)dr dt.
                                                               (CAT11)

Their sum is at most half the original stable lower floor. Indeed
CAT6 bounds it by

    Cc sum_j (a_j/R)^2 |r|^(-d-sigma),

whose geometric sum is finite. Thus fresh thinning of the SAME original
jumps implements every source; its actual POSTstate and future are
unchanged. The variable compensator `a_(j,l)(t)` is bounded above by
`kappa_R q_j pi_l` even with the whole history and tag retained.

For `f>=0`, `int f<=1-vartheta`, use the exact SSR variable-compensator
weight

    W^(j,l)_(t,tau)=1+(kappa_R q_j pi_l)^(-1)
       int_0^t f(tau+t-s)[dN_(j,l)(s)-a_(j,l)(s)ds],
    rho_(t,tau)(j,l,dz,dI)
       =q_j pi_l E[W^(j,l)_(t,tau) delta_(Z_t,I)].
                                                               (CAT12)

It is positive with floor vartheta and is a true diagonal martingale,
also conditionally on the initial tag. Against the ordinary population
with independent dummy labels, its JOINT total variation is bounded by

    delta_R<=kappa_R^(-1/2)||f||_2
                         sum_(j,l) sqrt(q_j pi_l)
            <=C R^(sigma/2)||f||_2.
                                                               (CAT13)

The finite direction label costs the factor `sqrt(N)`. The geometric
annulus labels have summable square roots. This joint bound retains
physical state and tag; it does not assume a source event is independent
of its actual future.

Let `J_j^i` be the original JSF tensor of the annulus `(a_j/2,a_j]`,
averaged under the SAME ordinary incoming prior `mu_i`, and set

    Jtilde_R^i=sum_j (J_j^i*_v phi_(a_j)),
    Xi_R=sum_j q_j p_(a_j^sigma).

The projector-weighted aggregate TRUE birth is exactly

    Gbold_R^i=(1/A_*){
        (1-2^(-gamma))R^(sigma-2) Jtilde_R^i
                           +B I (mu_i*_v Xi_R)}.
                                                               (CAT14)

Its trace is the unweighted positive aggregate birth. This is an exact
matrix identity with fixed projector labels; it is not an inference
that an arbitrary matrix weighting preserves a scalar score.

Each bin's actual phase source is
`q_j pi_l f(tau)(g_(j,l)-m_(j,l))`, with its true incoming subpopulation
`m_(j,l)<=mu`. Its spatial directed reaction vanishes. SLC gives
`S_+/(r_rho+eta)<=f/vartheta`, retaining the POSTfield or immutable-tag
source square and the receiving refit. The four complete signed current
faces and the extra revealed information are paid by CAT13 exactly as
in GSB/DRS. Positive parts of currents are not transferred by TV.

The aggregate normalized source kernel has the bound `C R^sigma nu`
and uniformly bounded sub-sigma receiver moments for `R<=1`. LHP's
even receiving pairing and actual POSTsource conditioning therefore
retain its original native field/action budget. At orders at most one,
one uses those sub-sigma moments, not a nonexistent first moment of the
large stable source marks. All statements use the actual physical law.

## 5. Exact full-core defect is one bounded signed stable-type row

Write `L_j` for the original annular operator and

    n_j(z,r)=1_(a_j/2<|r|<=a_j)k_z(r)|r|^(-d-sigma),
    m_j(z)=int n_j(z,r)dr.

For a smooth phase test psi, exact commutation of constant velocity
translations gives

    <div_v div_v Jtilde_R,psi>
                    =sum_j <mu,L_j M_(a_j) psi>.

Consequently the SAME-density forward equation is exactly

    partial_t mu+v.grad_x mu
       =div_v div_v Jtilde_R+D_R^*mu+L_(>R)^*mu,
    D_R=sum_j L_j(Id-M_(a_j)).
                                                               (CAT15)

All original large marks are still present. No transport is altered by
CAT15, because its unknown remains mu.

There is a useful exact receiving representation. For each j let

    d_j(z,r)=n_j(z,r)+m_j(z)phi_(a_j)(r)
                                      -(n_j(z,.)*phi_(a_j))(r).
                                                               (CAT16)

Then `d_j` is even and signed, and

    L_j(Id-M_(a_j))psi(z)
                         =(1/2)int delta_r^2 psi(z)d_j(z,r)dr.
                                                               (CAT17)

One direct check uses

    delta_y^2 delta_w^2 psi
       =delta_(w+y)^2 psi+delta_(w-y)^2 psi
                                      -2delta_w^2 psi-2delta_y^2 psi.

The left side of CAT17 is `-(1/4)int n_j(w)phi_(a_j)(y)` times
this identity. Evenness makes its two translated terms equal. This
derivation takes no derivative of n_j, including at its annular edges.

For almost every nonzero r the sum `d_R=sum_j d_j` converges absolutely,
and

    |d_R(z,r)|<=C |r|^(-d-sigma)1_(|r|<=2R).
                                                               (CAT18)

Indeed the n_j have disjoint annular supports, whereas

    m_j phi_(a_j)+(n_j*phi_(a_j))
                     <=C a_j^(-d-sigma)1_(|r|<=2a_j).

For fixed r the sum runs only over `a_j>=|r|/2`; its geometric maximum
is at the smallest such radius. Thus it is bounded by
`C|r|^(-d-sigma)`. Symmetric second differences justify CAT17 after
summing: the original tensor masses sum like `R^(2-sigma)`, and CAT18
is integrable against the C2 Taylor remainder.

Each d_j also has zero second-moment matrix. In fact the second moment
of `n_j*phi_(a_j)` is the second moment of n_j plus m_j times that of
`phi_(a_j)`, since both first moments vanish. Thus the same is true of
d_R. For a bounded fourth-velocity-derivative test one has the stronger
weak estimate

    |D_R psi|<=C R^(4-sigma)||D_v^4 psi||_infinity.

This follows directly by applying the second-difference estimate to
`L_j(Id-M_(a_j))`, at cost `a_j^(4-sigma)`, and summing. It is not a
pointwise smallness estimate for the signed row against arbitrary
measurable tests or for an unregularized posterior.

In particular, for ANY common field F with finite original curvature,

    |D_R F(z)|<=C int |delta_r^2 F(z)|nu(dr),
    int |D_R F|dmu<=C int dmu int |delta_r^2 F|nu.
                                                               (CAT19)

This is uniform in R and uses the incoming original prior, not a free
ballistic fan, a shifted source prior, or density derivatives. It applies
equally to a weighted actual prior when the tensor and row on both sides
are formed under that same weight. The available raw TSC curvature
budget pays this weak common-field action on its OWN occupation.

Compact support of the mollifier matters. If `phi_a` is replaced here
by `p_(a^sigma)`, the crude term `m_j p_(a_j^sigma)(r)` has size
`|r|^(-d-sigma)` for EVERY sufficiently small annulus. The above absolute
row summation then fails. The stable background in CAT4 is only a
positive source background; it is not used to smooth the operator
tensor in CAT15.

## 6. The copied information defect and its remaining term

CAT19 is not a bound for the complete copied information current. To
make the distinction exact, put

    p_i=mu_i*g_tau,       p=p_0+p_1,       b=p_1/p,
    Q_j^i=J_j^i*g_tau,    Qtilde_j^i=(J_j^i*phi_(a_j))*g_tau.

The difference between the raw and smoothed core information currents
is precisely

    I_D=sum_i <(D_R^*mu_i)*g_tau, 2i b-b^2>.
                                                               (CAT20)

For example, the raw tensor expression is
`2int (Q^1-bQ):D_v^2 b-2int Q:(grad_v b tensor grad_v b)`, with
`Q=sum_j(Q_j^0+Q_j^1)` and `Q^1=sum_j Q_j^1`; its smoothed counterpart
uses the corresponding tilde tensors, and their difference is CAT20.
The original copy generator, large-mark remainder and physical
transport terms are unchanged.

Write `H_R(z,r)=d_R(z,r)|r|^(d+sigma)`. It is a bounded SIGNED even
multiplier. Under the original copied prior define

    hbar(o,r)=E[H_R(Z,r)|O=o],
    c_D(o,r)=Cov(I,H_R(Z,r)|O=o).

The elementary perspective jump identity gives exactly

    I_D=int p(o)int {
           c_D(o,r)delta_r^2 b(o)
                    -hbar(o,r)[b(o+(0,r))-b(o)]^2}nu(dr)do.
                                                               (CAT21)

The second term is not automatically favorable because hbar can be
negative. CAT18 bounds its coefficient, not its sign.

For a common field F, set

    m(o)=E[F(Z)|O=o],          e(o)=b(o)-m(o),
    C_rF(o)=E[delta_r^2 F(Z)|O=o],
    K_F(o,r)=delta_r^2 m(o)-C_rF(o).

Then CAT21 splits exactly into

    I_D=int p int c_D C_rF nu
       +int p int {c_D[K_F+delta_r^2 e]
                          -hbar(Delta_r b)^2}nu.
                                                               (CAT22)

The absolute value of the first line is bounded by the right side of
CAT19: `|c_D|<=C` and conditional expectation returns the original
prior. This is a genuine copied-current payment by original common-field
curvature, with no inverse-copy derivative loss. The second line retains
the physical-receiver/observed-posterior commutator, the fidelity refit,
and the signed square. RIC explains why K_F cannot simply be replaced
by physical velocity curvature, even when F is a common spatial field
with perfect instantaneous label fidelity. No bound for this second
line is claimed here, and a pure raw-action bound is not substituted
for it. The special signed row CAT16 may still permit a temporal bound;
that requires a separate argument.

All identities hold first at positive copy time with justified compact
cutoffs. CAT18 and the fixed copy scores give the ordinary finite
positive-copy integrability. A fine-copy limit must retain the source
terms, true physical lower face and other three faces of the current.

## 7. Transport and scale commutators are not omitted

CAT15 changes only the flux, so it has no new transport term. If instead
one evolves an actual velocity-smoothed prior `M_a mu`, the exact formula
at constant a is

    (partial_t+v.grad_x)(M_a mu)
       =M_a[(partial_t+v.grad_x)mu]+div_x K_a^transport[mu],
    K_a^transport[mu](x,v)=int y phi_a(y)mu(x,v-y)dy.
                                                               (CAT23)

This is an identity of distributions. It follows by writing
`v=(v-y)+y` inside the convolution. At a differentiable changing scale,
the additional term is `a'(t)partial_a(M_a mu)`; in the directed
`partial_t-partial_tau` balance its coefficient is the corresponding
directed derivative of a. Piecewise radius changes have genuine finite
selection faces. DRS pays particular actual-population TV faces, not an
unwritten derivative of the tensor or of this smoothing commutator.

An instantaneous CAT7 birth need not remain a convolution under its
arbitrary actual future row. CAT23 is therefore not used to propagate
CAT8. Further, CAT14 is an ORDINARY-prior birth tensor in the additive
compensated-count construction. The weighted tensor in the current of
CAT12 is formed under its own weighted prior. These two tensors are not
identified by the small joint-TV allowance.

## 8. Exact remaining obligation

The supported gain is an all-dimensional true-source realization of a
specified annularly smoothed tensor, including finite projector labels,
with a finite revealed born-current clock. Its difference from the full
original core is an explicit signed stable-type row whose raw common-field
action is paid without density derivatives. Its copied information
defect retains the second line of CAT22. Positive physical age, the
ordinary/weighted tensor distinction, and that receiver/posterior
commutator are unresolved. None is supplied by a formal local diffusion
interpretation of the positive tensor.

The next executable action is to insert CAT14 and CAT22 in ONE actual
directed source balance, including the negative true birth/refit square,
and test a signed temporal cancellation for the remaining row CAT16.
An instantaneous tensor comparison alone does not close the target.

## Frozen source ledger

- JSF, `exact_positive_jump_segment_flux.md`,
  `e0188708ab2e323db9494e2faa0de5e1eea961cf`.
- SSR, `actual_segment_tensor_source_and_aligned_clock.md`,
  `8f47f6ada11c42eeccc6981fd85bf13532666ea2`.
- GSB, `gamma_stable_receiver_dyadic_reveal_born_current.md`,
  `cfb435dc4e0f691e35cec53661e0001c5776df42`; this records the exact
  additive stable/copy score primary-source check used here.
- EAS, `enhanced_annular_segment_receivers_and_born_current.md`,
  `82d96c4214e4f1670b56d9ffdcda025aee382d0f`.
- SLC, `segment_source_finite_positive_log_clock.md`,
  `6f839e31065f19a7f1d23f904088410ed41dde6e`.
- RIC, `raw_field_insertion_and_receiver_posterior_commutator.md`,
  `f9e9157554d5f8b78ac50cce236b7fba2271027d`.
- LHP, `long_history_aligned_cohort_budget_and_log_pressure.md`,
  `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- DRS, `dyadic_segment_radius_selection_and_regularized_pressure.md`,
  `c4820fec4f07e483e4896b82d268cd71a911dd2a`.
