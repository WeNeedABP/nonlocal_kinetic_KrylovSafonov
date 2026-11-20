# A finite-classical signed rectangle with power-height source payment

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: finite-classical integration theorem on the specified SAME
original law, with its actual semimartingale weak chain supplied below. It combines the new local and
finite-entrance identities. Unlike the previous rectangle it has no
separate unweighted bracket, root-capacity, or square-root frame error.
The strict communication inequality and a complete native weak passage
remain explicit obligations.

## R1. Complete inputs and exact scope

The following complete sources were read for this synthesis:

- SLC, `research/2026-10-30-second-window/clock_same_law_infinite_activity_lift.md`,
  Git blob `0ac7846692123919dd33a0fde7ac3a9e86608b18`, in particular
  the causal conditional law SLC5 and exact inserted-atom Palm law SLC7;
- SDR, `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
  `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`, with the original
  bounded Gaussian-tilt endpoint and its actual dilation bridge;
- the prior completed-graph rectangle,
  `challenge_signed_positive_brier_clock_rectangle.md`,
  `c3019458040517ac386910ddc28939904d3f36c8`, and its terminal refinement
  `4756a47cfd8b93f1f3f12bdfa210636a7d77efc6`;
- new observed-height convexity/frame theorem,
  `root_convex_height_observer_and_finite_frame.md`,
  `ed9a28cceb10c0c65171f68427f377a52c65ff9e`;
- new incoming-heat payment,
  `root_incoming_heat_paid_by_native_history.md`,
  `f5e70eacb0e35dbe14d1f4c0bad4adc738c002aa`;
- new local action, `duality_power_height_gaussian_matrix_action.md`,
  `076a97884a643ba0305a2eb5b7e09314bca12545`;
- new actual bridge classifier,
  `duality_height_bridge_endpoint_classifier.md`,
  `3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`;
- native power/source hypotheses,
  `duality_power_height_native_entropy.md`,
  `d5609347bbddf7baef85ad219a5af987d42c9116`;
- actual-filtration/Kunita--Watanabe chain including the initial germ,
  `duality_actual_semimartingale_height_bridge.md`,
  `9bfb5918afe47d56e99dd4c26581d91708f5ecf4`;
- intrinsic positive-lag regularisation and full crossing-mark Palm stop,
  `duality_intrinsic_clock_floor_and_actual_graph.md`,
  `e2d053193f77e647fc9b2984de007af672453310`.

A finite-classical application here means: one given original kinetic
jump law with the exact SLC mark lift; two nonnegative classical height
fields on its source box with their original full-tail generator; the
actual SDR bridge; a positive lag floor; and classical local derivatives
with full subcritical polynomial tails needed for the original generator.
First cap the ACTUAL heights as in M13--16 of the semimartingale note,
keeping the entire original row and path law. Its actual-filtration KW
proof supplies the weak product chain, without Markovness or a pointwise
bridge-height gradient. The intrinsic clock note supplies positive-lag
Gaussian regularisation and exact graph localization, including every
crossing mark. Height caps are removed at fixed classical/source/lag
parameters before the native limits. This theorem does not silently
promote an unconditional native source estimate to a future-conditioned
one, and it does not assert the later native family compactness.

## R2. ONE common original carrier and its height equation

Let mu_t be the alive state/history law of ONE original process, possibly
with an immutable original anchor label I used only for analysis. Both
heights H_0,H_1 are evaluated on that same process. The label is retained
as a latent coordinate if the actual source law includes it. The coefficient
row and its generator L are the actual ones on that history. Define

    u_i=1+tau H_i>=1,   g_i=u_i^(-p),
    Phi_k(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k),
    p>1,  0<k<1/p,  delta=(1-p k)/(p+1)>0.              (R1)

Write P=partial_t+v.grad_x. At the classical stage assume pointwise on
the alive source box

    (P+L)u_i=b_i(t,z),
    b_i=a(t)-v_i+e_i,   a(t)>=0,  v_i,e_i>=0,           (R2)

where one may take `v_i=(a-b_i)_+`, `e_i=(b_i-a)_+`.
The exact native source bound has e_i=0 and
`a(t)=tau(A+eps_j/alpha)` at its fixed classical/native parameters.
Keep a deterministic `c0>=p sup_t a(t)`.

At a bounded-height proof stage replace H_i by rho_M(H_i), where
rho_M(h)=Mh/(M+h). Its source bound remains the same, with an additional
favorable concave-chain drift included in v_i. The pointwise native sum
bound, if used after the cap has been removed, is

    H_0+H_1>=S_alpha,
    g_0+g_1<=1+(1+tau S_alpha)^(-p)=:M_pair.             (R3)

At finite M replace S_alpha in R3 by rho_M(S_alpha); this nonzero
M-dependent floor must not be taken through alpha->0. Because the
carrier is COMMON, R3 implies a physical total feature mass
bound M_pair times the original alive mass. The two arithmetic bridge
heights also obey the same sum bound by conditional expectation of the
same endpoint pair. Without a common carrier, R3 alone would not bound
the combined masses of two arbitrary mu_i; such an extension needs its
own explicit mass and source hypotheses. It is not used here.

Let M0 bound the operational and physical total feature masses. With a
probability original carrier, M0=2 always works, and R3 gives the sharper
M0=M_pair when that pointwise sum applies to the entire original endpoint.
The exact homogeneous bound is

    0<=E<=2^(-1-1/k) M0.                                (R4)

## R3. Current-target observation and the completed graph

Use the existing actual clock graph, with operational time eta and
physical time t=t(eta), as in the exact graph rectangle read above:

    a_op(eta)+b0(eta)=1,  a_op b0=0,  dt=b0 d eta,
    D=partial_eta-b0 partial_r.

The symbol b0 denotes physical clock speed; the observation amplitude
is b>0. Fix `0<epsilon<R` and a physical horizon T. The target height at
every current is the CURRENT physical field u_i(t,.) and therefore only
requires its source equation through T. The exogenous future clock used
for observation must still be available through T+R.

At a physical trace, condition on the same complete clock and observe
current populations g_i(t)mu_t with forecast centre M_r Z_t and heat
matrix `b Gamma_(t,r)`. At an actual physical Q-mark at time t, put

    U_i(s)=E[u_i(t,Z_post) | actual current Stein information at s,Q],
    mu_i^s(dw)=E[U_i(s)^(-p); W_s in dw],
    C_s=b[Gamma_(t,r)+Q(1-s)D_r D_r^T],  0<=s<=1.       (R5)

All expectations are on the same original incoming-history/Q fibre
before averaging that history. If a state density is desired at s>0,
it is `p_s(w) E[U_i(s)^(-p)|W_s=w]`, not generally
`p_s(w)U_i(s,w)^(-p)`: the ACTUAL martingale need not be Markov.

The independent Gaussian sample is unrevealed except through its output.
The same current row, actual endpoint and original Q label appear in
all parts of R5. The incoming height is u_i(t,Z_pre), whereas the bridge
entrance height at s=0- is
`m_i=E[u_i(t,Z_post)|incoming history,Q]`. A possibly nontrivial initial
filtration germ is then disclosed LATENTLY at s=0, centre W_0=0, creating
the positive curvature `D_F(U_i(0),m_i)` and no changed channel. It is
part of the local source below. No future physical target height is used.

Let E(eta,r) be the complete Phi_k overlap of these two observed
populations. On physical-only parts, forecast centre and future covariance
are constant along D; the current height contributes its true P u_i.
Indeed t+r is fixed along D, dX=Vdt, and there is no mark on that part.
This geometric statement is the same signed forecast cancellation as
in the earlier rectangle, with a changed current-target feature.

## R4. Finite entrance, local source, and literal Palm cancellation

At one original Q-mark, let C=b Gamma_(t,r), C'=C+bQ D_rD_r^T.
The new full observed convexity/frame theorem gives the entrance bound

    E_entrance-E_pre
      >=sum_i int F_p'(u_i)(m_i-u_i) T_i,C[u] dmu_pre
          -Delta_heat +B_ent,                           (R6)

where `F_p(u)=u^(-p)`, T_i,C is the COMPLETE base-frame first variation,

    Delta_heat=J_C'(u)-J_C(u)>=0,
    B_ent>=0

is the explicit strong-height convexity margin in that theorem's (8).
No posterior is held fixed across the two frames. The incoming-heat
lemma gives

    Delta_heat<=C_heat b int_0^1
              Q kappa_s E_old(s)log(eM/E_old(s)) ds.     (R7)

Its constant retains the actual Gaussian-tilt domination factor, and its
hypothesis `b<=c_-/2` is required. E_old is the actual frozen-INCOMING
native power pair, carried through the same current and same observer;
it is not E from R5. Both histories remain in the final bound.

The local power-height action, if additionally
`b<=delta lambda_*/8`, gives

    d_s E
      >=c_F Q F_k(s)ds+(delta/4)dS_T(s)
              -C_act Q kappa_s E(s)log(eM/E(s))ds,
    c_F=delta lambda_*/8.                               (R8)

Here F_k is its unweighted-direction entropy Fisher. The absolutely
continuous source is the actual height-curvature birth tested by the
complete nonnegative first variations. Its continuous singular part
uses the BV chain, and each positive population jump uses the EXACT
entropy secant, including the initial-germ disclosure. Their sum is
S_T; it is not a frozen old posterior weight at a jump. The actual
KW chain proves R8 as a measure inequality. The constant lambda_* is
the actual lower SDR covariance bound after normalizing by Q. No
unweighted root bracket appears in R8.

The main term in R6 is linear in m_i-u_i. Its actual inserted-atom
identity is

    int nu(dQ)(m_i(t,z,Q)-u_i(t,z))=L u_i(t,z)          (R9)

in the ORIGINAL even compensated convention. This follows from the
exact marginal SLC4/GTC10; it is not a different auxiliary generator.
Under the Palm law SLC7, the incoming history law and the strictly
future clock excluding the distinguished current Q are unchanged.
Thus u_i and the base T_i,C[u] in R6 are independent of the inserted
Q as FUNCTIONS under that Palm integral. They may depend on the
original past and on that strictly future clock. Consequently the
expected R6 main term is exactly

    E int_0^T dt int_epsilon^R dr
                    sum_i int F_p'(u_i) T_i,C[u] L u_i dmu_t. (R10)

On the physical-only graph the corresponding term is
`sum_i int F_p'(u_i)T_i,C[u] P u_i dmu_t`.
Their sum is therefore the ORIGINAL physical height action

    sum_i int F_p'(u_i)T_i,C[u] b_i dmu_t.             (R11)

This is the signed generator cancellation. It uses the exact SLC Palm
identity BEFORE estimating source terms. It does not bound the total
variation of an unpaired height generator by a root capacity, and it
does not assume a future-conditioned physical compensator.

Using R2 and F_p'=-p g_i/u_i, R11 is exactly

    -p a(t) E +R_phys(t,r)-E_phys(t,r),
    R_phys=sum_i int T_i,C p g_i
                      [a(t)(1-1/u_i)+v_i/u_i] dmu_t>=0,
    E_phys=sum_i int T_i,C p g_i e_i/u_i dmu_t>=0.       (R12)

Euler homogeneity `sum_i int T_i,C g_i dmu_t=E` was used. Replacing
p a(t) by c0 only adds a favorable term. The residual E_phys is
literal and bounded by `p sum_i int e_i dmu_t`; it is zero only when
the original classical source bound really gives e_i=0.

## R5. Full marks, weak chains and true exits

At a finite classical localization, R9 is first interpreted on finite
original Q bands and then in its compensated limit. For small Q,
original increment evenness, bounded local second derivatives of the
height, and the tilted Gaussian second moment give an O(Q) conditional
mean remainder. Its integral against Q^(-1-sigma/2)dQ is finite because
sigma<2. For large Q, bounded height localizations give integrability;
the actual native subcritical-height tails can then be restored in the
same genuine source convention. This is not a claim that every signed
height increment is absolutely integrable before its even pairing.

The new positive transformed curvature satisfies the exact splitting

    E D_p(u_post,u_pre)
       =E F_p(u_post)-F_p(m)+D_p(m,u_pre),              (R13)

so its total operational birth has the original nonnegative chain
budget as a bound. The first term on the right is the TOTAL bridge birth, including its
initial-germ, continuous orthogonal and latent-jump parts. This supplies
finite source/energy localization for the actual KW chain; it is not
paid again on the adverse side. At a fixed positive lag floor, the
intrinsic Gramian has all inverse moments uniformly on finite physical
windows. Moreover `int Q kappa_s ds=(2b)^(-1)log(1+bQ ell)`, whose
stable-mark integral is finite. These two facts give an M-independent
integrable dominator for both histories before the cap limit. Their
stronger finite native-window summability is provided by the two direct
classifiers.

Remove M first at fixed classical index, alpha, epsilon and R. Physical
face features converge uniformly by M16; arithmetic-height bridge
populations decrease by conditional monotone convergence; both histories
converge by the preceding dominator; all positive source/Fisher/entrance
reserves pass by lower semicontinuity. Pair the signed generator with
its physical term by R9--11 BEFORE passing the cap. For the stated
classical polynomial-tail fields, the original even-paired generator
passes by its local second-derivative and full-tail bounds. This proves
the finite-classical rectangle. The subsequent j/native limit is not
part of that claim and remains an obligation below.

At a true source-box exit, retain the original post-current endpoint
height and the ENTIRE current bridge first. Remove the alive population
only after that true endpoint; between-mark exits use their actual state.
Since `0<=partial_i Phi_k<=1` and each feature lies in [0,1], removing
both colours loses at most two times the exiting original mass. Thus
one valid total rectangle exit allowance is

    E_exit<=2 R P(tau_exit<=T),                          (R14)

for a probability original carrier, since the physical weight below is
at most one. True exterior values are never set to zero in L or R9.
An optional honest past-clock stop sigma_N=inf{t:S_t>N} adds at most
`2R P(S_T>N)` to this allowance. Its full crossing Q is retained before
removal, so I7 of the intrinsic-clock note proves that R9--11 still use
the full original row. The COMPLETE future observation clock is never
stopped. Let N tend to infinity at fixed classical/lag parameters; this
extra debit vanishes. Any other boundary operation or non-unit carrier
must carry its actual mass debit. The source residual allowance is

    E_res^psi=E int_0^T psi(t)int_epsilon^R E_phys(t,r) dr dt.
                                                               (R15)

## R6. Exact weighted boundary identity

Fix gamma>0 and let psi(t)=exp(-gamma t). Define physical trace quantities

    A(t)=int_epsilon^R E_clock E(t,r) dr,
    C^psi=int_0^T psi(t) E_clock E(t,R) dt,
    Fine^psi=int_0^T psi(t) E_clock E(t,epsilon) dt.

Let F^psi be the expected sum over ACTUAL current marks and r,s of
`psi(t_j) Q_j F_k`; let S^psi be the corresponding sum of
`psi(t_j) dS_T`, including its singular source atoms; let B_ent^psi be the sum of the nonnegative margins R6;
and let R_phys^psi be the dt,dr integral of R_phys with psi. Finally set

    H_act^psi=E sum_j psi(t_j)int_epsilon^R int_0^1
             Q_j kappa_(j,s,r) E(j,s,r)log(eM/E(j,s,r)) ds dr,
    H_old^psi=the same integral with E_old(j,s,r).       (R16)

All of these definitions retain the operational current measure;
none replaces it by a physical-time Lebesgue measure. Mecke/Palm may be
used to rewrite the NONNEGATIVE sums as the matching original mark
integrals, with their real incoming law and actual row labels.

The weighted graph integration identity is

    int psi D E
      =psi(T)A(T)-A(0)+gamma int_0^T psi(t)A(t)dt
                                         -C^psi+Fine^psi. (R17)

Combine R6--12 with R17, average the original complete clock, and retain
all favorable terms. This gives

    C^psi+A(0)+c_F F^psi+(delta/4)S^psi
                           +B_ent^psi+R_phys^psi
      <=Fine^psi+psi(T)A(T)
          +(gamma+c0)int_0^T psi(t)A(t)dt
          +C_act H_act^psi+C_heat b H_old^psi
          +E_exit+E_res^psi.                            (R18)

The initial age face is favorable. The terminal age face is adverse.
The signs in R17 can be checked directly by using dt=b0 d eta and
D psi=b0 psi'; the extra gamma term is on the adverse side of R18.

## R7. Exact current-target monotonicity and absorbed rectangle

At physical traces the two native heights are CURRENT, hence independent
of observation lag. Undo the forecast shear. For the SAME complete
future clock the covariance becomes

    b Sigma_(t,r)=b int_(0,r](-s I,I)^T(-s I,I)dS_(t+s).

Its increase with r is positive semidefinite. Gaussian data processing
therefore gives, pathwise,

    E(t,r)<=E(t,R),  epsilon<=r<=R,
    A(t)<=R E_clock E(t,R).                             (R19)

This is overlap monotonicity, not an asserted Gaussian Fisher
monotonicity. There is no coherent-to-current trace replacement.
If `(gamma+c0)R<1`, R4 and R19 turn R18 into

    [1-(gamma+c0)R]C^psi+A(0)+c_F F^psi+(delta/4)S^psi
                             +B_ent^psi+R_phys^psi
      <=Fine^psi+2^(-1-1/k)M0 R exp(-gamma T)
          +C_act H_act^psi+C_heat b H_old^psi
          +E_exit+E_res^psi.                            (R20)

For gamma=1/(4R) and c0 R<=1/4, at least half the same coarse face
remains. Its native coarse lower bound must use the actual power-feature
receiver comparison, including 2^(-1/k), the Gaussian amplitude and
all current-height/core premises.

## R8. Precise advancement and remaining obligations

At the proved finite-classical actual-chain scope, R20 has NO extra
`R K_cap`, `sqrt(R T K_cap)`, coherent-source-freezing or terminal
trace-replacement debit. They have been replaced by two exact native
history terms, a bounded physical height clock c0, and favorable source
and entropy-curvature reserves. The actual scalar source, Palm prior,
full receiver tails and true exits remain explicit.

R20 is still not a strict contradiction. A target application must:

1. complete the subsequent original classical-to-native passage of the
   height bridge and paired source term, preserving the source law and
   the order M->infinity first, then j at fixed alpha/positive lag, and
   only then the native alpha/fine-window limit;
2. make the fine, true exit and classical residual allowances vanish in
   that order;
3. prove that the SAME coarse common component, together with an allowed
   use of the favorable Fisher/source/entrance reserves, strictly exceeds
   the TWO actual history terms and the final weighted time face.

The direct p>1 classifiers prove summability of those histories; they do
not prove this final relative comparison. In particular the surviving
noise-only absolute certificate has the previously recorded small-lag
power limitation. No unrestricted theorem or classical counterexample
is claimed by this rectangle.
