# A paid base floor and a uniform square bound for the intermediate Euler test

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **IBA37**.
Status: proved same-objective bookkeeping and full-mark base-cross
estimate; independent audit requested. The colored shared-receiver
and literal-copy allocation is still open.

## 1. The unchanged gap and a paid fixed base floor

Use IPJ37 `dbab1a19e0c740898338632ca84c38be0a37c33e`, IPF35
`70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, and MPB35
`4e437d99318afbef62b53d73116b5ac553331a01` with audit
`315027eb8efdbea2a1eb079d0ad3d2d2c5fbf326`. Their complete
source identities were read. Here choose FIXED r>=2, c>r,+c-r>=1, 0<p<=1/2 and k=r+(c-r)/p.

Retain the actual source-feasible row, the actual weighted base
b=u_0^r+u_1^r, and the same finite-floor Gaussian objective. Set

    U_r=int b dmu,       U_c=int sum_i u_i^c dmu,
    Z=N-U_c.

For a fixed number M_b>0 the exact identity

    Z=[N+M_b U_r]-[U_c+M_b U_r]                             (B1)

introduces no new functional, prior or law. Since U_r=int K(b mu),
the first bracket can be analyzed as an observed functional whose
base Euler test is T_*+M_b. The actual colored Euler tests are unchanged.
Consequently

    M_b<=T_*+M_b<=M_b+2.                                    (B2)

Its covariance copy is EXACTLY the original copy of N: U_r and U_c
have no covariance dependence. This remains true for the literal
revealed boundary-variance copy with its changed optimal tests.

MPB applies to each fixed exponent r,c. If U_m(0)>=1-epsilon_m,
write E_m=epsilon_m+m C_s T/H. Then

    Var U_m<=epsilon_m+2m C_s T/H,
    int int J(sum_i u_i^m)dmu dt<=E_m/delta,
                                           m in {r,c}.      (B3)

Thus subtracting d(U_c+M_b U_r) has an honest O((1+M_b)/H)
adverse calendar budget, including the displayed birth errors.
The additional convex u^r receiving births and paired delta J
source are kept in the first bracket before that subtraction.
They cannot also be claimed as resources after discarding their
own baseline derivative.

If optimized raw comparisons are used, the actual Z optimizer is
a near-optimizer for N+M_b U_r on its OWN prior, with integrated
value deficit at most

    (Q/delta)(E_c+M_b E_r).                                (B4)

This is IPJ's exact bounded-box comparison applied to the raw
baseline w_c+M_b b. It does not identify two different optimized
laws. For a comparison valid on every feasible row, B4 is unnecessary.

## 2. Uniform control of the actual base Euler square

At an output set x_i=a_i/P_r in (0,1] and q_i=x_i^p. For another
output or decision let x_i',q_i' be the corresponding actual ratios.
The old-feature passive decision loss is

    D(y,h)=P_r(y) sum_i [(1-p)q_i'
                  +p q_i^(1/p)(q_i')^(1-1/p)-q_i]>=0.       (B5)

Here the primed ratios can be the literal ratios at y+L_t w. Each
summand is a scalar weighted Young gap. The two outputs use the
same actual observed arrays; no color or base posterior is refitted.

For s>=0 and q>=2, convexity of s^(q-1) at one gives

    s^q-q s+q-1-(q-1)(s-1)^2
       =s[s^(q-1)-(q-1)s+q-2]>=0.

Apply this with q=1/p and s=q_i/q_i'. It proves

    (1-p)q_i'+p q_i^(1/p)(q_i')^(1-1/p)-q_i
                  >=(1-p)(q_i-q_i')^2/q_i'.                 (B6)

Since 0<q_i'<=1 and T_*=(1-p)(q_0+q_1),

    |T_*'-T_*|^2<=2 D(y,h)/P_r(y).                         (B7)

The constant is independent of p,k and all rare-posterior ratios.
It is not improved to a factor p. Zero ratios follow by the
nonnegative extended convention or by positive approximation.

Let phi_*=K^*T_*. Jensen through the SAME Gaussian yields

    int b(z)|phi_*(z+L_t w)-phi_*(z)|^2dmu(z)
       <=int P_r(y)|T_*(y+L_t w)-T_*(y)|^2dy
       <=2 int D(y,w)dy.                                  (B8)

Integrating all stable marks gives

    int int b|Delta_w phi_*|^2nu(dw)dmu<=2 P_N,
    P_N=int nu(dw)int D(y,w)dy.                            (B9)

P_N is the SAME-prior unit-row passive discrete current for N.
It has a nonnegative full-mark representation. It is not a new
physical law or an identification with local Gaussian heat Fisher.

## 3. The complete base receiving cross can be paid explicitly

For one active source u=u_i and its TRUE receiver u'=u_i(z+L_t w),
let B_r(u',u)=u'^r-u^r-r u^(r-1)(u'-u)>=0. The augmented
base receiving contribution, after its actual linear u source
has been subtracted, is exactly

    C_base=u'^r phi_*'-u^r phi_*
              -r u^(r-1)phi_*(u'-u)+M_b B_r(u',u)
      =u^r Delta phi_*+(phi_*'+M_b)B_r
                         +r u^(r-1)Delta phi_* Delta u.    (B10)

The true cap 0<=u'<=1 remains. For r>=2 the scalar inequality
in section 2 also gives

    B_r(u',u)>=(r-1)u^(r-2)|Delta u|^2.

Since phi_*'>=0, Young's inequality now proves the finite-receiver bound

    C_base>=u^r Delta phi_*+(M_b/2)B_r
                         -C_r u^r|Delta phi_*|^2/M_b,       (B11)

with C_r=r^2/[2(r-1)] sufficient. This statement is valid at u=0
by the inactive-source convention: the linear terms vanish and the
remaining receiving birth is nonnegative. Other-color receiving
births are also nonnegative and have not been charged to B11.

For the actual source row q<=b, sum the two active possibilities,
integrate the full stable measure and apply B9. The complete
augmented base part obeys

    C_base,full>=J_base,frozen
          +(M_b/2)int int q sum_i B_r(u_i',u_i)nu dmu
          -(2 C_r b/M_b) P_N.                             (B12)

This controls the unequal-base receiving cross by an arbitrarily
small FIXED fraction of the actual passive discrete reserve, at
the explicit paid fixed-power baseline cost in B3. The colored
receiving terms and the original paired source reserve remain to
be treated; they were not used in B11--B12.

All formulas first hold on finite annuli at the legal finite-floor
classical stage. The positive Bregman and passive-current terms
have nonnegative exhaustions. B9 supplies the stated full-mark
negative majorant whenever P_N is finite; otherwise the finite
annular allocation must be retained before any extended limit.

## 4. Parameter and allocation limits

M_b may be chosen large depending on fixed structural constants.
Then B3--B4 remain O(1/H) and fit IPC37's fixed-H-then-small-p
source bookkeeping. If M_b is instead allowed to grow with p,
its entire factor in the baseline cost must remain.

In particular B12 by itself costs C/M_b of P_N, not Cp/M_b.
If the only remaining copy reserve is of size p^(sigma/2), one
cannot absorb B12 with a fixed M_b merely by calling its coefficient
small. A proof must retain enough reserve, improve this particular
allocation, or track the price of a growing M_b in the complete
closing criterion. No reserve is spent twice in B12.

The new useful facts are the legitimate positive floor B2, the
uniform posterior square inequality B7, and the exact complete
base-cross estimate B12. They leave a precise colored/shared
receiving problem, rather than asserting the full current bound.
