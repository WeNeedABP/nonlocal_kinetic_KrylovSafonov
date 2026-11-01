# Exact flat-prior test for the stable integrated Bregman gain

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: written derivation; independent audit requested. This is a
static Gaussian-observation diagnostic, not a counterexample to the
kinetic Holder target and not a disproof of a dimension-dependent gain.

## FBR1. The exact ratio

Let `0<alpha<1` and use Gaussian heat convolution `G_q` of covariance
`q I_d`. For a probability density m and bounded ratio r, set
`n=m r`, `m_q=G_q m`, `r_q=(G_q n)/m_q`, and

    L_q=integral m r^2-integral m_q r_q^2,
    B_q=integral m_q(r_q-r)^2,
    J_q=integral m(x)G_q(w)[r(x+w)-r(x)]^2 dx dw.

Direct expansion and heat-kernel symmetry give

    J_q=L_q+B_q.                                       (FBR1)

Fix an integer codimension `c>=1`, in ambient dimension `d=c+1`.
There are finite, strictly positive Gaussian priors and bounded
ratios, with a smooth approximation if desired, for which

    [integral_0^infinity B_q dq/q^(1+alpha)] /
    [integral_0^infinity L_q dq/q^(1+alpha)]
       tends to R_(c,alpha)-1,

    R_(c,alpha)
      =2^(-alpha) Gamma(c+alpha)Gamma(c/2)
                               /[Gamma(c)Gamma(c/2+alpha)].       (FBR2)

Examples at `alpha=1/2` are

    c=1: R-1=pi/(2sqrt(2))-1 = 0.1107207345...,
    c=2: R-1=3/(2sqrt(2))-1 = 0.0606601718....

The positive invariant-prior Fourier coefficient
`2^(1-alpha)-1` is therefore not valid for arbitrary varying priors.
Moreover

    R_(c,alpha)-1=alpha(1-alpha)/(2c)+O_alpha(c^(-2)).     (FBR3)

Thus no strictly positive gain depending on alpha ALONE can work in
all dimensions. A constant depending on fixed dimension may still
exist; this construction does not make the ratio vanish at fixed c.

## FBR2. Flat limit and optimal extension

Write `(x,y) in R x R^c`; x is tangential. First calculate per unit
length for the flat prior `dx delta_0(dy)` with trace label
`r(x,0)=cos(k x)`, `k>0`. This infinite prior is only a calculation
of a limit; FBR5 below supplies finite positive probability priors.

At Gaussian variance q the posterior ratio is

    r_q(x,y)=exp(-k^2 q/2)cos(k x),

and the normal marginal is the c-dimensional Gaussian g_q(y).
Averaging the tangential phase gives

    L_q=(1/2)(1-exp(-k^2 q)).                            (FBR4)

Choose the off-plane extension `r(x,y)=f(k|y|)cos(kx)`. To minimize
stable-integrated B over f, at each `y!=0` average the amplitudes
`exp(-k^2 q/2)` under weight `q^(-1-alpha)g_q(y)dq`. Put
`beta=alpha+c/2`. The minimizing extension is

    f(z)= [1/Gamma(beta)] integral_0^infinity
                    u^(beta-1) exp(-u-z^2/(4u))du.      (FBR5)

In particular `f(0)=1`, `0<f<=1`; it is radial, decreasing, and
bounded Lipschitz because `beta>1/2`. This follows by differentiating
under the integral away from zero and splitting the resulting
integral at `u=z^2` and `u=1` near zero. The same formula is sometimes
written using a modified Bessel function, but no special-function
identity is needed below.

## FBR3. Integrate the minimized direct jump energy

The normal stable kernel marginal is

    A(y)=integral_0^infinity q^(-1-alpha)g_q(y)dq
       =(2pi)^(-c/2) Gamma(beta)(|y|^2/2)^(-beta).

The pointwise conditional variance formula for the optimizing
extension, followed by tangential phase average, gives

    E:=integral_0^infinity J_q dq/q^(1+alpha)
      =(1/2)integral_(R^c) A(y)[1-f(k|y|)^2]dy
      =2^alpha Gamma(beta)/Gamma(c/2) k^(2alpha) I,

    I=integral_0^infinity z^(-1-2alpha)[1-f(z)^2]dz.      (FBR6)

All terms here are nonnegative, so Tonelli is available. Let U,V be
independent Gamma(beta,1) variables. Formula FBR5 says

    f(z)^2=E exp[-(z^2/4)(1/U+1/V)].

The elementary integral, obtained by `v=a z^2` and one integration
by parts, is

    integral_0^infinity z^(-1-2alpha)(1-exp(-a z^2))dz
                           =Gamma(1-alpha)a^alpha/(2alpha).

Consequently

    I=Gamma(1-alpha)/(2alpha) * 4^(-alpha)
                                       E(1/U+1/V)^alpha.         (FBR7)

Write `S=U+V` and `W=U/(U+V)`. Changing variables in their joint
Gamma density shows S and W independent, with laws Gamma(2beta,1)
and Beta(beta,beta), and `1/U+1/V=1/[S W(1-W)]`. Direct Gamma/Beta
integration, using `beta-alpha=c/2>0`, yields

    E(1/U+1/V)^alpha
       =Gamma(c+alpha)Gamma(c/2)^2
                                /[Gamma(c)Gamma(beta)^2].       (FBR8)

This proves convergence of I and evaluates it without an external
special-function formula.

On the other hand FBR4 and one integration by parts give

    L:=integral_0^infinity L_q dq/q^(1+alpha)
       =Gamma(1-alpha) k^(2alpha)/(2alpha).              (FBR9)

Combining FBR6--9 gives `E/L=R_(c,alpha)`. FBR1 therefore gives
`B/L=R_(c,alpha)-1` exactly in the flat limit.

## FBR4. Dimension asymptotic

For fixed a,b, the Gamma-ratio expansion
`Gamma(z+a)/Gamma(z+b)=z^(a-b)
 [1+(a-b)(a+b-1)/(2z)+O(z^(-2))]`
follows, for example, by subtracting the first two terms of the
logarithmic Gamma asymptotic. Applying it to the two ratios in FBR2
cancels their leading powers and gives

    log R_(c,alpha)=alpha(1-alpha)/(2c)+O_alpha(c^(-2)),

hence FBR3. Only this asymptotic interpretation uses the standard
Gamma asymptotic; the exact formula FBR2 is already proved above.

## FBR5. Finite positive probability priors and bounded nonnegative ratios

Take

    m_(R,epsilon)(x,y)=g_(R^2)(x) g_(epsilon^2 I_c)(y),
    r(x,y)=f(k|y|)cos(kx),
    n=m_(R,epsilon) r.

These priors are finite, strictly positive and smooth. Although this
r is signed, replacing it by `(1+r)/2` makes `0<=r<=1`; both L and B
are multiplied by 1/4, so their ratio is unchanged.

For each fixed q, first let epsilon decrease to zero and R increase
to infinity. The normal posterior of `f(k|Y_0|)` converges to 1 in
L2, since `Y_0` tends to zero and `f(0)=1`; conditional expectation
is an L2 contraction. In the tangential coordinate the exact Gaussian
posterior of cos(kX_0) is

    exp[-k^2 R^2q/(2(R^2+q))]
                             cos[kR^2 x/(R^2+q)].

Under its output Gaussian, the phase correction from kx has variance
`k^2 q^2/(R^2+q)`, tending to zero, while the mean squared cosine
tends to 1/2. These statements prove fixed-q convergence to FBR4 and

    B_q -> (1/2) integral g_q(y)
                   [exp(-k^2q/2)-f(k|y|)]^2dy.

Since r is bounded and globally Lipschitz, FBR1 and the elementary
bounds give, uniformly in R,epsilon,

    0<=L_q,B_q<=J_q<=C min(q,1).

Multiplication by `q^(-1-alpha)` makes this integrable at both
endpoints. Dominated convergence therefore proves FBR2 with actual
finite positive priors. Standard smooth approximations to the
bounded Lipschitz r with uniformly bounded Lipschitz constant preserve
these estimates and the limiting ratio.

## FBR6. Finite upper cutoff and a coarse error

For an upper clock cutoff Q>0, the flat formulas rescale by
`u=k^2 q`. Letting k increase makes the upper limit `k^2 Q` tend
to infinity, so the truncated B/L ratio approaches FBR2 as well.
The corresponding L integral grows like `k^(2alpha)`.

Thus an additive coarse error bounded by a fixed constant times the
prior mass cannot rescue a proposed gain coefficient exceeding
`R_(c,alpha)-1`: choose k large, then the finite positive prior
approximations above. This statement concerns a mass-only coarse
error with constants independent of k and the chosen prior.

The result supplies a sharp explicit upper bound on any possible
universal gain in ambient dimension c+1. It neither settles whether
some smaller positive dimension-dependent coefficient works nor
pays the actual terminal-weight changes in the research problem.

