# The retained powered-cap birth is a reverse-log receiver price

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **CBA37**.
Status: exact scalar/source identities and a full-stable critical-tail
calculation. This is not a general payment of the selected row covariance.

## 1. Exact sources and shared input

Use VSL37 version 2,
`potential_powered_cap_source_law_and_chain_birth.md`, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, independently audited
at `a82520906316c53dc24b79808e63cf842ae925ea`; and RCD37,
`challenge_rough_row_covariance_and_true_receiver_decomposition.md`,
exact `445f86586419687d3687c5f6a24e4fb1b6f72060`.
Read the complete RCS37 static calibration,
`repair_rare_center_critical_selected_calibration.md`, exact
`c5819a4d0b34186e55398377303736111b3c5e2c`, especially its actual
center profile, amplified price, complete source allocation, and
exclusions concerning the native exterior and new birth constraints.

The scalar exponential-profile formula and its growing integral for
sigma<1 were first sent to this author by `/root/proof_frontier`.
That contribution is explicitly credited. The all-order integral,
exact material coefficient, and two-power receiving decomposition
below were then reconstructed here. No independent-source authorship
or audit is claimed for the shared scalar observation.

## 2. Exact receiving divergence at fixed effective height

Let alpha>=2 be fixed, v=u^alpha, and v'=u'^alpha. At v>0 put
theta=v'/v. The original convex chain birth in VSL is exactly

    D_alpha(u',u)=v d_alpha(theta),
    d_alpha(theta)=theta-1-alpha(theta^(1/alpha)-1).     (C1)

For theta=0 this equals alpha-1. For theta>0 it increases with alpha
and tends to

    d_infinity(theta)=theta-1-log(theta).              (C2)

To verify monotonicity, put x=log(theta)/alpha. The derivative of
`alpha(exp(log(theta)/alpha)-1)` is `exp(x)(1-x)-1<=0`.
In particular

    d_alpha(theta)>=d_2(theta)=(sqrt(theta)-1)^2.       (C3)

The exact material price of the unfloored effective-height objective
is `pi_v=2v^(m-1)B`, with m=2/p and B the old Gaussian colored
backprojection without its factor p. Thus the retained source birth
has the actual weight

    pi_v D_alpha=2v^m B d_alpha(theta).                (C4)

The factor v^m B is the original amplified Euler source weight. It
must not be replaced by an unweighted rare-source mass. Conversely,
C1 is only quadratic for theta close to one; convexity does not give
a pointwise first-order payment of arbitrary material curvature.

## 3. A useful exact two-power physical decomposition

At one oriented mark let A_raw be the same full old raw coefficient,
and define its two material completions

    P_v=A_raw-pi_v(v'-v),
    P_u=A_raw-pi_u(u'-u),
    pi_u=alpha u^(alpha-1)pi_v.

Then C1 gives the exact identity

    q P_v+rho pi_v D_alpha=(q-rho)P_v+rho P_u           (C5)

whenever 0<=rho<=q. VSL has rho=rho_v=lambda/4 and
q>=3lambda/4, so this condition is satisfied on every mark.
C5 is an allocation of the ONE retained source birth. It does not
authorize adding the original map remainder a second time.

There is a corresponding explicit scalar lower bound. Let
`r=B_h/B>0`, x=v'/v, and g=v^m. Drop only the true upper receiving
cap to make a lower comparison. The active colored part, including
its allocated birth, is

    p gB {q[r x^m-1-m(x-1)]+rho m d_alpha(x)}.

Splitting as in C5 and minimizing the two terms separately gives

    >=p gB{(q-rho)(m-1)[1-r^(-1/(m-1))]
                +rho(m alpha-1)[1-r^(-1/(m alpha-1))]}. (C6)

The first minimizer is `x=r^(-1/(m-1))`. In the second term,
set y=x^(1/alpha); it becomes the same convex scalar problem
with exponent m alpha. This verifies C6 for every mean-changing
receiving value, including zero and upper-cap crossings. The full
passive-base raw increment remains outside this displayed colored
calculation with its original coefficient q.

For fixed r, the function `s[1-r^(-1/s)]` increases to log r as
s tends to infinity. Therefore the second term retains a genuine
nonnegative improvement over the first power envelope. It is not
an additional covariance-copy reserve: RCD's signed D_q remains.

## 4. The actual rare-center profile at fixed old objective

To compare with RCS, hold its effective sending feature v in (0,1)
fixed while varying alpha. Set u=v^(1/alpha), c=2alpha, k=c/p,
so the colored source value `u^k=v^(2/p)` and its original old
Gaussian posterior do NOT change with alpha.

Use RCS's center profile with precision correlation rho_G in (0,1),
separation D=d/sqrt(p), rare center mass exp(-L/p), and L>d^2/2.
To avoid confusion, rho_G is the Gaussian correlation, whereas rho_v
is the retained source-birth coefficient. The exact actual receiver is

    u_p(w)=u[phi_1(0)/phi_1(L_phys w)]^(1/k).

It is even and lies in (0,u]. RCS's Gaussian Laplace calculation
and its global logarithmic Lipschitz bound give, for fixed t,

    u_p(t/sqrt(p))/u ->exp[-s/alpha],
    v_p(t/sqrt(p))/v ->exp(-s),
    s=(d rho_G/2)|t|,
    u_p(t/sqrt(p))/u>=exp[-s/alpha].                  (C7)

The last inequality can use a smaller coefficient 1-p; the stated
one is a valid uniform majorant. It follows that the normalized
chain birth converges pointwise to

    F_alpha(s)=exp(-s)-1+alpha[1-exp(-s/alpha)].       (C8)

Because D_alpha(r u,u) decreases as r increases on [0,1], C7 gives
the honest bound

    0<=D_alpha(u_p(t/sqrt(p)),u)/v<=F_alpha(s)
       <=min{(1-1/alpha)s^2/2,alpha-1}.               (C9)

Thus the FULL stable birth has an integrable majorant for every
0<sigma<2, even when the separate limiting J_v cusp is not integrable.
This is a quadratic cancellation of the literal chain birth, not a
smoothed modification of the true receiving profile.

## 5. Exact full-stable integral for every order

Define

    I_sigma(alpha)=int_0^infinity F_alpha(s)s^(-1-sigma)ds.

Integration by parts, followed by a nonnegative integral representation,
gives

    I_sigma(alpha)
      =(1/sigma)int_0^infinity
                   [exp(-s/alpha)-exp(-s)]s^(-sigma)ds
      =[Gamma(2-sigma)/sigma]int_(1/alpha)^1 r^(sigma-2)dr.

Consequently the exact positive value is

    I_sigma(alpha)=
      Gamma(2-sigma)[alpha^(1-sigma)-1]/[sigma(1-sigma)],
                                                   sigma!=1,
    I_1(alpha)=log(alpha).                              (C10)

This proof uses nonnegative Tonelli integrals and does not require
analytically continuing individually divergent Laplace integrals.
The first boundary term vanishes because F_alpha=O(s^2) at zero;
the second vanishes because F_alpha is bounded at infinity.

For `nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw` in one physical
dimension, let B_alpha,p be the FULL VSL chain birth at the center.
The two symmetric receivers and the paired factor one half cancel,
so C7--C10 and dominated convergence give

    p^(-sigma/2) B_alpha,p
       ->2 c_sigma v (d rho_G/2)^sigma I_sigma(alpha).  (C11)

The exact RCS amplified source identity, rewritten in v, is

    mu_center pi_v v ->2 I_rare,
    I_rare=v^2 exp(-L-d^2/2).                           (C12)

Therefore the ONE retained source contribution has the limit

    p^(-sigma/2)mu_center rho_v pi_v B_alpha,p
       ->4 rho_v c_sigma I_rare
                         (d rho_G/2)^sigma I_sigma(alpha). (C13)

C13 keeps the source rarity, Gaussian displacement, and exact material
price. No term is inferred merely from an unweighted source birth.

## 6. What this test says about the critical selected calibration

For 0<sigma<1, I_sigma(alpha) grows like a positive multiple of
alpha^(1-sigma). For sigma=1 it grows like log alpha. For 1<sigma<2
it increases to the finite positive limit
`Gamma(2-sigma)/[sigma(sigma-1)]`.

In the adverse RCS range sigma<1, the outer raw coefficient and its
old posterior are unchanged when the effective v is fixed as above.
The extra center source price C13 can therefore be made arbitrarily
large relative to any fixed outer coefficient by choosing alpha first.
The original static RCS statement chooses its contrast after fixing c;
it does not exclude a proof that chooses c=2alpha after the given
ellipticity contrast. These two parameter orders must not be confused.

For RCS's outer implicit profile, its effective-height increment is
O(Lambda^(-1)) at fixed old source, so the corresponding D_alpha is
quadratic of order O(Lambda^(-2)). Multiplication by its large raw dual
still makes that outer birth negligible. The relevant new contribution
is the amplified center birth C13, not an invented large outer reserve.
Any complete recalibration must also rebuild the material source jets
and strict capacity for the VSL constraint and its original feasible
reference; this note does not declare that reconstruction complete.

At sigma>=1 the center's separate full J_v profile already has a
nonintegrable critical cusp in RCS. C11 remains valid for the chain
birth, but it is not a license to drop or regularize that other source
cost. RCS did not assert an adverse calibration at those orders.

Thus the calculation demonstrates a concrete positive resource of the
new powered-cap law and explains why the old static example cannot
be transferred by renaming its source feature. It does not prove a
uniform payment of the actual rough-row covariance D_q for arbitrary
native fields. All original receivers, the fixed native exterior,
the selected source capacity, and the same actual law still have to
be retained in that remaining comparison.
