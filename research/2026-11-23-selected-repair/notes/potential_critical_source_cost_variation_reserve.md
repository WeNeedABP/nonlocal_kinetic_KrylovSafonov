# Critical source costs leave an explicit amplified variation debit

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **CSV37**.
Status: proved finite-configuration critical-limit current inequality.
The amplified source-cost debit is explicit and remains unpaid in a
general native history.

## 1. Exact sources and purpose

Read CBM37, `potential_critical_binary_mixture_fractional_reserve.md`,
exact `7ff24a39e045a2ef6785674610c0577fe934452a`; RPS37, exact
`63fc80e2a1965d27c440d0f304c80b46f93b8da2`, audited at
`0d664d785fd911583e0f45f031d2d2793dc20313`; and GBF37, exact
`5dbd13c471136738fe1439a6da5b4061959399d9`, audited at
`0679d6fd79ca4ca02fbd9bacde227825ab75d37c`.

After CBM was communicated, `/root/proof_frontier` observed that a
common source cost cancels and that a winning colored source has
H(c) equal to its own cost. The present note records the quantitative
cone estimate with the remaining cost VARIATION and its exact old
posterior weight. This shared observation is credited rather than
presented as an independent discovery or audit.

## 2. Fixed finite configuration with height and rarity costs

Normalize the observation covariance and physical map as in CBM,
`Gamma=I_n`, `L^T L=I_d`. Fix distinct points x_j, positive prefactors
q_j, and nonnegative base rarity costs lambda_j with min lambda_j=0.
Give each point a feature cost b_j in [0,+infinity]; at least one b_j
is finite. For 0<p<=1/4 define

    Z_p=sum_j q_j exp(-lambda_j/p),
    mu_p=Z_p^(-1)sum_j q_j exp(-lambda_j/p)delta_(x_j/sqrt(p)),
    nu_p=Z_p^(-1)sum_(j:b_j finite)
                    q_j exp[-(lambda_j+b_j)/p]delta_(x_j/sqrt(p)). (C1)

This is an actual bounded feature measure nu_p<=mu_p. If k=c/p,
the source feature is `u_j=exp(-b_j/c)`; the infinite cost denotes
u_j=0. The total colored source cost is

    beta_j=lambda_j+b_j.

All locations, prefactors and costs are fixed before p decreases.
The same current, Fisher, and receiving relaxation as CBM are used.

Let

    B_0(y)=min_j[lambda_j+|y-x_j|^2/2],
    C_0(y)=min_(j:b_j finite)[beta_j+|y-x_j|^2/2],
    phi(y)=C_0(y)-B_0(y)>=0,
    H(s)=sup_y[phi(y)-|y-s|^2/2],
    m_0=inf_y phi(y)>=0.                                (C2)

The difference phi is piecewise affine and has at most linear growth,
so H is finite. The elementary finite-mixture Laplace bounds give
`p log R_p(y/sqrt(p))->-phi(y)` and
`p log B_p(s/sqrt(p))->H(s)`, with the same Gaussian-tail justification
as CBM. The notation B_p is the OLD decision backprojection, while
B_0 in C2 is the rate of the original base density.

## 3. Only surviving base sources enter the old limiting experiment

Let J_0={j:lambda_j=0}, normalize their prefactors by
`q_j^0=q_j/sum_(l in J_0)q_l`, and for j in J_0 let T_j be the
colored points minimizing `beta_c+|x_j-c|^2/2`. Put

    phi_j=phi(x_j)=C_0(x_j), I_j=exp(-phi_j),
    g_(j,c)=x_j-c,
    phi_j=beta_c+|g_(j,c)|^2/2 for c in T_j.              (C3)

The limiting colored posterior tie probabilities omega_(j,c) are the
Gaussian directional tie probabilities defined in CBM, now restricted
to these cost-minimizing points. The source prefactors affect no tie
outside the null Gaussian hyperplanes in this fixed-parameter limit.

The actual base posterior concentrates on x_j for j in J_0. The other
base masses vanish. The exact posterior identities therefore imply

    I_p -> I_*:=sum_(j in J_0)q_j^0 I_j,
    V_p -> V_*:=sum_j sum_(c in T_j)
                  q_j^0 I_j omega_(j,c)|L^T g_(j,c)|^2.  (C4)

For every winning source c,

    H(c)=beta_c.                                        (C5)

The upper bound follows from
`phi(y)<=beta_c+|y-c|^2/2`, since B_0(y)>=0. At a surviving base
point that it wins, C3 gives the matching lower bound in the supremum.
The exact amplified source weight converges to
`W_c=sum_j q_j^0 I_j omega_(j,c)`; a nonwinning colored source has
zero limiting weight. These are the actual old source weights, not
the unweighted probabilities of their rare source atoms.

## 4. The limiting pair current is positive and keeps the cost difference

As in CBM, the complete relaxed limit is the sum of old pair values
with weights `q_j^0 I_j omega_(j,c)`. Each normalized value is

    Q_(j,c)(t)=1+A_(j,c)(t)
                    -2exp[(beta_c-H(c+Lt))/2],
    A_(j,c)(t)=exp[phi_j-phi(x_j+Lt)].                    (C6)

The choice y=x_j+Lt in H gives

    H(c+Lt)>=phi(x_j+Lt)-|g_(j,c)|^2/2
                     =phi(x_j+Lt)-phi_j+beta_c.

Thus its cross factor is at most sqrt(A), and Q>=0 pointwise.
Also H>=m_0, so the only global cross enlargement retained here is

    exp[(beta_c-H(c+Lt))/2]<=exp(delta_c/2),
    delta_c=beta_c-m_0>=0.                              (C7)

Adding one common constant to ALL colored costs shifts phi, H, beta
and m_0 by that same constant. It leaves delta_c and every normalized
pair current unchanged. A common height or normalization cost is
therefore not incorrectly charged as variation.

With `a=L^T g_(j,c)`, the same trial colored point as in CBM gives

    A_(j,c)(t)>=exp[-a.t-|t|^2/2].

Combining this with Q>=0 and C7 yields the exact useful lower bound

    Q_(j,c)(t)>=
      [exp(-a.t-|t|^2/2)-1-2(exp(delta_c/2)-1)]_+.       (C8)

No sign is assigned to an omitted receiving term: the positive part
in C8 uses the already proved positivity of the FULL pair value.

## 5. A linear source-cost debit suffices in the critical limit

For 0<sigma<2 there are positive structural constants such that

    int Q_(j,c)(t)nu_sigma(dt)
                  >=c_(d,sigma)|a|^2-C_(d,sigma)delta_c. (C9)

Here is a direct proof. Write z=|a|^2. If a=0 there is nothing to
prove. Restrict to the angular cone `a.theta<=-|a|/2` and radii
`|a|/4<=r<=|a|/2`. Throughout that cone annulus,
`-a.t-|t|^2/2>=z/16`.

If delta_c<=z/64, then delta_c/2<=z/128. The elementary inequality
`exp(8s)-1>=8(exp(s)-1)` implies

    exp(z/16)-1-2(exp(delta_c/2)-1)
                            >=(3/4)[exp(z/16)-1].       (C10)

The cone annulus has stable mass `c_(d,sigma) z^(-sigma/2)`.
For 0<z<=1, exp(z/16)-1>=z/16 and z^(1-sigma/2)>=z.
For z>=1, exp(z/16)-1>=z^2/512 and z^(2-sigma/2)>=z.
This proves a lower bound c z on this first case. If delta_c>z/64,
then `c z-64c delta_c<=0`, and Q>=0 proves the other case.
Thus C9 holds, with for example C=64c after fixing the cone constant.

Define the exact amplified variation

    A_cost=sum_j sum_(c in T_j)
                   q_j^0 I_j omega_(j,c)(beta_c-m_0).   (C11)

Fatou for the nonnegative prelimit current, followed by C9, proves

    liminf_(p->0) p^(-sigma/2) J_p
                       >=c_(d,sigma)V_*-C_(d,sigma)A_cost. (C12)

An equivalent sharper statement retains only pairs satisfying
`|L^T g|^2>=64 delta_c` as a positive reserve; the lost directional
Fisher is then at most 64 A_cost. For `L^T L=kappa^2 I_d`, first
normalize L and restore the usual kappa^(sigma-2) Fisher scale and
kappa^sigma cost scale.

## 6. An entropy upper bound and the actual missing payment

Since beta_c<=phi_j on every winning pair, C11 also gives

    A_cost<=sum_j q_j^0 exp(-phi_j)(phi_j-m_0)
               <=I_* log(exp(-m_0)/I_*).                (C13)

The final inequality is the concavity of `x log(1/x)` applied to
`x_j=exp(m_0-phi_j) in [0,1]`. It is a valid output-entropy bound,
but it is not generally small and is not a vanishing Cp clock.

For fixed-mass finite sources (all lambda_j=0), m_0 is the smallest
finite feature cost. Then the debit is the amplified variation of
the source height costs. If the features are binary, every winning
cost is zero, A_cost=0, and C12 recovers CBM.

With exponential source rarity, beta_c also includes lambda_c. Its
unweighted source mass can vanish while W_c stays positive; RPS is an
explicit example of this amplification. Hence neither C11 nor C13
can be replaced by an unweighted own-height budget. RPS actually pays
its special rarity geometry without this debit, so C12 is a sufficient
interface and not a sharp obstruction for all rare configurations.

The constants in C12 are uniform for each fixed finite critical
configuration, but no finite-p convergence rate is claimed for a
p-dependent actual law. Paying C11 by native source/receiver structure,
or improving the geometry so that it is absent, remains a genuine task.
The selected rough row, material price, and complete copy allocation
are not supplied by this critical-limit calculation.
