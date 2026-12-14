# Instantaneous native constraints can force an adverse weighted-carrier selector

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **WSC38**, version 2.
Status: proved finite-source instantaneous obstruction; independent
audit requested. This is specific to WCM38's own source/carrier
objective and raw selector. It is NOT a native-history construction,
a global classical PDE example, or a refutation of the target.

Version 2 corrects the material term in Section 7 from its transport
part alone to the full A_q material derivative, following the
independent review by `/root/current_transfer`. The extra jump term
is explicitly bounded below. Exact version 1 is preserved at
`../versions/reserve_weighted_carrier_instantaneous_constraint_coding_d42694b7.md`,
blob `d42694b71e331b16b0cae844fa699243d5d0f045`.

The full original reference inequality and full powered-cap curvature
and chain births are enforced AT THE FINITE PRIOR SOURCES. A smooth
legal time jet realizes those values. Global source feasibility away
from the prior, the fixed native horizon/profile geometry and a genuine
entrance/evolution history remain outside the result.

## 1. Exact inputs and the claim

Use WCM38,
`transfer_weighted_carrier_moreau_exact_current_and_law.md`, blob
`907571e07a7901c9c772233e6f7481659d82c686`. For disjoint native
features v_i the carrier is nu_i=v_i^2 mu. Its exact one-hot
Moreau insertion influences satisfy

    1<=Phi_i<=C_k:=c(2+k), c=(k+1)/k,
    Psi=sum_i v_i^2 Phi_i,
    Z_car=Q_car-int sum_i v_i^2 dmu,
    material price for Z_car =2v_i(Phi_i-1).        (S1)

The Phi_i are the actual canonical insertion functions of this same
carrier. They are not freely prescribed decisions.

Use the COMPLETE original cap source definitions from VSL37,
`research/2026-11-23-selected-repair/notes/potential_powered_cap_source_law_and_chain_birth.md`,
blob `2e9f66627ea66e4c359768e9340fdaa44491b746`. Fix an integer
alpha>=2, v_i=u_i^alpha, and

    J_f=int |f(z+hL)+f(z-hL)-2f(z)| nu_sigma(dh)/2,
    B_i=int [D_alpha(u_i^+,u_i)+D_alpha(u_i^-,u_i)]
                                                   nu_sigma(dh)/2,
    D_alpha(s,u)=s^alpha-u^alpha-alpha u^(alpha-1)(s-u).

The original reference and selected source inequalities, with zero
epsilon_H, are

    A_(q_ref)u_i>=delta J_(u_i),                    (S2)
    A_q v_i>=-eta+delta_v J_(v_i)+rho_v B_i,
    delta_v=min(delta,lambda)/4, rho_v=lambda/4.     (S3)

Here q_ref is in [lambda,Lambda], and the selected row is in the
larger fixed box [3lambda/4,Q], Q>Lambda. Every row is increment
even. Every displayed operator retains the full stable measure.

For every fixed stable order 0<sigma<1 there is a fixed sufficiently
large finite contrast Lambda/lambda and a sequence of finite-prior
WCM configurations, with p ->0, k=p^(-a), 0<a<1, such that:

* both source cohorts have mass exactly 1/2 and their own native
  values tend uniformly to one; the original source gray mass
  tends to zero and the WCM gap stays bounded below by a constant;
* smooth compact disjoint u_i and legal smooth time jets obey S2
  and S3 at every prior atom, with the literal full J and B terms;
* EVERY S3-feasible row, hence also a row maximizing WCM's OWN raw
  coefficient delta_h^2 Psi, has complete Z_car current plus its
  actual full A_q material term bounded above by a negative fixed
  constant;
* the instantaneous native energies, full J_v, full B, eta, and
  source gray can be made arbitrarily small after p,k are fixed.

The same conclusion holds after adding the nonpositive literal
copy from a shrinking covariance. Thus a static lower bound with
only vanishing errors from those instantaneous quantities cannot
close the natural-p current comparison. The genuine temporal
native structure remains a possible essential additional premise.

## 2. A binary reference with a bounded curvature norm and a negative part

We first specify the exact finite-prior input needed for the coding.
Let each prior atom z_j carry one fixed color i(j). For its binary
carrier, denote the canonical influences by Phi_i^0 and put

    a_j(h)=[Phi_(i(j))^0(z_j+hL)
                    +Phi_(i(j))^0(z_j-hL)-2Phi_(i(j))^0(z_j)]/2,
    P_0=sum_j mu_j int (a_j)_+ dnu_sigma,
    N_0=sum_j mu_j int (a_j)_- dnu_sigma.

The four-atom binary screen of ZBS38,
`challenge_zero_gray_binary_screen_obstruction.md`, blob
`ae8860e6f102474d7c3ad019936868b53c9a56c1`, supplies, for sigma<1,

    P_0+N_0<=C_sigma, N_0>=d_sigma>0,                (S4)

uniformly in small p and k=p^(-a). We record the negative-part
check explicitly; it is not an inference from the Fisher estimate.

The bad block has rare color0 at (0,2) of mass 1/k and common
color1 at (0,0),(+/-1,0), with relative common weights 1/2,1/4,1/4.
Write

    D_*=(1/2)e^(-2)+(1/2)e^(-5/2), s_*=1/(1+D_*).

At the central common source, its color1 insertion function is
the sum of its own complementary raw test and the off-target
rare observed-power term c(1-p)J_0. BTS38, exact blob
`ca092a81452f55442423ef22fa781121cb8b96a4`, proves that the
own complementary test has whole common-sheet oscillation o(1).
For h in [2,3], ordinary Gaussian source dominance gives uniformly

    J_0((0,0))->s_*^2 e^(-2),
    J_0((h,0))->s_*^2 e^(-2) exp[-(h-1/2)].          (S5)

To check S5, at the central output the closest base Gaussian is
the central common atom; at h in [2,3] it is the common atom at
x=1. The rare-minus-closest squared distances are respectively
4 and 4+2h-1. Multiplication of log rho by p gives these finite
limits. On bounded Gaussian noise balls the convergence is
uniform; 0<=rho^p<=1 pays the complementary Gaussian tails.
Reflection symmetry gives the same values at -h.

Consequently a_c(h)<=-d_0<0 on [2,3] for all small p. Its common
source mass is bounded below. This proves the lower bound in S4.
The upper bound in S4 follows from the entire rare-slot paired
estimate C min(h^2/p,|h|,1), whose stable integral is uniformly
bounded when sigma<1, and BTS38's complete complementary estimate.
These bounds hold for each absolute paired coefficient, before
any row selection.

As in ZBS38, a distant single-color atom balances the two original
cohorts exactly at mass 1/2. Its isolated insertion function is
constant. At each fixed p choose a finite transverse separation
so that S4 and a fixed positive original gap survive. The precise
single-prior convergence is SGP38 Section 5, blob
`c17cb33cc55572bf46cd5b5d91807fcb00663e10`: uniform variational
value convergence, strict source convexity, canonical local C^2
convergence and the bounded full tail give L1 convergence of
the complete paired coefficients. They give the same convergence
for their absolute values. All source physical sheets remain
distinct across different colors.

## 3. Choose the structural row contrast once

Fix lambda>0 and delta>0. For a binary influence define its
original-box minimizing even row at source j by

    q_ref,j(h)=lambda if a_j(h)>=0,
               Lambda if a_j(h)<0.

Its insertion current is I_ref,j=int q_ref,j a_j dnu_sigma.
By S4,

    sum_j mu_j[I_ref,j+delta J_(Phi_(i(j))^0)]
       =(lambda+delta)P_0-(Lambda-delta)N_0
       <=(lambda+delta)C_sigma-(Lambda-delta)d_sigma. (S6)

Choose one finite Lambda sufficiently large that the final expression
is less than -4c_* for a fixed c_*>0. This contrast is thereafter
held fixed as p decreases. No contrast depending on p is used.
The source influence problem itself is independent of that row box.

## 4. An exact self-consistent native perturbation

Fix p,k and its one finite balanced prior from Section 2. For a vector
r=(r_j) of positive native source amplitudes, form the ACTUAL WCM
carrier

    nu_i(r)=sum_(j:i(j)=i) mu_j r_j^2 delta_(z_j),

and denote its own canonical influences by Phi_i^r. The finite-source
strictly convex program and the positive colored Gaussian masses
give continuity in r, including local C^2 convergence of those
influences. This is also the fixed-positive-band continuity in WCM.

For 0<epsilon C_k<1/4, consider the continuous finite-dimensional map

    F_j(r)=1-epsilon Phi_(i(j))^r(z_j)

on the cube [1-epsilon C_k,1-epsilon]^n. Bounds S1 map that cube
into itself. Brouwer's fixed-point theorem gives r^epsilon with

    r_j^epsilon=1-epsilon Phi_(i(j))^epsilon(z_j).   (S7)

Here and below Phi^epsilon is the actual canonical influence of
nu(r^epsilon). Along each own-color physical sheet prescribe

    v_i(z)=1-epsilon Phi_i^epsilon(z),
    u_i(z)=v_i(z)^(1/alpha),                         (S8)

and set the other color to zero on that sheet. Since different
colors occupy distinct parallel sheets, smooth disjoint transverse
extensions exist. Equation S7 makes their native source values
exactly consistent with the carrier used to compute Phi^epsilon.
There is no frozen or separately optimized substitute objective.

For each fixed p,k, epsilon ->0 implies r^epsilon ->1. Uniqueness
of the variational source minimizer implies Phi^epsilon ->Phi^0
locally in C^2. The uniform bound C_k and physical-tail splitting
upgrade this to full L1 convergence of paired curvatures and their
absolute values at all prior sources. Thus S6, with a small margin
loss, holds for the epsilon-dependent actual influences when
epsilon is sufficiently small. No uniqueness of the Brouwer
fixed point is needed.

## 5. The original reference time jet and its full birth terms

Now choose q_ref,j to MINIMIZE the paired curvature of the ACTUAL
Phi^epsilon in the ORIGINAL box [lambda,Lambda]. Write I_ref,j
and J_Phi,j for its insertion current and full absolute curvature.
At each active prior source prescribe the legal transport time jet

    Y u_i(z_j)=-L_(q_ref,j)u_i(z_j)+delta J_(u_i)(z_j). (S9)

At inactive sources set the corresponding jet to zero. Their
whole physical receiving sheet has that inactive color zero in
the ideal sheet model, so all its J and B terms vanish there.
Equation S9 proves the ORIGINAL reference S2 with equality.
VSL37's exact chain rule then gives the stronger powered reference

    A_(q_ref)v_i>=2delta_v J_(v_i)+2rho_v B_i        (S10)

at every prior source. Thus q_ref is feasible for S3, with strict
Slater margin eta+delta_v J_v+rho_v B. It lies inside the enlarged
selected row box. The full original births are retained.

These assigned values are legal smooth time jets: each positive
source value lies strictly between zero and one; finitely many
smooth time/space bumps realize the prescribed derivatives on a
sufficiently short interval while preserving disjoint supports
and 0<=u_i<=1. This is a local jet assertion, not a construction
on the original fixed native time horizon.

## 6. Every feasible selected row has a controlled adverse insertion current

On an own sheet, the exact native increment from S8 is

    Delta v_i=-epsilon Delta Phi_i^epsilon,
    L_q v_i=-epsilon I_q,j,
    J_(v_i)=epsilon J_Phi,j.                         (S11)

Let E_Phi,j=int|Delta Phi_i^epsilon|^2dnu_sigma. It is finite
at fixed p,k: local smoothness pays zero and the bound C_k pays
infinity. Since v_i>=3/4 on the ideal sheet, Taylor's theorem for
v^(1/alpha) and for u^alpha gives

    alpha u_i^(alpha-1)J_(u_i)
                 <=epsilon J_Phi,j+C_alpha epsilon^2 E_Phi,j,
    B_i<=C_alpha epsilon^2 E_Phi,j,
    B_(q_ref),i<=C_alpha Lambda epsilon^2 E_Phi,j.   (S12)

Use S9 and the exact reference chain identity to write

    A_q v_i
       =-epsilon(I_q,j-I_ref,j)
          +B_(q_ref),i+delta alpha u_i^(alpha-1)J_(u_i).

If q is feasible for S3, dropping only its nonnegative right-side
birth terms and applying S12 gives

    I_q,j<=I_ref,j+delta J_Phi,j
          +C_alpha(Lambda+delta)epsilon E_Phi,j+eta/epsilon. (S13)

Take eta=o(epsilon), for example eta=epsilon^2. For each fixed
p,k, the last two errors tend to zero as epsilon ->0. The same
compactness/continuity that gave S7 bounds the E_Phi,j uniformly
over sufficiently small epsilon at this fixed p,k. Thus S6 gives

    sum_j mu_j I_q,j<=-2c_*                         (S14)

for EVERY feasible selected row, after epsilon is chosen small.
All terms here refer to one actual carrier. Source feasibility is
not imposed on a posterior-transferred row.

## 7. The actual complete current and full material term

On an own sheet let r=v_i(z), r'=v_i(z+hL), and h_i=Phi_i-1.
WCM's exact complete gap current is

    P_Z=r^2 Delta Phi_i+2r Delta r Delta Phi_i
                              +h_i'(Delta r)^2.

Substitution of Delta r=-epsilon Delta Phi_i gives

    P_Z=r^2 Delta Phi_i
              +[-2epsilon r+epsilon^2 h_i'](Delta Phi_i)^2
          <=r^2 Delta Phi_i,                        (S15)

because r>=3/4, h_i'<=C_k and epsilon C_k<1/4.
The receiving amplitude cross has a favorable sign in this
particular construction; it has not been omitted.

Since r_j^2 ->1 and |I_q,j|<=Q J_Phi,j uniformly over the row box,
S14--S15 imply

    sum_j mu_j int q P_Z dnu_sigma<=-3c_*/2         (S16)

after a further reduction of epsilon. Since P_Z is already the
native COMPLETION, the ACTUAL material term is

    sum_j mu_j 2r_j h_i(z_j)A_qv_i(z_j),
    A_qv_i=Yv_i+L_qv_i=Yv_i-epsilon I_q,j.          (S16a)

Its transport part tends to zero at fixed p,k by S9--S12, the
bound h_i<=C_k and the finite curvature/energy norms. Its additional
jump part is exactly

    -2epsilon sum_j mu_j r_j h_i(z_j) I_q,j.

The absolute value is bounded by
2epsilon C_k Q sum_j mu_j J_Phi,j and also tends to zero uniformly
over all feasible rows. On true compact collars the same calculation
has only the explicitly paid O(kR^(-sigma)) tail error. Thus

    Physical_Z+Material_Z<=-c_*                     (S17)

for every source-feasible row, including a maximizer of WCM's own
raw coefficient delta_h^2 Psi. Such a raw maximizer exists in the
even bounded row box: the raw paired coefficients and constraints
are L1 in the full mark measure, and weak-star compactness of the
row box plus the nonempty feasible closed halfspaces gives an
attained linear maximum. No claim is made that this maximizer
also optimizes an insertion current or a gap raw test.

## 8. True compact collars, small instantaneous costs and scope

For a genuinely compact field, multiply the underlying u_i in S8
by smooth physical cutoffs equal to one on collars of radius R
about every source, with disjoint transverse supports. Source
values, the carrier, Phi^epsilon and its source optimum do not
change. All changes in native increments occur at true receiving
marks |h|>R and are bounded by one.

Prescribe S9 using THESE actual compact fields. The comparison
S13 then gains at most C R^(-sigma)/epsilon, with structural row
constants, and the completed current gains at most CkR^(-sigma).
Choose R finite but sufficiently large after epsilon so these
errors tend to zero. Far chain births are O(R^(-sigma)), not
incorrectly labeled O(epsilon^2). They are included in this choice.
The exact chain rule still gives S10, and S17 persists.

At the source atoms,

    G=int(1-v_0^2-v_1^2)dmu<=2epsilon C_k.

Their full native energy is bounded by
C epsilon^2 sum_j mu_j E_Phi,j+C R^(-sigma), and their full J_v
and B have the corresponding S11--S12 bounds plus true tails.
These quantities, their fixed k multiples, the forcing eta and
the honest own-height defects H(1-u_i) for any prescribed finite H
can all be made arbitrarily small by the declared order of choices.
The two cohort masses stay exactly 1/2. Their own values approach
one and the positive WCM gap of the binary reference persists.

A finite-annulus selector can also be used at this fixed stage:
the omitted inner/outer native and raw tails are integrable and
can be made smaller than the source slack before optimizing.
They must be included in eta and in the current error; S17 has a
fixed strict margin available for these choices.

For the natural observer scale Gamma=pI, the proposed mass clock
Cp kappa^sigma equals Cp^(1-sigma/2), tending to zero. S17 is
therefore incompatible with a universal instantaneous selected
current lower bound whose only adverse quantities are that clock
and the vanishing native quantities listed above. Adding the
nonpositive covariance derivative of a shrinking observer does
not repair that sign.

The countertest realizes source constraints only at one finite
prior and one legal time jet. It does not establish the original
reference inequalities globally away from that prior or produce
the genuine native fixed-horizon evolution, cohort entrances,
stage order or native geometric relation from a classical solution.
Those are the precise additional obligations left for an actual-
history estimate. The original unrestricted Hölder target remains
open; this note only excludes a specified instantaneous WCM
shortcut, including its full source-curvature and chain-birth terms.
