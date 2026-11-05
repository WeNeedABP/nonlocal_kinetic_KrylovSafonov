# A coupled logarithm of the two native deficits

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: JCR. Status: exact coupled-generator contact estimate and
a natural-scale consequence. The global contact geometry remains open.

The useful distinction from separate logarithms is that the SUM of
the two positive deficits is additive in the two phase points. Its
generator may therefore be represented by any coupling of the two
literal original velocity rows. The construction below keeps both
marginal rows increment-even; no compensating drift is discarded.

## JCR1. Positive native fields and the pair equation

On a fixed valid classical strip, use the positive fields from NPL,

    w_0(t,x,v)=exp(-C_* t)[W(t,x,v)+K alpha Phi(x,v)],
    w_1(t,x,v)=exp(-C_* t)[1-W(t,x,v)+K alpha Phi(x,v)],

where each `(T+L_k)w_i<=0`, and all receiving values are positive.
Here `T=partial_t+v.grad_x` is native time. This use of NPL is on a
FIXED finite strip; its exponential factor does not itself dispose of
a future time face. Alternatively the calculation below can retain the
literal signed source of another positive barrier construction.

For `z_i=(x_i,v_i)`, set

    Z(t,z_0,z_1)=w_0(t,z_0)+w_1(t,z_1),
    F=-log Z,
    T_pair=partial_t+v_0.grad_(x_0)+v_1.grad_(x_1).

At the two sources let `K_i(w)=k_i(w)|w|^(-d-sigma)`, where each
`k_i` is the corresponding original even row in `[lambda,Lambda]`.
Their dependence on the two sources is unrestricted.

## JCR2. An even coupling with a common velocity receiver

Suppose `Delta=|v_0-v_1|>0`. Define the finite receiver density

    m(c)=lambda min(|c-v_0|^(-d-sigma),
                    |c-v_1|^(-d-sigma)).                  (JCR1)

Its total mass is comparable to `lambda Delta^(-sigma)`.
For each receiver c put `a_i(c)=c-v_i`, and define the joint component

    L_com H = (1/2) integral [H(v_0+a_0,v_1+a_1)
                           +H(v_0-a_0,v_1-a_1)-2H(v_0,v_1)]
                                                           m(c) dc.
                                                               (JCR2)

The first branch sends BOTH velocity coordinates to c. The second
branch is its simultaneous negative increment. The i-th marginal
Lévy density of this joint component is

    M_i(w)=(m(v_i+w)+m(v_i-w))/2
                        <=lambda |w|^(-d-sigma)<=K_i(w).   (JCR3)

It is even. Add independent single-coordinate jumps with the even
densities `K_i-M_i`. The resulting pair operator `L_pair` has the
exact two original marginal generators. In particular,

    (T_pair+L_pair)Z<=0,
    T_pair F>=L_pair Z/Z.                                 (JCR4)

The pair construction is pointwise at the two sources; no existence
of a new martingale law is needed for this contact inequality. Both
joint and residual parts are paired even, so JCR4 contains no hidden
first-order drift, including when `sigma>=1`.

## JCR3. The exact contact bound

Suppose at the fixed spatial pair a contact satisfies

    F(v_0',v_1')-P(v_0',v_1')
                       <=F(v_0,v_1)-P(v_0,v_1)

for all velocity receivers, where the velocity penalty is quadratic
with Hessian bounded above by `2b` times the identity. More precisely,
the following proof only needs, for every pair increment a,

    P(v+a)<=P(v)+grad P(v).a+b|a|^2,
    P(v-a)<=P(v)-grad P(v).a+b|a|^2.                       (JCR5)

The contact gives `Z(v')/Z(v)>=exp(P(v)-P(v'))`. Averaging the two
signs in any even jump component therefore gives the lower bound

    (Z(v+a)+Z(v-a))/(2Z(v))
               >=exp(-b|a|^2) cosh(grad P(v).a)
               >=exp(-b|a|^2).                           (JCR6)

Since `1-exp(-b(|a_0|^2+|a_1|^2))` is at most the sum of its two
one-coordinate versions, exact marginal preservation yields the
usual global lower bound `-C Lambda b^(sigma/2)` for `L_pair Z/Z`.

There is an additional positive term that should not be dropped.
Let

    E=B((v_0+v_1)/2,Delta/4),
    S_R=inf_(c in E) [w_0(t,x_0,c)+w_1(t,x_1,c)].

The common branch in JCR2 has receiving value at least `S_R`; the
other branch is positive. On this component its actual paired
integrand is therefore at least `S_R/(2Z)-1`. The improvement over
the baseline JCR6 is at least `S_R/(2Z)-1`, while the improvement is
always nonnegative if instead the baseline estimate is used.
Moreover `integral_E m(c)dc>=c(d,sigma)lambda Delta^(-sigma)`.
Consequently

    T_pair F >= -C Lambda b^(sigma/2)
          +c lambda Delta^(-sigma) (S_R/(2Z)-1)_+.        (JCR7)

This is an actual original-row contact estimate. It is valid with a
source debit `-g_pair/Z` added when JCR4 has a nonzero signed source.
It is not obtained by identifying the two original rows.

## JCR4. The sharp same-velocity modulus supplies S_R

Put `p=1+sigma` and `R=|x_0-x_1|<1`. In the native limiting sharp
profile, the exact same-time modulus gives

    W(t,x_0,c)-W(t,x_1,c)>=-R^(alpha/p).

The two positive barrier contributions do not weaken the following
lower bound:

    S_R>=exp(-C_*t)[1-R^(alpha/p)].                       (JCR8)

For the native classical prelimit, replace the right side by
`exp(-C_*t)[1-(1+epsilon_n)R^(alpha/p)]` on every fixed receiver
compact, with `epsilon_n->0`; take n to infinity first. A strictly
positive finite lower bound used in an argument must be chosen after
this error has been paid. No modulus of arbitrary TVA approximants is
being assumed.

If `alpha log(1/R)<=p`, then

    1-R^(alpha/p)>=c_p alpha log(1/R).                    (JCR9)

Thus a contact with `Z<=C_0 alpha exp(D)` receives a favorable source
contribution of size

    c Delta^(-sigma) [c_(H,C_0)exp(-D)log(1/R)-1]_+.
                                                               (JCR10)

All parameters and R are fixed before alpha is made small. JCR9 is
not a uniform replacement of `1-R^(alpha/p)` down to arbitrary
alpha-dependent distances.

## JCR5. What changes at the natural meeting scale

Consider IPC's normalized centers, now at the NATURAL exponent
`theta=1/p`:

    P_v=B(|v_0/R^theta+A e|^2+|v_1/R^theta-A e|^2).

At fixed spatial sources the velocity Hessian bound is
`b=B R^(-2/p)`. Suppose relative placement gives
`c A R^(1/p)<=Delta<=C A R^(1/p)`, and the logarithmic contact has the
height bound in JCR4. Then JCR7 implies

    T_pair F >= R^(-sigma/p)
       {c A^(-sigma)[c_(H,C_0)exp(-D)log(1/R)-1]_+
                                           -C B^(sigma/2)}.
                                                               (JCR11)

At this exponent the adverse moving-center derivative from IPC has
the SAME power `R^(-sigma/p)`, multiplied by a constant depending on
the fixed placement parameters and their error bound. The favorable
coefficient in JCR11 grows like `log(1/R)`. Therefore, for those fixed
parameters, a sufficiently small but fixed meeting neighborhood can
be excluded at a legitimate full contact, provided the other source
and time-penalty terms have a compatible bounded coefficient.

This differs from choosing `theta<1/p`: in that case the adverse
moving-center term has a strictly more singular power than JCR10,
and a logarithmic gain alone does not dominate it near meeting.

## JCR6. The remaining obligations are genuine

JCR11 does not yet produce a complete barrier. Its threshold can be
exponentially small in the height debit and polynomially large powers
of A. Between that threshold and the anchor separation, the favorable
spatial-penalty transport still has to dominate the center error and
the negative collision term. The ordinary height estimate in IPC
does not provide that domination.

An ordered spatial contact on `x_0>x_1` also has a one-sided boundary
at `x_0=x_1`. A receiving estimate at that boundary cannot be combined
with a two-sided spatial derivative inequality that the ordered
domain does not supply. The common-receiver term in JCR7 therefore
does not, by itself, repair a discontinuous choice of inward centers.

Finally NPL's fixed-strip time factor pays the original source but
leaves the future time face. The normalized capped barriers in LSCN
and BGD offer a different exact source ledger; inserting them here
requires retaining that ledger and its time terms. No fixed-horizon
constant has been silently treated as uniform on an ancient strip.

The concrete new asset is JCR7--11: an even, exact-marginal coupling
which adds a positive sharp-separation term to the quadratic contact
estimate. Closing the remaining intermediate-scale and time geometry
would be an additional mathematical result.
