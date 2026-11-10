# Independent audit of the natural-law low-moment bridge

Date: 2026-11-10 UTC. Reviewer: `/root/old_prior_current`.

CANDIDATE_VERSION: NLI,
`../notes/natural_doob_linear_fidelity_and_low_moment_source_score.md`,
Git blob **`ab373839124c55a376b0e9a88ee5009fe2c7dba8`**.

VERDICT: **NO_GAP_FOUND in NLI1--11 and the stated conditional
same-law interfaces.** This is an independent written reconstruction,
not formal verification. The ordinary common mean-velocity current and
the original even-row covariance remain unpaid.

## 1. The natural exponent is sufficient for the linear fidelity step

I read the complete frozen NLI and CFL sources and rechecked GSR's
exact likelihood, constant reset, stopping-moment and receiving sections.
For `g=epsilon r`, with `r=c_m<v>^(-m)` and `m=d+sigma`, the product
and reflected product bounds do give a common increment-even finite
subchannel after choosing a fixed sufficiently small epsilon. Its total
rate is `2g(v)`. The use of exponent exactly `m` is justified by GSR's
two-sided bound `|L_q g|<=C g`; the faster-weight statement of CFL
is not being used beyond its actual hypotheses.

For `I` binary and `f` in `[0,1]`, the binary absolute error is affine
in `f`. Consequently the exact receiving identity is

    integral K(v,dy)|f(y)-I|
      =2g(v)|f(v)-I|+(1-2I)L_K f.

Increment evenness and full channel domination bound `|L_K f|` by
the supplied full centered-curvature integral. This retains every
receiving value and the actual exit mark. Integrating before the
original exit gives an `O(D)` receiving deficit; it does not require
a receiver-prior derivative or a count multiplier.

The product component satisfies

    g(v)|theta(t,x)-I|
      <= (||g||_infinity/a) integral K(v,dy)|f(y)-I|,

with `theta=integral eta f`, `eta=rg/a` and `a=integral rg`.
Keeping the factor `g(V_t)` in the actual product-start likelihood
cancels the incoming weight exactly. The normalizer `a0=integral r0g`
is fixed and common to the tags. Its bounded potential pays the time
factor. The unstopped continuation adds only the original true-exit
probability multiplied by the same fixed likelihood bound. This proves
NLI4 on the stated ordinary natural Doob family.

At a bounded stopping age `S`, the same likelihood gives

    E^g <V_S>^P
      <= exp(CT)/a0 * sup_v [g(v)<v>^P],

which is finite through the endpoint `P=m`. No old velocity moment
or fourth moment is needed. If `r0=r`, the tilted initial receiver
is exactly `eta`; otherwise the source correctly retains TBC's
separate initial-product premise.

## 2. The shot-weight moments and velocity interpolation are exact

The specified reset count has deterministic intensity `a` in the
filtration containing the immutable tag. Its marginal counting law is
Poisson, but neither NLI nor this audit assumes it independent of the
physical trajectory. For

    S_t=integral_0^t exp[-(t-s)/ell]dN_s,

the Poisson partition expansion of its kth moment has one factor
`a integral exp[-j(t-s)/ell]ds<=a ell/j` per block of size `j`.
There is at least one block and finitely many partitions for fixed
integer `k`. Since `ell<=1`, their sum is at most `C_(a,k)ell`.
Dividing by `(a ell)^k`, and including the deterministic seed with
the elementary kth-power inequality, gives

    sup_t E L_ell(t)^k <= C ell^(1-k).

This reasoning also respects a finite-mass birth cohort: the final
estimates scale with its mass, which is at most one in the application.

Choose `1<p<m` and `k` with `pk/(k-1)<=m`. Holder gives

    E[L_ell |V|^p]
      <= (E L_ell^k)^(1/k)
         (E|V|^(pk/(k-1)))^((k-1)/k)
      <= C ell^(-(1-1/k)).

Integrating on the fixed time interval proves NLI7. All exponents and
constants are selected before the native alpha limit; a very small
`m-1` makes the chosen structural integer large but does not invalidate
the argument.

## 3. Binary flux and the copied source diagonal

I read the complete frozen SRC and SCF sources and the matching
root SCF/CBF audit. Testing the spatial risk of the seeded cohort
with the same deterministic `theta`, whose squared error is at most
its absolute error, and applying `E L_ell^2<=C/ell`, gives
`integral r(n_ell)<=C ell^(-1/2)sqrt(alpha)`.

For the ordinary posterior `B`, conditional binary expectation gives,
at each spatial fiber,

    E(|I-B|^q)=B(1-B)^q+(1-B)B^q<=2B(1-B),  q>1.

Therefore the total variation of
`E_ell=G_(ell,1)-B_ell G_ell` is bounded by the integral of
`|v||I-B_ell|` against the actual tagged occupation. Holder on this
whole finite measure, with exponents `p` and `p/(p-1)`, yields

    integral ||E_ell||_TV
      <= C ell^[-theta/2-kappa/p] alpha^(theta/2),
    theta=1-1/p,  kappa=1-1/k.

This verifies NLI9, including its alpha exponent. No derivative of
the ordinary posterior occurs. A Student spatial copy with bounded
relative first score gives `|grad U|<=C/rho`; thus only the explicitly
identified `K_rho E_ell` portion of the spatial current receives the
additional factor `rho^(-1)` in NLI10.

At `rho=alpha^beta`, `z=beta log(1/alpha)` and
`ell=c/log z`, with `beta<theta/2` and `c>2T`, the flux bound tends
to zero because its log-power factor is dominated by
`alpha^(theta/2-beta)`. SCF's exact source/refit bound becomes
`C(log z)^(3/2) z^(T/c-1/2)`, which also vanishes. Both strict
exponent inequalities are correctly stated. The explicit choice
`p=(m+1)/2`, `k>2m/(m-1)` satisfies the required moment inequality.

## 4. Scope and source checks

The normalized spatial modulus is an explicit premise at the
prescribed fixed-alpha classical/exit limit. The natural transform
does not manufacture that modulus or a uniform derivative estimate.
With that premise, the first velocity moment just checked supplies
CBF's correlated ballistic displacement bound on this same law.
This verifies the asserted law interface without transferring a
formula between two different observation maps.

In particular, the spatial-only seeded source is `(m-n_ell)/ell`.
The scalar ballistic observation has a different source involving its
actual fresh velocity. NLI explicitly keeps this distinction. Its
moment interpolation neither controls SCF's copied mean-velocity
commutator nor removes TBC's even-row covariance. A critical `R/tau`
clock is not made integrable by the polynomial native-error diagonal.

Version hashes checked directly:

- GSR: `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`.
- SRC: `0902b10295b966c4f4f785e91f00b5370c97144e`.
- CFL audit: `13da9ce6f2db4041eb1a24316045e49071eab6a0`.
- SRC audit: `b0fdfc2b20200ad30d8a50af37efdb2cf8714fac`.

The complete SCF, CBF and TBC arguments were read in this investigation;
their named auxiliary scopes are unchanged by this audit. No complete
solution or counterexample to the original target follows from NLI.
