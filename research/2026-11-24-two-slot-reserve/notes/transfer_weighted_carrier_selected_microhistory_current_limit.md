# The weighted-carrier objective on its own selected microscopic history

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **WCH38**, version 1.
Status: written exact-interface extension; independent audit requested.
It gives a failure of the enhanced reserve on synthetic microscopic
histories selected for WCM's OWN raw objective. It is not a target PDE
counterexample and does not reconstruct the original macroscopic birth.

## 1. Frozen inputs and the exact change from SMH

All current-window paths below are in
research/2026-11-24-two-slot-reserve/notes/.

- WCM38, transfer_weighted_carrier_moreau_exact_current_and_law.md,
  907571e07a7901c9c772233e6f7481659d82c686: the exact carrier objective,
  bounded Euler/material derivatives, complete receiving-weight current,
  and its own finite-annulus actual-law construction.
- CPH38, transfer_controlled_patch_hitting_via_proposal_subsets.md,
  b48b983d9b7e14cb3318c50d77a151cad16e30b7: uniform hitting/displacement
  bounds for every bounded predictable increment-even physical row.
- BPH38, transfer_bellman_patch_history_with_full_native_source.md,
  08c1d0cb5c46b3df78c78badaf64a3bfd22e706d: compact classical fields
  with the original full positive-J reference and powered chain births.
- LPH38, transfer_localized_height_repair_for_log_pair_geometry.md,
  d527cc8e6e1f92bfb9af9eb7f935ad0dc4374041: its stated logarithmic
  opposite-active-pair height correction, with unchanged full sources.
- SPF38, challenge_shrinking_patch_variational_fisher_limit.md,
  a7f88169e5beffc6e78288d821a009fc48f0e754: continuous shrinking-source
  value/Fisher limits without a fixed-p atomic replacement.
- CRI38, challenge_continuous_reference_history_full_current_limit.md,
  50856a815a48fc329c774a6e8980eb6772d58f9d: the coupled rare/far source
  optimization and local Fisher limit on the balanced geometry.
- BOE38, challenge_binary_output_entropy_and_uniform_history_copy.md,
  0c6fc0b3b34379969213976cc59f6498e775619e: the pointwise ENTIRE Fisher
  limit, using output entropy and the exact rare/far mixture inequality.
- SMH38, challenge_actual_selected_microhistory_current_obstruction.md,
  1aa2053a19f740775b322610bc76a7b26c03f601: original QSL's own selected
  microscopic history. Its law is NOT used below. Its original sending
  ledgers and predictable-row cluster verification are reproduced in
  the scope needed for WCM.

QSL37 is the inherited source-law interface at
6a6785bc7c7751d3f270abc2f932e53d56fc5a68; VSL37 is the literal source
and chain convention at 2e9f66627ea66e4c359768e9340fdaa44491b746.
No change is made to the two original physical source constraints.

The new step is exact: at each actual time, WCM is QSE with one-hot
targets on its ACTUAL tagged carrier nu_i=v_i^2 mu. We verify the
value/Fisher hypotheses on that carrier before using any static result.
Its physical evolution is still derived from the original smooth v_i
and original physical law mu, with WCM's receiving weights retained.

## 2. Parameters and deterministic profiles

Fix 0<sigma<2, beta=sigma/2, k=p^(-a), 0<a<1, and

    rho=k^[-1/(sigma+2)],
    e_sigma=1+sigma^2/[2(sigma+2)], H=k^h,
    1<h<e_sigma.                                             (H1)

Use the actual enhanced-observer normalization eta=pk:

    l(u)=(1-(m+2)u/2, sqrt(m(m+2))u/2), m=2/sigma,
    epsilon=C_* k^(-beta), -theta<=u<=1,
    Gamma_(p,A,u)=p Sigma_(A,u), Sigma_(A,u)=A Sigma_(1,u).     (H2)

Fix a closed age band I=[u_a,u_b] inside (-theta,1), and a compact
positive amplitude interval. Sigma and its inverse are uniformly
bounded on that band; -partial_u Sigma is positive semidefinite.
The physical generator is A_q=partial_u+epsilon L_(u,q).
The native J and chain B in normalized time include the same factor
epsilon. This is the physical clock, not an independently slowed row.

Use BPH's fields and LPH's optional correction. The original coefficient
is in its literal range 0<delta<=q0, with q0 in [lambda,Lambda].
With fixed integer alpha>=2, let v_i=u_i^alpha. These smooth fields
satisfy, globally through u=1,

    0<=v_i<=1, v0 v1=0,
    A_(q0)v_i>=2delta_v J_(v_i)+2rho_v B_i,
    delta_v=min(delta,lambda)/4, rho_v=lambda/4.              (H3)

All receiving tails and the original unweighted power births B_i
are present. Their active supports are compact. Write v0=v_r+v_s,
where the rare component is supported in B_(C rho)(z_r), z_r=(0,2),
and the far component in B_(C R_s)(z_s). The common field v1 is zero
on B_(R_s/2)(z_s). The polynomial scales R_s,D_s and the true outer
cutoff are chosen successively large; D_s is the spectator distance.
The spectator direction lies outside the full interval's one-jump cone,
so no physical mark joins the rare and far active components.

For LPH's logarithmic pair-height conclusion, retain its ACTUAL native
coordinate hypothesis: if Pi_u is the physical/native linear map,

    inf_u s_min(Pi_u)>=c k^(-A_*)                              (H4)

on the declared interval, or else use the literal LPH cost instead.
Under (H4), its rare height K_k is O(log k). The fields then obey LPH's
logarithmic inequality for every opposite active pair, with the source
margin (H3) unchanged. No complete original pre-cap/unit-modulus origin
is inferred from this one repaired inequality.

Start the original labeled cohorts at u=-theta. Put w=1/k and
B_k=1/[2(1-w)]. The label0 rare mass is B_k/k at z_r; its spectator
mass is M_s=1-B_k. Label1 has masses alpha_j/2 at

    z_0=(0,0), z_+=(1,0), z_-=(-1,0),
    alpha_0=1/2, alpha_+=alpha_-=1/4.

Each label has total mass 1/2. The total physical mass is one.
BPH/LPH give the ORIGINAL own-fidelity defect

    D_in<=C[k^(-e_sigma)+k^(-1)K_k/H]+smaller true tails.     (H5)

These are microscopic entrance locations; their small defect does not
establish the original prescribed coarse birth theorem.

## 3. Construct WCM's own raw law, in its established scope

At each trial physical prior mu form

    a_i=v_i^2, nu_i=a_i mu, nu=nu0+nu1, U=nu(1),
    c=(k+1)/k, m_p=2/p,
    Q_car=c inf_(t0,t1>=0) sum_i {
      int P^(1-p)[K(a_i t_i^m_p mu)]^p
                              +k int a_i(1-t_i)^2 dmu},
    P=K nu.                                                   (H6)

Compute its own canonical insertion influences Phi_i by WCM W2--W3,
and its own raw original-prior test

    Psi_Q=sum_i a_i Phi_i, 1<=Phi_i<=6k.                       (H7)

The row maximizes the paired increments of THIS raw test subject to

    A_q v_i>=-F(u)+delta_v J_(v_i)+rho_v B_i,
    q_lower<=q<=q_upper, q(u,z,h)=q(u,z,-h).                    (H8)

Here F is the original scalar forcing in the normalized calendar plus
the selected construction tolerance. In particular calendar forcing
alpha C_cap/H becomes tau0 alpha C_cap/H. Choose tau0<=1 and the
actual tolerance so that

    int_(-theta)^(u_b) F(u)du<=C/H+o(1/H).                    (H9)

For precise existence scope, fix p,k,H, the classical stage, a closed
positive observer-age band containing [-theta,u_b], and one finite
symmetric controlled annulus E_p. Retain the full stable background
q_lower on its complement. Choose its radii after the fields so that
the full reference q0, restricted to E_p and completed by this background,
has source error smaller than the chosen positive slack in (H8).
This is possible because the full small-mark error is bounded by
C_stage r_in^(2-sigma) and the large-mark error by C_stage r_out^(-sigma).
The strict reference margin (H3) and the original enlarged box give
the same feasible Slater witness. No receiving tail is deleted.

Apply WCM Section 7 to this objective: add only the VARIATIONAL carrier
weights zeta, construct its lagged bounded-test raw law on E_p, remove
lag and optimization tolerance, and then let zeta decrease to zero on
the actual positive carrier band. The physical law and the original two
constraints stay (H8). The resulting common tag-blind row is raw-optimal
for Q_car on its OWN marginal on E_p. The outside background is kept in
every source and every current below. Each annulus may be chosen as
large as prescribed at its fixed stage; the conclusions below hold
uniformly over all such selected laws.

This note does not assert a new all-mark, zero-slack or singular-age
optimizer theorem beyond WCM's existing construction. If a declared
application has legal additional annular limits, all the quantitative
bounds here survive them. They are not needed for the finite-stage
countercomparison: a purported uniform enhanced estimate at the
controlled-annulus stages already encounters the family below.

The positive carrier band used in the construction follows from the
original source inequalities, as the next section shows. It is not
borrowed from the QSL law of SMH. The observer amplitude may change
this new law; all estimates below are uniform over bounded feasible rows.

## 4. Original sending ledgers on this actual law

Let mu_i be the two original labeled marginals of this one tag-blind
physical law. Write

    D_i(u)=int(1-v_i)dmu_i, D(u)=D0(u)+D1(u),
    D_*=D_in+C int F.                                         (H10)

Dynkin and (H8) give D(u)<=D_* at every time. Thus kD_* tends to zero,
and each int v_i^2 dmu is bounded below by a structural positive constant.
This is exactly WCM's required positive carrier band.

Summing the two source inequalities on the pooled physical law and
using v0+v1<=1 yields

    int du int sum_i [delta_v J_(v_i)+rho_v B_i]dmu<=C D_*.
                                                                    (H11)

Each negative part (A_q v_i)^- is at most F. The integrated signed sum
A_q(v0+v1) is at most its initial deficit. Consequently

    int du int sum_i |A_q v_i|dmu<=C D_*.                       (H12)

In the ORIENTED stable convention set

    Gamma_q(v)=epsilon int q|Delta v|^2 nu_sigma(dh).

The exact identity A_q(v^2)=2v A_qv+Gamma_q(v), followed by
v0+v1<=1, gives

    int du int sum_i Gamma_q(v_i)dmu<=C D_*.                    (H13)

All these are full-tail integrals on the SAME actual physical law.
They imply k times native energy, full curvature/birth resources and
absolute material action tend to zero. In particular no shadow price
or transported-posterior budget is used.

## 5. Exact carrier comparison and the continuous-prior hypotheses

The carrier is not transported as a new physical population. Nevertheless
at each time it is close to the original labels in a precise static
sense. With total variation denoting the total absolute variation,

    ||nu_i-mu_i||_TV
       <=int(1-v_i^2)dmu_i+int v_i^2 dmu_(1-i)
       <=2D_i+D_(1-i).                                      (H14)

The last inequality uses disjointness: v_i^2<=1-v_(1-i).
Also

    1-2D_*<=U=int(v0^2+v1^2)dmu<=1.                          (H15)

Equations (H14)--(H15) are used only to check static masses and weak
limits. They do not replace mu by nu in a physical equation or turn a
receiving weight into a sending weight.

CPH's bounds apply to every row in (H8), including the selected one.
Thus each common packet concentrates at its initial center as
k tends to infinity, and the spectator escapes from bounded regions.
The phase marginal of the actual carrier has the uniform vague limit

    nu -> nu_*=sum_j(alpha_j/2)delta_(z_j).                    (H16)

Let nu_r be the restriction of nu0 to its rare support and nu_s its
far restriction. The rare exit mass is O(k^(-1)epsilon rho^(-sigma));
each common packet hits the rare ball with probability at most
C(epsilon rho^2+epsilon^N); and the spectator-to-rare tail is smaller
by the chosen polynomial distances. These are all o(1/k), since

    epsilon rho^(-sigma)log(1/epsilon)^sigma ->0,
    k^(-1)epsilon rho^(-sigma)=O(k^(-e_sigma)),
    epsilon rho^2=O(k^(-e_sigma)).

Together with (H14) and D_*=o(1/k), this proves

    k nu_r(1)->1/2, nu_s(1)->1/2, nu1(1)->1/2.                (H17)

The Gaussian base output P=K_(pSigma)nu has mass 1/2+o(1) in the
far output ball B_(D_s/4)(z_s), and also in the smaller spectator core
B_(R_s/4)(z_s). This follows from the same displacement/tail estimates,
(H14), and the variance-p Gaussian tail. The common carrier is exactly
zero on B_(R_s/2)(z_s), and the far carrier is exactly supported in
B_(C R_s)(z_s), with R_s/D_s tending to zero.

All convergence is uniform on the age band, compact observer-amplitude
set, and all the selected rows just constructed. A conditional rare
feature-fidelity hypothesis is now automatic: on tagged nu_r the
one-hot target equals one EXACTLY. In addition p|log nu_r(1)| tends
to zero. No density bound or atomic approximation at finite p occurs.

## 6. The exact static tagged-prior identification

Regard nu_i as a measure on phase times tag i. Let the observation
kernel ignore the tag and let e_i be the exact one-hot targets.
QSE's original source variational formula on this tagged prior is
LITERALLY (H6). Every off-target source slot vanishes at its minimum;
the active slot is t_i. The Gaussian base output is P=K(nu0+nu1),
and the colored output is K(t_i^m_p nu_i). Hence its optimized value
and its full Gaussian covariance derivative are exactly those of WCM.
This identity is not an approximation and does not change mu's law.

We give the value argument explicitly because the same-color rare
and far sources share ONE optimizer. Put

    D(A,u)=sum_j alpha_j exp[-|z_j-z_r|_(Sigma^-1)^2/2],
    b=1/2, A_r=D(A,u)/2, t_*=1/[1+D(A,u)],
    f(A,u)=(1/2)D(A,u)/[1+D(A,u)].                            (H18)

The source objective is bounded uniformly by a constant, by a constant
one-hot trial. Thus k int(1-t_i)^2dnu_i<=C. In particular the actual
far component and common slot have source L2 mass tending to 1/2.

For the rare source write

    r_r=[int t_r^2dnu_r/nu_r(1)]^(1/2),
    S_r=[int t_r^(2/p)dnu_r/nu_r(1)]^(p/2).

SPF's Gaussian coefficient sandwich, valid on this ACTUAL phase prior,
gives the rare power coefficient A_r+o(1), uniformly over every trial
source. Power means give S_r>=r_r, and the rare penalty is at least
k nu_r(1)(1-r_r)^2. The far output region is disjoint from the bounded
common output regions. On it, the exact power-mean lower bound retains
int K(t_s^2 nu_s), which tends to 1/2. The usual disjoint-output lower
bound therefore gives

    liminf Q_car,0 >=1/2+min_r[A_r r^2+b(1-r)^2]
                      =1/2+f(A,u).

For the upper bound use one coupled source trial: t_r=t_* on nu_r and
t_s=k/(k+1) on nu_s. Subadditivity of x^p retains both colored outputs;
the true far Gaussian tail makes its power value tend to 1/2.
This yields the matching upper bound. Strict convexity of the scalar
quadratic and the same source sandwich force

    r_r->t_*, S_r->t_*.

This proves the needed asymptotics for the rare part of the actual
COUPLED optimizer, without declaring it an isolated-slot minimizer.

For the common slot, the exact Jensen/Moreau bound is at least its
carrier mass nu1(1). Its constant-source trial is at most 1/2+o(1):
on the complement of the far core the base-output mass is 1/2+o(1),
while the common source vanishes on a wider core and its true Gaussian
receiving tail there is exponentially small. Therefore, uniformly,

    Q_car=1+f(A,u)+o(1), Z_car=Q_car-U=f(A,u)+o(1).            (H19)

The variable carrier mass U tending to one causes no normalization
error; all variational formulas are homogeneous and the preceding
mass estimates used their actual values.

## 7. Entire Fisher, including common and far output regions

Write R_i=K(t_i^(2/p)nu_i)/P for the actual optimized colored ratios.
Every one-hot optimizer obeys t_i<=t_base=k/(k+1), by the exact QSE
supremum argument used in CDF/BOE. Normalize each far/common component
by t_base when using BOE's entropy inequality. This normalization is
analytic only and does not assert that the component is an optimizer
of a new problem.

For any arbitrary normalized source input 0<=t<=1, let
R=K(t^(2/p)nu)/P, g=R^p and H_g=int P g(-log g). BOE proves

    p^2 int P g(grad log R)^tensor2
        <=[8(1-p)H_g+5 n p U] Sigma^(-1).                    (H20)

Here the prior is the ACTUAL carrier and n=2. The far component's
output-power mass tends to 1/2, its base-output region also has mass
1/2+o(1), and its g^r tail outside that region tends to zero for every
fixed 0<r<1. The Gaussian far-support bound proves that last fact.
Exactly the same statements hold for the common slot, using the exact
zero common source on the larger spectator core. BOE's binary-output
entropy criterion therefore gives H_g->0 for both components.
Their ENTIRE scaled Fisher matrices vanish by (H20), not just their
Fisher on a bounded output set.

SPF's coefficient/posterior-noise proof, using S_r->t_* and the shrinking
rare source support, gives the full rare-component matrix. The actual
color0 mixture is bounded above by the sum of component Fishers with
this SAME base P, by BOE's exact mixture inequality. Its local Fisher
on common output neighborhoods has the rare lower limit, because
the far colored source has a true Gaussian tail there. These bounds
prove the full matrix convergence

    F_p:=c p^2(1-p)sum_i int P R_i^p
                    (grad log R_i)^tensor2 -> T(A,u),
    T=t_*^2 sum_j(alpha_j/2)exp[-|z_j-z_r|_(Sigma^-1)^2/2]
                  [Sigma^-1(z_r-z_j)]^tensor2.                (H21)

The convergence is uniform over the actual selected families. No
covariance-amplitude averaging is used. Consequently it is legitimate
for each amplitude to have its own Q_car-selected physical law.

If V_car includes the harmless factor c, namely

    V_car=c p(1-p)sum_i int P R_i^p
                              |l(u)^T grad log R_i|^2,

then p V_car=l^T F_p l tends uniformly to l^T T l. The three common
displacement vectors span the plane, and their affinities are positive
on the compact parameter band. Thus p V_car>=c_I>0 for small p.

The literal positive temporal Gaussian copy is

    Copy_car=-(1/2)partial_u Sigma:F_p.

Differentiating the scalar f in (H18) gives
(1/2)partial_u Sigma:T=partial_u f, so

    int_I Copy_car du=f(A,u_a)-f(A,u_b)+o(1).                  (H22)

This is WCM's single covariance copy. It has not been paid or counted
again through the carrier representation.

## 8. Exact physical current on the original law

For each actual physical receiver z'=z+l(u)h, use primes and Delta.
WCM's exact original-prior completed current integrands are

    P_Q=sum_i [v_i'^2 Delta Phi_i+Phi_i(Delta v_i)^2],
    P_Z=sum_i [v_i'^2 Delta Phi_i+(Phi_i-1)(Delta v_i)^2].      (H23)

Define the full physical rates

    mathfrak_P_Q=int dmu int q P_Q nu_sigma(dh),
    mathfrak_P_Z=int dmu int q P_Z nu_sigma(dh).

The receiving weights v_i'^2 in (H23) are retained. In particular
these are not the source-carrier currents obtained by treating nu_i
as a passively transported population. At the fixed classical stage
and positive observer band the full matched expression is legitimate
in the even principal-value convention of WCM.

The exact variational/Dynkin identity on the law selected in Section 3 is

    dQ_car/du=-Copy_car+epsilon mathfrak_P_Q
                         +int sum_i 2v_i Phi_i A_qv_i dmu.   (H24)

The material is the FULL A_q v_i, not only its time derivative.
By (H7) and (H12), its integrated absolute value is at most
C k D_*, tending to zero. Equation (H19) at both endpoints and the
single copy limit (H22) consequently give

    int_I epsilon mathfrak_P_Q du ->0.                       (H25)

The exact gap identity has material 2v_i(Phi_i-1) and the same copy.
It gives the same result for mathfrak_P_Z. Equivalently,

    P_Q-P_Z=sum_i(Delta v_i)^2,
    int_I epsilon(mathfrak_P_Q-mathfrak_P_Z)du=O(D_*),

by (H13). The baseline U also has total integrated variation O(D_*),
from its exact square identity and (H12)--(H13). Thus subtracting the
true carrier baseline creates no unaccounted endpoint or source term.
This statement about the gap is on Q_car's raw-selected law; it does
not declare that row optimal for the different raw gap test.

## 9. The enhanced comparison fails in this declared selected scope

Let kappa=||(p Sigma)^(-1/2)l(u)||, comparable to p^(-1/2).
Equations (H2) and (H21) imply

    liminf int_I epsilon (pk)^beta
                   kappa^(sigma-2)V_car du >0,
    int_I epsilon p kappa^sigma U du ->0.                    (H26)

The latter rate is O(k^(-beta)p^(1-beta)). By (H13), k times the
integrated actual native energy tends to zero. Therefore an estimate
with fixed c0>0 and fixed constants C0,C1 of the form

    mathfrak_P_Q+C0 k E_native_normalized
       >=c0(pk)^beta kappa^(sigma-2)V_car-C1 p kappa^sigma U  (H27)

cannot hold uniformly over all these WCM raw-selected microscopic
histories at their declared controlled-annulus stages. Here the
normalized energy excludes the activity epsilon; multiplying it by
epsilon gives exactly the energy in (H13). Integrating (H27) would
contradict (H25)--(H26). The same conclusion holds for the complete gap
current on these laws, and for extra debits whose actual integrated
sizes tend to zero under (H10)--(H13).

This conclusion uses WCM's actual optimized one-hot carrier, its own
physical raw law, and its receiving-weight completion. It does not
follow merely from identifying the current with a previous QSL row.
The favorable WCF cross payment is compatible with this result: it
does not by itself create the missing enhanced pk reserve.

## 10. Exact limits of the result

The established scope retains full original J/chain sources, true
receiving tails, smooth compact native fields, the optional stated
logarithmic pair-height geometry, balanced original labels, and its
own WCM raw optimizer on the declared finite controlled annuli.
Its birth is still microscopic. The original macroscopic birth and
its preceding physical evolution, the full pre-cap/common-PDE origin,
and any exponentially ill-conditioned fine-age substitution remain
unproved. These are independent missing native hypotheses.

For the natural observer eta=p the normalized native activity is fixed
structurally, rather than k^(-beta). The shrinking-patch concentration
and cheap fidelity used here then fail. No natural-observer full-current
obstruction or target regularity counterexample is claimed.

All fixed-stage selector/regularization limits are completed before
the asymptotic p-family. The exact authoritative regularity problem
remains open. This note removes an overly broad enhanced-current route
for WCM in a stronger, genuinely selected-history scope; it does not
settle a theorem restricted to the complete original native stage.
