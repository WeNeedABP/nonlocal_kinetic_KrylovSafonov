# A double envelope pays fractional gradient energy at the same physical point

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: exact envelope and residual identities, self-checked;
independent review requested. This strengthens a conditional receiving
payment without assuming a Hessian bound on the original potential.

The starting point is the descent-gap observation in LJB7 of
`current_legendre_jacobian_balance.md`. Applying its curvature bound
directly to F would require an additional lower Hessian bound on F.
Here the potential used in the descent step is an ACTUAL first
envelope, and a second-envelope residual is paid by an exact positive
telescope against the original source row. No curvature of F is inferred.

## DEG1. The exact envelope semigroup and its intermediate winner

Fix the physical (t,x), suppress it in notation, and let F be bounded
with osc(F)<=L. Define

    (S_B F)(c)=sup_v [F(v)-B|v-c|^2],       B>0,
    g=S_B F,       h=S_B g.

Completing the quadratic penalty gives the exact identity

    h=S_(B/2) F.                                         (DEG1.1)

Indeed the infimum over z of
B|v-z|^2+B|z-c|^2 is (B/2)|v-c|^2, attained at z=(v+c)/2.
Interchanging two suprema is legitimate for these finite bounded
envelopes and does not involve any minimax interchange.

Let v be an ACTUAL maximizing velocity for h(c), in the original
classical equation patch when the PDE is used. Set

    z=(v+c)/2.

Then simultaneously

    g(z)=F(v)-B|v-z|^2,
    h(c)=g(z)-B|z-c|^2.                                  (DEG1.2)

For if either equality failed, the composed envelope would exceed
the value supplied by the original maximizing v in (DEG1.1).

There are exact global upper and lower quadratic supports at z:

    g(z)+p.u-B|u|^2 <= g(z+u)
                          <=g(z)+p.u+B|u|^2,
    p=2B(v-z)=2B(z-c).                                   (DEG1.3)

The lower bound uses the fixed original winner v; the upper bound
uses the second-envelope winner z. Thus g is differentiable at z,
with grad g(z)=p, even when no differentiability of either envelope
was assumed beforehand.

## DEG2. The actual residual is a positive telescope

For every physical velocity increment w define

    R_Fh(c,w)=exp(F(v)-F(v+w))-exp(h(c)-h(c+w)),
    R_Fg(z,w)=exp(F(v)-F(v+w))-exp(g(z)-g(z+w)),
    R_gh(c,w)=exp(g(z)-g(z+w))-exp(h(c)-h(c+w)).

The translated competitors v+w and z+w in (DEG1.2) give

    R_Fh=R_Fg+R_gh,       R_Fg>=0, R_gh>=0.               (DEG2.1)

All these quantities are evaluated at the SAME original physical
time and position. Every integral below uses the SAME actual row
K_(t,x,v)(w). No row at z or c is substituted, no averaged row is
introduced, and no auxiliary PDE for g is asserted.

In particular, if the actual coarse residual has a finite payment

    E_Fh(c)=integral R_Fh(c,w)K_(t,x,v)(w)dw,

then

    integral R_gh(c,w)K_(t,x,v)(w)dw<=E_Fh(c).            (DEG2.2)

If payment instead comes from a receiving upper test phi for h,
one may use the same conclusion only on receiving points where
phi>=h. A global test or the corresponding glued extension pays the
full integral; a local test pays the corresponding truncated integral.

## DEG3. Descent with the first envelope's genuine semiconvexity

The finite function g+B|.|^2 is convex. At every receiving point a,
choose any semiconvex subgradient xi(a), meaning

    g(y)>=g(a)+xi(a).(y-a)-B|y-a|^2    for every y.        (DEG3.1)

Such subgradients exist because the associated convex function is
finite everywhere. At almost every a, xi(a)=grad g(a). If an actual
velocity maximizer v_a for g(a) is available, then
xi(a)=2B(v_a-a) is one such subgradient. At the intermediate point z,
(DEG1.3) forces the unique value xi(z)=p.

Put H_g(y)=B|y|^2-g(y). Inequality (DEG3.1) becomes the GLOBAL upper
quadratic bound

    H_g(a+u)<=H_g(a)+(2Ba-xi(a)).u+2B|u|^2.              (DEG3.2)

For a=z+w and dual vector P=2B(c+w), set

    q_a=2Ba-xi(a)-P=xi(z)-xi(z+w).

Apply (DEG3.2) to the actual trial u=-q_a/(4B). The function
H_g(y)-P.y drops by at least |q_a|^2/(8B). Its infimum is
-H_g^*(P), so its Fenchel gap obeys

    H_g(a)+H_g^*(P)-P.a >= |xi(z+w)-xi(z)|^2/(8B).       (DEG3.3)

No convexity or lower Hessian bound for H_g is needed in this descent
argument. No smoothness of g at the receiving point is needed either.
The global support (DEG3.1) supplies exactly the required trial bound.

By (DEG1.2), the Fenchel gap in (DEG3.3) is EXACTLY

    r_gh(c,w)=h(c+w)-h(c)-g(z+w)+g(z).                    (DEG3.4)

Both envelopes lie between inf F and sup F. Thus

    R_gh=exp(h(c)-h(c+w))(exp(r_gh)-1)
                                   >=exp(-L) r_gh.       (DEG3.5)

## DEG4. Pointwise and integrated conclusions

Combining the exact positive telescope with the descent gap gives,
for EVERY receiving subgradient in (DEG3.1),

    |xi(z+w)-xi(z)|^2
          <=8B exp(L) R_gh(c,w)
          <=8B exp(L) R_Fh(c,w).                         (DEG4.1)

In particular, using the almost-everywhere gradient of g,

    integral |grad g(z+w)-grad g(z)|^2
                         K_(t,x,v)(w)dw
                     <=8B exp(L) E_Fh(c).               (DEG4.2)

The original kernel is a density with respect to Lebesgue measure,
so its integral ignores the null set of gradient nondifferentiability.
Its stable lower bound then gives the pointwise fractional energy

    integral |grad g(z+w)-grad g(z)|^2
                            |w|^(-d-sigma)dw
                  <=[8B exp(L)/lambda] E_Fh(c).          (DEG4.3)

When receiving maximizers are attained, (DEG4.1) additionally controls
ANY chosen maximizer gradient, not only an almost-everywhere selection.
For the finer maximizer map beta_B, where defined,
grad g(a)=2B(beta_B(a)-a). Consequently (DEG4.2) is also

    integral |beta_B(z+w)-beta_B(z)-w|^2 K_(t,x,v)(w)dw
                  <=[2 exp(L)/B] E_Fh(c).                (DEG4.4)

The energy is paid at the intermediate center z, not automatically at
the original center c. It compares receiving values of the finer
envelope at that same physical (t,x). The payment premise is the
actual coarser residual at c. Bounded T F alone does not establish
this premise at a nonsmooth coarse envelope; SMC/DMC do not provide
such a payment by default.

## DEG5. What is automatic about the intermediate contact set

For two coarse centers c_i and chosen original winners v_i, maximizing
comparisons for S_(B/2)F give

    (v1-v0).(c1-c0)>=0.

With z_i=(v_i+c_i)/2 and p_i=B(v_i-c_i), this implies both

    |c1-c0|<=2|z1-z0|,
    |p1-p0|<=2B|z1-z0|.                                 (DEG5.1)

The first follows by taking the scalar product with c1-c0. The
second follows from
(v1-v0).(c1-c0)=|z1-z0|^2-|p1-p0|^2/(4B^2).
Thus the inverse relation z->c is single-valued and 2-Lipschitz on
the intermediate contact set, and grad g is already 2B-Lipschitz
WHEN RESTRICTED TO that set. The new content of (DEG4.2) is its
energy against ALL receiving centers, not merely a weaker modulus
between two intermediate contacts.

For measurable selected contact families, (DEG5.1) also gives the
lower image-volume bound |Z|>=2^(-d)|C|, by the ordinary Lipschitz
volume bound for the inverse map. This does not give an upper image-
volume bound, a positive density floor, or overlap with a different
potential's intermediate contact set. In particular the contact image
need not cover every center, and unpaid exceptional coarse centers
can leave genuine image gaps.

## DEG6. Parameter variant and exact remaining use

The same argument for g=S_aF and h=S_b g=S_(ab/(a+b))F has
intermediate point z=(a v+b c)/(a+b). The upper quadratic coefficient
for b|.|^2-g is a+b, so (DEG4.2)'s constant becomes
4(a+b) exp(L). The equal-parameter version above is sufficient to
turn any paid residual at coefficient B/2 into the displayed energy
for the envelope at coefficient B.

These formulas keep the common original potential and physical point,
the actual source row, and the receiving comparisons. They do not
produce independent center jumps, do not pay spatial or temporal
derivatives of the selected maximizers, and do not prove common
spatial overlap for complementary data. A continuation should use
this genuinely paid fractional energy in one of those still-open
interfaces rather than replace it by an arbitrary transport modulus.
