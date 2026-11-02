# At order one, a paid residual permits non-Holder maximizer maps

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: self-contained critical addendum to SMC; self-checked,
independent review requested. No counterexample to the original target.

Use the construction and notation of
`direct_paid_residual_singular_maximizer_calibration.md`, but replace
its fixed-ratio Cantor staircase by the variable-ratio staircase below.
The original smooth potentials and solutions still have uniform
C^(1,1) bounds. At sigma=1 their full actual residual remains uniformly
finite, while the unique limiting maximizer map has no positive Holder
exponent. A second choice makes the logarithmic modulus sharp up to
iterated logarithms.

## DMC1. A continuous singular staircase with a Dini modulus

At level k put 2^k disjoint endpoint intervals of length

    ell_k=exp(-k^2),       k=0,1,2,... .

Each level-k interval retains its two endpoint subintervals of length
ell_(k+1). The inequality 2 ell_(k+1)<ell_k makes this possible.
The limiting compact set K is null because
2^k ell_k tends to zero. Give each level-k interval probability 2^(-k),
and let C be the continuous distribution function, extended as before.

Let omega_C(r)=sup_(|x-y|<=r)|C(x)-C(y)|. If
ell_(k+1)<=r<=ell_k, an interval of length r meets at most two
level-k intervals (for k>=2 the intervening gap is already larger
than ell_k). Thus

    omega_C(r)<=min(1,2^(1-k)).                            (DMC1.1)

In particular

    integral_0^1 omega_C(r) dr/r
       <=sum_(k>=0) 2^(1-k) log(ell_k/ell_(k+1))
       =sum_(k>=0) 2^(1-k)(2k+1)<infinity.                (DMC1.2)

However C(ell_k)-C(0)=2^(-k). For every gamma>0,

    [C(ell_k)-C(0)]/ell_k^gamma
                    =exp(gamma k^2-k log 2) -->infinity. (DMC1.3)

Hence C is Dini continuous but not gamma-Holder for any gamma>0.
It is still a singular staircase supported on a null Cantor set.

## DMC2. Reconstruct the smooth exact envelopes and pay the residual

Choose S as in SMC1, set b=C-S, fix 0<a<=1, and use

    beta_epsilon=c+a(b*eta_epsilon),
    Psi_epsilon=beta_epsilon^(-1),
    F_epsilon(v)=2B integral_(-infinity)^v
                                  [z-Psi_epsilon(z)]dz.

All of SMC2 and SMC4 remain valid because they used only positivity of
dC and the bound S'<=1/2. In particular F_epsilon is smooth, bounded
in [0,13Ba], has |F_epsilon'|<=2Ba and |F_epsilon''|<=2B, and its
unique envelope maximizer is beta_epsilon. Also

    g_epsilon'=2Ba(b*eta_epsilon).

The modulus omega_b is Dini: omega_b<=omega_C+omega_S, with
omega_S(r)<=r/2. Convolution does not increase this modulus. At the
actual contact velocity v=beta_epsilon(c), the common-gradient
cancellation now gives

    0<=Delta g-Delta F
       <=2Ba |w| omega_b(|w|)+B|w|^2,       |w|<=1.       (DMC2.1)

Consequently, with L=13Ba and sigma=1, the actual full residual obeys

    E_epsilon(c)
       <=2 Lambda e^L [
            2Ba integral_0^1 omega_b(r) dr/r+B+1].        (DMC2.2)

This is uniform in epsilon and c. As in SMC, the smooth global test
phi=g_epsilon is valid at every center, and
f_epsilon=exp(-F_epsilon), h_epsilon=-L_K f_epsilon form exact
smooth bounded velocity-only solutions for a constant allowed row.
Their source norms and velocity C^(1,1) norms are uniform.

The limiting maximizer beta(c)=c+a b(c) fails every positive Holder
exponent by (DMC1.3). Any uniform positive-exponent Holder bound for
the smooth beta_epsilon would pass to the limit and is impossible.
The null-set-to-positive-measure distortion in SMC5 persists unchanged.

## DMC3. Near-logarithmic sharpness at one fixed energy ceiling

There is a more quantitative choice. Fix p>1 and an integer k0 so
large that the following successive length ratios are at most 1/4.
Set

    L_k=2^(k+k0)/(k+k0)^p-2^k0/k0^p,
    ell_k=exp(-L_k),       k>=0.                         (DMC3.1)

Such k0 exists: L_(k+1)-L_k is eventually positive and grows
geometrically. Repeat the two-endpoint-interval construction with
these lengths. The same interval-count argument gives
omega_C(r)<=2^(1-k) on [ell_(k+1),ell_k], and

    integral_0^1 omega_C(r)dr/r
       <=sum_(k>=0)2^(1-k)(L_(k+1)-L_k)<infinity,         (DMC3.2)

because its summands are bounded by a constant times (k+k0)^(-p).
Thus (DMC2.2) again gives a fixed finite energy ceiling independent
of epsilon. At the leftmost endpoint scales,

    beta(ell_k)-beta(0)>=a 2^(-k)
       asymp 1/[log(1/ell_k) (log log(1/ell_k))^p].       (DMC3.3)

The comparison in the last line is for k tending to infinity, with
constants allowed to depend on the fixed a,p,k0. It follows from
L_k asymp 2^k/k^p and log L_k asymp k.

For every eta>0, (DMC3.3) is larger than any fixed multiple of
[log(1/ell_k)]^(-1-eta) for all sufficiently large k. Hence the
RMM critical bound C/log(e/delta) cannot be replaced, on this paid
energy class, by any higher negative power of the logarithm. The
remaining iterated-logarithm loss in this calibration is explicit;
no assertion of an exact extremal logarithmic modulus is made.

## DMC4. Scope and comparison with the target

The construction tests the passage from a paid exact log-envelope
residual to regularity or volume distortion of its maximizer map.
At sigma=1, finite residual still guarantees uniqueness and continuity
as proved in RMM. This example shows why no positive Holder exponent
can be inserted into that conclusion without additional information.

It does not produce rough original solutions: f_epsilon are uniformly
C^(1,1). It does not pay the spatial/history dependence needed for a
general kinetic transition minorization. The all-dimensional passive-
coordinate extension and the fixed interior velocity rescaling in
SMC7 apply verbatim.
