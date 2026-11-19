# Source-relative overlap: exact receiver loss and a joint entropy/colour criterion

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary same-law comparison and a conditional native criterion. The receiver-weighted activity and its mixed source term are retained explicitly. No upper-density estimate is converted into a lower overlap estimate, and no unrestricted target conclusion is asserted.

The source-paid finite-activity note `duality_source_paid_finite_activity_krylov_estimate.md`, blob `8496f62ba3df9bcec168bef774eea1199727b2ae`, already gives the exact signed Duhamel equation with a constant linear in ACTUAL expected activity. The forward binary gate is in `duality_forward_entropy_two_colour_gate.md`, blob `f75446b77b73a807eee2b1c1e868a60b06a9bf1a`. This note records a positive one-sided comparison, its localized receiver loss, and the sharper optimization available when height, reserve and entropy are paid jointly.

## 1. A positive common submeasure from actual one-sided activity

Let Q be one existing conservative canonical kinetic law on [0,T], with an even predictable row q_t(w) satisfying

    ell<=q_t(w)<=u,
    X_t=X_0+int_0^t V_s ds.

The continuous velocity martingale characteristic and the additional velocity drift in the usual symmetric truncation convention are zero. These are the original pure-jump stable-law characteristics used throughout this comparison.

Put d_t(w)=u-q_t(w)>=0, and suppose only

    A_t=int_0^t int d_s(w)nu(dw)ds,
    E_Q A_T<infinity.                                      (R1)

The lower bound is convenient for later entropy formulas; the comparison itself uses the one-sided inequality and the stated actual integrability. Let P be the additive constant-u kinetic law from the same initial distribution.

On an extension of the existing Q path, sample an independent exponential variable E of mean one. Until the first time A_t reaches E, retain that actual Q path. At that time sample one added velocity mark with conditional measure `d_t(w)nu(dw)/int d_t nu`; use its literal receiver, and thereafter run an independent constant-u kinetic continuation. The usual generalized-inverse construction covers zero hazard intervals. R1 makes A_T finite Q-almost surely.

Reveal only the progressively observed survival and the added mark when it occurs, not E initially. In this filtration the added mark has the stated predictable intensity d; initially revealing E would not give that compensator.

Before the added mark, the surviving prefix has the original q compensator and the additional hazard d. Their sum is u. The added row is even, so no odd compensator drift is introduced. After that mark the row is again u by construction. Constant-u uniqueness, or its explicit characteristic function, identifies the resulting path law with P. This construction uses the given Q prefix; it does not choose a different q solution or reinterlace all of its jumps.

On the event with no added mark the two entire paths agree. Thus

    C(d path)=exp(-A_T) Q(d path)                           (R2)

is a common submeasure of Q and P. In particular, with total variation normalized as the supremum over events,

    TV(P,Q)<=E_Q[1-exp(-A_T)]<=E_Q A_T.                     (R3)

This is linear in the actual expected activity. No exponential of a deterministic worst-path envelope and no inverse likelihood moment is needed. The same construction can be localized first at `A_t=n`; monotone convergence gives R2–R3 under R1 alone.

For the endpoint measure C_T, the first-added-mark decomposition is the exact POSITIVE identity

    P_T-C_T
      =E_Q int_0^T exp(-A_t) int d_t(w)
           S^u_(T-t)(Z_t+(0,w),dy)nu(dw)dt.                 (R4)

Here `S^u` is the full kinetic constant-u transition kernel, and the receiver is not replaced by the sender. The formula can first be tested against a nonnegative bounded endpoint function and follows directly by conditioning on the first added mark. Its total mass is `E_Q(1-exp(-A_T))`.

## 2. Exact loss of a reference common component

Take two entrances, existing laws Q_i, and their respective constant-u references P_i. Suppose a specified endpoint measure gamma satisfies

    gamma<=P_(0,T),P_(1,T),    gamma(whole space)=b.

Write rho_i=d gamma/dP_(i,T), so 0<=rho_i<=1, and define the reference backward potentials

    psi_i(t,z)=S^u_(T-t)rho_i(z).

If C_i is the common submeasure R2 for entrance i, put `f_i=dC_(i,T)/dP_(i,T)`. The measure with density `min(f_0,f_1)` against gamma is below both Q endpoint laws. Its mass is at least

    b-L_0(gamma)-L_1(gamma),                              (R5)

where the exact localized losses are

    L_i(gamma)
      =int rho_i d(P_(i,T)-C_(i,T))
      =E_(Q_i) int_0^T exp(-A_(i,t)) int d_(i,t)(w)
                    psi_i(t,Z_t+(0,w))nu(dw)dt.            (R6)

The first equality follows by integrating `1-f_i` against gamma; the second is R4. Consequently, if the Q_i laws retain disjoint own-good endpoint sets with losses epsilon_i, necessarily

    epsilon_0+epsilon_1+L_0(gamma)+L_1(gamma)>=b.             (R7)

This is a concrete receiver-local comparison. The cruder `L_i<=E_Q A_i` is available, but R6 is stronger and identifies precisely where a relative improvement would have to occur.

For example, an additional proved estimate `L_i(gamma)<=c b epsilon_i` would make R7 a relative native criterion. Such an estimate is NOT a consequence of R1 or a spatial Lp bound. The potential in R6 is evaluated at the literal postmark receiver and already incorporates the reference continuation to the common component.

## 3. Why conditioning on the overlap does not remove the debt

At a fixed positive observation/time regularization, psi_i solves the constant-u backward equation. Along the actual Q path,

    (partial_t+L_q)psi_i
       =-int d_t(w)[psi_i(receiver)-psi_i(sender)]nu(dw).

After multiplying by exp(-A_t), its drift is exactly

    -exp(-A_t)int d_t(w)psi_i(receiver)nu(dw).                (R8)

This is another direct proof of R6, with initial value psi_i(0,z_i)=b. A transform by this positive backward potential changes the actual row to `q_t(w)psi_i(receiver)/psi_i(sender)` and retains its compensating killing term. It is not the original unconditioned law.

In particular, if the original source field F obeys

    (partial_t+L_q)F<=s-R,

then the normalized source under that potential transform contains the extra current

    int q_t(w)[psi_i(receiver)/psi_i(sender)-1]
                                  [F(receiver)-F(sender)]nu(dw). (R9)

The statement is first made for smooth positive psi_i and then with the corresponding localization if a quotient degenerates. The exact product formula gives R9; source information about R alone does not determine its sign. Bounds for the original Q source cannot silently be applied after conditioning on a reference overlap component. R9 is the first additional obligation in that attempted relative argument.

## 4. A joint entropy/retention inequality

There is a separate rigorous improvement when the WHOLE height/reserve budget is retained. Let P and Q be probability laws on one finite path horizon, and let B be a terminal bad event. Suppose

    K=D(Q||P),  epsilon=Q(B),
    K+tau epsilon<=B_total,    tau>0.                       (R10)

The entropy variational inequality, with test `-tau 1_B`, gives

    K+tau Q(B)>=-log E_P exp(-tau 1_B)
                 =-log[1-P(B)(1-exp(-tau))].               (R11)

Equivalently,

    P(B)<=[1-exp(-B_total)]/[1-exp(-tau)].                   (R12)

This is exact. It is also the minimum of `kl(epsilon||P(B))+tau epsilon` over epsilon, attained by the binary exponential tilt. Thus separate worst-case substitutions for K and epsilon lose information that R12 retains.

For two references whose endpoints have common mass b, and two disjoint own-good endpoint sets A_i, the complements B_i obey `P_0(B_0)+P_1(B_1)>=b`. Hence R10 for each entrance implies the necessary condition

    b<=sum_(i=0,1)
                [1-exp(-B_(total,i))]/[1-exp(-tau_i)].       (R13)

A strict reverse inequality is a valid native contradiction criterion. It does not require equality of the two actual selected rows, although it does require the stated common reference component and each literal entropy direction.

## 5. Paying the joint budget on the same honest stopped law

Let theta be an honest bounded stopping time. Suppose an existing q law satisfies nonnegative cost estimates

    E_Q Z_theta+E_Q int_0^theta R_t dt<=B_source,
    D(Q|F_theta || P|F_theta)<=c_K E_Q int_0^theta R_t dt,
    Q(failure before theta)<=E_Q Z_theta/H
                                  +c_F E_Q int_0^theta R_t dt. (R14)

The last line can combine a genuine height exit, where `Z_theta>=H`, with a colour-changing-jump intensity bounded by `c_F R`; any other failure needs its own explicit cost. The constants and the carrier R are fixed in this statement.

Continue Q after theta with the same reference P transition law, from the actual stopped state/history. The entropy chain rule then identifies the FULL path relative entropy of this continued law with the stopped entropy in R14. Its pre-stop history and source budget have not changed. If absence of the declared failures ensures the final own-good event, its terminal bad probability is no larger than the failure probability in R14.

For every tau>0 the continued law therefore obeys

    K+tau Q(B)
       <=max(tau/H,c_K+tau c_F) B_source.                  (R15)

Combining R12 and R15 yields the explicit one-dimensional optimization

    P(B)<=inf_(tau>0)
       {1-exp[-B_source max(tau/H,c_K+tau c_F)]}
                                           /[1-exp(-tau)]. (R16)

No optional-stopping entropy is substituted for a later continuation entropy without this reference continuation. When c_F=0 and `0<B_source/H<1`, the optimizer is `tau=c_K H`, with the continuous c_K=0 limit:

    P(B)<= [1-exp(-c_K B_source)]/[1-exp(-c_K H)].           (R17)

For `H c_F<1`, the crossover `tau=c_K H/(1-H c_F)` is always a legal explicit choice in R16. It need not be the optimizer. This formulation keeps the exact allocation of the source budget between entropy and retention.

For the one-sided rounded selector of the current investigation, write `D=delta^2 F`, `Delta=u-ell`, and

    u-q=Delta D_+/sqrt(D_+^2+e^2 F^2).

If the actual reserve satisfies `R>=c_R int|D|nu`, then

    int[q log(q/u)-q+u]nu
           <=Delta^2/(4 ell c_R e F) R.                    (R18)

Indeed the scalar entropy is at most `(u-q)^2/(2ell)` and `t^2/(1+t^2)<=t/2`. On a preterminal interval with `e>=e_min` and `F>=m`, R18 supplies `c_K=Delta^2/(4ell c_R e_min m)` for the unweighted reserve. Alternatively the logarithmic source retains `R/F` as its carrier and supplies the better coefficient `Delta^2/(4ell c_R e_min)`.

In the latter case, if `(partial_t+L_q)F<=a(t)F-R`, the true jump logarithm identity gives

    E_Q log(F_theta/m)+E_Q int_0^theta R/F
                     <=log(F_0/m)+int_0^T a(t)dt,          (R19)

after dropping its additional nonnegative logarithmic jump dissipation. A height exit at F=H_F has threshold `H=log(H_F/m)`. To include colour changes one must prove their rate bound with this SAME `R/F` carrier; it is not inherited automatically from a different reserve normalization. The genuine native source a and the fixed preterminal floor remain explicit in R19.

## 6. Activity is not automatically a failed-colour cost

The implication `E_Q A<=C Q(failure)` does not follow just from an upper source/reserve budget. A simple finite-state diagnostic shows the missing premise. On the two-point periodic state space, let both states carry the SAME retained colour, let the symmetric base mark measure flip the state, and put

    F(0)=m,   F(1)=m+delta,    m,delta>0.

Use the displayed one-sided selector: its row is strictly below u at state 0, where the paired curvature is positive, and equals u at state 1, where it is negative. Put `R=c_R|delta^2 F|`. A finite constant source S bounds `L_q F+R` at both states. Thus the exact nonnegative height/reserve inequality holds, the initial height can be the genuine positive floor m, and the actual expected activity is strictly positive on every positive horizon from state 0. Yet colour failure and a height exit above m+delta have probability zero.

This is a diagnostic for a source-only inference, not a counterexample in the kinetic stable class and not a model of the full two-colour native geometry. It exhibits the essential issue: positive curvature and its paid reserve can occur entirely INSIDE one retained colour. A genuine relative estimate must distinguish receiving geometry, for example through R6 or an additional conditional cost theorem. The source budget alone does not make that distinction.

## 7. Current usable criterion and remaining action

R7 is the exact receiver-local activity gate, and R13–R16 are the exact joint entropy/retention gate. Both use the existing actual prefix and the literal reference continuation. Their constants are linear or variational in source-paid quantities, not exponentials of a worst-path activity bound.

What remains is either a proved bound on the receiver-weighted loss R6 proportional to a native failure cost, or parameter choices making the honest joint criterion R16 smaller than the supplied reference common mass. The potential-transform current R9 and the within-colour diagnostic explain why neither follows from upper occupation bounds alone. These are concrete continuation obligations, not a claim that the original target is false.
