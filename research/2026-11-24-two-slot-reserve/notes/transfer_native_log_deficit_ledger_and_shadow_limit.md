# Native log-deficit accounting and the limit of a reciprocal-deficit shadow bound

Date: 24 November 2026 UTC. Author: `/root/current_transfer`.
Identifier: **DLP38**, version 1.
Status: exact actual-law logarithmic accounting and a separate instantaneous
weighted-carrier calibration; independent audit requested. No integrated
dual-price theorem or resolution of the target is claimed.

## 1. Prior search and precise purpose

The current and archived APPROACHES and the 20--24 November SOURCE_INDEX
files were searched for logarithmic deficits, barriers, entropy prices and
large shadows. The following relevant exact sources were read:

- HEB37, `root_height_entropy_weighted_feature_births.md`,
  409c6acb61ab795dba246e54fb716c549246991e, supplies an actual-law
  height-entropy Bregman ledger and preserves its unpaid kernel products.
- SLL37, `repair_power_large_shadow_limit_and_search_bound.md`,
  c45d6175e30648f15fba481315bfb3dd9d5e9d13, and SPO37,
  `repair_selected_power_logarithmic_source_calibration.md`,
  ac48b1a7ccd6d087e9a1f0bef8f8117b79a595ab, retain the original
  source capacity and demonstrate large-shadow mechanisms for earlier
  power objectives. Their static scope is explicit.
- ETQ35, `envelope_exponential_tightening_and_logarithmic_deficit.md`,
  3f1dcccc41c7727c4933af970e62e24dfd01afa6, concerns changing contact
  quadratics and a different deficit; it supplies no raw-shadow bound.
- GER35-contact, `contact_global_envelope_regularisation_and_deficit_price.md`,
  6f43b8bd441121bb327946470e9a6a07cb2aa831, sharpens a contact collision
  price and does not identify the constrained selector's multiplier.
- NPP37, `root_native_polynomial_price_and_true_receiver.md`,
  2bc596e5b06553e3ab1baf0f64a43b0b44d136dd, bounds the old MATERIAL
  price on an actual positive-time law; that price is not the raw shadow.

The scalar log chain rule below is standard, not a novelty claim. Its
useful point here is exact pooled native bookkeeping, including the
wrong-color baseline, future forcing, full receiving remainder and all
endpoints. The later calibration addresses WCM's OWN canonical objective,
using the corrected WSC38/WSF38 versions, rather than transferring a
shadow example from an unrelated functional.

## 2. Same-law log identity with the original source and all receivers

Let mu_t be the original conservative law of mass M on [t_0,T], with
generator A_q=Y+L_q and the full even stable row. At the declared classical
stage suppose

    0<=v_i<=1, v_0 v_1=0,
    A_q v_i >= -F(t)+S_i,
    S_i=delta_v J_(v_i)+rho_v B_i>=0.                  (L1)

The exact VSL37 definitions of J and the convex-power birth B are used.
F includes the actual scalar forcing and any declared approximation slack.
Write

    R_i=A_q v_i+F >= S_i,
    e(t)=epsilon+int_t^T F(s)ds, epsilon>0,
    h_i=1-v_i+e(t).                                   (L2)

The buffer is deterministic; it has no physical receiving increment.
Since A_q h_i=-R_i, the exact jump chain rule gives

    A_q log h_i = -R_i/h_i - D_(log,i),
    D_(log,i)=int q [h_i'/h_i-1-log(h_i'/h_i)]nu(dw)>=0. (L3)

Every actual receiver is included. At fixed epsilon, the classical
quadratic small-mark bound and the bounded positive h_i range justify
the full integral. The identity is equally valid after the usual
finite-annulus approximation and bounded-test limit. No receiving row
or source measure is reversed.

Integrating (L3) along the SAME law yields the exact equality

    int_(t_0)^T int sum_i [R_i/h_i+D_(log,i)]dmu_t dt
       =int sum_i log h_i(t_0)dmu_(t_0)
                         -int sum_i log h_i(T)dmu_T. (L4)

In a stopped version, use the TRUE stopped native values and the actual
buffer e(t_stop) on the right. Replacing them by invented zero exit
values is not permitted. The upper bounds below remain valid because
e(t_stop)>=epsilon.

For clarity, the integrand is the nonnegative compensated source R_i,
not |A_qv_i| and not a differently normalized material derivative.
The favorable source J and original B remain within R_i. In particular
(L4) bounds their h_i-weighted sum without dropping them.

## 3. Disjointness removes the wrong-color endpoint baseline

Put d=1-v_0-v_1 in [0,1]. Because v_0v_1=0, there is the pointwise
identity

    (1-v_0+e)(1-v_1+e)=(1+e)(d+e).                  (L5)

Thus the endpoint sum of logarithms in (L4) consists of one common
baseline log(1+e) and the actual native deficit log(d+e). Let

    D_0=int d(t_0)dmu_(t_0), f_0=int_(t_0)^T F(t)dt,
    B_0=D_0+M f_0.

Jensen at the initial endpoint and d(T)>=0 imply

    int int sum_i [R_i/h_i+D_(log,i)]
       <= M log(1+B_0/(M epsilon))
                            +M log(1+f_0/(1+epsilon)).       (L6)

The same bound holds when the integral stops earlier. No initial
wrong-color log(1/epsilon) term has been charged. Also

    d <= 1-v_0^2-v_1^2 <= 2d,

so the inherited pooled native gray budget may bound D_0 directly.
For 0<epsilon<=1, a convenient consequence of (L6) is at most
2B_0/epsilon. If B_0=O(H^-1) and epsilon=H^-theta, 0<theta<1,
this tends to zero as H^(theta-1). At epsilon=H^-1 the generic
bound is only O(1); a smaller polynomial epsilon gives an O(log H)
bound. Those distinctions cannot be suppressed.

Two useful one-sided receiving consequences, with r=h_i'/h_i, are

    r-1-log r >= (sqrt(r)-1)^2,
    r-1-log r >= (r-1)^2/[2 max(1,r)].                (L7)

They follow respectively from x-1-log x>=0 at x=sqrt(r), and
integration of 1-1/r on either side of one. Hence (L6) also bounds
the actual receiving square-root energy divided by the sending h_i,
and the square increment divided by 2h_i max(h_i,h_i').

If an independent argument gives nonnegative shadow fields ell_i
with ell_i<=C/h_i, then (L6) bounds int sum ell_i S_i by C times
its right side. If instead ell_i<=p C/h_i, that entire bound gains
the factor p. The log chain rule itself supplies NEITHER comparison.
Multiplying (L3) by a time-varying observer clock also introduces its
literal derivative times log h_i; no free 1/(T-t) estimate is obtained.

## 4. A shifted, actual-canonical WCM calibration

This section is INSTANTANEOUS. It does not contradict (L4), which is an
actual-history identity, and does not construct such a history.

Use corrected WSC38 version 2,
`reserve_weighted_carrier_instantaneous_constraint_coding.md`,
5377f66336968d157aa9082a33ba8b4ff422d45b, and WSF38 version 2,
`reserve_weighted_carrier_constraint_coding_with_native_forcing.md`,
a4ab8458980a328d6cdc93c33a30e5801e9eabe8. Their independent review is
`transfer_audit_weighted_carrier_constraint_coding_and_native_forcing.md`,
02c7119f6292c774cf424f3f1287c822c089c744. Fix one sufficiently small
p and its finite k and balanced finite prior for which WSC has a strict
adverse-current margin. The stable order is fixed in (0,1), and the
finite ellipticity contrast is the one already chosen there.

Now let H tend to infinity and set

    b_H=1-H^-2, xi_H=H^(-5/2), epsilon_H=C/H,
    eta_H=xi_H^2.                                    (L8)

Here xi_H is a new perturbation size, unrelated to the regularization
epsilon in (L2). At the finite sources solve the same Brouwer system,
with a common offset:

    r_j=b_H-xi_H Phi_(i(j))^r(z_j),
    nu_i=sum_(j:i(j)=i) mu_j r_j^2 delta_(z_j).        (L9)

The map preserves [b_H-xi_H C_k,b_H-xi_H]^n because
1<=Phi_i<=C_k. At every receiver on an own-color physical sheet set
v_i=b_H-xi_H Phi_i, and set the other native color to zero.
The Phi_i are the actual canonical influences of (L9). The source
vector tends to one, so the canonical fixed-prior convergence used
in WSC remains valid. Uniform rescaling of the limiting carrier
would leave its degree-zero influence unchanged as well.

Take u_i=v_i^(1/alpha) and prescribe the ORIGINAL reference jet

    Yu_i=-L_(q_ref)u_i+delta J_(u_i)-epsilon_H.        (L10)

The reference q_ref minimizes the actual insertion current in the
original row box, as in WSC. At the prior atoms, this gives the exact
original reference equation and hence the full powered reference and
selected source constraints. All source values remain above 3/4.

The only changed forcing estimate is

    1-u_i^(alpha-1)=O(H^-2+xi_H C_k),
    [1-u_i^(alpha-1)]epsilon_H/xi_H = O(H^-1/2).       (L11)

Thus the exact WSF residual still tends to zero. All its curvature,
chain-birth and material estimates persist with epsilon replaced by
xi_H. The full A_q material term has an O(xi_H)+O(H^-1) part at
fixed p,k, and the forcing part retains its favorable sign.

Choose true finite receiving collars R_H after xi_H so that
R_H^-sigma=o(xi_H). The full source comparison then pays
O(R_H^-sigma/xi_H)=o(1), and the matched current pays
O(k R_H^-sigma). The original far chain birth is retained with
its actual O(R_H^-sigma) size. Consequently EVERY source-feasible
row has the same fixed negative total-current margin as in WSC.

Nevertheless, at the actual prior sources,

    1-v_i=H^-2+xi_H Phi_i ~ H^-2,
    H(1-u_i)=O(H^-1) ->0,
    J_(v_i)=O(xi_H), B_i=O(xi_H^2)+O(R_H^-sigma),
    G_native=O(H^-2).                               (L12)

All constants in this section may depend on the now FIXED p,k and
finite prior. There is no assertion of a bound uniform before fixing
that prior, nor of a uniform lifetime of the smooth time jets.

## 5. Every optimal raw dual is too large for reciprocal deficit control

This argument applies separately to the raw Q_car and raw Z_car
programs at the one frozen configuration. It does not identify their
different actual-law evolutions.

Write the scalar active constraint at source j in paired convention as

    int q d_j dm <= c_j,
    d_j=-delta_h^2 v_i,
    c_j=Yv_i+F-delta_v J_(v_i)-rho_v B_i,
    F=alpha epsilon_H+eta_H.                         (L13)

Let a=3lambda/4 be the admissible constant floor. Denote the raw
objective coefficient by A_j, its feasible maximum by V_j, and an
optimal nonnegative dual multiplier by ell_j. Such a multiplier exists:
the finitely many integral coordinates of the bounded even row box
form a compact convex set, and the original reference gives strict
Slater slack. The usual finite-dimensional separation/duality proof
therefore applies even though the full stable mark measure is infinite.

The optimal dual inequality evaluated at the floor gives

    int a A_j dm - V_j
        <= ell_j [int a d_j dm-c_j].                 (L14)

The exact stronger original reference implies, with a structural C,

    [int a d_j dm-c_j] <= C J_(v_i).                 (L15)

Indeed it is the selected source requirement minus A_a v_i. Subtract
the stronger reference source inequality and bound L_ref v_i-L_a v_i
by (Lambda-a)J_vi. The surplus forcing slack, reference curvature and
chain births have nonpositive signs in this upper bound. This remains
true for the compact fields and their full tails.

The summed floor RAW value is at least -o(1). To check this without
assuming floor source feasibility, WCF38's exact constant-row carrier
identity gives

    sum_j mu_j r_j^2 int a Delta Phi_(i(j)) nu >=0.

Replacing this carrier insertion by the raw increment of v_i^2 Phi_i
costs O(xi_H) at fixed p,k: use Delta v=-xi_H Delta Phi, bounded Phi,
the full paired-curvature norm and the full square-increment norm.
The true collar adds o(1). Subtracting the true baseline v_i^2 to
obtain the raw Z program also changes this value by only o(1).

In contrast, WSC's strict feasible complete-current bound and the
O(xi_H)+O(H^-1) transport material term imply a negative fixed
upper bound on every feasible RAW value. Thus, after summing (L14)
with the original source masses, (L15) yields

    sum_j mu_j ell_j J_(v_i) >= c_*>0,
    sum_j mu_j ell_j >= c/xi_H.                      (L16)

The second conclusion uses the uniform fixed-prior bound
J_vi<=C xi_H, including the chosen true tails. These conclusions hold
for EVERY optimal dual vector, so selecting a smaller representative
of a nonunique multiplier does not remove them.

Since every active sending deficit is at least H^-2, (L16) proves

    sum_j mu_j ell_j(1-v_i) >= c H^(1/2) ->infinity,
    sum_j mu_j ell_j(1-v_i+H^-1)
                                      >=c H^(3/2) ->infinity. (L17)

In particular neither ell<=C/(1-v) nor
ell<=C/(1-v+H^-1) follows from the actual canonical WCM objective,
the original source inequality, full J/B, literal C/H forcing,
raw optimality and vanishing honest own-height defects alone.

## 6. What the log ledger does and does not pay

The distinction is visible even in the direct log integrands at these
instantaneous sources. On an uncut own sheet, for any nonnegative
common buffer e, the denominator 1-v_i+e is at least H^-2 and the
relative receiving perturbation is O(xi_H/H^-2)=O(H^-1/2).
The quadratic bound for r-1-log r near one therefore gives

    sum_j mu_j D_(log,i) <= C H^-1 E_Phi+o(1),
    sum_j mu_j S_i/(1-v_i+e) =O(H^-1/2)+o(1).        (L18)

For the compensated actual source R_i=A_qv_i+F the same bound
holds uniformly over feasible rows: its forcing residue is O(H^-3),
its insertion part O(xi_H), and all fixed-prior norms are finite.
Inactive colors contribute only O(F), since their receiving sheet
is identically zero. Far log remainders are bounded by
C H^2 R_H^-sigma=o(1) under the declared collar choice.

Thus these ordinary native log resources vanish at one instant while
the price-weighted curvature in (L16) stays bounded below. An
instantaneous comparison with a uniform constant cannot identify
the two quantities. The exact history identity (L6) remains valid,
but an additional genuinely temporal or geometric argument is needed
to control raw shadows from it. RSE38 gives such extra information
for one specified persistent slab geometry; it is not a general
multiplier estimate and is not used to assert one here.

The open natural-observer obligation is still a complete actual-law
current/copy estimate with a vanishing total error. A price bound
with an independently justified small prefactor would use (L6), but
no such prefactor has been proved. No additive unscaled age clock
is hidden in this note, and no claim about the unrestricted target
is altered by this scoped calibration.
