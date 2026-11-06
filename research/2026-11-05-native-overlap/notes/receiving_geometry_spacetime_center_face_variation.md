# Bounded original sources do not bound the absolute spacetime center face

Date: 2026-11-06. Author: `/root/receiving_pressure`.
Abbreviation: GAV.

Claim status: **WRITTEN AUXILIARY CALIBRATION; independent audit requested.**
The construction uses bounded smooth free-transport fields and a fixed
constant, increment-even stable row. It is not a complementary sharp
native failure family or a refutation of the target. It rules out an
absolute-variation payment of the finite-center GCF face from a bounded
source and a nondegenerate Gibbs seed. The signed face still cancels.

## 1. Statement and exact face being tested

Fix dimension one and `0<sigma<1/2`. Fix `b,theta>0`, a smooth even
probability density `chi`, positive on `(-1,1)` and zero outside that
interval, and a center interval `Omega=[0,C]` with `C>0`. Write
`a=2b/theta`. All these parameters remain fixed.

There exist smooth bounded fields `h_N(t,x,v)`, on `0<=t<=1` and
all real x,v, along a sequence `N=2^m ->infinity`, with

    1<=h_N<=3,
    T h_N=0,
    ||L h_N||_infinity<=C_sigma,
    ||h_N-2||_infinity<=C N^(-sigma),                         (GAV1)

where `L` is the full constant-row stable operator with
`nu(dq)=|q|^(-1-sigma)dq`. Thus either original sign convention has
a uniformly bounded forcing, because transport vanishes exactly.

For their actual Gibbs moments and the GCF joint center drift,

    J_N=Sigma_N,
    A_N=(a Sigma_N rho_N)^(-1) partial_x(rho_N Sigma_N),

the finite-center face is

    B_N(t,x)=[J_N A_N](t,x,C)-[J_N A_N](t,x,0).                (GAV2)

The source covariance term in GCF8 is zero here because `T h_N=0`.
On the fixed spatial interval `D=[-1/2,1/2]`, the construction gives

    int_0^1 int_D |B_N(t,x)| dxdt>=c N^(1/2-sigma) ->infinity. (GAV3)

Meanwhile the Gibbs covariance stays uniformly above zero and below
a finite constant at every source and every `c in [0,C]`. The actual
L1 receiver bounds and the inner-mean Legendre height bounds are
uniform, even at ALL these spacetime sources, not just initially.

This is a spacetime strengthening of the instantaneous FGR calibration
`receiving_geometry_free_transport_gibbs_rate_calibration.md`, blob
`91fe3eebc74266c3ea26d2dd5d99901bc37d2675`. GCF's exact identity used
here is `receiving_geometry_gibbs_center_cofactor_balance.md`, blob
`0d16a2ed6474a7bb97a476bedd7ea19bf88a5cf1`.

## 2. A self-contained bounded polynomial packet

Define the Rudin--Shapiro polynomial pair recursively by

    P_0=Q_0=1,
    P_(m+1)(z)=P_m(z)+z^(2^m)Q_m(z),
    Q_(m+1)(z)=P_m(z)-z^(2^m)Q_m(z).

For `N=2^m`, each polynomial has N coefficients in `{+1,-1}` and

    |P_m(z)|^2+|Q_m(z)|^2=2N,       |z|=1.                   (GAV4)

The identity follows at once by expanding the two squares at each
recursion. Hence both full polynomials have supremum at most
`sqrt(2N)` on the unit circle. Every prefix of either coefficient
sequence also has supremum at most `C sqrt(N)`: recursively split
the prefix into dyadic blocks, at most one at each size; each block
is a monomial times `+/- P_k` or `+/- Q_k`. Summing their bounds
gives a geometric sum of square roots of the block sizes.

Let `R_N` be one of `P_m,Q_m`, chosen in Section 4, and write

    R_N(z)=sum_(k=0)^(N-1) epsilon_k z^k,
    A_N^amp=N^(-sigma-1/2),
    w_N(t,x,v)=A_N^amp Re[e^(iN(x-tv)) R_N(e^(iv))],
    h_N=2+w_N.                                               (GAV5)

The amplitude symbol `A_N^amp` is distinct from the center drift
`A_N` in (GAV2). Formula (GAV4) gives the last bound in (GAV1),
and after omitting finitely many N also `1<=h_N<=3`.
Each summand is a literal free-flight mode, so `T h_N=0` exactly.

On a velocity Fourier mode `e^(iomega v)`, the full stable operator
is `-c_sigma |omega|^sigma e^(iomega v)`, where

    c_sigma=int_R (1-cos q)|q|^(-1-sigma)dq in (0,infinity).

The velocity frequencies in (GAV5) are `k-Nt`. The weight sequence
`|k-Nt|^sigma`, for `0<=k<N` and `0<=t<=1`, has maximum at most
`N^sigma` and total variation at most `2N^sigma`. Summation by
parts and the prefix bound following (GAV4) therefore give

    sup_(t,v) |sum_k epsilon_k |k-Nt|^sigma e^(ikv)|
                                         <=C N^(sigma+1/2).

Multiplication by `A_N^amp` proves the source bound in (GAV1).
This calculation includes the complete stable receiving integral.
No tail cutoff, coefficient oscillation, or source-row symmetry
assumption is introduced.

## 3. The true face and its linearization about a constant field

For a fixed center c, denote the constant-field Gibbs law by

    pi_c^0(v)=chi(v)e^(-b(v-c)^2/theta)
                     /int chi(w)e^(-b(w-c)^2/theta)dw,
    beta_c^0=E_(pi_c^0)v,
    f_c(v)=(v-beta_c^0)^2 pi_c^0(v).

These are fixed smooth compactly supported functions. Set

    f=f_C-f_0,       K(p)=int f(v)e^(-ipv)dv.                 (GAV6)

The function f is not identically zero. The mean map is strictly
increasing, so `beta_C^0>beta_0^0=0`. At `v=beta_C^0`, the first
summand `f_C` vanishes whereas `f_0` is strictly positive. Consequently
K is a nonzero Schwartz function.

Let `M_k=int v^k q_c(v)dv`, for `k=0,1,2`, so `rho=M_0` and
`beta=M_1/M_0`. Direct differentiation gives the exact identity

    J A=(1/(a M_0))
          [partial_x M_2-2 beta partial_x M_1
                                      +beta^2 partial_x M_0]. (GAV7)

Linearizing at `h=2` therefore gives, for the face difference,

    B_N^lin(t,x)
      =-(A_N^amp N/(a theta))
          Re[i e^(iNx) S_N(Nt)],
    S_N(p)=sum_(k=0)^(N-1) epsilon_k K(p-k).                 (GAV8)

The nonlinear error satisfies

    ||B_N-B_N^lin||_(L1([0,1]xD))
       <=C A_N^amp N epsilon_N,
    epsilon_N=A_N^amp sqrt(N)=N^(-sigma).                   (GAV9)

Here and below constants may depend on the fixed prior, centers,
b, theta, sigma, and D, but not N. Section 5 proves (GAV9) using a
direct spacetime velocity-average estimate; a pointwise derivative
bound would be too wasteful for this step.

## 4. The leading face has large absolute time integral

Choose `R_N` between the two polynomials so that

    int |f(v)|^2 |R_N(e^(iv))|^2dv
                                >=N int|f(v)|^2dv.          (GAV10)

Such a choice exists by (GAV4). Both choices retain all prefix and
supremum bounds in Section 2.

Plancherel's identity and (GAV6) imply

    int_R |S_N(p)|^2dp>=2 pi N int|f|^2.                    (GAV11)

Since K is Schwartz,

    sup_p sum_(k in Z)|K(p-k)|<infinity,

so `||S_N||_infinity<=C_K` independently of N. The L2 mass outside
`[0,N]` is bounded independently of N as well: for `p<0`, bound
`sum_(k=0)^(N-1)|K(p-k)|` by
`C_M sum_(k>=0)(1+|p|+k)^(-M)`, and use the analogous reversed
sum for `p>N`. These tails are square integrable with uniform norm.
Consequently, for large N,

    int_0^N |S_N(p)|dp
       >=||S_N||_infinity^(-1) int_0^N |S_N(p)|^2dp
       >=cN.                                               (GAV12)

For any complex number z and the fixed interval D, elementary
integration over complete sine periods gives

    int_D |Re[i e^(iNx)z]|dx>=c_D |z|

for all sufficiently large integer N. Applying this to (GAV8),
then changing variables `p=Nt`, yields

    ||B_N^lin||_(L1([0,1]xD))>=c A_N^amp N.                 (GAV13)

Since `epsilon_N->0`, (GAV9) and (GAV13) imply (GAV3).

## 5. Spacetime control of the nonlinear Gibbs remainder

Here is the velocity-average estimate needed above. For any fixed
smooth compactly supported test psi and integer `n>=1`, expand
`w_N^n` into its finitely many spatial frequencies
`ell N`, where `ell=2k-n`, `0<=k<=n`. The frequency-zero term has
zero spatial derivative. For a nonzero frequency, Plancherel in t
gives

    int_R |int psi(v) R_N(e^(iv))^k
                    overline(R_N(e^(iv)))^(n-k)
                         e^(-i ell N t v)dv|^2dt
      =(2 pi/(|ell|N))
          int |psi(v)|^2 |R_N(e^(iv))|^(2n)dv.              (GAV14)

Orthogonality in x on `[0,2pi]`, the binomial expansion, and
`||R_N||_infinity<=sqrt(2N)` then give

    ||partial_x int psi(v)w_N(t,x,v)^n dv||_(L2(Rx[0,2pi]))
       <=C_psi sqrt(n) A_N^amp N
                              (C epsilon_N)^(n-1).         (GAV15)

For example, use
`int |psi|^2 |R_N|^(2n)<=C_psi(2N)^(n-1)N` and
`sum_k binom(n,k)^2 |2k-n|<=n4^n` to check the bound.
All constants exponential in n are absorbed in the displayed C;
the forthcoming factorial makes the series summable.

For each of the two fixed centers, write

    M_k=e^(-2/theta) int v^k chi(v)e^(-b(v-c)^2/theta)
                                       e^(-w_N/theta)dv.

Expand the last exponential in its convergent power series. Equation
(GAV15) shows that the spatial derivative of its linear part has
L2 norm at most `C A_N^amp N`, and the derivative of the sum of all
orders `n>=2` has norm at most
`C A_N^amp N epsilon_N`. The differentiated series is justified by
these summable L2 estimates, as well as by smoothness at each fixed N.

Pointwise, all the undifferentiated moments differ from their
constant-field values by `O(epsilon_N)`. Their zeroth moments remain
bounded away from zero, and their means remain bounded. Thus each
coefficient in the rational expression (GAV7) differs from its
constant-field value by `O(epsilon_N)`. Combining this fact with the
preceding derivative estimates proves an L2 remainder bounded by
`C A_N^amp N epsilon_N`. Restricting to `[0,1]xD` and using
Cauchy--Schwarz proves (GAV9).

## 6. Nondegeneracy, true source scope, and signed cancellation

The field oscillation tends uniformly to zero. On the whole fixed
center interval its Gibbs density is therefore between fixed
positive multiples of `pi_c^0`. The base variance is positive and
continuous on that compact center interval. The variational formula
`Var_pi(v)=inf_z E_pi|v-z|^2` then proves a uniform positive lower
variance bound and a uniform finite upper bound. Every fixed receiver
ball has the uniform actual L1 height bound following from `h_N<=3`.
The GSE variational identity likewise bounds the renormalized
Legendre height on each fixed inner mean ball.

The original fields are classical, bounded, and satisfy the exact
free-transport identity with uniformly bounded original full-tail
forcing. No hypothetical adapted profile or unrelated moment closure
is used. Their oscillation tends to zero, and they do not have the
complementary sharp anchors required for a target refutation.

Finally the exact GCF continuity equation reads

    partial_t int_0^C J_N dc
        +partial_x int_0^C J_N beta_N dc+B_N=0.            (GAV16)

Integrating this SIGNED identity over `[0,1]xD` retains both time
faces and the two spatial boundary fluxes. Each is uniformly bounded
because the velocity support, covariance, and center interval are
fixed. Thus the signed total face is bounded, while its absolute
spacetime variation diverges by (GAV3).

The calibration therefore requires a future GCF/GSE propagation
argument to retain its signed cancellations. It does not invalidate
such an argument, and it does not imply failure of a native spatial
overlap theorem.
