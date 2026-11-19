# A sharp two-colour gate using source-paid forward entropy

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: new exact source/communication comparison candidate; independent
audit requested. This avoids an inverse-likelihood estimate in one
particular contradiction criterion. It does not exhibit parameters
satisfying that criterion and does not prove the target theorem.

## 1. The elementary sharp probability inequality

Let P0,P1,Q0,Q1 be probability measures on the same measurable output
space, with Qi absolutely continuous with respect to Pi. Suppose P0
and P1 have a common submeasure of mass at least b, where 0<b<=1.
Let A0,A1 be disjoint measurable own-colour sets and put

    eps_i=Qi(Ai complement), eps=eps_0+eps_1.

For `0<=eps<b`, define binary relative entropy by

    kl(x||y)=x log(x/y)+(1-x)log((1-x)/(1-y)),

with the continuous endpoint conventions. Then

    D(Q0||P0)+D(Q1||P1)
                         >=2 kl(eps/2 || b/2).          (E1)

The proof retains the direction of the relative entropy. Write
pi=Pi(Ai complement). If mu<=P0,P1 has mass b, disjointness implies

    p0+p1>=mu(A0 complement)+mu(A1 complement)>=b.

Data processing under the indicator of Ai complement gives
`D(Qi||Pi)>=kl(eps_i||pi)`. Joint convexity of binary relative
entropy, which follows directly from the log-sum inequality, yields

    sum_i kl(eps_i||pi)>=2kl(eps/2||(p0+p1)/2).

For fixed x, the derivative of kl(x||y) in y is
`(y-x)/(y(1-y))`. Since `(p0+p1)/2>=b/2>eps/2`, the last expression
is at least the right side of E1. Infinite relative entropy or an
endpoint pi=1 is handled by the same limiting convention.

The same conclusion holds with an upper bound eps_bar for eps, as
long as eps_bar<b: for fixed y>x the derivative in x is
`log[x(1-y)/(y(1-x))]<0`, so the right side can be replaced by
`2kl(eps_bar/2||b/2)`.

At zero own-colour loss, the threshold is

    2kl(0||b/2)=-2log(1-b/2)=b+O(b^2).              (E2)

Thus a source-paid entropy budget of order b can be decisive. Applying
Pinsker separately would instead require an entropy budget of order
b squared. No lower bound on actual common mass is asserted by E1
for arbitrary finite entropy: the stated smallness comparison is
essential.

### Sharpness from overlap information alone

Take four points a,b,c0,c1 and reference measures

    P0=(1-b)delta_a+(b/2)(delta_c0+delta_c1),
    P1=(1-b)delta_b+(b/2)(delta_c0+delta_c1).

Use A0={a,c0}, A1={b,c1}. Each reference own-set probability is
1-b/2, and their common submeasure has mass exactly b. Define Qi by
putting mass 1-eps/2 on its own set and eps/2 on its complement,
using the normalized restriction of Pi within each part. Equality
holds in E1. In particular no improvement of the order-b threshold
can follow merely from these four endpoint measures and their common
reference mass.

## 2. Exact forward path entropy for the one-sided actual row

Use the fixed original one-sided selected law from
`root_one_sided_semiconcave_selector.md`, blob
`dc05113153b9880f6b186273d927c896046d660e` (OS), and its independently
audited same-law source passage
`duality_same_row_semiconcave_source_passage.md`, blob
`1a8d2f565af07108adc231acdea6e15f523a0f61`.

Fix t0<T. For each entrance i let Qi_path be the actual q-law and
Pi_path the additive upper-u reference law from the SAME entrance.
Every increment is retained. The initial likelihood is one. The
finite L1 row difference gives the exact path entropy identity

    D(Qi_path||Pi_path)
      =E_Qi int_0^t0 int [q log(q/u)-q+u]nu(dw)dt.    (E3)

One can verify E3 first on finite mark annuli using the actual
likelihood, and then pass by monotone/Fatou localization. Here the
deterministic preterminal finite L1 bound and ell<=q<=u give actual
finite integrability, so the equality is legitimate. There is no
comparison with a newly chosen martingale selection.

Since the second derivative of `x log x-x+1` is 1/x,

    q log(q/u)-q+u <= (u-q)^2/(2ell).                 (E4)

Put Delta=u-ell and D=delta^2_(J_c w)F. The one-sided formula gives

    (u-q)^2=Delta^2 D_+^2/(D_+^2+e^2 F^2)
                         <=Delta^2 D_+/(eF).

Consequently, for the ACTUAL retained reserve
`R>=c_R int |D|nu`,

    D(Qi_path||Pi_path)
       <= C_ent E_Qi int_0^t0 R/(eF)dt,
    C_ent=Delta^2/(2ell c_R).                         (E5)

The reserve and path law in E5 are the same ones as in the source
inequality. The independent upper semiconcavity bound and its
deterministic proposal count do not occur in E5.

For a source `(partial_t+L_q)F<=a(t)F-R`, the conditional logarithmic
source from the audited companion, used only at the actual entrance,
therefore gives

    D(Qi_path||Pi_path)
      <=(C_ent/e_min)[log F(0,z_i)-E_Qi log F(t0,Z_t0)
                                               +int_0^t0 a],  (E6)

where e_min is the minimum on [0,t0]. Dropping the nonnegative
logarithmic jump dissipation is legal and is the only loss in this
step beyond E4--E5.

At exact own births, F(0,z_i)=(ST)^beta, and F(t0,.) is bounded below
by `[S(T-t0)]^beta. Hence

    K_i:=D(Qi_path||Pi_path)
      <=(C_ent/e_min)[beta log(T/(T-t0))
                                    +int_0^t0(a0+ae)].        (E7)

This is an entrance-specific bound. It uses neither the global cap
logarithm `beta log(M/[S(T-t0)])` nor a conditional restart bound
with an arbitrary starting height. A classical approximate own birth
is inserted literally before its fixed-alpha j-first limit.

## 3. The comparison is already valid before the focus

Fix t0<T and a height h for which the two separate envelope sublevel
sets

    Ai={z:Ui(t0,z)<=h}

are disjoint by the established native contact geometry. The actual
low-colour retention theorem bounds Qi_t0(Ai complement) by honest
height/flip/source errors, including any declared exits. The constant
upper-reference endpoint laws Pi_t0 have their literal phase common
mass b=b(t0)>0. Applying endpoint data processing to E3 and then E1
gives the necessary inequality

    K_0+K_1 >= 2kl(eps/2||b/2),     whenever eps<b.    (E8)

This does not need a terminal density or a terminal source passage.
The output is the actual PRETERMINAL phase, and Ai are its separate
envelope sets. The same argument works for any other actual output
with both a proved reference common submeasure and a single pair
of disjoint measurable retained-colour sets.

Thus a sufficient native contradiction criterion is

    eps_bar<b,
    Kbar_0+Kbar_1<2kl(eps_bar/2||b/2),                (E9)

where each bar is an independently proved bound on its SAME law.
No actual common-component lower bound is first manufactured using
an inverse moment. This is useful when the source directly pays
forward path entropy, as in E5.

## 4. Explicit remaining parameter tradeoff

For t0=theta T, 0<theta<1, e=e0(c/T)^k, the exact preterminal
minimum is e_min=e0(1-theta)^k. The multiplicative source estimate
in OS gives, at this horizon,

    int_0^t0 ae
      <=C_(theta,k,p,sigma) D1 e0^(1-sigma/2),
    D1=(beta Q0/(ST))^(sigma/2).                      (E10)

No endpoint focusing integrability restriction on k is needed for
this PRETERMINAL calculation; a full focusing construction keeps its
separately declared restriction. Combining E7 and E10 gives

    K_0+K_1 <= C_(theta,k)[
          (beta+A0)/e0 + D1 e0^(-sigma/2)].           (E11)

Here A0 is the retained integral of a0 on the same interval. The
constant includes C_ent and the exact logarithm of 1/(1-theta).
Increasing e0 reduces this entropy certificate, whereas it increases
the rounding source used for colour retention.

The newer sublinear source budget
`root_one_sided_sublinear_source_budget.md`, blob
`95bb324da3eef74d28c36e868023ae8310b75be7`, gives a complementary
stopped height/whole-reserve bound when its enlarged beta range is
used. If inserted into eps_bar, all its constants and native metric
separation constraints must remain. E9 is a concrete comparison;
neither E10--E11 nor the sublinear estimate proves that a successful
choice exists. The unit spatial anchor gap is retained in b(t0).

## 5. Provenance and scope

I inspected the exact historical notes
`root_entropy_robust_forecast_overlap.md` (EFO29,
`2396882e831582759d01da301b05732794d2e9e6`) and
`root_bounded_common_doob_law_and_forward_entropy.md` (DBC31,
`c0d1bd246570511502885160fdc1ba1c81bde8e1`). EFO already transfers
specific forecast overlap estimates under small path entropy or true
killing. DBC already constructs an explicitly changed common law and
pays forward entropy on that law. Neither supplies the unproved
source/parameter smallness needed here. E1 is the elementary binary
testing refinement, and E5--E9 apply it to the newly established
one-sided SAME-row source interface.

The exact orientation matters: forward entropy of Qi relative to Pi
is what E1 and E3 use. A forward bound on a different Doob law cannot
be substituted without its actual likelihood and source carriers.
No new unrestricted overlap theorem or Holder estimate is claimed.
