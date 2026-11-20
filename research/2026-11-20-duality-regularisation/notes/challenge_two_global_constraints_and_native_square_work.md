# Two global source constraints recover the native full square work

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **TGS34**.
Status: exact same-law weighted source identities, a finite two-penalty extension of the GST construction, and the resulting native occupation and square-work resources. No sign of the remaining optimized current is asserted. The compact fixed-point realization uses GST's explicitly stated positive mild-map argument as a dependency.

Complete inputs read: ODP32 **9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and its audit; ZBU32 **13364903477669cc33c67f721b252a011b191c57**, ZDH32 **5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78** and their audits; PTS34 **1f42952965916a45d0d37cd245a8e80580bb04c9**; GOT34 **083ad87e3b54e5e919023d5fbe7c5ce364a01a7a**; GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**; NTR34 **3b46e22df72dd6ae53dce9107407bc1a080b4ef9**; RDI34 **4903daad66fdd056082233bfc6006885d3450e89**; and SWQ34 **3cdaf5671739f34a4c31858ff7b01737618599a9**.

The new observation is that an aggregate quadratic control inequality, with the opposite orientation to the own-height inequality, suffices to restore full squared receiving increments. It requires one additional global scalar, not the old statewise preservation of the original drift.

## 1. One actual live pair and two linear functionals

Fix a resource horizon `T_*<=1/4`. At a finite classical stage let `M_i(t)` be the actual live pair before its literal exit, `M=M_0+M_1`, and `r=dM_1/dM`. Set

    chi(t)=T_*-t,
    a(t,z,w)=delta_w^2 W_j(t,z),
    L_u W_j=(1/2)int_A a u nu,
    s=1-2r,
    Q=W_j-r.                                        (T1)

The control interval and controlled finite annulus are exactly those of GST. Outside it the full constant lower-row baseline remains. The original equation and the excluded-annulus drift debt combine into a deterministic error `e_j` on live sources:

    (T+L_q)W_j=L_u W_j+f_j^rem,
    |f_j^rem|<=e_j.                                 (T2)

At each finite stage the annulus can be chosen so that this error, including its product with the finite-stage first-moment bound below, tends to zero as fast as required in the first limit.

Define two GLOBAL space-time source functionals on this same live pair:

    A_1(u)=int_0^T_* chi(t) int M_t s L_u W_j dt,
    A_2(u)=int_0^T_* chi(t) int M_t Q L_u W_j dt.    (T3)

The desired constraints are

    A_1(u)<=d_1,             A_2(u)>=-d_2,
    d_1,d_2>=0.                                    (T4)

Their coefficients are `(chi s a, -chi Q a)` when both are written as upper inequalities. Each coefficient uses the actual raw source posterior. In particular the signed measure `Q M` is exactly `W_j M-M_1`, which is useful for its stability. The acceptance rule remains common to both labels after the deterministic flow is frozen.

## 2. The own-height occupation estimate is unchanged

Let `F_i=alpha H_i` be the globally nonnegative literal ZBU/ZDH fields, with their genuine zero limiting own birth. For every row in the structural interval their actual live drift satisfies

    (T+L_q)F_i<=A alpha+epsilon_j
                             +(1-2i)L_u W_j.       (T5)

Stopped Dynkin and time Fubini, retaining the true exit value, give

    int_0^T_* E F_I(t wedge tau_j,Z_(t wedge tau_j))dt
       <=T_* E F_I(0,Z_0)+A alpha T_*^2/2
                               +epsilon_j T_*^2/2+d_1.      (T6)

The live occupation is smaller because the stopped exit height is nonnegative. Thus the precise new normalized occupation price is `d_1/alpha`. The source in T6 is not a separate pointwise field inequality; it is the averaged consequence of T4 on this very law.

## 3. Raw-square occupation follows without a martingale assumption

At every live state the literal slack identity and the lower barrier bound `G_i>=-c_0 alpha` imply

    |clip_[0,1] W_j-I|<=F_I+c_0 alpha.              (T7)

The native global barrier also controls the outward overshoot

    O_j=(-W_j)_+ +(W_j-1)_+.

The estimate used in ODP Section 5 to bound its square is deterministic in the fields and uses only the original UPPER row bound. It does not use the drift-preserving constraint. Consequently it remains valid on the present law, including the literal stopped receiver:

    sup_(t<=T_*) E O_j(t wedge tau_j,Z_(t wedge tau_j))^2
                                      <=C_(T_*) alpha^2+o_j(1). (T8)

For precision, its proof writes `Q_geom^alpha-1<=alpha log(Q_geom)Q_geom^alpha` in the original barrier. Since `Q_geom` has quadratic velocity growth, squaring requires `4alpha` plus logarithmic slack. The inherited `alpha<=beta/8`, `beta<min(1,sigma)`, supplies the uniform upper-row beta moment. The finite-stage cutoff contribution `M_j^2 P(sup|Z|>=R_j)` is retained and tends to zero first. T8 is therefore not an estimate transferred from an old actual law.

For either label,

    |W_j-I|^2
       <=2|clip_[0,1]W_j-I|+2O_j^2.

Combining this with T6--8 gives the STOPPED raw-square occupation bound

    int_0^T_* E|W_j(t wedge tau_j,Z_(t wedge tau_j))-I|^2dt
                        <=C_(T_*) alpha+2d_1+o_j(1).        (T9)

All error symbols here are taken with alpha fixed first, exactly as in GST. A quantitative finite-stage version retains the initial birth, equation/cutoff errors and the displayed overshoot remainder. No conditional or arbitrary additional stopping-time estimate has been inferred.

## 4. Weighted Dynkin gives the full squared receiving increments

Write

    Gamma_q W_j(t,z)
      =int q(t,z,w)|W_j(t,z+D_0w)-W_j(t,z)|^2nu(dw). (T10)

This contains every physical mark and the actual crossing receiver. The stopped quadratic semimartingale identity is

    d E|W_j(stopped)-I|^2
      = E[1_live {2(W_j-I)(T+L_q)W_j
                                    +Gamma_q W_j}]dt.

Multiply by `chi(t)=T_*-t` and integrate by parts. Since `chi(T_*)=0`, the exact result is

    int_0^T_* chi int M Gamma_q W_j dt
      =int_0^T_* E|W_j(stopped)-I|^2dt
          -T_* E|W_j(0)-I|^2
          -2 A_2(u)
          -2 int_0^T_* chi int M Q f_j^rem dt.      (T11)

The coefficient `Q=W_j-r` follows by conditioning the immutable label on the actual LIVE source. This is why the second constraint has the orientation `A_2>=-d_2`.

At each finite stage the error term is finite. For example it is at most `2e_j T_* int E[1_live|W_j-I|]dt`, which is bounded using the native moment/occupation estimates, or first by the finite-stage bound and then by choosing the annulus error sufficiently small. Combining T9 and T11 proves

    limsup_j int_0^T_* (T_*-t) int M_t Gamma_q W_j dt
                           <=C_(T_*) alpha+2d_1+2d_2.       (T12)

No artificial truncation of Gamma, no receiving restriction, and no original-law change occur in this identity.

For a declared wedge whose physical horizon `T_w<=T_* -c_*` with fixed `c_*>0`, T12 gives

    limsup_j int_0^T_w int M_t Gamma_q W_j dt
                 <=c_*^(-1)[C_(T_*) alpha+2d_1+2d_2].       (T13)

The resource horizon can be chosen longer than the wedge before constructing the law; the objective is zero after the wedge closes. If one instead uses the same horizon, only the weighted estimate T12 has been proved and the vanishing terminal weight cannot be dropped.

## 5. Finite two-penalty realization

This section records the new finite-dimensional change to GST's actual-law construction. Its compact positive mild-map argument is unchanged; its scalar selector is replaced by the following two-dimensional one.

At a fixed candidate flow, maximize on the same interval box

    J_M(u) -(eta/2)int M r0 u^2
       -(beta/2){[A_1(u)-d_1]_+^2+[-A_2(u)-d_2]_+^2}.     (T14)

All integrals include the declared space-time source-mark measure. Strict concavity gives a unique weighted-Hilbert control. With

    b_1=chi s a,       b_2=-chi Q a,

it has the canonical form

    u_M=clip_[l,r_control]
          [(c_M-tau_1 b_1-tau_2 b_2)/(2eta r0)],
    tau_1=beta[A_1(u_M)-d_1]_+,
    tau_2=beta[-A_2(u_M)-d_2]_+.                   (T15)

The vector `A^b(tau)=(A_1(u^tau),-A_2(u^tau))` is monotone decreasing in the operator sense:

    (tau-sigma) dot [A^b(tau)-A^b(sigma)]<=0.      (T16)

This follows by multiplying the pointwise monotonicity of the clipped control by its changed numerator and integrating. Hence the orthant variational inequality for T15 has the strongly monotone operator

    tau/beta-A^b(tau)+(d_1,d_2).

Its modulus is `1/beta`. Equivalently it is the Euler condition for a strictly convex coercive function of two real variables on the nonnegative orthant. The multiplier vector is unique even if a source coefficient degenerates. Comparison with zero control bounds its norm at fixed parameters by `C sqrt(beta C_J)`.

For two candidate flows, apply their variational inequalities to each other's multiplier. Strong monotonicity gives

    |tau_M-tau_N|
       <=beta |A_M^b(tau_N)-A_N^b(tau_N)|.        (T17)

The right side is Lipschitz in space-time L1 at the finite parameters. For the first coefficient use `sM=M_0-M_1`; for the second use `QM=W_jM-M_1`, with the finite-stage bounded W_j. The remaining row difference is controlled by the PTS weighted posterior variation estimate and the finite clipped-control Lipschitz bound. Thus the accepted rate measures have the same finite L1 continuity needed for GST's compact positive map.

Applying GST's positive immigration/exit compactness argument supplies a deterministic live fixed point. Freezing it and its two numbers in T15 gives an actual common Borel row realized by the killed baseline and finite proposals. This invocation retains all of GST's finite-stage hypotheses; it is not a causal short-time contraction for a selector depending on the whole candidate time flow.

Testing any exactly feasible T4 control in T14 shows

    J_M(u_M)>=sup_(T4 feasible) J_M-C eta T_* int r0 nu.    (T18)

Both constraint violations are at most `sqrt(2C_J/beta)`, since zero control is feasible when `d_i>=0`. Choose finite beta_j so this is `o_j(alpha)`; the source identities then pass with the same d_i. No convergence or boundedness of limiting multipliers is required. For a fixed candidate flow the associated two-scalar dual is the interval support integral of `c-tau_1 b_1-tau_2 b_2`, plus `tau_1 d_1+tau_2 d_2`; it is an infimum over nonnegative scalars. T18 and the vanishing finite penalties can be used without claiming that this infimum is attained in a degenerate zero-slack case.

## 6. Exact resources and remaining limitation

With `d_1+d_2=O(alpha)`, this actual enlarged feedback class has the occupation-height estimate needed by QFF/SWQ and the full W square work needed by NTR/RDI on the shorter declared wedge. The fine price of the first allowance is still exactly `w(e)d_1/(alpha m)`. The second allowance enters the square-work estimate, not the height estimate.

More generally, allowances with `d_1+d_2->0` preserve a vanishing square resource. Their exact rates must be compared with any subsequent age weights; they are not free. Original clipped fidelity is an occupation estimate under GST, and a pointwise-in-time supremum cannot be substituted for it in a later argument without adjusting that argument.

There remain only two global dual coefficients, but their linear combination still depends on the native fields and the actual source posterior. This lemma gives no sign for its reference current and no uniform bound on either multiplier. It does not restore individual inverse-height birth, conditional future or arbitrary-stop resources. Those would require further verified constraints or a separate source argument.
