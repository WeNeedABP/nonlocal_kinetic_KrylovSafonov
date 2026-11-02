# A joint subgaussian budget for dyadic capped receiving clocks

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary source estimate; independent audit requested.
This is an estimate for the ACTUAL weighted event clocks, not their
canonical reverse compensators. It gives a joint cost across all receiver
radii. It does not establish an outgoing amplitude-debit telescope.

Inputs: PST's kernel-cancelling receiver weights and SCT's optional
postvalue identity. For the sharp profile application, MRP1 and MRP5
give the original true martingale M, its clipped terminal label error
O(alpha), and its terminal overshoot L2 norm O(alpha).

## JCB1. Dyadic radii have one bounded-jump tail source

Fix R0>=1 and a physical horizon T. Set

    R_j=R0 2^(j/sigma),       j=0,1,2,...,
    c_j=lambda (2R_j)^(-d-sigma),
    omega_j(t,w)=c_j 1_(|V_(t-)|<=R_j, |V_(t-)+w|<=R_j)/K_t(w).

The actual event clock is A_j(t)=integral_(0,t] omega_j dN. Its individual
jumps are at most one, and exact forward compensation gives

    integral omega_j(t,w)K_t(w)dw
        =a0 2^(-j) 1_(|V_(t-)|<=R_j),
    a0=lambda 2^(-d-sigma)|B_1| R0^(-sigma).        (JCB1.1)

All physical marks, including arbitrarily small ones, remain present.
The source weights need not be even; they do not modify the original row.

At a fixed physical event (t,w), let j_* be the first index whose ball
contains both pre- and postvelocity. Its receiver indicators are zero
below j_* and one thereafter. Thus, with

    theta0=2^(-(d+sigma)/sigma)<1,

the positive weights after j_* form an EXACT geometric sequence:
omega_(j+1)=theta0 omega_j. Since its first term is at most one,

    sum_(j>=J) omega_j(t,w)<=C0:=1/(1-theta0)        (JCB1.2)

for every J and every event. The tail clock

    B_J(t)=sum_(j>=J) A_j(t)

therefore has jumps at most C0 and weighted predictable intensity at
most 2 a0 2^(-J). It is a finite nonnegative variation process almost
surely, since its expected terminal mass is finite. Countable summation
and all compensation identities follow by nonnegative monotone convergence.

For every eta>0, the actual bounded-jump exponential estimate gives

    E exp(eta B_J(T))
      <=exp{b_J [exp(C0 eta)-1]/C0},
    b_J=2 a0 T 2^(-J).                              (JCB1.3)

Indeed exp(eta x)-1 <= x[exp(C0 eta)-1]/C0 for 0<=x<=C0.
The jump-compensator exponential supermartingale and localization give
JCB1.3. No independence between receiver radii, or between their event
clocks and the state, is asserted or needed.

## JCB2. The sum of individual capped clocks has a subgaussian tail

Fix any integer cap m>=1 and let

    C_j(t)=integral_(0,t] 1_(A_j(s-)<m) dA_j(s),
    C_*(t)=sum_(j>=0) C_j(t).

Each C_j(T)<=m+1 pathwise. Also C_*<=B_0, so C_* is finite and has
integrable terminal mass. There is no global cap on C_*.

For any integer J>=0,

    C_*(T)<=J(m+1)+B_J(T).                          (JCB2.1)

For r sufficiently large choose J=floor[r/(2(m+1))]. Then the first
term is at most r/2 and J>=r/(4(m+1)). Put x=r/2. If x>=b_J, Chernoff's
bound in JCB1.3 with C0 eta=log(x/b_J) yields

    P(B_J(T)>=x)
      <=exp{-[x log(x/b_J)-x+b_J]/C0}.              (JCB2.2)

Here log(x/b_J)=J log 2+log x-log(2a0 T). For all sufficiently large
r, this is at least J log 2/2, and the exponent in JCB2.2 is at most
-c r J. Enlarging constants to include bounded r gives

    P(C_*(T)>r)<=C exp(-c r^2),       r>=0,
    E exp(c' C_*(T)^2)<=C'                            (JCB2.3)

for some c'>0. Constants depend on the fixed cap m, T, R0 and structural
parameters, but not on the profile exponent alpha or on the number of
receiver scales retained. The same estimate holds for every finite
partial sum with those same constants.

This is stronger than applying the ordinary bounded-jump Poisson tail
to B_0 alone. The gain uses BOTH the individual cap and the exponentially
decreasing intensity of the remaining radii. The clocks may be completely
correlated; their exact shared-event geometric bound is what pays the
tail clock in JCB1.3.

## JCB3. One original-martingale trace payment for every receiver radius

Let I be the unchanged initial binary label, and let M be the original
true profile martingale. Write

    e_T=|clip(M_T)-I|,       o_T=dist(M_T,[0,1]).

The sharp family satisfies

    0<=e_T<=1,       E e_T<=C alpha,
    ||o_T||_2<=C alpha.                            (JCB3.1)

The second assertion is exactly the norm version of MRP5.1's squared
overshoot estimate E o_T^2<=C alpha^2. It is not the larger jump-energy
bound O(alpha).

For any random e in [0,1] with E e<=p, JCB2.3 and a tail split at
r comparable to sqrt(log(e/p)) give

    E[e C_*(T)]<=C p sqrt(log(e/p)),       0<p<=1.   (JCB3.2)

For example, bound the portion C_*<=r by r p and use the subgaussian
tail integral for the remainder. Its exponentially small remainder is
at most C p after a fixed enlargement of r. Cauchy--Schwarz and JCB2.3
also give E[o_T C_*]<=C alpha.

Apply SCT once to the summed actual source C_*, or first to its finite
partial sums and then pass by the preceding integrability. The optional
postvalue identity, with the sign of M_s-I as its bounded optional test,
gives

    sum_(j>=0) E integral_0^T |M_s-I| dC_j(s)
       <=E[|M_T-I| C_*(T)]
       <=C alpha sqrt(log(e/alpha)).               (JCB3.3)

Clipping the receiver value can only reduce the left side. Forward
compensation and Jensen's inequality for the receiver average q_Rj
therefore imply the concrete joint source estimate

    sum_(j>=0) a0 2^(-j) integral_0^T
      E[1_(|V_t|<=R_j, A_j(t-)<m)
                           |q_Rj(t,X_t)-I|]dt
          <=C alpha sqrt(log(e/alpha)).             (JCB3.4)

This is ONE joint terminal-error payment. It improves the finite-family
sum of the separate O(alpha) optional bounds when the number of relevant
dyadic radii is of order log(1/alpha). The factor sqrt(log(e/alpha))
is retained; no uniform joint O(alpha) conclusion is asserted.

## JCB4. Relation to the remaining copied-current obligation

JCB3 controls actual original-profile discrepancies at the full collection
of capped receiver sources. It may be combined with the original sharp
spatial predictor and the ordinary tail flags, just as in PST/HCT, but
it is not already a sum of copied-information amplitude debits.

In particular, the current debit e_amp(t,h) in OCP/ISR is the change of
the outgoing posterior under two independent noise amplitudes at the
same hidden shear X+hV. JCB3.4 tests q_Rj(t,X), with its actual source
flag and its original terminal profile. A transfer from the former
quantity to this summed source discrepancy would be a new mathematical
step and must preserve the true source flags and physical chronology.

The estimate uses the ACTUAL clocks A_j. It gives no all-parameter
exponential moment for a canonical reverse compensator. Nor does it
assume a monotone observation channel when h changes. The outstanding
task is a legal same-law amplitude/shear budget or a signed current
estimate; the exact Holder target remains open.
