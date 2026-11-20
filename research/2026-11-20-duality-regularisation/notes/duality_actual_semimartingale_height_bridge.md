# The actual height bridge needs no Markov or pointwise-gradient assumption

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: actual-bridge semimartingale product/energy lemma and a source-
preserving bounded-height approximation. It supplies the weak chain
input of the power-height local action on the genuine SDR bridge.
A complete native sharp-family passage and strict communication are
still separate tasks.

## M1. The precise inherited issue

The complete actual Stein source
`research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
Git blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`, and its audit
`50bf746595f4767f3edd423172babf6713d99673` were read. The audit explicitly
says that the limiting stationary reversible law need not be asserted
uniquely Markov. Its actual continuous martingale, deterministic
one-time dilation marginals and same-endpoint attachment are the proved
inputs. Consequently a new proof must not assume without justification
that an endpoint conditional expectation is a differentiable function
of the current state alone.

This note uses the ACTUAL filtration and Kunita--Watanabe projection.
Any additional orthogonal martingale variation creates favorable
convex-height source. The observation never reveals that extra latent
information separately.

## M2. One actual original mark

Condition on an original incoming history, its original exogenous variance
mark Q>0, and the declared complete clock. Let W_s, 0<=s<=1, be the
genuine SDR bridge, with its actual progressive filtration F_s. Then

    W_0=0,  W continuous martingale,
    d<W>_s=Q A_s ds,
    lambda_* I<=A_s<=Lambda_* I.                        (M1)

The coefficients retain all original latent history and row dependence.
Let U_i,1 in [1,L] be the actual endpoint height variable, measurable
in F_1, and define the bounded positive martingale

    U_i,s=E[U_i,1|F_s].                                 (M2)

Here L is a temporary finite height bound. The common Gaussian sample
used below is independent of the COMPLETE latent variables and is not
revealed. No Markov property of W or U is required.

Do NOT assume the actual F_0 germ is trivial. Put

    m_i=E[U_i,1|incoming history,Q,complete clock],
    U_i,0=E[U_i,1|F_0].

The outer conditioning in m_i is fixed on this mark fibre; the complete
future clock carries no endpoint information by the same-law causal
attachment. The scalar m_i is deterministic on this fibre, but U_i,0
need not be. Start the observer at the deterministic value m_i and
perform a zero-duration latent disclosure m_i -> U_i,0 at W_0=0.
Its extra curvature is

    B_i,0=D_F(U_i,0,m_i)>=0,
    E B_i,0=E F(U_i,0)-F(m_i)>=0.                      (M2a)

The complete latent initial information remains hidden from the output.
Thus the Gaussian channel does not change at this disclosure. It only
adds the positive population `E B_i,0 G_C0` to colour i. This convention
avoids adding an unproved germ-triviality hypothesis to SDR.

The Hilbert projection of U_i,1-U_i,0 onto stochastic integrals against
W gives a predictable vector eta_i and a square-integrable martingale
N_i, starting at zero and orthogonal to W, such that

    dU_i=eta_i.dW+dN_i,
    d<U_i,W>_s=Q A_s eta_i ds,
    d<U_i^c>_s=Q eta_i^T A_s eta_i ds+d<N_i^c>_s.       (M3)

For a direct justification, stochastic integration is an isometry from
the Hilbert space with norm `E int eta^T Q A eta ds` into terminal L2.
Its range is closed. Orthogonal projection and conditional expectation
produce N; orthogonality to each bounded predictable W-integral gives
its vanishing predictable covariation with W. Since W is continuous,
jumps of U_i are entirely in N_i. The continuous orthogonal bracket
and all jump remainders below are nonnegative.

## M3. Exact weak product equation and positive curvature measure

Let F(u)=u^(-p), p>0. Convex Itô gives the increasing curvature process

    dB_i=(1/2)F''(U_i,s-)d<U_i^c>_s
       +sum_(s:Delta U_i,s!=0)
          [F(U_i,s)-F(U_i,s-)-F'(U_i,s-)Delta U_i,s]delta_s.
                                                               (M4)

Here M4 applies on (0,1]; add the initial atom B_i,0 from M2a at zero.
Its jump summands are nonnegative. Its expected TOTAL mass is exactly

    E B_i([0,1])=E F(U_i,1)-F(m_i).                    (M5)

Without the initial atom the right side would instead be
`E F(U_i,1)-E F(U_i,0)`. The distinction is essential if the actual
filtration has a nontrivial initial germ.

The stochastic integral in Itô has zero expectation because U_i and
F' on [1,L] are bounded and the martingale is square integrable.

For every bounded C2 test phi on the bridge state, ordinary product
Itô on (0,1], together with the initial disclosure, gives

    d E[F(U_i,s)phi(W_s)]
      =E[F(U_i,s)(Q/2)A_s:D2 phi(W_s)]ds
       +E[F'(U_i,s)Q A_s eta_i,s . grad phi(W_s)]ds
       +E[phi(W_s)dB_i(s)].                             (M6)

This is the required weak equation. Its continuous current is the
original measure with vector weight `Q F'(U_i)A_s eta_i`. Its source is
the nonnegative measure M4, including any singular orthogonal or
revelation source. There is no pointwise derivative grad U_i in M6.
If U_i happens to be a smooth Markov backward solution, eta_i=grad U_i
and M6 reduces to the previously displayed gradient formula.

The part of the source needed for current payment is

    dB_i>=B_i^ac ds,
    B_i^ac=(Q/2)F''(U_i)eta_i^T A_s eta_i.              (M7)

Thus the source can only be larger than the one used in the smooth
power-height calculation.

## M4. One common Gaussian observation and the same source carrier

Let Z be the original incoming centre (fixed within this conditional
mark), Ldir the embedding of W into observed phase space, and observe

    Y_s=Z+Ldir W_s+G_(C_s),
    C_s=b[Gamma+Q(1-s)Ldir Ldir^T],  Gamma>0.            (M8)

The notation G_C means ACTUAL covariance 2C. The output densities are

    n_i(s,y)=E[F(U_i,s)G_Cs(y-Z-Ldir W_s)].             (M9)

All formulas can be averaged over the real incoming histories before
or after this observation. Their original row labels are retained.
Multiplying M6 by the Gaussian kernel, or first using bounded compact
smooth output tests, gives the exact measure-valued equation

    d n_i=[(Q/2)D_jD_l(m_i)_(jl)-div_D J_i
                                      -bQ Delta_D n_i]ds+d beta_i,
    m_i=E[A_s F(U_i,s)G_Cs],
    J_i=E[Q F'(U_i,s)A_s eta_i,s G_Cs],                (M10)

where D=Ldir^T grad_y, and beta_i is the positive observed pushforward
of M4. The last heat term is the exact derivative of C_s.

At fixed Q and positive Gamma, these densities are BV in time with
values locally (and, by Gaussian derivative estimates, globally) in L1.
The matrix term has integrable L1 norm bounded by a Gaussian second-
derivative constant times Q. The current is integrable by M7 and
Cauchy--Schwarz. The source has finite total mass by M5. Therefore the
usual BV chain of a C1 Lipschitz homogeneous overlap is legitimate after
positive-output regularization and compact truncation, followed by
bounded-variation convergence.

For the absolutely continuous source component, use

    S_ac=sum_i int T_i beta_i^ac,
    T_i=partial_i Phi_k(n0,n1).

The complete source/current estimate is unchanged from G17 of
`duality_power_height_gaussian_matrix_action.md`, exact source
`076a97884a643ba0305a2eb5b7e09314bca12545`, because

    F'^2/F''=[p/(p+1)]F

and M7 gives precisely the SAME latent Cauchy--Schwarz weights. The
conditional matrices are still m_i/n_i. Thus its matched A_eff
identity and positive Fisher estimate apply without a Markov gradient.

For a singular continuous source use the actual continuous BV chain
contribution `sum_i int T_i d beta_i^sing`. It is nonnegative. If n has
a time jump, M10 implies its jump is a nonnegative output-density
increment; the exact entropy increment is

    int_0^1 sum_i int partial_i Phi_k(n_-+theta Delta n)
                                      Delta n_i dy dtheta>=0. (M11)

The complete singular source reserve S_sing is the sum/integral of
these exact contributions. It is NOT identified with a frozen old
first variation at a jump. The new local inequality therefore holds
as a measure inequality with source reserve
`(delta/4)(S_ac ds+dS_sing)`, or with the singular reserve omitted.
No unfavorable revelation term is hidden: all extra information stays
latent and the centre/channel is unchanged at its singular revelation.
Revealing it to the observer would be a different construction.

## M5. Exact endpoints and original scalar source budget

The bridge starts with the deterministic conditional height m_i from
M2a, includes its possible initial latent disclosure, and ends with the
original endpoint height U_i,1. For an original sender height u_i,pre,

    E D_p(U_i,1,u_i,pre)
      =E B_i([0,1])+D_p(m_i,u_i,pre),                    (M12)

where D_p is the convex scalar remainder for F. This follows from M5
and addition/subtraction of F(m_i). It includes the initial-germ, orthogonal and
jump curvature automatically. Consequently the actual original
transformed-height source controls the total bridge birth measure in
full original-mark sums; no new arbitrary-martingale source budget is
needed.

The signed entrance term `F'(u_i,pre)(m_i-u_i,pre)` is still compensated
with the original physical height equation exactly as in the rectangle.
M12 does not make that signed term an absolute capacity.

## M6. A bounded approximation that keeps the original source and law

Let H>=0 be a classical original height with `(P+L)H<=A`, A>=0, on the
actual source box, and with its true exterior values. Keep the original
row and the entire original path law FIXED. For M>0 set

    rho_M(H)=M H/(M+H),   H^M=rho_M(H).                  (M13)

Then 0<=rho_M'<=1 and rho_M''<=0. The full nonlocal concave chain gives

    (P+L)H^M
      =rho_M'(H)(P+L)H
        +int [rho_M(H')-rho_M(H)-rho_M'(H)(H'-H)]K
      <=rho_M'(H)A<=A.                                 (M14)

Thus this cap creates extra FAVORABLE height drift and no adverse
source. It is a cap of the tested HEIGHT, not killing the physical
process or truncating its jump row. Full receiving tails and original
exits remain present. Apply M1--12 to bounded endpoints
`U_i,1^M=1+tau H_i^M(t,Z_post)`.

For a pair with H0+H1>=S, concavity and rho_M(0)=0 give

    H0^M+H1^M>=rho_M(H0+H1)>=rho_M(S).                  (M15)

One proof of subadditivity is to compare secant slopes of a concave
function from zero. Thus a shared-carrier feature sum is bounded by
`1+(1+tau rho_M(S))^(-p)`, with that ACTUAL M-dependent floor retained.
A fixed M must not be carried through alpha->0 and then called a
vanishing native floor.

For p>=1 there is also a uniform feature approximation bound

    0<=(1+tau rho_M(H))^(-p)-(1+tau H)^(-p)
                                         <=p/(tau M),   H>=0. (M16)

To prove it, differentiate with respect to epsilon=1/M:

    d/d epsilon [1+tau H/(1+epsilon H)]^(-p)
       =p tau H^2(1+epsilon H)^(p-1)
                             /[1+(tau+epsilon)H]^(p+1)
       <=p tau H^2/[1+(tau+epsilon)H]^2<=p/tau.

Integrate epsilon from zero to 1/M. The current-height cap error is
therefore uniform even for unbounded original receiver heights.
For the arithmetic bridge, conditional expectation is monotone in M,
so U_i,s^M increases to U_i,s and F(U_i,s^M) decreases to F(U_i,s).
The latter convergence is dominated by one; no uniform bridge rate is
claimed solely from M16, since its order of expectation and F differs.

## M7. Legitimate limiting order and exact remaining scope

At each fixed classical source index, alpha, positive lag floor and
finite scale window, first apply the bounded-height theorem. Remove
M by monotone/dominated convergence for endpoint and observation
populations. At each fixed original Q, a globally polynomially bounded classical
height has finite second moments under the Gaussian-tilted endpoint;
this includes the inherited small-power classical heights. Its Doob
martingales then converge in L2, including their F_0 projections, and
the KW projections converge in the corresponding bracket Hilbert norm.
The nonnegative energy measures have the associated weak/lower-
semicontinuity passage. If another endpoint class lacks this L2 bound,
one must retain the bounded M theorem or prove a separate localization;
endpoint integrability alone is not silently upgraded to L2. Full original-mark positive sources use M12 and the actual
original source budget, while the signed height term is paired with
its original physical generator BEFORE the limit. The classical even
small-jump pairing and subcritical full tails supply that source limit.

Only after this bounded-height limit is the original classical-to-native
j limit taken at fixed alpha and finite lag window. Then the outer
alpha limit and any enlargement of the native scale window follow the
saved research contract. Equivalently, any diagonal cap choice must
carry its explicit cap errors and floor; no such diagonal is presumed.

At a fixed positive lag window the histories have an M-independent
integrable bound: `E log(eM_ref/E)<=M_ref`, and the exact Gaussian score
satisfies `int_0^1 Q kappa_s ds=(2b)^(-1)log(1+bQ ell)`.
The latter is integrable against the stable mark measure after averaging
the intrinsic Gramian inverse moments. Since the bridge populations and
their overlaps decrease to their uncapped values, dominated convergence
therefore also passes both history terms before the fine-floor limit.
The endpoint bound M16 gives uniform physical-face errors at fixed T.
Positive source/entrance/Fisher terms are retained by lower semicontinuity;
the signed original generator is paired before this passage.

This proves the actual semimartingale product-chain input on the SDR
law, including the possible initial germ, non-Markov, and orthogonal/
revelation parts.
It does not prove all later native compactness or the strict relative
history/coarse inequality. Those are the remaining mathematical work,
not an assumed Markov property hidden in the bridge notation.
