# Sharp observed height-overlap cost and a subcritical scalar multiplier

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **SHM34**.
Status: exact same-observer inequality and a quantitative consequence
for the new GOC/UCO global programs. No sign theorem for their
remaining current or communication problem is claimed.

Complete inputs read: GAP34
**1d0b18639888913d2b5d41dc89ba2df8a4af8664**; GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78** and its independent
audit **822b78a81b98c3f93c44e0a71ad6cd40956e35a6**; UCO34
**77db10d074f652ce0fd5e2080d3ca365309017d1** (the scalar value
formulas are used, with the established triangular stable observer);
and the exact ZBU32 heights. The proof below keeps their complete
outer correction and all source/observation tails.

## 1. The posterior minority mass has an exact native price

At one time let mu_i be arbitrary finite nonnegative phase measures,
and let the literal native nonnegative heights H_i satisfy GAP's
global pair inequality

    alpha[H_0(z_0)+H_1(z_1)]
                  >=s_alpha-d_0(z_0,z_1)^alpha,
    s_alpha=2exp(-c0 alpha)-1>0.                   (H1)

The positive part in GAP may be dropped when writing this lower
bound. In particular H1 is valid for every full receiving pair,
including points outside the classical approximation box.

Apply the SAME convolution probability kernel K to both measures.
Write a_i=K*mu_i, a=a_0+a_1, b=min(a_0,a_1), and let pi_i(dz|y)
be their source posteriors at output y. On b>0 apply H1 to the
product posterior pi_0 times pi_1, then multiply by b(y).
Because H_i>=0 and b<=a_i,

    alpha sum_i int H_i dmu_i
       >=s_alpha int b
            -int b(y) E_(pi_0 pi_1)d_0(Z_0,Z_1)^alpha dy.
                                                               (H2)

The kinetic d_0 is a metric. Since 0<alpha<=1,

    d_0(Z_0,Z_1)^alpha
        <=d_0(Z_0,y)^alpha+d_0(y,Z_1)^alpha.

Again b<=a_i, so the last term of H2 is at most

    sum_i int mu_i(dz) int K(y-z)d_0(y-z,0)^alpha dy.
                                                               (H3)

Thus every posterior noise factor returns to its ORIGINAL source
measure. There is no pointwise bound on a posterior tail, and no
source density or source-receiver symmetry is assumed.

For the declared current-coordinate triangular stable observer at
age e and fixed structural amplitude, its velocity and position
marginal scales are e^(1/sigma) and e^(1+1/sigma). Their stable
moments at orders alpha and alpha/(1+sigma) therefore give

    int K_e(y)d_0(y,0)^alpha dy<=C e^(alpha/sigma),            (H4)

uniformly for alpha below a fixed small ceiling. This follows also
directly from the two marginal characteristic functions; both
orders stay below their stable moment threshold. The cross
covariance or dependence of the two noises does not affect this
upper bound.

## 2. Quadratic concavity gives a useful second term

Integrate over an objective interval with 0<=omega(t)<=1. Put

    mathcal_T=int omega(t)dt>0,
    B=int omega(t) int b(t,y)dy dt,
    J=int omega(t) int a_0 a_1/a dy dt,
    C_H=int sum_i int H_i dmu_i dt.

Assume total live mass is at most one. H2--4 give

    B<=[alpha C_H+C mathcal_T e^(alpha/sigma)]/s_alpha=:L.
                                                               (H5)

The pointwise identity a_0a_1/a=b-b^2/a and Cauchy--Schwarz on
the SAME weighted space-time output measure give

    J=B-int omega b^2/a
      <=B-B^2/mathcal_T.                           (H6)

The actual total mass-time could be used in place of mathcal_T;
using its upper bound only weakens the inequality. If
L<=mathcal_T/2, then the right side is increasing for 0<=B<=L,
and hence

    J<=L-L^2/mathcal_T.                            (H7)

This is stronger than the usual first-moment classifier. It
retains the strict quadratic correction in the overlap itself.
It applies unchanged when the paid full heights F_i=H_i+P
dominate H_i, by replacing C_H with their actual occupation.

## 3. Apply it to a new global program with a growing allowance

Now DECLARE GOC's global overlap program, or UCO's union program,
with the allowance depending on alpha:

    d_alpha=alpha^(-kappa),  1/2<kappa<1.            (H8)

The source equation still gives on EVERY feasible actual law

    int E F_I(t wedge tau_D)dt<=d_alpha+A_0,        (H9)

after making the classical errors small, for one fixed structural
A_0. The initial own height and bounded original-source term are
included in A_0. This is a genuinely enlarged source resource;
no earlier fixed-allowance law is relabelled. At each fixed alpha,
the original box is chosen large enough to pay its real exit cost
O((d_alpha+A_0)/R_j^beta), and the classical annulus debt can be
made |C_ref|<=1 before the remaining finite-stage limits.

Choose the still-positive observation age

    e_alpha=alpha^(4 sigma/alpha).                 (H10)

Then the full noise term in H5 is O(alpha^4). This does NOT use
the logarithmic good-core restriction alpha m<<1. It uses the
exact global pair barrier H1 directly. Every classical/output
limit is taken at the declared fixed positive e_alpha first.

Since s_alpha=1+O(alpha), H5 and H9 imply

    L<=alpha d_alpha+O(alpha A_0+alpha^2d_alpha+alpha^4).
                                                               (H11)

Here alpha d_alpha->0 and

    alpha A_0+alpha^2d_alpha+alpha^4
                                  =o(alpha^2 d_alpha^2),  (H12)

because kappa>1/2. In particular L<mathcal_T/2 for small alpha.
Combining H7 and H11 gives

    J_opt<=alpha d_alpha
                    -c alpha^2d_alpha^2/mathcal_T          (H13)

for a fixed positive c and all sufficiently small alpha. A
smaller c absorbs every error in H11. The reference reward is
nonnegative.

## 4. The scalar multiplier is strictly below the unit height scale

For GOC's attained optimizer, its exact scalar bound is
tau<=J_opt/(d_alpha-C_ref). For UCO, choose the true finite
near-optimizer so that its same-test linear value gap is
o(alpha^2 d_alpha^2); its scalar bound has that same error in
the numerator. This is possible after the box and e_alpha are
fixed, even when the Taylor constant is very large.

Since |C_ref|<=1 and alpha d_alpha^2->infinity, H13 yields,
after decreasing the fixed constant,

    0<=tau/alpha<=1-c_* alpha d_alpha
                         =1-c_* alpha^(1-kappa).           (H14)

The positive correction from dividing by d_alpha-C_ref is
O(1/d_alpha), which is smaller than alpha d_alpha precisely
because kappa>1/2. The barrier correction O(alpha) is smaller
as well. Thus H14 is a strict statement below the numerical
unit scale, not just tau=O(alpha).

The allowance H8 still gives vanishing raw colour uncertainty:
alpha times the full-height occupation is O(alpha d_alpha)->0.
Its unnormalized height budget diverges, and every compact or
exit constant must retain that change. The costate reference
growth of CHR remains compatible with H14, but earlier fixed
hard-core or fixed-allowance estimates cannot be imported.

## 5. Why this is not already a contradiction

An opposite-cohort posterior test need not equal one: the actual
mixing uncertainty can be O(alpha d_alpha), the SAME scale as
the strict deficit in H14. A source/Young comparison must retain
that term. Static two-site mixing illustrates this balance and
prevents discarding it simply because it tends to zero.

Likewise the smaller multiplier does not make tau times a height
of order 1/alpha vanish. H14 can be useful only in an estimate
whose precise critical coefficient is the unit scale and whose
other debts are smaller than alpha d_alpha. Establishing that
matched kinetic comparison is a remaining task. No unrestricted
Hölder theorem is claimed here.
