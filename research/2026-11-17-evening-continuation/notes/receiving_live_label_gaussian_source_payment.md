# A paid live-label source on the same Gaussian prior

Date: 2026-11-17 UTC. Author: /root/receiving_exit.
Identifier: **LLS28**, version 2.
Status: written auxiliary identity and estimate; independent audit requested.
This does not prove an unrestricted Hölder theorem or a missing interior sign.

## 1. One actual process, its stopped live label, and the observation

Use the full actual even-row CPB/GSM continuation on [0,H], in
free-transport coordinates

    Z_t=(X_t-tV_t,V_t),     L_t=(-t Id,Id)^T.

Its velocity jump compensator is q_t(w)nu(dw)dt, where

    nu(dw)=|w|^(-d-sigma)dw,    0<sigma<2,
    q_t(w)=q_t(-w),            0<=q_t(w)<=Lambda_0.

The row may depend on its actual predictable history. There is no
continuous velocity martingale or residual velocity drift in the radial
compensation convention. No mark is deleted in this note.

Let F_t in [0,1] be the ACTUAL stopped clipped CPB field, retaining
the true original box-exit value and constant thereafter. It is a
bounded semimartingale

    F_t=F_0+A_t+M_t,

where A is continuous predictable finite variation, M is a square
integrable purely discontinuous martingale, and every jump of F
occurs at an actual physical velocity jump. Assume the native bounds

    E TV(A;[0,H]) <=Delta,
    E sum_(t<=H)(Delta F_t)^2 <=Delta,
    sup_(t<=H) E|F_t-I| <=Delta,                         (LLS1)

with I the original immutable bit. CPB11 supplies these bounds with
Delta=C alpha+o_j(1) on each fixed strip, including the true exit
errors. The middle estimate is the actual bracket estimate because
A is continuous. The physical phase is continued after that original
stop; F is not asserted to remain a function of the current phase.

For a deterministic positive definite covariance path C_t which is
locally absolutely continuous (piecewise C1 suffices) on every compact
positive-floor branch, add an independent centered Gaussian of covariance
C_t at each observation time. Require the local covariance-variation
quantity int ||C_t^(-1/2) C_t' C_t^(-1/2)|| dt to be finite there;
this follows from absolute continuity and a compact positive floor.
The actual SGC family below is smooth. A merely measurable C_t is
enough for the source-pairing estimates taken alone, but no covariance
derivative or full observed-evolution identity is claimed in that case. Define

    P_1(t,y)=E[F_t p_(C_t)(y-Z_t)],
    P_0(t,y)=E[(1-F_t)p_(C_t)(y-Z_t)],
    P=P_0+P_1,       u=P_1/P,
    B_F(t)=int P u(1-u)dy.                              (LLS2)

These are one same-prior pair. They may be viewed at a fixed time
as the colored densities of an auxiliary Bernoulli bit of conditional
mean F_t, but no evolving Bernoulli process or resampling law is
introduced. P is the actual uncolored observed density.

Write

    U_t(z)=int u(t,y)p_(C_t)(y-z)dy,
    kappa_t=||C_t^(-1/2)L_t||_op.                       (LLS3)

The same posterior u appears in every source term below.

## 2. Exact weak product formula, including all compensated marks

For a bounded smooth test phi(t,z), integration by parts gives

    d E[F_t phi(t,Z_t)]
      = E[F_(t-) (partial_t+L_q)phi(t,Z_(t-))]dt
        +E[phi(t,Z_(t-)) dA_t]
        +E sum_(jumps at t) Delta F_t Delta phi(t,Z_t). (LLS4)

The martingale terms have mean zero after localization. In the last
term Delta phi is its true physical state increment, not a derivative
at the sender. A is continuous, so no simultaneous A atom is hidden.
For CPB, Delta F_t is a predictable function of the pre-jump history
and the actual proposed mark; denote it by D_t(w). Then the last
term has compensator

    E int D_t(w)[phi(t,Z_(t-)+L_t w)-phi(t,Z_(t-))]
                    q_t(w)nu(dw)dt.                    (LLS5)

The 0-color equation has the negative of the two extra terms in
LLS4--5. Its nominal physical term is weighted by 1-F_(t-).

One can first derive LLS4 on finite annuli and with bounded
localizations. Original increment evenness cancels the linear
compensator on every intervening radial annulus. The product term
contains the paired first differences D_t(w) Delta phi. Its
absolute convergence follows from Cauchy--Schwarz, the actual
F bracket in LLS1, and the physical energy of phi. Thus the
finite-annulus exhaustion does not silently replace a first
difference by a second difference. Full tails and true box
overshoots remain in D_t(w).

After Gaussian convolution, the two additional signed observed
sources are

    dS_A^1(y)=E[p_(C_t)(y-Z_(t-)) dA_t],
    dS_A^0=-dS_A^1,

    S_J^1(t,y)
       =E int D_t(w)
          [p_(C_t)(y-Z_(t-)-L_t w)-p_(C_t)(y-Z_(t-))]
                                       q_t(w)nu(dw),
    S_J^0=-S_J^1.                                      (LLS6)

The covariance derivative and nominal physical generator are
separate unchanged parts of the observed evolution. They are
not paid by the estimates below.

## 3. Exact Brier orientation and a positive-power payment

The Brier first variations with respect to (P_0,P_1) are

    g_0=u^2,       g_1=(1-u)^2,       g_1-g_0=1-2u.

Therefore the exact extra source contribution is

    dE_A=E[(1-2U_t(Z_(t-))) dA_t],

    E_J(t)=-2 E int D_t(w)
            [U_t(Z_(t-)+L_t w)-U_t(Z_(t-))]
                                  q_t(w)nu(dw).         (LLS7)

This fixes both the color orientation and the sign. In particular,
the jump term is a cross current and does not have a favorable
sign in general. It is not discarded.

Because 0<=u<=1, differentiation of the Gaussian kernel in LLS3
and the bound by the range give, uniformly in z,w,

    |U_t(z+L_t w)-U_t(z)|
                   <=C min(1,kappa_t |w|).              (LLS8)

No density lower bound, posterior derivative bound, latent moment,
or source-receiver symmetry is required. Integrating the square
of this estimate against the stable upper row gives

    sup_z int |U_t(z+L_t w)-U_t(z)|^2 q_t(w)nu(dw)
                           <=C_(d,sigma) Lambda_0 kappa_t^sigma. (LLS9)

Indeed split the radial integral at kappa_t^(-1); both pieces have
the displayed homogeneity. Retain the predictable history inside
q if necessary; its upper bound is sufficient.

Cauchy--Schwarz on the ACTUAL joint time/history/mark measure,
together with LLS1, yields

    TV(E_A)+int_0^H |E_J(t)|dt
       <=Delta
          +C sqrt(Delta int_0^H kappa_t^sigma dt).       (LLS10)

This is a payment of the complete extra source on this one prior.
At a fixed positive observation floor it implies the rough bound

    Delta+C sqrt(Delta H) R_min^(-sigma/2)

when kappa_t<=C/R_min. The integral form LLS10 is substantially
better on the kinetic backward covariance below.

For clarity about regularity, at each positive covariance floor
the convolved source S_J also has finite L1 time variation: replace
Delta U in the preceding argument by
||p_C(.-Lw)-p_C||_1<=C min(1,kappa_t|w|).
The convolved A source has variation bounded by E TV(A).
The physical even-row and deterministic covariance terms have
finite L1 variation on a compact positive-floor family as well.
The usual first-variation chain rule can therefore be obtained
there by time smoothing and bounded convergence. Equivalently,
LLS7 is first proved for finite-annulus classical observations,
then LLS10 and the L1 bounds pass its actual sources to the limit.

## 4. Kinetic backward covariance costs only a logarithm

Use the exact SGC/GBC family with a fixed structural amplitude
theta>0 and a=(2-sigma)/sigma:

    C_(s,T)=2theta int_s^T (T-r)^a L_r L_r^T dr,
    0<=s<=T-r_f,
    L_s^T C_(s,T)^(-1)L_s
            =(a+2)theta^(-1)(T-s)^(-2/sigma) Id.        (LLS11)

Thus

    int_0^(T-r_f) kappa_(s,T)^sigma ds
       =[(a+2)/theta]^(sigma/2) log(T/r_f).             (LLS12)

For terminal T in a fixed compact strip 0<T_a<=T<=T_b, the actual
source payment on each branch is consequently

    C[Delta+sqrt(Delta log(T_b/r_f))].                  (LLS13)

The physical law, original stop and live label do not depend on T.
When terminals are averaged, apply the bound to every predeclared
branch or integrate the exact bound with the same finite terminal
measure. No posterior of a mixture of terminal priors appears.

The important point is the logarithm in LLS12. Replacing it by
H R_min^(-sigma) would lose an available gain and would wrongly
suggest that every exponentially fine floor makes this source
unmanageable.

## 5. General bounded color-gradient differences and density powers

The same proof applies to any differentiable observed functional
whose two color first variations have difference g_t(y) bounded by
K_t. Its A source is E[(O_C^*g_t)(Z)dA], and its jump source is

    E int D_t(w) Delta[O_C^*g_t](Z,w) q_t(w)nu(dw)dt.

Gaussian differentiation gives

    |Delta[O_C^*g_t]|<=C K_t min(1,kappa_t|w|).

If sup K_t<=K_*, the complete extra source is at most

    C K_* [Delta+sqrt(Delta int kappa_t^sigma dt)].      (LLS14)

This criterion concerns the actual gradient of the chosen
functional. It does not assert that a matrix-label functional
has no additional moving-label or product-jump terms.

For 1<p<=2, set epsilon=p-1 and

    R_p=int[P^p-P_0^p-P_1^p]dy.

Its exact color-gradient difference is

    g_1-g_0=p(P_0^epsilon-P_1^epsilon),

hence K_*<=p sup_t||P_t||_infinity^epsilon. Under the usual bounded
Gaussian density inflation, LLS14 pays its complete live-label
source with the same order as LLS13, before normalization by
epsilon. The p-1 factor is NOT asserted for this source.

## 6. Compatibility with logarithmic width selection

This section is a parameter consequence, conditional only on
the explicitly stated SFF family and its already verified fine
faces. It does not pay an unproved interior current.

Let L=log(1/alpha), fix any b in (0,1/3), and declare

    Z_min=L^2,       Z_max=alpha^(-b),
    ell=log(Z_max/Z_min),       eta=ell^(-1/2),
    dPi(z)=dz/(z ell),         epsilon_z=eta/z,
    r_f(z)=exp(-sigma z).                              (LLS15)

The SFF logarithmic selection proof uses only that ell tends to
infinity, Z_min tends to infinity and Z_max=o(1/alpha). Thus this
smaller Z_max has the same normalized selected fine-face conclusion.
The exact same-prior estimate int B_z dz<=C must still be supplied
by SFF/BGR on the chosen physical/source family.

For the kinetic Gaussian on this branch,

    sup_s ||P_s||_infinity^epsilon_z
       <=C exp(Q epsilon_z z)=C exp(Q eta),
    Q=d(2+sigma),

where the fixed coarse strip and theta enter C. Hence the density
inflation is uniformly bounded and tends to one in its z-dependent
part. Take j to infinity at fixed alpha over this entire declared
finite positive-floor family before sending alpha to zero.

With Delta<=C alpha+o_j(1), LLS13--14 divided by epsilon_z give

    normalized source
       <= C/eta [alpha z+sqrt(alpha) z^(3/2)]+o_j(1)/epsilon_z
          with the square-root prelimit error retained likewise. (LLS16)

The maximum over the declared z interval tends to zero, since

    alpha Z_max =alpha^(1-b),
    sqrt(alpha) Z_max^(3/2)=alpha^((1-3b)/2),

and b<1/3. The logarithmic factor eta^(-1)=sqrt(ell) is harmless.
At fixed alpha the minimum epsilon_z is positive, so the native
j-errors are removed uniformly before this conclusion.

Thus the full scalar live-label source can be paid even after
SFF's branchwise coarse normalization, by reducing its upper
logarithmic width exponent from 1/2 to any number less than 1/3.
This is not a change of physical law or a threshold-dependent stop.

## 7. Endpoint replacement, true exits, and limitations

Let P_i^I be the same Gaussian observed colors using the original
immutable bit I, rather than live F. The uncolored P is identical.
Convolution and the last part of LLS1 give

    ||P_1-P_1^I||_1<=E|F-I|<=Delta.

Since r(1-r) is 1-Lipschitz on [0,1],

    |B_F-B_I|<=Delta.                                  (LLS17)

For R_p, the exact color-gradient difference bound gives

    |R_p(F)-R_p(I)|
          <=p||P||_infinity^epsilon Delta.              (LLS18)

These bounds hold at the TRUE stopped live label on the fully
continued phase law. On box exit F uses clip(W_j) at the actual
overshooting receiver, and then stays frozen. No reset to a
boundary value and no assertion that F is a current phase
function after exit is needed.

If one instead substitutes the un-stopped current phase field
clip(W_j(t,Z_t)), its difference from F on the original box-exit
event must be added explicitly. CPB's fixed-alpha exit bound
pays that event; it is not silently removed here.

The source lemma has three precise limitations.

1. It does not supply a small ordinary Brier fine face at a
   polynomial-log width. LLS17 transfers the existing endpoint
   difficulty to the same live label; it does not resolve it.
2. SGC's Brier integrating factor is exp(C z) at r_f=exp(-sigma z).
   A source tending to zero before that factor need not remain
   small after it. LLS13 alone does not close the SGC inequality.
3. A density-power or matrix scheme still needs its actual signed
   physical current, covariance faces and clocks. LLS16 pays a
   specific previously exposed scalar source, not those debts.

The next concrete use is to insert LLS7 or its R_p analogue into
a fully written same-prior current, keeping the nominal physical
term exact, and test whether any favorable field-dependent
cancellation survives. Replacing hard gray killing by a cutoff
of F/ delta generally reintroduces inverse-delta derivative and
bracket costs; no such cancellation is presumed.

## Sources and provenance

- CPB v2, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d; in particular CPB11.
  Matching audit blob 790be0c49ec3f659b2bcf76c9f001b2d94eb2b86.
- SGC27 v2, research/2026-11-17-morning-continuation/notes/audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate.md,
  blob c7d805706ca3e8d5ef6f011b11ea43845c3a13bf, for the covariance convention.
- SFF27 v1, research/2026-11-17-morning-continuation/notes/alternative_unkilled_selected_gaussian_power_fine_face.md,
  blob 320742338a112dfbad318460c9729acc6d46aacc.
- BGR27 v2, research/2026-11-17-morning-continuation/notes/alternative_binary_gaussian_remainder_and_moving_label_budget.md,
  blob bd492bf2be595774ac9e6634a668012f8a67462c.

Version 1 is preserved at
../versions/receiving_live_label_gaussian_source_payment_v1.md,
blob c3e12194b50c4072196466e124bfdc8884863378. Version 2 states the
covariance-path regularity needed for the observed evolution, following
root review; the source estimates and their native scope are unchanged.

The new claims are the exact same-prior source identity LLS7,
its full-mark payment LLS10, the logarithmic kinetic improvement
LLS13, and the normalized parameter consequence LLS16.
They are auxiliary written results pending independent review.
