# A nonlinear low-slope Hopf--Lax model retains the full fractional reserve

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **HLC37**.
Status: proved auxiliary critical-limit theorem on a periodic uniform
base. It treats nonconstant feature costs, but is not a finite-p
uniform-prior theorem, an actual native history, or a target proof.

## 1. Why retain the amplified source weight

Use GBF37 `5dbd13c471136738fe1439a6da5b4061959399d9`, with
root audit `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`, and GTE37
`e6613c15b622ab91e86414378525c3866bfd84d5`. GRD37
`ab8c9c389379817e742eb178ebe9ea26b749ebf0` shows that an
undefective relaxed comparison fails for a different high-frequency
family. The present example is at the critical covariance scale and
keeps a nonconstant effective source height before taking p to zero.

The decisive term is a Jacobian in the actual amplified source
nu_p B_p. Replacing that source by uniform measure would lose an
entire positive gradient reserve. The result below is an exact
nonlinear calculation in this specified auxiliary class.

## 2. Periodic one-slot actual observation

Fix a period L_per>0. All spatial integrals below use normalized
Lebesgue measure over one period. Gaussian convolution is the ordinary
Gaussian convolution of periodic functions, equivalently the wrapped
Gaussian observation on the circle. Its covariance is p. The base
measure is uniform, so P_p=1 exactly.

Let b be C^4, periodic, nonnegative, and satisfy

    |b'|<=1/4, 1+b''>=eta>0.                            (H1)

The parameters b,eta,L_per are fixed before p tends to zero. Put

    g_p=exp(-b/p), A_p=K_p*g_p,
    f_p=A_p^(p/2), a_p=A_p^(p-1), B_p=K_p*a_p,
    I_p=int A_p^p, m=2/p.                               (H2)

This is an actual one-slot Gaussian posterior: nu_p=g_p mu. For any
fixed c>=2 and k=c/p, one can take the literal bounded cap
u=exp(-b/c), so g_p=u^k. Its true physical receivers remain u(x+w).
The other cap may be zero. No two-cohort native entrance or source
inequality over a time interval is claimed.

GBF's independently receiving-height-relaxed finite current is

    Bcal_p(w)=(2-p)[I_p-C_p(w)],
    C_p(w)=int g_p(c)B_p(c)
                    [B_p(c)/B_p(c+w)]^(p/(2-p)).         (H3)

The simplification uses I_(p,w)=I_p under the uniform base. The
quantity H3 is nonnegative. It remains a lower bound for the original
constant physical floor, which also retains the true receiving surplus
and the convex original-height change remainder.

The actual local covariance Fisher is

    V_p=p(1-p)int A_p^p |(log A_p)'|^2.                  (H4)

Since Gamma=p and L=1, kappa=p^(-1/2). The desired scale is
`p^(sigma/2)kappa^(sigma-2)V_p=p V_p`.

## 3. The exact critical limit and its source Jacobian

Let v=b'. Condition H1 makes the map

    x=c+v(c)                                            (H5)

a periodic increasing diffeomorphism. It is the unique minimizer
relation for the Hopf--Lax envelope

    q(x)=inf_c[b(c)+(x-c)^2/2],
    q(c+v(c))=b(c)+v(c)^2/2,
    q'(c+v(c))=v(c).                                    (H6)

All formulas use the periodic lift; the quadratic chooses the relevant
lift automatically. Standard elementary Laplace expansion at the unique
nondegenerate minimizer gives, uniformly on one period,

    A_p(x)=exp(-q(x)/p)[1+b''(c(x))]^(-1/2)[1+O(p)],
    -p(log A_p)' ->q'.                                  (H7)

The differentiated conclusion follows by differentiating the Gaussian
integral and its unique minimum, or by the same uniform localized
Laplace expansion. The C^4 regularity and positive eta suffice;
the constants here may depend on the fixed b and eta.

The inverse envelope is exactly

    sup_x[q(x)-(x-c)^2/2]=b(c).                          (H8)

For proof, semiconvexity b''>=-1 implies
b(s)>=b(c)+b'(c)(s-c)-(s-c)^2/2. Substituting x=c+b'(c)
in the supremum gives equality, while the same inequality or the
definition of q gives its upper bound. The maximizing x is H5 and
its second derivative satisfies 1-q''=1/(1+b'').

Applying the localized Gaussian Laplace calculation once more gives

    g_p(c) B_p(c) -> W(c),
    W(c)=exp[-b(c)-v(c)^2/2](1+v'(c)),                   (H9)

uniformly on one period. The two square-root determinant factors,
one from A_p^(p-1) and one from the outer Laplace integral, multiply
to 1+v'. This is the genuine amplified source weight.

Consequently

    I_p -> I=int W,
    p V_p -> V=int W v^2,
    Bcal_p(w) -> Bcal(w)=2[I-C(w)],
    C(w)=int W(c) exp[(b(c)-b(c+w))/2].                  (H10)

The finite-shift limit is uniform in c and in w modulo the period.
The limiting value is nonnegative, also directly inherited from H3.
No unweighted source substitution occurs in H9--H10.

## 4. An exact integration-by-parts representation

Write

    alpha(c)=exp[-b(c)/2],
    Theta(v)=int_0^v exp(-s^2/2)ds,
    Phi(v)=exp(-v^2/2)+v Theta(v).

Then Phi'=Theta and Phi''=exp(-v^2/2)>0. Periodic integration
by parts gives exactly

    I=int alpha^2 Phi(v).                               (H11)

For v_h=v(c+w), alpha_h=alpha(c+w), the symmetric cross is

    C(w)+C(-w)
      =int alpha alpha_h
         [Phi(v)+Phi(v_h)
                    -(1/2)(v-v_h)(Theta(v)-Theta(v_h))]. (H12)

To check it, write
`exp(-v^2/2)(1+v')=exp(-v^2/2)+(Theta(v))'`.
In C(w), differentiation of alpha alpha_h contributes
`(v+v_h)/2`; after the shifted change of variables in C(-w),
the sum is precisely H12. All boundary terms vanish by periodicity.

Thus the symmetrized current has the exact pointwise-integrated form

    [Bcal(w)+Bcal(-w)]/2
       =int {alpha^2 Phi(v)+alpha_h^2 Phi(v_h)
          -alpha alpha_h[Phi(v)+Phi(v_h)
                    -(1/2)(v-v_h)(Theta(v)-Theta(v_h))]}. (H13)

This representation keeps the nonconstant source weight through its
Jacobian. The second term below is absent if W is replaced by a
uniform source before integrating.

## 5. A uniform nonlinear low-slope lower bound

For |v|,|w|<=1/4,

    1<=Phi<=1+1/32,
    |(sqrt(Phi))'|<=1/8,
    Phi''>=exp(-1/32).

Hence

    (1/2)(v-w)(Theta(v)-Theta(w))
                     -(sqrt(Phi(v))-sqrt(Phi(w)))^2
                       >=(7/16)(v-w)^2.                (H14)

The integrand in H13 therefore equals a nonnegative square plus
a quantitative remainder:

    (alpha sqrt(Phi(v))-alpha_h sqrt(Phi(v_h)))^2
       +alpha alpha_h[(1/2)(v-v_h)(Theta(v)-Theta(v_h))
                       -(sqrt(Phi(v))-sqrt(Phi(v_h)))^2].

Using `alpha_h^2<=2alpha alpha_h+(alpha-alpha_h)^2`,
the derivative bound in H14, and |v-v_h|<=1/2 gives the safe
uniform estimate

    integrand in H13
       >=(1/4)[(alpha-alpha_h)^2
                        +alpha alpha_h(v-v_h)^2]
       >=(1/8)[(alpha-alpha_h)^2
                        +(alpha'-alpha_h')^2].          (H15)

For the second inequality use alpha'=-alpha v/2 and the same
elementary bound for alpha_h^2. These constants do not depend on
the amplitude of b, its common additive offset, its period, or eta.
Only the slope bound in H1 is used for H14--H15.

## 6. Every stable mark supplies an all-order gradient reserve

Normalize nu_sigma so that
`int(1-cos(xi w))nu_sigma(dw)=|xi|^sigma`.
For every 0<sigma<2, H15 and periodic Fourier expansion give

    J:=int Bcal(w)nu_sigma(dw)
      >=(1/8)int int[(alpha-alpha_h)^2
                              +(alpha'-alpha_h')^2]nu_sigma(dw)
      >=(1/4)int |alpha'|^2.                             (H16)

The last inequality is the elementary frequency bound
`|xi|^sigma+|xi|^(sigma+2)>=|xi|^2`, separately for
|xi|<=1 and |xi|>=1. It is valid for any period. Both the small
and large physical marks are retained.

To compare with the actual limiting Fisher, set
Psi(v)=int_0^v s^2 exp(-s^2/2)ds. Another periodic integration
by parts gives

    V=int exp(-b)[exp(-v^2/2)v^2+v Psi(v)]
       <=(49/48)int exp(-b)v^2
       =(49/12)int |alpha'|^2.                           (H17)

Indeed |Psi(v)|<=|v|^3/3 and |v|<=1/4. Combining H16--H17
proves, with room in the constant,

    J>=V/32.                                            (H18)

Finally Bcal_p>=0, so Fatou in the full stable measure and H10 give

    liminf_(p->0) int Bcal_p(w)nu_sigma(dw)
                          >=V/32,
    p V_p ->V.                                          (H19)

For V>0 this is a genuine positive limiting fractional reserve
relative to `p^(sigma/2)kappa^(sigma-2)V_p`, for every sigma<2.
There is no frozen-copy or infinitesimal-mark substitution.

## 7. Exact restriction of the result

This is a periodic uniform-base, one-slot, critical-limit theorem.
The low-slope condition is essential to the displayed quadratic-form
bound; it has not been removed. The finite-p approximation is taken
for fixed b,eta,period, and no uniform rate as those data vary is
asserted. This does not establish the general Euclidean Gaussian-prior
defective comparison, arbitrary covariance geometry, a selected rough
row estimate, or a native source-feasible history.

Its useful conclusion is narrower: nonconstant feature costs can
retain the desired nonlinear all-order reserve when the actual
amplified source is kept. Their effect is not represented correctly
by an unweighted phase profile or by a pointwise cost-variation debit
alone. The exact H12 gradient resource is the reason this class passes.
