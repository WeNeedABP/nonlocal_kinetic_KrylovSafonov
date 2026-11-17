# A whole scalar decoder has a kinetic primitive coercivity estimate

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: DPC27, version 1.
Status: complete common-frequency auxiliary estimate; independent audit requested.
It uses the actual original bit and a complete bounded decoder, with no
positivity premise on individual Fourier velocity measures. The material
time derivative of the decoder's spatial primitive remains an explicit
unpaid term in the general native application.

## 1. Same ordinary law, fixed positive age, and one observed coordinate

Use one conservative ordinary natural cohort on `[t0,t1]`, with the full
row and original increment-even bounds of PFM27. All original births have
occurred by t0. Keep their original weights and immutable bit I; write
`s_I=2I-1`. This notation denotes the sign of the bit, not the original
birth timestamp. A previously declared birth mixture is normalized once.
The result can equivalently be applied to its two colored forward measures;
no new source, receiver, or Markov selection is inserted.

Let `x=e.X` for a fixed unit original-position direction, with transport
`x'=r=e.V`. The position may remain Euclidean. We use bounded periodic
functions of x only as tests; we do not replace the law by a periodic or
projected natural process. Let its period be `2pi` for convenience.

For every real center c use

    f_c(v)=(r-c)/(1+(r-c)^2),
    h_c(v)=(r-c)f_c(v).

PFM's full-tail bounded-test proof and direct lower generator bound give

    |f_c|<=1/2,     |partial_r f_c|<=1,
    |L_q^g f_c|<=Cf,
    E h_c(V_t)>=kappa_a>0      for t>=t0+a, every c,     (DPC1)

uniformly in the center. The last statement is unconditional velocity
spread at a fixed positive age. No raw-position conditional spread is
being assumed.

## 2. A bounded decoder and its complete spatial primitive

Let H(t,x) be real, C1 in time and smooth periodic in x, with `|H|<=1`.
Its actual bit deficit is

    d_H(t)=E[1-s_I H(t,x_t)]>=0.                        (DPC2)

For BFM's same-noise decoder this equals `4B_epsilon`; bounded smooth
approximations add only their displayed same-law approximation and tail
errors. The following estimate uses the actual deficit DPC2 rather than
asserting a Fourier-mode error.

Let

    a0(t)=(1/(2pi)) integral_T H(t,x)dx,
    partial_x G(t,x)=H(t,x)-a0(t),
    integral_T G(t,x)dx=0.                              (DPC3)

Thus G is the unique mean-zero periodic primitive of the ENTIRE nonconstant
part of H. Let c(t) be any real C1 global velocity center. Define

    D_c G=partial_t G+c(t) partial_x G.

No spatially dependent center is used in this note.

For a nonnegative `zeta in C_c^1((t0+a,t1))`, the exact colored weak identity is

    integral zeta E[s_I(H-a0)h_c]dt
       = -integral zeta' E[s_I G f_c]dt
         -integral zeta E[s_I (D_cG) f_c]dt
         +integral zeta c' E[s_I G partial_r f_c]dt
         -integral zeta E[s_I G L_q^g f_c]dt.             (DPC4)

To reconstruct it, test the SAME colored forward equation with
`zeta(t)G(t,x)f_c(t)(v)`. Its transport and time derivative are

    (partial_t+r partial_x)[G f_c]
       =(D_cG)f_c+(H-a0)h_c-c'G partial_r f_c.

The collision acts only on f_c and leaves G unchanged. Compact velocity
and spatial cutoffs are removed in the same order as PFM/PSF, using bounded
`r f_c=h_c+c f_c` on the compact time support. Every physical row term is
retained in the last term of DPC4. The sign and receiving tails have not
been replaced by a standalone pressure estimate.

## 3. Coercivity of the complete decoder sum

Since `0<=h_c<=1` and `1-s_I H>=0`,

    E[s_I H h_c] >=E h_c-d_H(t).

Also `|E[s_I h_c]|<=E h_c`. Therefore

    E[s_I(H-a0)h_c]
          >=(1-|a0(t)|)kappa_a-d_H(t).                 (DPC5)

Combining DPC1, DPC4, and DPC5 yields the explicit common-frequency bound

    BOX:
    integral zeta [(1-|a0|)kappa_a-d_H]dt
       <=(1/2) integral |zeta'| ||G(t)||_infinity dt
         +(1/2) integral zeta ||D_cG(t)||_infinity dt
         +integral zeta [|c'(t)|+Cf]||G(t)||_infinity dt. (DPC6)

This estimate uses no sum of absolute Fourier coefficients, no number of
modes, and no individual positive-phase assumption. The original immutable
bit is the multiplier throughout. Its nearbit fidelity enters linearly
through the exact scalar deficit d_H, or equivalently through BFM's positive
complete velocity-measure deficit.

The term `D_cG` is material. It has not been bounded by d_H, by the width
integral of d_H, or by receiving fidelity. Its actual signed expectation is
retained in DPC4 if the supremum bound in DPC6 is too expensive. Likewise the
c' term is present for a moving center; unlike PFM's special sine identity,
a general decoder gives no reason for it to vanish.

A cutoff-and-periodization in BFM can keep `|a0|` bounded away from one:
choose its spatial support to occupy at most a fixed fraction of the larger
periodic box. The same-law error outside its compact core must still be paid.
This observation does NOT make G or its material time derivative small.

## 4. A genuine inverse-derivative bound for a whole frequency block

Suppose every nonzero spatial Fourier frequency of H has absolute value
at least K>=1. Then

    ||G(t)||_infinity <=C K^(-1)||H(t)||_infinity,          (DPC7)
    ||D_cG(t)||_infinity
                     <=C K^(-1)||D_cH(t)||_infinity.     (DPC8)

The constant does not depend on the number or density of frequencies.
Here is an explicit kernel proof, avoiding an l1 coefficient bound.
Choose a real even smooth frequency cutoff chi, equal to one near zero and
supported in (-1,1). Its inverse Fourier transform p is Schwartz, even,
and has integral one. Define the integrable odd kernel

    K0(y)=sign(y)/2-integral_0^y p(s)ds.

It has a jump of size one at zero, rapidly decays at both infinities, and
its distributional derivative is `delta_0-p`. Its Fourier transform is
`[1-chi(xi)]/(i xi)`, with value zero at xi=0. The scaled kernel K0(Ky)
has L1 norm `C/K` and Fourier transform
`[1-chi(xi/K)]/(i xi)`.

Periodize that integrable kernel and convolve H with it, using Lebesgue
measure on one period. Since chi vanishes on every admitted nonzero
frequency and its zero-frequency multiplier is zero, the resulting function
is exactly G in DPC3. Its convolution L1 norm proves DPC7. The same operator
commutes with `partial_t+c(t)partial_x`, since c depends only on time, which
proves DPC8. The mean mode of D_cH is annihilated. Finite trigonometric
polynomials suffice for the initial proof; bounded smooth functions with the
stated spectral gap follow by the same convolution identity.

## 5. Fixed-age consequence for complete rapidly oscillating decoders

Normalize `integral zeta=1` and suppose `|a0(t)|<=1-rho0` on its support,
with a fixed rho0>0. If H has the preceding spectral gap, DPC6--8 imply

    rho0 kappa_a-integral zeta d_H
       <=(C/K){Cf+(1/2)||zeta'||_1
                +integral zeta |c'|
                +(1/2)integral zeta ||D_cH||_infinity}.  (DPC9)

Consequently there cannot be a fixed-age family of such bounded decoders
with `K->infinity`, deficit integral tending to zero, and

    (1/K) integral zeta [|c'|+||D_cH||_infinity]dt ->0.    (DPC10)

This includes arbitrary bounded spatial profiles transported by one constant
velocity c: then D_cH=0 and c'=0, so their high-frequency nearbit cannot
persist on a macroscopic positive-age interval. It includes dense frequency
blocks and arbitrary Fourier signs. It is not restricted to Riesz products
or to positive individual Fourier velocity measures.

For general nearbit decoders, DPC9 instead gives a lower bound on their
material temporal rearrangement rate. Such a rate can be of order K or
larger. Neither BFM's complete positive-sum identity nor PFF's logarithmic
noise-width budget currently bounds it by o(K).

## 6. Live native interface and limits

BFM27 constructs bounded smooth approximations of the actual noisy decoder
with small d_H and paid compact-core tails. It does not supply a spectral
gap after discarding low modes while preserving `|H|<=1` and nearbit fidelity.
Even if a high-frequency portion is identified, its material primitive time
variation remains a separate term in DPC4--6. These are the exact outstanding
obligations; no arbitrary time-dependent decoder is treated as a transported
profile.

The estimate applies after the original births on an ordinary cohort.
An externally renewed recent population would have an extra literal source
term when testing G f_c; it cannot use DPC4 unchanged. Original birth records
may be mixed only with their already declared weights. No birth parameter is
newly revealed, and no favorable future or receiving velocity is selected.

Inputs are PFM27 v1 (`9fcdd85a97f805e670c945fbc02c61395c7ac308`) and BFM27 v1
(`39a1ff4cade45301f1fdc73e7da96d0ac794f923`). This note records a common scalar
frequency estimate with its precise macroscopic-time debit. It supplies no
general native beta bound, multidimensional density, two-color communication,
or unrestricted Holder resolution.
