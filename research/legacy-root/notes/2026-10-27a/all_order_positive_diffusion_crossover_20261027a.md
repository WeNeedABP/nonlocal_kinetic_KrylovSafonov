# Positive velocity diffusion at every fixed nonlocal order

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: written auxiliary proof, self-reconstructed; separate review pending.
This does not prove the exact target when the added diffusion is zero.

## ADC1. Statement

Write `T=partial_t+v dot grad_x`. Let `0<sigma<2`, let
`lambda_0 I<=A(z)<=Lambda_0 I` be measurable, and let the increment-even
jump coefficient obey only `0<=k(z,w)=k(z,-w)<=Lambda_J`. On the fixed
nested boxes and whole-velocity strip of NLB, consider a bounded classical
solution of

    T f=A(z):D_v^2 f+L_(sigma,k) f+h.                 (ADC1.1)

There are `beta>0` and `C<infinity` such that

    [f]_(C^beta(d_2);K)<=C (||f||_infinity+||h||_infinity).

Here `0<beta<min(1,alpha_0)` can be fixed independently of sigma, where
alpha_0 is the continuous local Pucci Liouville exponent for
`lambda_0,Lambda_0`. The constant is uniform when sigma ranges in a
compact subinterval of `(0,2)`, with the other displayed parameters fixed.
No positive lower bound for k is needed.

For the original domain and core in `launch_message.txt`, if instead

    T f=epsilon A(z):D_v^2 f+L_(sigma,k) f+h,
    0<epsilon<=1,                                    (ADC1.2)

then the following explicit, possibly nonoptimal estimate holds:

    [f]_(C^beta(d_2);core)
       <=C_sigma epsilon^(-beta/(2-sigma))
                            (||f||_infinity+||h||_infinity). (ADC1.3)

Consequently the Euclidean exponent beta/3 is available with the same
epsilon dependence. The loss in (ADC1.3) is an upper bound supplied by
this proof, not a theorem that the loss is necessary.

## ADC2. Weighted selection and the local limit

Use exactly NLB2's finite weighted seminorm, now with the fixed distance
d_2 and exponent beta. Its boundary weight omits the top time. If ADC1
fails, normalize the boundedness/source sum to one and choose a
half-maximizing pair with distance r_n, minimum boundary weight b_n,
amplitude A_n, and seminorm M_n tending to infinity. Thus

    A_n>=(M_n/2)(r_n/b_n)^beta,
    r_n/b_n ->0,
    R_n=c b_n/r_n ->infinity.

The exact local kinetic dilation has time scale r_n^2, position scale
r_n^3 and velocity scale r_n. Subtract the later center value and divide
by A_n. On expanding backward balls, the rescaled functions have the
uniform beta modulus and growth furnished directly by the weighted
selection, and a normalized pair of distance one has difference one.
The equation is

    T u_n=A_n^loc(z):D_v^2u_n
          +r_n^(2-sigma_n)L_(sigma_n,k_n)u_n+h_n,
    ||h_n||<=r_n^2/A_n<=2/M_n.

Here the matrix notation A_n^loc is distinct from the scalar amplitude
A_n. The matrices retain lambda_0,Lambda_0. The orders may vary in a
fixed compact interval `[sigma_-,sigma_+]` inside `(0,2)`.

Local uniform compactness gives a continuous, nonconstant ancient limit
u, including the finite cap, with `|u(z)|<=C d_2(0,z)^beta`. It remains
to check that the entire lower-order jump operator disappears. It is
not sufficient to say its prefactor tends to zero: the normalized
whole-velocity bound is of size A_n^(-1).

## ADC3. All tails disappear, even when beta>=sigma

For a fixed compact set of centers, the weighted growth bounds the
absolute centered difference by `C(1+|w|^beta)` for `|w|<=c_1 R_n`.
Outside this range it is bounded by C/A_n. For fixed eta>0, the jump
contribution outside eta is therefore at most a constant times

    q_n int_eta^(c_1 R_n) (1+r^beta)r^(-1-sigma_n) dr
       +q_n A_n^(-1)R_n^(-sigma_n),
    q_n=r_n^(2-sigma_n).                              (ADC3.1)

The part below radius one is O_eta(q_n), hence tends to zero. Above one,

    int_1^R r^(beta-sigma-1) dr
       <=log(R) max(1,R^(beta-sigma)).                 (ADC3.2)

If beta<=sigma_n, this is paid by
`r_n^(2-sigma_+) log(C/r_n) ->0`. If beta>sigma_n, set
rho_n=r_n/b_n. Up to fixed geometric constants,

    q_n R_n^(beta-sigma_n)
       =b_n^(2-sigma_n) rho_n^(2-beta)
       <=rho_n^(2-beta).                              (ADC3.3)

Multiplication by log R_n=log(c/rho_n) still tends to zero. This is why
no restriction beta<sigma is needed in this local-dominated argument.

For the farthest tail, the selected amplitude gives

    q_n A_n^(-1)R_n^(-sigma_n)
       <=(C/M_n)q_n R_n^(beta-sigma_n) ->0.            (ADC3.4)

Use q_n->0 when beta<=sigma_n and (ADC3.3) otherwise. All estimates
are uniform on each fixed compact set of centers.

At a smooth test contact, replace the function only inside radius eta.
The small-ball jump integral is bounded by
`C_phi q_n eta^(2-sigma_n)/(2-sigma_n)`, which tends to zero uniformly
on the chosen compact order interval. The local matrix contribution is
bounded by the usual local Pucci extremals. ADC3.1--ADC3.4 remove the
remaining whole-velocity tails. Thus the limit satisfies

    P^-_(lambda_0,Lambda_0)(D_v^2u)<=Tu
                    <=P^+_(lambda_0,Lambda_0)(D_v^2u).

As in NLB5, essential source/exterior bounds are handled by clipping the
exterior representative first, using Fubini, and applying the uniform
absolute tail bound before extending the continuous local/test part of
the a.e. inequality to the contact point. There is no evaluation of an
arbitrary L-infinity source representative at a selected point.

The local viscosity Liouville theorem makes u constant, contradicting
the normalized pair. This proves ADC1. The local input is the precisely
stated theorem in `local_kinetic_viscosity_pucci_bridge_20261026b.md`,
VP6; its external dependency remains Hao--Zhang, arXiv:2609.15534v1.

## ADC4. The Brownian crossover and the explicit epsilon loss

Choose a fixed rho=rho(sigma)>0 with rho<=1/64 and rho^sigma<=1/64.
At any center z_0 of the original target core put

    ell=min(rho,epsilon^(1/(2-sigma))),
    a=ell^2/epsilon.

Then `ell^2<=a<=ell^sigma<=1/64`. Under the exact map

    (t,y,w) -> (t_0+a t,
                 x_0+a t v_0+a ell y,
                 v_0+ell w),                         (ADC4.1)

the local coefficient becomes A, the jump coefficient becomes
`q k_tilde` with `q=ell^(2-sigma)/epsilon<=1`, and the source becomes
a h. The standard fixed boxes fit in the original equation region;
the entire transformed velocity strip remains in the original strip.
ADC1 applies with the same upper jump bound Lambda_J.

The transformed d_2 distance is at most `ell^(-1)` times the original
d_2 distance, up to a fixed geometric constant. Indeed the three
denominators are a^(1/2), ell, and (a ell)^(1/3), and a>=ell^2 makes
each at least ell. All pairs with original d_2 distance less than a
fixed multiple of ell fall in a transformed core. The other pairs are
controlled by boundedness. This gives C ell^(-beta) times the data norm.
Finally

    ell^(-beta)
      <=rho^(-beta) epsilon^(-beta/(2-sigma)),

proving ADC1.3. On the bounded original velocity core,
`d_2(z,z')<=C |z-z'|_Euclidean^(1/3)` at small distances.

## ADC5. What a homotopy still needs

The crossover length is ell approximately epsilon^(1/(2-sigma)).
For a blowup of the mixed equation at a stable kinetic scale r, the
local/nonlocal ratio is epsilon r^(sigma-2). As epsilon tends to zero,
this ratio can tend to zero, a positive number, or infinity according to
the selected scale. The zero-ratio regime retains the unresolved pure
nonlocal viscosity problem. ADC1.3 therefore supplies no uniform
epsilon->0 estimate and does not close order continuation.

A precise sufficient alternative can be recorded. Suppose a continuous
function u admits classical mixed approximants f_epsilon, on fixed
slightly larger boxes, with uniformly bounded data and a uniform rate
`||f_epsilon-u||<=C epsilon^kappa`, for some kappa>0. Combining ADC1.3
with this error and optimizing epsilon gives the kinetic exponent

    beta*kappa / (kappa+beta/(2-sigma)),                (ADC5.1)

and one third of this exponent in Euclidean distance. This is merely a
conditional rate criterion. Neither the mixed approximant construction
nor such a structural algebraic convergence rate is established here.

## Verification scope

The proof reconstructs the weighted-tail estimate, including the
beta>=sigma regime and the far exterior, and the exact crossover
rescaling. The local viscosity theorem is a named load-bearing input,
not re-proved in this note. No full-target conclusion or counterexample
is asserted. Separate review is pending.
