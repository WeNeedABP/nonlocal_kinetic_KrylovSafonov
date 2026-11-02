# Expanding receiving balls and the critical stable tail improve spatial information

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.
The expanding-ball observation was independently found by `/root/copy_current`;
the weak-critical-stable-tail sharpening was proposed by `/root`.
The unrestricted Holder target and the remaining kinetic communication
estimate are not resolved here.

Dependencies read in full: CRP,
`physical_common_receiving_posterior_trace.md`, frozen
`cbd4848fdb39c43531bd92e4050d6742d4954710`; SPI,
`covariance_source_paid_spatial_information.md`, frozen
`672669c451e79d66766b349ce2bbd14f119d4da1`; MRP1--3,
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`; DSC3--4,
`../../direct_same_time_contact_overlap_reduction_20261027a.md`; and NBM,
`../../near_binary_uniform_microscopic_copy_budget_20261027a.md`.
The source versions of those inherited notes remain in the repository.

## EBR1. One actual law and its genuine receiving trace

Use the same EPM law as CRP/SPI. Its original predictable even stable row
has lambda<=k<=Lambda, its initial binary label is I, and its actual ordinary
and receiving posterior has the common trace gamma supplied by CRP. Set

    m(t,x)=E[I|X_t=x],
    r_X(t)=E m(t,X_t)(1-m(t,X_t)),
    r_Z(t)=E B_t(1-B_t),
    H_X(t)=E h2(m(t,X_t)), H_Z(t)=E h2(B_t).

Let r0=r_Z(0), H0=H_Z(0), L=r_Z(T)-r0 and epsilon=H_Z(T)-H0.
CRP gives actual physical-jump costs D2(t), DKL(t) with

    integral_0^T D2(t)dt<=L,
    integral_0^T DKL(t)dt<=epsilon,

where

    D2(t)=integral mu_t(dx,dv) integral k(t,x,v,u-v)
                  |gamma(t,x,u)-gamma(t,x,v)|^2 |u-v|^(-d-sigma)du,

and DKL has the factor KL(gamma(t,x,v)||gamma(t,x,u)) instead.
Other continuous, nonphysical-jump and terminal information losses remain
as unused nonnegative budget. As before, gamma equals ordinary B only on
the ordinary time-phase measure where that equality is used.

## EBR2. The receiving ball should expand with the incoming cutoff

For every fixed R>0 define the legal receiving mean

    q_R(t,x)=|B_R|^(-1) integral_(B_R) gamma(t,x,u)du.

CRP14 makes this a Borel function for dt mu_t^X-almost every (t,x).
For |v|<=R and u in B_R, |u-v|<=2R. Hence the full stable lower row
and Jensen give

    D2(t)>=c_d,sigma lambda R^(-sigma)
       integral_(|v|<=R) |gamma(t,x,v)-q_R(t,x)|^2 mu_t(dx,dv), (EBR2.1)

where c_d,sigma=|B_1| 2^(-d-sigma)>0. The factor R^d from the receiving
volume cancels the R^(-d) in the kernel lower bound. The diagonal u=v
has zero receiving Lebesgue measure, so it causes no exception.

Put J_R=1_(|V_t|<=R) and m_R(t,x)=E[I|X_t=x,J_R=1], with an arbitrary
bounded value where the conditional event has zero probability. At fixed
(t,x), m_R is the conditional mean of gamma on that truncated incoming
velocity law and minimizes its squared error among constants. Therefore

    E[J_R m_R(1-m_R)]
      =E[J_R gamma(1-gamma)]+E[J_R(gamma-m_R)^2]
      <=r_Z(t)+C R^sigma D2(t).

Using m_R as an estimator of I on all velocities adds at most
p_R(t)=P(|V_t|>R). Conditional-mean optimality for m consequently yields

    r_X(t)<=r_Z(t)+C R^sigma D2(t)+p_R(t).             (EBR2.2)

This is the same exact conditional-variance argument as SPI2, with a
stronger geometric lower coefficient. It does not require ordinary
conditional velocity densities or regularity of gamma.

If sup_t E|V_t|^beta<=K_beta for any beta>0, integrate EBR2.2, use
r_Z(t)<=r0+L, and optimize R. For 0<L<=1,

    integral_0^T r_X(t)dt
       <=T r0+C[(1+R^sigma)L+R^(-beta)]
       <=T r0+C L^(beta/(sigma+beta)).                (EBR2.3)

The constants include the fixed horizon and moment bound. At L=0 let
R increase to infinity. The exponent no longer contains dimension.
This replaces SPI2.4's beta/(d+sigma+beta) wherever only its stated
moment premise is available. Dimension still enters structural constants.

For binary I one has exactly E|I-m(t,X_t)|=2r_X(t), with no square-root
loss in converting this spatial risk to a time-integrated L1 color error.

## EBR3. A weak critical stable tail holds on the unchanged actual law

The actual predictable row, increment evenness and zero symmetric-truncation
drift imply, for every a>0,

    V_t-V_0=M_t^a+integral_0^t integral_(|w|>a) w N(ds,dw),

where M^a is the compensated small-jump martingale. Changing the standard
truncation to radius a contributes the integral of w k over a symmetric
finite annulus; this is exactly zero by increment evenness. No first
moment of the untruncated large-jump sum is needed for this decomposition.
There are finitely many jumps of size greater than a on each finite horizon,
almost surely, because their expected count is finite.

The original upper row gives

    E trace <M^a>_T<=C_d,sigma Lambda T a^(2-sigma),
    E N([0,T]x{|w|>a})<=C_d,sigma Lambda T a^(-sigma).

If no jump exceeds a=R/2 and sup_t|V_t-V_0|>R, then
sup_t|M_t^a|>R. Vector L2 Doob and the large-jump count estimate thus prove

    P(sup_(0<=t<=T)|V_t-V_0|>R)
          <=C_d,sigma Lambda T R^(-sigma),  R>0.     (EBR3.1)

One may cap the right side at one. This is a weak sigma-tail bound, NOT
a finite critical sigma moment. It is uniform over the complete original
predictable row and does not require a Markov property or a row approximation.

If |V_0|<=R0 almost surely, then for R>=max(1,2R0),

    sup_t P(|V_t|>R)<=C_d,sigma Lambda T R^(-sigma).  (EBR3.2)

More generally the same conclusion with a changed constant follows from
a weak-sigma initial tail. Indeed
P(sup|V_t|>R)<=P(|V_0|>R/2)+P(sup|V_t-V_0|>R/2).

The source check for the sharp family is explicit. MRP1 allows a prescribed
initial law and only imposes a beta moment for its GENERAL statement; that
statement by itself does not imply a critical stable tail. However the two
raw sharp anchors have bounded velocities, and DSC3--4's alternative
common receiving density is supported in one FIXED finite velocity annulus.
Either allowed sharp two-anchor initialization therefore has |V_0|<=R0
with structural R0. EPM preserves that exact initial law and the full even
row, so EBR3.2 applies to its selected replacement without changing the law.

The same proof conditionally after a bounded actual stop tau gives

    P(sup_(0<=u<=delta)|V_(tau+u)-V_tau|>R | F_tau)
                   <=C Lambda delta R^(-sigma),     (EBR3.3)

within the available horizon. It also gives the corresponding weak tail
for the deviation of X from its starting free flight, since that deviation
is at most delta times the velocity increment supremum. This last estimate
is only weak/Wasserstein control; it is not an actual overlap theorem.

## EBR4. The sharp-family spatial risk is at most C sqrt(L)

Assume the bounded-initial-velocity or weak-sigma-tail premise of EBR3.
Insert p_R<=C R^(-sigma) in EBR2.2 and choose R of order L^(-1/(2sigma)),
enlarged to the fixed threshold in EBR3.2. Then

    integral_0^T r_X(t)dt<=T r0+C sqrt(L),             (EBR4.1)
    integral_0^T E|I-m(t,X_t)|dt<=2T r0+C sqrt(L).     (EBR4.2)

At L=0 these follow by increasing R. For non-small L enlarge C. The
exponent one half is independent of both dimension and stable order;
all constants still have their declared structural dependence. No critical
moment, phase density or uniformity as sigma approaches an endpoint is
claimed. For the pure-initial-label sharp family r0=0 and L<=C alpha.

## EBR5. The entropy comparison improves with the same ball

Convexity in the receiving Bernoulli parameter gives

    DKL(t)>=c lambda R^(-sigma)
                E[J_R KL(gamma(t,Z_t)||q_R(t,X_t))].

Its conditional decomposition is

    E[KL(gamma||q_R)|X,J_R=1]
      =KL(m_R||q_R)+h2(m_R)-E[h2(gamma)|X,J_R=1].

The same truncation-indicator entropy chain rule as SPI3 therefore proves

    H_X(t)<=H_Z(t)+C R^sigma DKL(t)
                       +h2(p_R(t))+p_R(t)log 2.      (EBR5.1)

All statements use the lower-semicontinuous KL conventions. With only a
beta moment, optimization now gives, a=beta/(sigma+beta),

    integral_0^T H_X(t)dt
        <=T H0+C epsilon^a[log(e/epsilon)]^(1-a).     (EBR5.2)

With the weak-sigma tail of EBR3, choose R^sigma of order
sqrt(log(e/epsilon)/epsilon). This yields

    integral_0^T H_X(t)dt
        <=T H0+C sqrt(epsilon log(e/epsilon)).        (EBR5.3)

The zero-loss value is understood by increasing R, and non-small epsilon
is absorbed into C. For pure initial labels, SHC gives
epsilon<=2L log(e/L), hence

    integral_0^T H_X(t)dt<=C sqrt(L) log(e/L).         (EBR5.4)

## EBR6. Full-row readout and receiving-source consequences

Let P_h be the verified compatible stable-copy convolution, h>0, and let
b_h(t,o) be ANY Borel readout in [0,1]. The relative second derivative
bound for the additive copy, or its absolute L1 second derivative bound,
gives |L_j P_h b_h|<=C Lambda_j/h for every nonnegative even testing row
j<=Lambda_j. Thus, for the SAME fixed readout on both sides,

    T_h[b_h;F]-T_h[b_h;m]
          =2 E[(F(t,Z_t)-m(t,X_t)) L_j P_h b_h(Z_t)].

In the sharp family take F=clip U and its ORIGINAL noisy posterior b_h.
MRP gives sup_t E|F-I|<=C alpha, and EBR4 gives integrated spatial error
C sqrt(L). Consequently

    integral_0^T |T_h[b_h;F]-T_h[b_h;m]|dt
                   <=C (alpha+sqrt(L))/h.            (EBR6.1)

With F replaced by I and the original I-posterior as readout, the alpha
term is absent. Combining that version with MSC/OPH improves SPI4.3--4
by replacing L^(beta/(d+sigma+beta)) with sqrt(L), in the present tail scope.

Likewise SPI5's exact weighted receiving comparison becomes

    integral omega |gamma_post-m(x)|^2 d beta
           <=2L+C c_* sqrt(L)

for pure initial labels and a FWT weight with
sup_t Lambda integral q_t(w)nu(dw)<=c_*. The original clipped profile
has the corresponding bound with its separately paid canonical-clock
trace added. No first-power small-mark integral is inferred from it.

## EBR7. An explicit shrinking-horizon spatial-color reduction

This corollary concerns the ACTUAL residual row j=k-A, with fixed
0<A<=lambda/2, and the original clipped sharp profile F. Its current
below the cutoff is paid by NBM5, applied to the ORIGINAL law and color.
Let gamma_NBM=sigma/(2d+3sigma+2), choose any fixed p>0, and put
h_alpha=alpha^p and S_alpha=p log(1/alpha). For sufficiently small alpha,
S_alpha<=sigma/alpha. NBM1.3 and the explicit signed balance in NBM5 give

    integral_0^T integral_0^(h_alpha) |T_j[b_h;F]| dh dt
       <=C {S_alpha^(-gamma_NBM)
             +alpha^gamma_NBM [log(e/alpha)]^(1-gamma_NBM)
             +h_alpha+S_alpha^(-1)
             +sqrt(h_alpha alpha)+h_alpha alpha}.   (EBR7.1)

The summed-current absolute value on the left is bounded by NBM's stronger
absolute channel integral. The right side tends to zero. No such estimate
is being asserted for a different prior or for the full row k below zero
copied horizon.

For h_alpha<=h<=H, EBR6.1 applies directly to the same residual testing
operator and the SAME original F-posterior. Therefore

    integral_0^T integral_0^H
      |T_j[b_h;F]-1_(h>=h_alpha)T_j[b_h;m]| dh dt
       <= right_side_of_EBR7.1
                  +C(alpha+sqrt(L)) log(H/h_alpha).  (EBR7.2)

Here h_alpha<H for small alpha. Since L<=C alpha, the final term tends
to zero. This is an explicit full-copied-horizon reduction to a spatial
color with the original readout, while the spatial-color test current is
deliberately omitted on the shrinking microscopic interval. Its own
integrability at h=0 is not asserted. The diagonal limit is justified by
the displayed uniform quantitative estimates, not by interchanging two
uncontrolled limits. No finite-bin law is substituted for the actual law.

## EBR8. Remaining obligation

The true source trace now gives a stronger intrinsic spatial-purity bound,
and for the sharp family that bound is O(sqrt(L)). All original small jumps
remain and the current can be reduced to a spatial color on an explicitly
shrinking copied horizon. The spatial color has no proved spatial or
temporal derivative. Its signed coefficient covariance, the kinetic
transport, and the actual time/copied-horizon/exit faces still need a
favorable estimate. Neither the tail bound nor the expanding receiving
average establishes positive structural communication.

## EBR9. The abstract global tail exponents are sharp

This is a STATIC information/Dirichlet calibration, not an actual kinetic
evolution, classical solution, or target counterexample. It shows why a
better exponent cannot follow from only the abstract premises used above.

Fix three distinct spatial points x_0,x_1,x_* in one bounded set and a
smooth function Phi:R^d->[0,1], equal to one near e_1, zero near -e_1,
and compactly supported. For R increasing to infinity choose p=R^(-beta).
At x_* place probability p/2 on each phase velocity -R e_1 and R e_1,
with respective labels zero and one. At x_0 and x_1 put the remaining
probabilities (1-p)/2 with velocity zero and labels zero and one.
The label prior is exactly balanced, its ordinary phase posterior is pure,
and its spatial risk is r_X=p/4.

Use the full constant stable row k=1. Define the common phase/receiver
function to be constant zero at x_0, constant one at x_1, and
gamma(x_*,v)=Phi(v/R). This is a legitimate Borel receiver extension for
this static measure. Its full quadratic receiver energy is

    D=p R^(-sigma) C_Phi,
    C_Phi=(1/2) sum_(a in {-e_1,e_1})
              integral |Phi(u)-Phi(a)|^2 |u-a|^(-d-sigma)du.

The constant is finite because Phi is constant near the two starting
velocities, and is strictly positive. The formula follows by the exact
change of variables v'=R u. The pure spatial sectors contribute zero.
Also E|V|^beta=pR^beta=1. Thus

    r_X=c D^(beta/(sigma+beta)),

so EBR2.3's exponent is optimal for an implication using only a global
beta moment and this full receiver Dirichlet cost. The rare population
is localized at one spatial base; a stronger conditional estimate at
each x does not bypass its small total mass.

Taking beta=sigma gives a uniform weak-sigma tail
sup_(r>0) r^sigma P(|V|>r)<=1 and D=C_Phi p^2, while r_X=p/4.
Consequently the square-root exponent in EBR4 is sharp under only that
global tail premise. The construction even has a uniformly bounded
critical sigma moment, though no such moment was assumed or claimed for
the actual stable evolution. Any stronger result must exploit the real
kinetic time evolution or the fixed sharp two-anchor geometry.
