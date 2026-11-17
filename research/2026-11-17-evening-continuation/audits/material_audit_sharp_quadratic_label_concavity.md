# Independent audit of the sharp quadratic-label concavity constant

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Identifier: **AQLC28**, version 2.
Verdict: **NO_GAP_FOUND in the stated auxiliary algebra and conditional scope.**
This is an independent mathematical review, not formal verification.

Audited frozen source:
`../notes/product_sharp_quadratic_label_concavity_constant.md`, QLC28 v2,
blob `ac17f2b3d4c17748a1716df278a2bfad859339ac`.
The complete CTJ source, blob `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`,
and MET source, blob `80f3cf15137f7752bf8904da876eb90bc2a4e544`, were
read at the exact local paths cited by QLC28. The proof checks below
reconstruct the new constants rather than inferring them from the
historical audit status.

## 1. Exact Hessian and sharp least constant

Let the Hilbert label space be nontrivial, as in all scalar or matrix
applications. The cone P_i>0, ||N_i||<=M P_i is convex. Along an affine
line, R'/R=m, R''/R=-F, A_i'=T_i and A_i''=-2s_iT_i. Differentiating
`Q_C=R(C-sum_i a_i||A_i||^2)` gives exactly QLC3.

The sharpened identity is

    sum_i a_i(m-s_i)^2
       =S-(2-p)m^2=F-(1-p)m^2<=F.

Completing the weighted Hilbert square with U_i=(m-s_i)A_i gives

    Q_C''/R
      =-2sum_i a_i||T_i+U_i||^2
           -(C-sum_i a_i||A_i||^2)F
           +2sum_i a_i||U_i||^2
      <=-[C-(p+2)M^2]F.

This proves joint concavity at and above the displayed threshold.
For necessity choose A_i=Ae, 0<A<M, both colors sharing a unit vector,
choose nonzero s with sum_i a_i s_i=0, and put T_i=s_iAe. Then the
square vanishes and the Hessian is exactly
`R[(p+2)A^2-C]S`. The base point is in the interior of the cone, so
the affine direction is admissible for a nontrivial two-sided interval.
Taking A up to M proves necessity. The argument is valid already for
one-dimensional real labels. If the Hilbert space were the zero space,
the least constant would instead be 0; the source now explicitly excludes this vacuous case.

## 2. Quantitative reserves

In the weighted label norm,

    4<U,T>+(2-kappa)||T||^2
       >=-4||U||^2/(2-kappa),      0<=kappa<2.

Together with ||U||^2<=M^2 F and sum_i a_i||A_i||^2<=pM^2, this
gives QLC7 for exactly the constant in QLC6. At kappa=theta=1,
C_b=(p+5)M^2 pays both M^2 R F and R T. Moreover
`5M^2R<=Q_b<=(p+5)M^2R`, as stated. No factor 1/(1-p) is needed.

## 3. Global endpoint estimate uniform as p decreases

For ratios x_i in [1/2,2], the affine interpolation satisfies

    R(P(s))>=2^(-p)R(P),
    |A_i'(s)|=x_i/(1-s+s x_i)^2 |A_i'-A_i|
              >=(1/2)|A_i'-A_i|.

Integrating the label reserve against 1-s gives constant 2^(-p)/8,
uniformly bounded below by the first term in QLC10.

For arbitrary ratios, apply weighted arithmetic-geometric mean to
the three values 1,sqrt(x_0),sqrt(x_1), with weights 1-p,a_0,a_1.
If m_1 and m_2 denote their weighted first and second moments,
then sqrt(K)<=m_1 and

    D_R/R=m_2-K>=m_2-m_1^2
       >=(1-p)sum_i a_i(sqrt(x_i)-1)^2.

The final inequality keeps the variance pairs involving the constant
input 1; all remaining pairs are nonnegative. Outside the ratio box,
one distance from 1 is at least d_0=1-1/sqrt(2). For equal exponents
a_i=p/2 this gives a lower bound
`(1-p_0)p d_0^2/2`. Since
`sum_i a_i||A_i'-A_i||^2<=4pM^2`, the density reserve
`D_(Q_b)>=M^2 D_R` gives the second constant in QLC10. The powers
of p cancel, so the resulting endpoint constant is uniformly positive
for 0<p<=p_0<1. No receiving density ratio was assumed.

## 4. Exact conditional-current gate

For fixed density ratios the monomial density gap is of order p;
the label energy already includes the same a_i=p/2 factor. MET's
physical Young constant is at most 12/ell on the declared small-p
range, and the improved endpoint constant stays bounded away from
zero there. Neither creates a further small factor p.

Substituting the Q_b dissipation into the stated SAME-current premise
therefore gives exactly

    S=(m_*-K C_b)E+K int V,
    0<=int V<=pM^2 E.

Its sufficient uniform positive lower bound remains
`[m_*-K(p+5)M^2]E`. Adding an extra multiple of R to Q cancels from
S, as in MET's exact calculation. The sharp concavity constant itself
tends to 2M^2, so decreasing p cannot make this particular correction
of order pM^2. The stated M^2=N h^2 bound for a vector of N centered
labels is the usual Euclidean norm bound; rescaling the factor vector
moves the same factor into its dual increment norm.

This verdict does not establish the conditional physical-current
premise, arbitrary-contrast positivity, weighted full-space limits,
or a rank-uniform target theorem. QLC28 properly retains those gates
and confines its obstruction to this specific quadratic-label route.

Version 1 of this audit, blob `8eda6409cf1e2d1c8f7ba897f94377887a4cca40`,
is preserved at `../versions/material_audit_sharp_quadratic_label_concavity_v1.md`.
Version 2 independently checked the source diff: it only makes the
positive Hilbert-space dimension explicit and records that provenance;
all audited formulas and arguments are unchanged.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
