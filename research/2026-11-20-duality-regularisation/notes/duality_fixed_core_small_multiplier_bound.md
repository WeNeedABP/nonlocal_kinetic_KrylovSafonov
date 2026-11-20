# Fixed height cores exclude small rescaled dual multipliers

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **FCM34**.
Status: quantitative lower bound for the exact fixed-band one-source dual. It excludes alpha*tau tending to zero. It does not eliminate the remaining positive parallel mode.

Sources read completely: FHK34 **7b81965cc5ec5ba73192298b41fda9f6c459033a**, FUC34 **c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**, GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, and the literal ZBU32 height construction **13364903477669cc33c67f721b252a011b191c57**. The full RHP34 and PFR34 notes were also read: their large-multiplier and receiving-carrier warnings are retained here.

## 1. The exact fixed-band problem

Use FHK's declared height-killed live pair M_i, its original common source row k in [lambda,Lambda], and its optimized row range

    ell=lambda/2,  U=Lambda+lambda/2.

Let chi(t)=T_*-t, let the objective horizon lie in t<=T_w<T_*, and keep one fixed age band

    h0<h<H-zeta t.

The live supports are disjoint and H_i<M0 on component i. The full fixed-band coefficient is

    c(t,z,w)=sum_i r_i(t,z)
            int_(h0)^(H-zeta t)delta_w^2 phi_i(t,h,z)dh,
    b(t,z,w)=chi(t)(1-2r_1(t,z))delta_w^2W_j(t,z),
    phi_i=K_h^*T_i.

The age integral is zero when its upper endpoint is below h0. The source constraint is one global inequality

    1/2 int M u b nu dt<=d_alpha,  d_alpha>=0,

with u=q-k on the controlled symmetric annulus A. Outside A the actual row is the constant ell. The original exterior source debt is kept in the finite-stage source statement.

At a candidate multiplier tau>=0 define the full residual-current dual value

    D_j(tau)=J_ref
       +1/2 int M int_A sup_(ell-k<=u<=U-k)
                                      u(c-tau b)nu dt
       +tau d_alpha.                              (M1)

Here J_ref is the literal current of the row k on A and ell outside A, after subtracting the reserved constant branch lambda_b. It uses the same coefficient c. The infimum of M1 is the exact fixed-flow constrained dual. No different law or posterior is substituted.

## 2. A lower bound for the negative source curvature on large marks

For the actual live colour i, ZBU gives exactly

    alpha H_i=i+(1-2i)W_j+G_i+E_j,
    H_i>=0 globally,  H_i(source)<M0.              (M2)

The barrier bounds are

    int |delta_w^2G_i|nu(dw)<=C alpha,
    sup_live int |delta_w^2E_j|nu(dw)<=epsilon_j,
    epsilon_j ->0 at each fixed alpha.            (M3)

The last term is the literal cutoff contribution C M_j R_j^(-sigma); the constant delta_j has zero curvature. At these live sources,

    (1-2i)delta_w^2W_j
       =alpha delta_w^2H_i-delta_w^2(G_i+E_j)
       >=-2alpha M0-delta_w^2(G_i+E_j).            (M4)

Thus for any rho>0,

    int_(|w|>=rho) [b(t,z,w)]_- nu(dw)
       <=C chi(t)[alpha M0 rho^(-sigma)+alpha+epsilon_j]. (M5)

This is a full receiving estimate: the only premise on H_i at the two receivers is its global nonnegativity. A receiver is not required to remain in the height core or box.

## 3. A legitimate test of the dual

Test the support function in M1 with the single even control

    u=0 on A intersect {|w|<rho},
    u=ell-k on A intersect {|w|>=rho}.             (M6)

This is an admissible pointwise test of the dual support function. It need not itself satisfy the source constraint, because the source multiplier remains in M1.

The tested physical row equals the constant ell everywhere except on the small-mark portion of A, where it equals k. Its constant part has nonnegative quadratic common action. Consequently

    D_j(tau)
       >=-C int M int_(|w|<rho)|c|nu dt
          +tau/2 int M int_(A intersect {|w|>=rho})
                                          (k-ell)b nu dt. (M7)

The nonnegative allowance term and constant common action were only dropped after their signs were identified. In particular there is no assumption that the constant ell row is feasible for the original source constraint.

For rho<=h0^(1/sigma), TDP/FUC's complete small-mark bound gives

    int M int_(|w|<rho)|c|nu dt
       <=C rho^(2-sigma)
             int_0^T_w int_(h0)^(H-zeta t)
                              h^(-2/sigma)M_obs(t,h)dhdt
       <=C_(h0,H,T_w)rho^(2-sigma).               (M8)

The last step uses only bounded total live mass. All constants are independent of alpha, j, the selected row, and tau. Combining M5--8 yields

    D_j(tau)>=-C_0 rho^(2-sigma)
                 -C_1 tau[alpha M0 rho^(-sigma)+alpha+epsilon_j]. (M9)

No positive-action budget or source square-work estimate has been spent.

## 4. The rescaled multiplier threshold

Put x=alpha tau. For x small enough that the optimizing scale satisfies rho<=h0^(1/sigma), choose rho proportional to sqrt(x), absorbing the fixed M0 into the constants. Then

    D_j(tau)>=-C_(h0,M0,H,T_*)[x^(1-sigma/2)+x]
                                      -C tau epsilon_j.  (M10)

If x=0, let rho decrease to zero in M9. For any fixed bound x<=K, the cutoff term tends to zero uniformly as j tends to infinity at fixed alpha, because tau<=K/alpha. Thus the valid ordered-limit statement is

    liminf_j inf_(0<=alpha tau<=x) D_j(tau)
       >=-C[x^(1-sigma/2)+x],                    (M11)

for sufficiently small fixed x. The original finite-stage residual source and exterior approximation errors are retained before this limit. No estimate uniform in completely unrestricted tau_j is inferred from epsilon_j->0.

FHK forces the optimized residual current below a fixed negative structural number. Hence any sequence of near-minimizing multipliers responsible for that negative gate must satisfy

    liminf alpha tau >=c_(h0,M0,H,T_*,lambda,Lambda)>0,      (M12)

unless it leaves every bounded alpha*tau range. The latter case also satisfies the displayed lower-threshold conclusion. Bounded multipliers and, more generally, multipliers o(1/alpha) cannot explain the negative gate.

This quantifies the large-multiplier scale seen in RHP's functional diagnostic. It is an actual native-core statement and uses the literal nonnegative heights and barrier curvature, not an arbitrary bounded-height surrogate.

## 5. Positive allowances bound the opposite end, but do not close the gap

At fixed positive ages, J_ref is uniformly bounded by the deterministic full kernel envelope. The support term in M1 is nonnegative because u=0 is admissible. If d_alpha=D alpha with D>0, any near-minimizing multiplier with bounded dual value therefore obeys

    alpha tau<=C_(h0,H,T_*)/D.                   (M13)

The same allowance adds D to the normalized GST occupation budget and thus changes the fixed height threshold needed to pay the sink. The resulting h0 can become much smaller. It is therefore not legitimate to combine M12 and M13 while treating all structural constants as independent of D. No contradiction follows merely by increasing D.

For several nonnegative global multipliers, positive allowances give analogous bounds on their scaled sum. Their source identities and actual native resource costs must still be retained separately.

## Remaining obligation

The surviving scale is alpha*tau bounded away from zero, or larger. At that scale the dual is sensitive to the normalized own-height curvature, even though the unscaled field W is almost a pure label on each live core. The present estimate does not transport the residual to new spatial fibres, make an odd-centre relation absolute, or control material derivatives on unvisited connecting flights. A further source-relative kinetic argument is still required.
