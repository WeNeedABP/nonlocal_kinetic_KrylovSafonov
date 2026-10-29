# Smooth shell endpoint carriers survive positive compact-cone restriction

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new exact variant of the audited FGC construction; author
reconstructed, independent audit requested. This is a single endpoint
carrier interface, not an occupation tag or a classical counterexample.

Exact sources read in full:

* FGC, `trace_fixed_gap_common_endpoint_carriers.md`,
  `7b035ac8d2e782fd063bed02d6cd797f69751171`.
* FPD, `trace_floquet_digits_pure_dense_endpoints.md`,
  `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`.
* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.

FGC/FPD use indicator annuli. Here all annular mark cutoffs are smooth.
This matters for comparing a row with its small Mobius deformation.
No equivalence or coordinate-change theorem is assumed in this note.

## SEC1. Fixed smooth profile and actual law

Work in one dimension, with `0<sigma<2`, and fix

    0<epsilon<a0,       lambda=a0-epsilon, Lambda=a0+epsilon.

Choose once and for all an even `rho` in `C_c^infinity(R)`, with

    0<=rho<=1,    supp rho subset {1<|z|<2},   rho not identically zero.

There is a sufficiently large odd integer `B`, depending only on these
parameters and `rho`, with the following property. For any horizon
`H>0` and any sufficiently large integer `N0` (arbitrarily large is
allowed), put

    p=1+sigma,
    n_j=N0 B^j,       M_j=n_j^(1/p),
    tau_j=M_j^(-sigma),
    c_j(t)=tau_j-((t-H) mod tau_j),
    m_j(t)=n_j c_j(t),                 j>=1.

All clocks focus at `H`. The kernel

    K(t,x,v,w)=k(t,x,v,w)|w|^(-1-sigma),
    k=a0+epsilon sum_(j>=1)
                       cos(n_j x+m_j(t)v)rho(M_j w)       (SEC1.1)

is Borel, increment even, and has the displayed fixed stable bounds.
Since `Q=B^(1/p)>2`, the mark supports are disjoint. Its kinetic
martingale problem is well posed from every deterministic starting
point and time, by the CFU argument with the smooth symbols

    ell_j(eta)=int (1-cos(eta w))rho(M_j w)|w|^(-1-sigma)dw.

They are nonnegative and satisfy

    sum_j ell_j(eta)<=c_sigma |eta|^sigma.

Thus the characteristic Duhamel contraction is still exactly
`epsilon/a0<1`. For existence, finite heads have finite proposal
interlacings. Their omitted smooth-test generator tails are bounded
by `C ||D_v^2 phi|| infinity M_(J+1)^(sigma-2)`, uniformly in phase.
Stable tightness and the same deterministic-clock-time passage as
CFU construct the full law. No new phase discontinuity was introduced
by replacing the annular indicators with `rho`.

There is one Borel Lebesgue-null set `A_H` in real position such that

    P_(s,x,v)(X_H in A_H)=1
                      for every deterministic s<H and every (x,v). (SEC1.2)

The same kernel and same carrier work for all these starts. The proof,
including the changes required by smoothing the annuli, follows below.

## SEC2. Smooth one-band Floquet chain

The microscopic one-cycle multiplier is

    a0+epsilon cos(xi+(1-u)eta)rho(z),       0<=u<1.

The quotient at integer cycles is the same two-torus quotient as FPD2:
the starting shift `(2pi k,2pi l)` changes the focal phase by the
constant `2pi(k+l)`. The mark profile does not affect this identity.

Use the translation-invariant reference multiplier `a0-epsilon rho`.
The remaining nonnegative proposals have intensity

    epsilon[1+cos(xi+(1-u)eta)]rho(z)|z|^(-1-sigma)dz.

Their total dominating rate is finite. With a fixed positive
probability no proposal occurs during a unit cycle. The reference
contains an independent `(a0-epsilon)`-stable component; the integrated
kinetic stable increment has a strictly positive continuous density.
As in FPD2, its periodization on the two-torus has a positive minimum.
The one-cycle transition therefore has a fixed Doeblin minorization
and a unique invariant law `pi`, with geometric uniform mixing.

Its cosine mean is strictly negative. Indeed define

    ell_rho(r)=int (1-cos(rz))rho(z)|z|^(-1-sigma)dz.

For every `r!=0`, this is strictly positive: `rho` is positive on some
open interval and the cosine zero set cannot contain that interval.
The one-band Dyson expansion, from Haar initial position and an
independent Gaussian velocity, has only negative terms contributing
to spatial mode one: each contributing word has odd length, every
`ell_rho` is nonnegative, and the remaining initial velocity
characteristic is nonnegative. The last-cycle single-interaction term
therefore gives, at every positive integer cycle endpoint,

    E cos(xi_L)<=-b_rho,
    b_rho=(epsilon/2) int_0^1 ell_rho(r)
                 exp[-a0 c_sigma r^p/p]dr >0.             (SEC2.1)

Absolute convergence is paid by the same contraction as above.
Sending `L` to infinity yields

    int cos(xi)pi(dxi,deta)=-b,       b>=b_rho>0.

Choose a fixed integer `L` so large that uniform mixing places the
backward terminal-cosine function

    U(u,xi,eta)=E_(u,xi,eta) cos(xi_L)

below `-3b/4` at `u=0`, for every initial real pair.

The finite-proposal perturbation is now
`epsilon[1+cos(xi+c(u)eta)] I_rho`, where `I_rho` is a finite smooth-
annulus generator. It is bounded on each `C_b^k`. The reference
kinetic semigroup preserves the required bounded spatial derivatives
on the fixed horizon, by its affine dependence on the initial pair.
The differentiated bounded-perturbation series consequently gives

    |U|<=1,        sup_(0<=u<=L)||D^2 U(u,.)|| infinity<=C_L.

Clock resets are patched exactly as in FGC2; no derivative of a
different shell's coefficient is needed.

## SEC3. The full smooth infinite kernel keeps the conditional bias

In shell-j microscopic coordinates, its own smooth profile is exactly
`rho(z)`. Coarser shells lie at `|z|>=Q`; finer shells at `|z|<=2/Q`.
Since their total pointwise perturbation magnitude is at most epsilon,
the same bounded-test and centered-difference estimates as FGC3 give

    |(A_full-A_one)U|
       <=C_sigma epsilon[C_L Q^(-(2-sigma))+Q^(-sigma)]. (SEC3.1)

There is no dependence on the number of shells, and smoothing their
cutoffs can only decrease the full small- and large-mark bounds.
Choose the fixed `B`, hence `Q`, large enough that `L` times this
right side is at most `b/4`. Conditional Dynkin over the last `L`
complete j-cycles before `H` then yields

    E[cos(n_j X_H)|F_(H-L tau_j)]<=-b/2,                (SEC3.2)

whenever that window lies after the starting time. Localization,
bounded generator difference, and conservative actual paths justify
the same passage as FGC3. All larger and smaller original jumps are
retained. This is not a no-jump conditioning argument.

## SEC4. The common null carrier

Choose a subsequence `j_l` so fast that, writing `h_l=L tau_(j_l)`,

    n_(j_l) h_(l+1)<=2^(-l^2).

Put `a_l=H-h_l`, `Y_l=cos(n_(j_l)X_H)` and
`Z_l=cos(n_(j_l)X_(a_(l+1)))`. For any fixed deterministic initial
point, a stable upper bound gives a finite beta0 moment of the velocity
supremum for `0<beta0<min(1,sigma)`. Hence

    sum_l E|Y_l-Z_l|<infinity.

The bounded martingale differences
`Z_l-E[Z_l|F_(a_l)]` have averages tending to zero almost surely.
SEC3.2 and the summable errors imply

    limsup_K (1/K)sum_(l=1)^K cos(n_(j_l)X_H)<=-b/2
                                                        almost surely.

The distinct integer cosines are orthogonal under Lebesgue measure
on `[0,2pi]`. Their dyadic averages converge to zero almost everywhere,
by the squared L2 bound `1/(2K)` and Borel--Cantelli. Therefore

    A_H={x: limsup_(q->infinity) 2^(-q)
                   sum_(l=1)^(2^q)cos(n_(j_l)x)<=-b/2}

is Borel and Lebesgue null, and it has probability one under every
deterministic starting law. Removing a finite prefix permits every
start `s<H` without changing the carrier. Mixture gives the same
assertion for any earlier initial probability. This proves SEC1.2.

## SEC5. A compact positive velocity cone has positive survival mass

Let `I=(r_-,r_+)` with `0<r_-<r_+`, choose `r0` in its interior, and
choose `0<delta<=1` smaller than its distance to both endpoints. For
any law of SEC1 started at velocity `r0`, the original even stable
upper bound gives

    P(sup_(0<=t<=H)|V_t-r0|>=delta)
                                <=C_sigma Lambda H delta^(-sigma). (SEC5.1)

For completeness, split velocity jumps at `delta/4`. The probability
of a larger jump is at most its compensator expectation, bounded by
`C Lambda H delta^(-sigma)`. The remaining centered small-jump
martingale has expected quadratic variation at most
`C Lambda H delta^(2-sigma)`; its maximal inequality supplies the
same bound after division by `delta^2`. Increment evenness cancels
the drift generated by changing the symmetric truncation radius.

Choose `H>0` so small that the right side of SEC5.1 is at most one half,
and construct the smooth focused kernel above for this `H`. Then

    P(E)>=1/2,    E={V_t in I for every 0<=t<=H}.        (SEC5.2)

Since `P(X_H in A_H)=1`, the positive subprobability

    P(X_H in dx, E)

is supported on the SAME null set `A_H`. Its normalization is a purely
singular probability. This is a direct restriction of a probability-one
endpoint property; no conditional-law stable compensator is asserted.

If another finite-horizon path law is genuinely equivalent to this law,
then `E` still has positive probability and this restricted endpoint
measure still has the same null support. Equivalence must be proved
separately, including its drift and truncation characteristics. A
one-sided absolutely continuous change without a positive density does
not by itself preserve positive mass of this particular event.

All shells can be placed below any prescribed positive mark radius by
choosing the integer `N0` large. The microscopic constants, the fixed
gap `Q`, and the carrier proof are unaffected. The translation-invariant
stable baseline remains at every mark, as required for the actual law.

## SEC6. Scope for a hitting-time application

The theorem supplies exactly a smooth-shell, fixed-parameter, actual
singular spatial endpoint together with a positive compact-positive-
velocity survival event. An inversion and position-clock argument may
turn such an endpoint into a hitting-time countertest only after its
exact transformed generator and path-law interface are paid.

Nothing here constructs singular physical-time spatial occupation,
opposite immutable spatial tags, or an original classical sharp family.
The fixed unrestricted Holder target remains unresolved.
