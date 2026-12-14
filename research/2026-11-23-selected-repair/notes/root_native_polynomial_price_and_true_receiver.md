# NPP37: native polynomial material prices and a one-sided true-receiver bound

Date: 2026-11-23. Author: `/root`.

Status: **PROVED auxiliary native-law estimate**, conditional only on the
already proved positive-time polynomial ball bound and the stated fixed
classical cap stage. The actual material price has a polynomial, rather
than exponential, small-p upper bound. Actual receivers above their
independently relaxed value have a vanishing integrated clock on the
critical mark window. This does not pay the remaining selected row mean.

The estimate was derived by the root and independently algebraically
checked by `/root/repository_history` before this note was frozen.

## 1. Exact sources and parameter order

Use NPR37, `potential_native_polynomial_base_and_hopf_lax_rates.md`,
exact Git blob `f4f9911ab892b00430116eb2e4d469c0ef4f462a`, audited at
`05ec776382e8ff35afef634583b3c8425895919e`; VSL37,
`potential_powered_cap_source_law_and_chain_birth.md`,
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`; and the exact same-prior
BRH37 identities, `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`.
GMC37, `d13bcae38cfbea6a9c0877eacfcbd97a9e4e6ec5`, with root audit
`a62660a3480e443e5766e86095b58da38a25b9fb`, specifies the critical
mark window used below.

Let the actual finite measure mu have mass M and satisfy, on a fixed
compact neighborhood of the native cap support,

    mu(B(z,r)) >= a_* r^Q,   0<r<=r_*,                 (P1)

with fixed positive constants. In the application this is the actual
positive-elapsed-time law from NPR/PBO, uniformly over its declared
bounded rows. A fixed positive cohort mass can be incorporated in a_*.
It is not a density assumption.

Fix one native classical feature `0<=u<=1`, supported in that compact,
with a fixed phase Lipschitz constant. Choose the integer

    alpha >= max(2,Q),   c=2 alpha,   v=u^alpha,
    m=2/p,   k=c/p,   0<p<=1/4.                       (P2)

The choice of alpha precedes H and the native field stage. NPR's
revised entrance comparison permits fixing that classical stage before
p. Constants below can depend on that stage, on alpha, and on the
fixed positive elapsed-time and observer-age bands. They do not depend
on p, on the actual selected bounded row, or on law annular/lag errors.

Let `Gamma=p Sigma`, where Sigma and its inverse have fixed bounds,
and use the actual unfloored slot

    g=v^m=u^k, P=K_Gamma mu, A=K_Gamma(g mu), R=A/P,
    B=K_Gamma(R^(p-1)), C(z)=g(z)B(z),
    pi(z)=2 v(z)^(m-1)B(z).                           (P3)

This pi is the material price for the VSL variable v. The formulas
also make analytic sense at an old law, but source budgets may only
be taken from the law actually constructed. A zero colored slot is
omitted. At u=0 set C=pi=0, as prescribed by the original Euler
derivative; existing Gaussian finiteness applies to B.

## 2. A local native ball bounds the full backprojection

Choose a fixed small a>0 so `a<=r_*` and `a Lip(u)<=1/4`. For any
active source z, take the ball

    D_z=B(z,a p u(z)).                                (P4)

For z' in that ball,

    u(z')>=u(z)(1-a Lip(u)p),
    u(z')^k>=u(z)^k exp(-2c a Lip(u)).                (P5)

The Gaussian kernel, with its literal normalization, satisfies for
every output y in the entire phase space

    K_(p Sigma)(y-z')
       >= K_(p Sigma)(y-z)
          exp[-C_1 u(z)|y-z|-C_2 p u(z)^2].          (P6)

This follows by expanding the quadratic Gaussian exponent: the
displacement is at most a p u, so its linear exponent is bounded by
`C u|y-z|` and its square exponent by `C p u^2`.
Integrating only D_z in A and using P1 gives the GLOBAL lower bound

    A(y)>=a_1 (p u)^Q u^k K_(p Sigma)(y-z)
                      exp[-C_1 u|y-z|-C_2 p u^2],     (P7)

where `u=u(z)` and a_1>0 is fixed. No output tail has been removed.

Since p-1 is negative, substituting P7 into B gives

    B(z)<=C (pu)^(-Q(1-p)) u^(-k(1-p))
             int K_(p Sigma)(y-z)^p P(y)^(1-p)
                                      exp(C_3 u|y-z|)dy. (P8)

Holder with exponents 1/p and 1/(1-p) bounds the integral by

    M^(1-p) [E_(Y~N(0,p Sigma)) exp(C_3 u|Y|/p)]^p
       <= C M^(1-p) exp(C_4 u^2).                    (P9)

For example, after writing `Y=sqrt(p) Sigma^(1/2)G`, Young's
inequality bounds the exponent by `|G|^2/4+C u^2/p`; the Gaussian
moment is finite, and its power p removes the apparent 1/p from
the latter constant. Thus P9 is uniform in p and `0<u<=1`.

Multiplication by the exact material factor in P3 now proves

    pi(z)<=C M^(1-p) p^(-Q(1-p))
                                  u(z)^(alpha-Q(1-p))
           <= C_* p^(-Q).                            (P10)

Here M and the ball constants are fixed in C_*. The exponent of u
is nonnegative by P2. This is a uniform price bound over every active
source in the actual native support, including arbitrarily small
positive u. At inactive sources pi=0. In particular the bound also
applies to every actual receiver, even for unbounded receiving marks.

The large choice of alpha is substantive: without it P8 alone leaves
a negative power of u near the zero feature boundary. No uniform
pointwise price bound is asserted for arbitrary small c.

## 3. An exact price ratio compares true and relaxed receivers

At an active sending source and for any physical increment h define

    theta(z,h)=v(z+h)/v(z),
    T(z,h)=[B(z)/B(z+h)]^epsilon,
    epsilon=p/(2-p)=1/(m-1).                          (P11)

When the receiver is active, the definitions give the exact identity

    theta/T=[pi(z+h)/pi(z)]^epsilon.                 (P12)

At a zero receiver theta=0, so the ensuing one-sided inequality is
automatic. There is no substitution of a limiting contact field.

Fix L>0 and split sending sources at `pi(z)=p^L`. On the upper part,
P10 implies

    theta <= exp{epsilon[log(max(1,C_*))
                               +(Q+L)log(1/p)]} T.   (P13)

On the lower part, retain the true upper cap `v(z+h)<=1` to obtain

    C(z)theta(z,h)=pi(z)v(z+h)/2 <= p^L/2.            (P14)

The same-prior BRH negative-power mass identity and Holder give

    int C T dmu <= M.                               (P15)

More explicitly, with `r=(1-p)/(2-p)`, the identity says
`int C T^(1/r)dmu<=I_h<=M`, while `int C dmu<=M`.
Thus P15 follows by Holder with no source-rarity lower bound.
Combining P13-P15 proves for every physical increment, uniformly,

    int C(z)[theta(z,h)-T(z,h)]_+ dmu(z)
       <=C_L M p[1+log(1/p)] + M p^L/2.              (P16)

This bound concerns the actual true receiver and the exact original
relaxed receiver at the same prior. It uses no bound on the total
true-receiver surplus and spends none of the favorable source,
chain-birth, or BRH floor resources.

## 4. Consequence on the genuine critical mark window

Assume `L_phys^T Gamma^(-1)L_phys=kappa^2 I_d` and use the GMC window

    eta <= sqrt(p) kappa |w| <= R_big,  eta>0.        (P17)

Its full stable mass is at most
`C_(d,sigma) p^(sigma/2) kappa^sigma eta^(-sigma)`.
Consequently the P16 error for either sign of h, multiplied by any
fixed bounded original row coefficient, has integrated clock at most

    C p^(sigma/2) kappa^sigma eta^(-sigma)
                                 [p(1+log(1/p))+p^L]. (P18)

For fixed eta, fixed field stage and the fixed positive time/age bands,
this is `o(p^(sigma/2)kappa^sigma)`. The singular zero-mark region
is not integrated using the constant per-mark bound P16; GMC already
handles that region with its quadratic mark factor. The physical
exterior and arbitrarily large receivers were retained in P7-P16.

## 5. What remains

P16 pays only the portion where the actual receiving ratio exceeds
the independently relaxed one. It does not control `T-theta`, does
not change the sign of SMR's posterior row difference, and does not
pay the critical `Mean_large`. True receiving surplus, the literal
source constraint and its full curvature/birth remain available for
that comparison.

The positive elapsed-time band is necessary for P1. A complete
argument must still account for its initial boundary layer and keep
the actual endpoint/current parameter order. This auxiliary estimate
alone does not close DGO37 or enlarge the established regularity
sectors of the original target.
