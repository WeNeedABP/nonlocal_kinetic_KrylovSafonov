# A uniform ridge mixture with a legal zero lower ridge and its exact pressure current

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **URM26**, version 2, frozen for independent audit.
Status: proved scoped ordinary-law potential and current reduction.
The signed pressure current remains OPEN.

This takes a positive average of BCV/LTA's SAME affine-velocity
regression, rather than passing an individual optimizer to zero ridge.
The average has an explicit logarithmic formula, a legal complete
physical ledger under the actual third moment, and the unchanged
product-birth and native fine interfaces. Positive ridge averaging
does not turn the residual quadratic-velocity feature into a Gaussian
noise Dirichlet form.

## 1. Same law and exact conditional moments

Use BCV26 v2, blob `8be4e3e3899e49b9e9d41c6d86144feef922d328`,
and LTA26 v1, blob `6d3b154a9955bb0805db8d408979bd02ff92b45e`,
on ONE ordinary actual natural continuation. Thus d=1, 1<sigma<2,
the original increment-even row is between lambda and Lambda, all
receiving marks and the canonical natural drift are retained, and the
true reset is counted once. The same pre-reward field U in [0,1] is
harmonic for that law. Its ordinary work is W_U=E Gamma_Q U.
BCV provides a fixed p_0 with 3<p_0<1+2sigma and uniform actual
p_0 moments on the strip. No fresh receiving law is substituted.

Observe raw X with the same Student kernel k_epsilon(y-X), epsilon>0,
whose relative score has absolute value at most p/epsilon. Write m
for its density and E_y for this actual posterior. Set

    u=E_y U,       A=V-E_y V,
    r=E_y(U-u)^2,  s=E_y A^2,
    c=E_y[(U-u)A],
    h=E_y[(U-u)A^2],       t=E_y A^3.                 (URM1)

Thus 0<=r<=1/4 and c^2<=r s. For a positive ridge rho,

    b_rho=c/(s+rho),       e_rho=U-u-b_rho A,
    R_rho=int m[r-c^2/(s+rho)]dy
           =E e_rho^2+rho int m b_rho^2dy.           (URM2)

Both physical parameters are fixed until Section 6.

## 2. Explicit potential and lower comparisons

For an upper ridge B>0 define the UNIFORM positive mixture

    P_B=(1/B)int_0^B R_rho d rho
       =int m [r-(c^2/B)log(1+B/s)]dy.              (URM3)

At s=0, c=0, and the second term is defined as zero. This is the
continuous extension on the admissible set c^2<=r s. In particular
P_B is well defined without a conditional pressure lower bound.

Let p_B(y) denote the bracket in URM3. The elementary bounds are

    0<=p_B<=r,
    p_B>=r[1-(s/B)log(1+B/s)]
         >=r B/[2(s+B)].                             (URM4)

For the last inequality, integrate
(1+z)^(-1)<=1-z/(1+B/s) over 0<z<B/s; the s=0 limit is immediate.
This lower bound is not uniform as B decreases or s increases.

If M_2=int m s<=E V^2, Cauchy--Schwarz also gives

    P_B >= B (int m r)^2
                  /[2(M_2/4+B int m r)].             (URM5)

Indeed (int m r)^2 is at most
(int m r/(s+B))(int m r(s+B)), while the first factor is at most
2P_B/B and the second at most M_2/4+B int m r. A zero denominator
means the raw risk is zero. This is a global moment-dependent lower
comparison; it is not an inverse conditional-variance estimate.

The exact averaged coefficient-square is

    (1/B)int_0^B b_rho^2 d rho
        =c^2/[s(s+B)] <= r/(s+B) <=1/(4B),           (URM6)

with zero value at s=0, assigned by the original integral of b_rho^2.
No continuous extension of the quotient in URM6 across all admissible
(s,c) is asserted; that quotient need not have such an extension.

## 3. Complete collision and leading transport survive the mixture

LTA's exact frozen-parameter reverse ledger and its absorption imply,
for every rho>0,

    -d R_rho/dt
       <=[C_0+C_1 rho^2/epsilon^2]R_rho+W_U
          -(c_0/2)int m b_rho^2 E_y<V>^2
          +2 int m H_rho partial_y b_rho,            (URM7)

where H_rho=h-b_rho t. The constants are independent of rho and
epsilon. Averaging, using URM6 and rho<=B, yields

    BOX:
    -d P_B/dt
       <=[C_0+C_1 B^2/epsilon^2]P_B+W_U
          -(c_0/2)int m
                 c^2 E_y<V>^2/[s(s+B)]
          +PRES_B,                                 (URM8)

    PRES_B=(2/B)int_0^B int m
                         (h-b_rho t)partial_y b_rho dy d rho.

Consequently B<=L epsilon pays the full collision and both leading
transport terms with one structural linear clock. Half of the full
coefficient-square dissipation remains. The genuine source/reset
has not been added, removed, or replaced.

Section 5 proves that this is a legal zero-lower-ridge limit of the
complete physical identity, not only an average of formal inequalities.

## 4. Exact pressure formula and the independent feature it contains

For s>0 put

    f_1(s)=B^(-1)log(1+B/s),
    f_2(s)=1/[s(s+B)],
    f_3(s)=(2s+B)/[2s^2(s+B)^2].                     (URM9)

These are exactly B^(-1)int_0^B(s+rho)^(-j)d rho for j=1,2,3.
Since

    partial_y b_rho=c_y/(s+rho)-c s_y/(s+rho)^2,

the SAME pressure in URM8 is exactly

    PRES_B=2 int m[
          h c_y f_1-h c s_y f_2
          -t c c_y f_2+t c^2 s_y f_3]dy.            (URM10)

Its value on s=0 is interpreted by the original nonnegative-ridge
integral, whose integrable limit is proved below. No sign is assigned.

There is a useful feature-space interpretation. Define

    Q_rho(V)=A^2-s-[t/(s+rho)]A.

Then

    E_y[(U-u)Q_rho(V)]=h-c t/(s+rho)=H_rho,
    E_y Q_rho=0,
    E_y[A Q_rho]=rho t/(s+rho).                       (URM11)

Thus H_rho is the remaining quadratic-velocity feature covariance
after the affine predictor has been fitted. The ridge envelope
partial_rho R_rho=int m b_rho^2 sees c, not this independent h.

For example, at a location where c=0 but c_y and h are nonzero,
the pointwise pressure density in URM10 is 2m h c_y f_1(s),
while every b_rho^2 and every ridge-envelope density vanishes.
This is an algebraic diagnostic only, not an actual-row counterexample
or a claim about the spatial integral. It explains why the Gaussian
full-posterior variance identity from VSA does not follow by simply
averaging the affine ridge parameter. Any integration by parts in y
must retain the actual h and t fluxes.

## 5. Legal zero lower ridge with the full receiving tails

This section concerns the limit rho_min down to zero at FIXED
epsilon>0 and B>0. It does not pass B or epsilon to zero.

The relative Student score gives the exact centered derivative formulas

    c_y=E_y[(U-u)A(ell-E_y ell)],
    s_y=E_y[A^2(ell-E_y ell)].

Consequently

    |c_y|<=p epsilon^(-1)sqrt(s),
    |s_y|<=2p epsilon^(-1)s,
    |b_rho|<=sqrt(s)/[2(s+rho)],
    |partial_y b_rho|
                  <=2p epsilon^(-1)sqrt(s)/(s+rho).  (URM12)

Also |h|<=s and therefore
|H_rho|<=s+|t|sqrt(s)/[2(s+rho)]. It follows pointwise that

    (2/B)int_0^B |H_rho partial_y b_rho|d rho
       <=(4p/epsilon)[
          s^(3/2)B^(-1)log(1+B/s)
                       +|t|/[2(s+B)]]
       <=(4p/epsilon)[sqrt(s)+|t|/(2B)].             (URM13)

After multiplying by m and integrating, the right side is finite:
int m sqrt(s)<=sqrt(E V^2), and
int m|t|<=int m E_y|V-E_yV|^3<=8E|V|^3.
The actual third moment is exactly what is needed here. No conditional
third/fourth moment bound, inverse pressure, or receiving cutoff is used.
The same domination is integrable in physical time by BCV's uniform
strict p_0 moment.

For completeness, the averaged collision identity is absolutely
integrable as well. Its exact expression before the inequality is

    2E[b_rho e_rho L_Q V]-E Gamma_Q(U-b_rho V).

BCV gives |L_Q V|<=C<V> and Gamma_Q V<=C<V>^2. Since the average of
b_rho^2 is bounded by 1/(4B), and

    average |b_rho| <=sqrt(average b_rho^2)<=1/(2sqrt(B)),

the terms containing U-u and the square term are bounded by the
ordinary W_U plus C_B E<V>^2. For the remaining b_rho^2 A L_Q V
term, use |A L_Q V|<=C(A^2+<V>^2) conditionally, then URM6.
All bounds are at the ACTUAL sender and retain the full receiving
tails already present in Gamma_Q V.

The leading transport combination is also uniformly integrable:
D_rho=partial_y u-b_rho partial_y E_yV=E_y[e_rho ell],
E_y e_rho^2<=r<=1/4, and rho|b_rho|<=sqrt(rho)/4.
Thus |2rho b_rho D_rho|<=C_p sqrt(B)/epsilon.

Integrate the exact ledger over rho_min<rho<B with normalization
1/B, use these absolute bounds, and let rho_min decrease to zero.
The potentials converge by dominated convergence, their signed
physical currents by the preceding domination, and their endpoint
terms converge as well. This proves the complete weak-in-time
ledger and hence URM8. In particular no unproved individual
zero-ridge optimizer passage has been used.

## 6. Native faces and moving parameters

At a genuine product birth, the immutable bit I is independent of
the same eta receiver conditional on X. Hence c_I=0 and

    P_B(I)=r_X(I) for every B>0.                       (URM14)

For a fixed prior, each R_rho is a positive contraction quadratic
form in its target. Their uniform positive average is another such
quadratic form. Therefore

    |sqrt(P_B(U))-sqrt(P_B(I))|
                       <=(E|U-I|^2)^(1/2),          (URM15)

and at all times P_B(U)<=r_X(U)<=r_X(I)+2E|U-I|.
These bounds are uniform in B. They preserve an ALREADY established
same-birth coarse face and same-prior fine budget. They do not assert
a coarse face at an arbitrarily shrinking epsilon or at a new time.

The exact upper-ridge derivative is

    partial_B P_B=(R_B-P_B)/B,
    0<=B partial_B P_B<=P_B.                          (URM16)

The upper bound follows because rho -> R_rho is nonnegative,
increasing and concave, so R_B<=2B^(-1)int_0^B R_rho=2P_B.
Likewise each complete squared-loss/ridge envelope has relative
Student scale derivative bounded by C_p/epsilon, uniformly in rho;
averaging gives

    |partial_epsilon P_B|<=C_p epsilon^(-1)P_B.       (URM17)

For varying B(t),epsilon(t), the reverse ledger includes the exact
additional terms -B'partial_B P_B and
-epsilon'partial_epsilon P_B. The first is favorable if B increases;
otherwise its absolute clock is |B'|/B. No moving-parameter cost
has been incorporated silently into URM8.

## 7. Provenance and next obligation

BCV26 and LTA26 supply the same full-tail ordinary-law regression and
its paid collision/leading transport. The parent proposed testing
inverse-ridge averaging against the remaining pressure. The present
uniform mixture is a concrete admissible potential with an explicit
Stieltjes formula and a justified zero lower-ridge limit. No new
communication regime or target estimate is claimed.

The next mathematical action is to estimate the SIGNED expression
URM10 using the actual fixed-future harmonic chronology and unchanged
ordinary source. Positive ridge averaging by itself does not supply
that estimate. A further moment equation must retain its higher
transport flux, its full generator, and all native work/source terms.
The complete target remains unresolved.

Version 2 preserves version 1, blob
`34e481366d26e02945a082086ea51796e755c93b`, and clarifies that URM6's
s=0 value is assigned by its defining integral, not by an asserted
continuous extension of that quotient. No estimate has changed.

Storage note: this text was created as a GitHub blob during the local
execution-server outage. The parent owns its eventual tree/commit.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
