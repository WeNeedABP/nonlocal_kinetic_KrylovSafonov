# A contrast-dependent degree floor for every bounded-period radial log shape

Date: 3 November 2026. Author: `/root`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: UPD.

FPL constructs a power family with contrast of order 1/p. This note proves that this order cannot be removed merely by changing the periodic logarithmic shape, even when its derivatives are arbitrarily large. The proof compares two actual zero-velocity source points, rather than testing only one center phase. It does not settle the unrestricted kinetic problem.

## UPD1. Statement and exact scope

Fix d>=1, 0<sigma<2, q=1+sigma, and two positive period bounds 0<L_0<=L_1<infinity. Fix smooth cutoffs eta_x,eta_v with values in [0,1], equal to one on B_(1/4), and supported in B_(1/2). Let chi be any C2 periodic real function with period L in [L_0,L_1] and

    max chi=1,       min chi=-1.

There is no bound on its derivatives or on the widths of its extreme-value sets. Put

    rho_r(x,v)=[|x|^2+(|v|^2+r^2)^q]^(1/(2q)),
    f_r(x,v)=A rho_r(x,v)^p chi(log(1/rho_r(x,v))) eta_x(x)eta_v(v),

where A>0 and 0<p<=p_0. A fixed spatial rescaling x->b x, b>0, is also permitted; it changes only how small r must be for the two source points to lie in the original interior.

There are positive constants p_0,c_0,C_0,r_0 depending only on d,sigma,L_0,L_1 and the fixed cutoffs such that, if this stationary classical profile solves the original equation with any admissible increment-even row in [lambda,Lambda] and essential source norm H, then for every sufficiently small r,

    lambda c_0 <= Lambda C_0 p + C_0 (H/A) r^(sigma-p).       (UPD1)

The constants are independent of chi and its derivatives. Therefore

    p <= c_0 lambda/(2 C_0 Lambda)

forces

    H >= c_(d,sigma,L_0,L_1) lambda A r^(p-sigma).             (UPD2)

In particular, for fixed positive p and A, a full small-r family with uniformly bounded actual forcing requires p>=c lambda/Lambda. The shape can be chosen anew for each p, and even anew for each r, without affecting UPD1, as long as its period and range satisfy the displayed conditions. This is a statement about these actual radial power profiles, not a general regularity lower bound.

If A is allowed to vary with r, UPD1 remains the quantitative assertion; no stronger normalized Hölder conclusion is inferred from it alone. The proof does not constrain nonperiodic shapes, periods escaping every fixed compact interval, or general transport-active profiles.

## UPD2. Both extreme phases occur at actual sources in one bounded radial ratio

For every fixed r, the interval of radii [r,e^L r] traverses one full period of log(1/rho). Choose rho_+,rho_- in this interval with

    chi(log(1/rho_+))=1,       chi(log(1/rho_-))=-1.

At velocity zero these radii are attained at the two actual spatial points

    x_+=sqrt(rho_+^(2q)-r^(2q)) e_1,
    x_-=sqrt(rho_-^(2q)-r^(2q)) e_1.                         (UPD3)

Their positions are O(r^q), uniformly in the shape. For small r the cutoffs are one there. Time derivatives vanish because the profile is stationary, and transport vanishes at v=0. No assertion about a derivative of the coefficient is used.

Fix either point, write rho for its radius, a=r/rho in [e^(-L_1),1], and rescale a receiving mark as w=rho y. The exact receiving radius is rho Phi_a(y), where

    Phi_a(y)=[1-a^(2q)+(a^2+|y|^2)^q]^(1/(2q)).             (UPD4)

Thus Phi_a(0)=1, Phi_a>=1, and Phi_a is strictly increasing with |y|>0. At v=0 both receivers have the same value. The half-second-increment is therefore exactly the ordinary receiving increment; no one-receiver approximation has been introduced.

## UPD3. A uniform upper bound on favorable curvature

For |y|<=1, elementary differentiation of (a^2+|y|^2)^q, uniformly for 0<=a<=1, gives

    0<=Phi_a(y)-1<=C_q |y|^2.

For |y|>=1, Phi_a(y)<=C_q(1+|y|). Consequently, after fixing p_0<=min(1,sigma/2),

    integral_Rd [Phi_a(y)^p-1]|y|^(-d-sigma)dy <= C p        (UPD5)

uniformly in a and p. To verify the factor p, use e^(p z)-1<=p z e^(p_0 z), z=log Phi_a. Near zero z<=C|y|^2. At infinity z<=C+log|y|, and p_0<sigma makes the stable tail integrable.

Let P_+,N_+ be the normalized positive and negative full receiving-curvature masses at the positive extreme, and P_-,N_- those at the negative extreme. Normalized means division of the actual masses by A rho_+^(p-sigma) or A rho_-^(p-sigma), respectively. All actual cutoffs and exterior values are retained.

At the positive departure, a positive receiving increment is at most Phi_a^p-1 because the receiver cutoff lies in [0,1] and chi<=1. At the negative departure, the absolute value of a negative increment is at most Phi_a^p-1 because chi>=-1. Therefore

    P_+ + N_- <= C p.                                      (UPD6)

This bound uses neither a derivative bound for chi nor any positive measure of its maximum/minimum sets.

## UPD4. One of the two unfavorable curvature masses stays structural

Write tau=log Phi_a(y). In polar coordinates the exact stable measure becomes |S^(d-1)| W_a(tau)d tau, with

    B_a(tau)=e^(2q tau)-1+a^(2q),
    W_a(tau)=e^(2q tau) B_a(tau)^(1/q-1)
                        [B_a(tau)^(1/q)-a^2]^(-(sigma+2)/2). (UPD7)

Indeed |y|^2=B_a^(1/q)-a^2 and differentiation gives
`d|y|/d tau=e^(2q tau)B_a^(1/q-1)/|y|`. The angular integration then gives UPD7. The density is positive and continuous for 0<=a<=1 and tau>0. In particular

    W_a(tau)>=w_*>0
    for 0<=a<=1, 1<=tau<=1+L_1,                            (UPD8)

where w_* is structural.

On this compact tau range all receiving velocities have magnitude at most C_(q,L_1)rho. Since rho<=e^(L_1)r, they are inside the true cutoff-one region when r is small. If theta_+=log(1/rho_+), the negative increment at the positive extreme satisfies

    [1-e^(p tau)chi(theta_+-tau)]_+
       >=1-chi(theta_+-tau)-(e^(p tau)-1).

At the negative extreme, with theta_-=log(1/rho_-), the positive increment similarly satisfies

    [1+e^(p tau)chi(theta_--tau)]_+
       >=1+chi(theta_--tau)-(e^(p tau)-1).

Integrate each inequality over tau in [1,1+L], using its own actual a and UPD8. The two nonnegative leading integrands each have a full period. Their unweighted integrals sum to exactly 2L, regardless of their two phase origins. The gain-error terms are bounded by UPD5. Hence

    N_+ + P_- >= 2|S^(d-1)|w_* L - C p.

Shrinking p_0, independently of chi, gives

    N_+ + P_- >= c_0>0.                                   (UPD9)

This is the step that prevents a narrow exceptional negative or positive region from evading the test: making its contribution small at one extreme increases the complementary period integral at the other extreme.

## UPD5. The original equation and the essential source norm

At the positive source, the maximal permitted generator is

    A rho_+^(p-sigma) [Lambda P_+ - lambda N_+].

At the negative source, the minimal permitted generator is

    A rho_-^(p-sigma) [lambda P_- - Lambda N_-].

Because both time and transport vanish at these points, the equation with |h|<=H entails

    lambda N_+ <= Lambda P_+ + (H/A)rho_+^(sigma-p),
    lambda P_- <= Lambda N_- + (H/A)rho_-^(sigma-p).          (UPD10)

These inequalities remain valid when H is the essential norm, not a pointwise bound assigned at the chosen sources. For each fixed smooth bounded f_r, both full nonlocal extremal operators are continuous: a local Hessian controls small marks and boundedness controls the tail. The classical transport is also continuous. Their inequalities hold almost everywhere by the original equation and therefore at every point by continuity. This argument does not require the original row or h to be continuous.

Add UPD10 and use UPD6 and UPD9. Finally rho_+,rho_-<=e^(L_1)r and 0<p<sigma give

    rho_+^(sigma-p)+rho_-^(sigma-p)<=2e^(sigma L_1)r^(sigma-p).

This proves UPD1 and then UPD2. A fixed spatial rescaling leaves these zero-velocity tests unchanged and keeps both sources in the original interior for sufficiently small r.

## UPD6. Relation to the complete target

FPL attains the same 1/p contrast order with one fixed smooth plateau shape, uniform data bounds, an explicit finite-annulus row and complete exterior values. UPD shows that replacing its periodic shape by ever sharper or differently weighted periodic shapes cannot remove that order while the period stays structurally bounded. No assumption about derivative-size uniformity is needed for this obstruction.

The target still permits an exponent depending on contrast. UPD is not a lower regularity theorem for arbitrary solutions, and it does not cover nonradial or genuinely time-dependent mechanisms. A fixed-contrast counterexample must escape more than the particular sine or plateau shape tested so far.

All formulas used above are proved in this note. The kinetic radius and the motivating complete construction are recorded in `counter_flat_plateau_linear_contrast.md`; no external result is imported.
