# The reference-kernel bound retains physical dissipation

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **RKR**, version 1.
Status: proved auxiliary estimate and stronger native reduction;
independent audit requested. The terminal-ground reaction remains open.

RKP pays the complete physical current by the lower reference-age face.
It is unnecessary to spend all of the negative physical forms to do so.
A fixed constant stable core has zero conditional coefficient/color
covariance for the very same observation experiment. Apply RKP to the
remaining still elliptic row and retain the core's negative forms.
This is a decomposition of one current, not a replacement of the parent
law, its posterior, or any physical receiver.

## 1. The experiment and the exact row split

Use IRA/RKP with its original first-product population, immutable I,
reference kernel K_a, and sole observed coordinate

    W=V+y,   F=X+tau W+epsilon Z,
    G(v;y)=g(v)k(v+y)h(X+tau(v+y)+epsilon Z).

The measure is

    E_N Phi=z^(-1) E_(M_t,Z) int K_a(y)g(V)k(W)h(F)
                                                   Phi(F,I)dy,
    z=log(tau_*/tau),   R=E_N |I-u(F)|^2,

where u is this entire experiment's own unrestricted posterior. Either
of IRA's or LGR's terminal weights is allowed. Both have the bounded
first two relative derivatives used below. All physical rows obey

    lambda_0<=q(t,x,v,w)<=Lambda_0,   q(w)=q(-w).

Fix once and for all

    q_c=lambda_0/2,   q_r=q-q_c.                       (RKR1)

Then q_r is increment even and

    lambda_0/2<=q_r<=Lambda_0-lambda_0/2.

For any nonnegative row b denote by J_b the complete physical current
in IRA11, with b in place of q but with EVERY OTHER quantity unchanged.
In particular neither N nor u is recomputed. At each finite symmetric
physical cutoff, and then in the full cutoff limit,

    J_q=J_(q_c)+J_(q_r).                               (RKR2)

Define the true small and large forms for this same posterior by

    D_sm(b)=E_N int_(0<|w|<=1) b(w) G(V+w;y)/G(V;y)
                                  |u(F+tau w)-u(F)|^2 nu(dw),

    R_lg(b)=E_N int_(|w|>1) b(w) G(V+w;y)/G(V;y)
                                          |I-u(F+tau w)|^2 nu(dw).
                                                             (RKR3)

These expressions retain all actual receiving states and all large
physical marks. They are linear and nonnegative in b. Thus

    D_sm(q_c)>=(lambda_0/(2Lambda_0))D_sm(q),
    R_lg(q_c)>=(lambda_0/(2Lambda_0))R_lg(q).            (RKR4)

## 2. The constant core pays its errors and leaves its negative forms

The PRC/IRA17 algebra immediately gives

    J_(q_c)<=C R-(1/2)D_sm(q_c)-R_lg(q_c),              (RKR5)

since Cov_N(I,q_c|F)=0. The zero covariance refers only to the
artificial constant summand. No such assertion is made about q.

For clarity, the same estimate follows directly without assuming any
coefficient independence for the original row. Put r=I-u(F),
delta u=u(F+tau w)-u(F), and G'=G(V+w;y). On the small mark region,
the integrand of J_(q_c) expands exactly as

    -r^2 q_c(G'-G)/G + 2r q_c(G'/G)delta u
                                      -q_c(G'/G)(delta u)^2.

The part 2r int q_c delta u nu vanishes after expectation: at every
finite cutoff the integral is a bounded function of F alone and
E_N(r|F)=0. The remaining cross term is bounded by

    (1/2)D_sm(q_c)
       +C E_N r^2 int_(|w|<=1)
                    q_c (G'-G)^2/(G G') nu(dw).

The first two logarithmic velocity derivatives of G are uniformly
bounded for tau<=H. Hence G'/G is bounded above and below for
|w|<=1, and |G'-G|/G<=C|w|. Since sigma<2, the latter cross-term
error is at most C R. Increment evenness and the second derivative
bound also give

    |int_(ell<|w|<=1) q_c(G'-G)/G nu(dw)|<=C,

uniformly in ell. This pays the paired ground term. On |w|>1 the
exact expression is -R_lg(q_c) plus the finite outgoing rate times
R. These facts prove RKR5 with a structural constant independent of
a, epsilon, the native index, and the fine range. Individual cutoff
limits use the already established IRA/PRC-L fixed-floor legality;
the estimates above are uniform in the physical cutoff.

## 3. Spend the lower-age face only on the remaining row

RKP4 applies to q_r with lower ellipticity lambda_0/2. Consequently,
with structural C_0,C_1 and the same unnormalized face L_a,

    J_(q_r)<=C_0 R+(C_1/(a z))L_a.                    (RKR6)

The proof retains the full q_r receiving integral, shifts only the
reference variable at a positive physical cutoff, and keeps q_r
frozen at the original sender. RKP's full-tail passage applies
unchanged. Adding RKR5 and RKR6 and using RKR4 yields

    J_q<=C R+(C_1/(a z))L_a
           -(lambda_0/(4Lambda_0))D_sm(q)
           -(lambda_0/(2Lambda_0))R_lg(q).              (RKR7)

No Bellman control margin is consumed: the split is solely an
algebraic evaluation of the original law's current. The measure and
the Bayes projection are the original ones at every step.

## 4. Accelerated age and the stronger signed obligation

Choose a fixed structural constant

    A>=max(1,2C_1/(sigma+1)),   a=A tau.                (RKR8)

The exact IRA/RKP current identity then gives

    R'<=C R-S+R/(tau z)
       -(sigma+1)L_(A tau)/(2tau z)
       -c_sm D_sm(q)-c_lg R_lg(q)-D_k/tau,             (RKR9)

where c_sm=lambda_0/(4Lambda_0), c_lg=lambda_0/(2Lambda_0),
and D_k is the unchanged signed terminal-ground reaction. All
forms in RKR9 belong to the ONE accelerated experiment. The
original source floor persists by the compact age restriction above
AH, and the fine and receiving upper budgets persist from
K_(A tau)<=K_tau, using the original classifiers. The constants,
including the source constant, may depend on the fixed A but never
on the fine range or native index.

For example, the following native signed-prefix estimate would now
suffice to close the accelerated IRA contradiction:

    int_T int_(tau_f)^(T-a_birth) z exp[-(C+C_2)tau]
                                              [-D_k/tau]
    <=int_T int_(tau_f)^(T-a_birth) z exp[-(C+C_2)tau]
       [(sigma+1)L_(A tau)/(2tau z)
                       +c_sm D_sm(q)+c_lg R_lg(q)+C_2 R]
       +E_native.                                    (RKR10)

Here E_native must vanish in the established fixed-floor native
limit, with the required uniformity over finite fine prefixes.
Multiplication by z exp[-(C+C_2)tau] cancels R/(tau z) exactly,
and the original source floor would give the same critical fine
lower bound as IRA19. RKR10 is an OPEN native obligation. RKR9
does not prove it, and the presence of retained negative forms is
not itself an estimate of the ground reaction.

## Exact dependencies

- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`:
  the full frozen-row kernel supersolution, exact current shift,
  full-tail legality, and structural age acceleration.
- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`:
  the same population/posterior, complete risk identity, physical
  ground derivatives, source floor, and fine budget.
- LGR v1, `ea96b762f3e149070b11a179da878d81ca5f87e4`:
  the logarithmic terminal-weight variant and its full-tail legality.

No claim about a solution of the exact target is made in this note.
