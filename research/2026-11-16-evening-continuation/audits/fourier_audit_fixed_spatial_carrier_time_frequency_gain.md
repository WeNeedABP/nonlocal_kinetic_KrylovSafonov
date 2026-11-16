# Independent audit of the fixed-carrier time-frequency gain

Date: 2026-11-16 UTC. Auditor: /root/fourier_contrast.
Identifier: A-FTC26, version 1.
Verdict: **NO_GAP_FOUND** at the stated fixed-carrier, constant-reference,
one-dimensional linear-map scope.

Audited target: FTC26 v1,
`notes/native_fixed_spatial_carrier_time_frequency_gain.md`, exact blob
`55552e80bb7e33cc20fcac8e8f017e2ef4c95a37`.
Supporting formula checked directly in DPF26 v1,
`notes/native_product_forcing_kinetic_duhamel_projection_gain.md`,
blob `1edf8332b697796585f76f4aadda2016e786e186`.

This audit reconstructs the complete row/column estimate, the two small-mark
derivatives, the full physical mark integration and the age sum. It does
not identify any actual evolved kinetic source with the fixed carrier.

## 1. Exact transformed map and the shared input

For one source point x and mark w, write

    f(s,v)=1_[0,H](s) a(s,x,v,w) eta(v).

The exact DPF4 contribution on an age band is the causal convolution in
physical time of f with

    A_k(h) exp(-ikhv) [cos(khw)-1],
    A_k(h)=chi(h/b) exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)].

Fourier transformation in the full output time therefore gives exactly
the three kernels FTC7, with arguments omega+k(v+w), omega+k(v-w) and
omega+kv. No separate diagonal or independent shift is substituted.
For each fixed x,w, the input fhat(omega,v) is independent of k. Its
time Plancherel integral is bounded by C H M^2 eta(v)^2.

The same statement remains true after multiplication by any bounded
r(s,x) because it can be included in a. The spatial phase exp(-ikx)
has modulus one and is independent of omega.

## 2. Row and column estimates

Let L>1 and suppose

    |K_k(lambda)| <= C b E (1+b|lambda|)^(-L).

For N<=|k|<2N, changing variables lambda=omega+k(v+c) gives

    int |K_k(omega+k(v+c))| dv <= C E/N.

Weighted Cauchy--Schwarz thus bounds the squared output by C E/N
times the integral of |K_k| |fhat|^2 in v. For each fixed omega,v,

    int_(N<=|k|<2N) b(1+b|omega+k(v+c)|)^(-L) dk
       <= C min(Nb,1/|v+c|).

The first alternative is the interval-length bound; the second changes
variables from k to omega+k(v+c). At v+c=0 only the first alternative
is used. The two frequency signs merely change the fixed constant.

Tonelli followed by time Plancherel gives

    ||T_c f||_2^2 <= C E^2 H M^2 N^(-1)
                  int eta(v)^2 min(Nb,1/|v+c|) dv.

This verifies both the order of operations and every factor of N,b.
If Nb<=1 the integral is at most Nb ||eta||_2^2. Otherwise split
|v+c| into [0,(Nb)^(-1)], [(Nb)^(-1),1], and [1,infinity).
The contributions are at most

    2||eta||_infinity^2,
    C||eta||_infinity^2 log(Nb),
    ||eta||_2^2,

respectively. This is uniform over the shift c, even when eta has
unbounded support. It gives precisely FTC6.

In particular, separate time Plancherel estimates for k-dependent
inputs would not prove this calculation: the k integral is taken
before applying the common-input bound.

## 3. Age localization and cancellation of every small mark

On the support of the fixed smooth cutoff, h is comparable to b.
Set D=N^sigma b^(1+sigma). Each fixed-order h derivative of A_k
has its L1 norm bounded by the appropriate power of b times a
fixed polynomial in D and exp(-c0 D). Integration by parts has no
boundary terms. Absorbing the polynomial into a smaller exponential
gives

    |K_k(lambda)| <= C_L b exp(-cD)(1+b|lambda|)^(-L).

For the second lambda derivative the integrand gains h^2, so the
identical calculation gives C_L b^3 exp(-cD) with the same decay.

For |w|<=(Nb)^(-1), the symmetric second difference in FTC7 is an
integral of (kw)^2 K_k'' at intermediate shifts. Since b|kw|<=2,
the polynomial lambda decay at those shifts is bounded by a constant
times the decay at omega+kv. Hence its complete kernel is bounded by

    C b exp(-cD) (Nb|w|)^2 (1+b|omega+kv|)^(-L).

Apply the row/column estimate with this extra scalar factor. For
larger marks apply it separately to the three exact shifts, using
the uniformity in c proved above. Minkowski is then legal against
the full Levy measure because

    int min((Nb|w|)^2,1) nu_sigma(dw) = C_sigma (Nb)^sigma

for every 0<sigma<2. Both the incoming small-mark cancellation and
all receiving tails are retained. Arbitrary measurable dependence
of a on w creates no issue: the common-input estimate was proved
for each fixed physical mark before that integral.

Minkowski in the fixed finite positive measure mu adds precisely
mu(1), yielding FTC10. No spatial regularity of mu is used.

## 4. Full age sum and the asserted Sobolev range

Put b_N=N^(-sigma/(1+sigma)). At that age the high-Nb branch of
FTC6 gives

    (N b_N)^sigma N^(-1/2) sqrt(log(eN))
      = N^[(sigma-1)/(2(1+sigma))] sqrt(log(eN)).

For (1/N)<b<b_N, summing the increasing factor b^sigma over dyadic
ages costs a fixed geometric constant. Above b_N the factor
exp[-c(b/b_N)^(1+sigma)] dominates both all powers and the additional
logarithm. Below 1/N, the remaining dyadic sum is

    sum (Nb)^sigma sqrt(b) <= C N^(-1/2),

which is smaller than the displayed main bound for every sigma>0.
This proves FTC2 with a constant independent of H except for the
explicit sqrt(H), as the high-frequency output norm can be taken on
the whole time line after zero extension of the source.

On the finite output strip, the absolute full-mark DPF4 bound is

    |Fhat(t,k)| <= C M mu(1) |k|^sigma int_0^t h^sigma ds,

which supplies the claimed elementary low-frequency norm. If sigma<1,
the strict weighted dyadic square sum converges for exactly the stated
range alpha<(1-sigma)/(2(1+sigma)); the logarithm is harmless there.
At equality it is not summable by this estimate. At sigma>=1 no
positive Sobolev conclusion follows and none is asserted.

## 5. Cutoff passage, premises and verdict

Finite physical annuli and one compact age band justify all initial
Fourier manipulations. For each fixed t,k the complete mark integrand
is absolutely dominated by C M |hk|^sigma mu(1), integrable in
0<h<t<=H. The finite-annulus Fourier maps therefore converge pointwise.
The uniform block bounds pass by Fatou; summing ages and the strict
Sobolev blocks is justified by the bounds already reconstructed.

The proof needs bounded eta in addition to its L2 norm for the middle
velocity region. Both are explicit assumptions. It needs the ONE
fixed spatial carrier mu; a moving source would put exp(-ikX_s)
inside the time transform and destroy the common-input step. The
note explicitly retains this distinction. It is a constant-reference
Duhamel estimate, not a statement about the actual rough propagator,
native posterior trace, or same-coefficient communication.

At those precise premises, the proof is complete and the numerical
powers, logarithm, full-mark scope and strict endpoint restriction are
consistent. **NO_GAP_FOUND.**
