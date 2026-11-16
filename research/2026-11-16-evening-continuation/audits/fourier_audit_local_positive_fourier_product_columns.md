# Independent audit of positive-Fourier localization of the product column obstruction

Date: 2026-11-16 UTC. Auditor: `/root/fourier_contrast`.
Verdict: **NO_GAP_FOUND at the stated uniform-family local L2 scope.**

Reviewed complete LPF26 version 1,
`notes/root_local_positive_fourier_product_column_obstruction.md`,
exact blob `89f1761beb8b6e91c92177338718cc3c76fe5108`.

I reconstructed the changed exponents and source, the all-real-frequency
positivity, the compact cutoff and the local Parseval calculation. RPF's
periodic chain and its rounded-label comparison were derived in my own
note and independently audited by root; this review checks the new LPF
steps rather than asserting a second independent derivation of my own
RPF proof. The precise MCL/FMP inherited interfaces retain their stated
scopes.

## 1. Changed fixed exponents and initial law

The new exponents are `beta_-=1/320`, `beta_*=1/160` and
`beta_+=1/128`. They have the same ratios to beta_* as in RPF.
MCL's sign coefficient is

    B_b=(11/4)b+17/16>0,

and beta_* is below sigma=1/4. Thus a sufficiently small c may be
chosen once for this NEW beta_*. With epsilon defined from its
Mellin coefficient, log-convexity gives the two strict comparison
directions used by RPF. LPF does not silently retain the old
epsilon after changing beta_*.

If `phi=u*z`, with u the normalized uniform box and z a nonnegative
smooth compact probability density, then phi is smooth, compact and
nonnegative. Its convolution with its reflection is again a smooth
compact probability density. Its real Fourier transform is exactly
`|phihat(k)|^2`, and is nonnegative at every real k. At each nonzero
integer vector, at least one uniform-box sinc factor vanishes.
Hence the resulting f_X has Haar periodization, as does M X_0
modulo 2pi for every integer M.

The Student density has a positive gamma mixture of Gaussians.
The integrated Gaussian masses are finite when A>d/2, so Tonelli
justifies its nonnegative Fourier transform. The additional condition
`p<2A-d` gives the needed p moment. Thus the fixed product law has
a real nonnegative phase characteristic function on the ENTIRE
real frequency space. It also retains the exact Haar property for
the projected initial phase conditional on the independent V_0.

## 2. Actual Fourier positivity, not merely lattice positivity

For these rows each perturbation is a negative cosine with no extra
phase. The FMP recording uses its two symmetric atoms and real
multiplier b=-1. In the actual forward characteristic equation the
pre-shift physical symbol is nonnegative and the two minus signs
give a positive integral operator. The free kinetic factor is stable
damping times the initial characteristic at its free-flowed argument.
It is nonnegative everywhere under this source.

The normalized operator has norm at most one and epsilon<1, so
the exact Neumann expansion converges absolutely in the bounded
characteristic norm. Every term is nonnegative. This proves LPF6
for all real phase frequencies. Positivity on just the integer
lattice would not suffice for the subsequent convolution argument;
the full FMP equation supplies precisely the stronger statement.

RPF's projected nonkinetic clock and its deterministic-time lower
bound therefore apply unchanged with the new fixed powers. The
uniform actual upper stable activity and the fixed p moment give
both the time modulus and the frequency-translation modulus in
LPF7--8. Those estimates use the actual spatial and velocity moments,
not a moment of the auxiliary frequency chain or an independent
continuation.

## 3. Compact cutoff and its exact frequency-width loss

Choose nonzero nonnegative smooth psi supported compactly in
B_(R/2). Then `chi=psi*psi_tilde` is nonnegative, supported in B_R,
and has nonnegative integrable Fourier transform `|psihat|^2`.
Its value at frequency zero is strictly positive, so its Fourier
transform has a positive lower bound on one fixed neighborhood
of zero.

Fourier inversion of this single fixed cutoff and Fubini against
the finite spatial law give

    (chi mu_t)hat(k)
      =(2pi)^(-d)int chihat(u)Phi(t;k-u,0)du.

Every integrand is nonnegative. Restriction to a selected frequency
ball consequently gives a valid LOWER bound with no residual term
of unknown sign.

Around a lattice peak k=M_N n, the p moment preserves half its
height on a ball of physical frequency radius
`a_N=c N^(-beta_+/p)`. This is the physical radius a_N, not a radius
scaled by M_N. Its volume costs `N^(-d beta_+/p)`. Multiplication
by the peak height gives precisely

    (chi mu_t)hat(M_N n)
       >=c_R N^(-beta_+(1+d/p)).

The cutoff lower bound applies for all sufficiently large N for
each fixed R. The same fixed cutoff is used for every row index.

## 4. Local measure disintegration and Parseval

If the occupation restricted to `[1/2,1] times B_R` has an L2
density, disintegration identifies the same density with the
restricted spatial law at almost every physical time. Multiplying
by chi then gives a compactly supported L2 density for chi mu_t.
If no such density exists, the claimed failure of a uniform finite
L2 bound already holds.

At a torus point, periodization of the compactly supported density
has at most C_R nonzero terms. Cauchy--Schwarz and Parseval therefore
bound the full integer Fourier square sum by
`C_R ||rho(t,.)||_(L2(B_R))^2`. The selected M_N n are distinct
integer frequencies because M_N is an integer. There are order N^d
of them in the specified annulus.

The common physical time window has length
`c M_N^(-1)N^(-1-beta_+/p)`. Squaring the localized height, summing
the lattice annulus and integrating the actual window yields

    c_R M_N^(-1)
       N^(d-1-2beta_+-(2d+1)beta_+/p).

For d=2, p=1/8 and beta_+=1/128 this exponent is

    1-1/64-5/16=43/64.

The rounding of the microfrequency changes only constants in
`M_N<=C(log(eN))^4`. Thus LPF1 follows with the stated divergent
rate. In particular no growing spatial truncation box is being
silently used in this local conclusion.

## 5. Verdict and limits

The same fixed smooth product source and the same fixed strict
ellipticity interval are used for all N. The full original marks,
kinetic transport and actual FMP laws remain. The row class is
general timewise Fourier measure; fixed outgoing labels are not
supplied. This is a uniform-family local L2 obstruction, not yet
a one-row statement, a failure of absolute continuity, or a
bounded classical counterexample. No gap was found within that
scope. The common adjoint growth may cancel in differences of laws;
this audit makes no assertion about that different question.
