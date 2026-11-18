# COM-KDM30-A1 — Review of the full-future Fourier-ray remainder

Date: 2026-11-18. Reviewer: `/root/communication`.

**Verdict: NO_GAP_FOUND in KDM30's stated constant-original-row,
finite-mode full-future calibration and its actual occupation consequence.**

Frozen source read in full:
`forecast_kinetic_fourier_ray_future_remainder.md`, blob
`f85d0f68749efcdfd89b38142d8f6be61cbbaf76`.
I also read FTM30 v3 `e19e3c22b8541480a637a54dddcc1d40679eba7f`
in full, and reread the full GHR30 source
`7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2` to check the
time-dependent-envelope application. The audit below reconstructs the
complete small- and large-mark estimates, including a frequency focus.
It does not infer the unrestricted target or an arbitrary-row damping
estimate from this calibration.

## 1. The action estimate remains uniform at a zero-frequency crossing

Write `B=|b_0|+|k|^(1/(1+sigma))`, `u=B^(-sigma)tau`,
`a=b_0/B`, and `c=k/B^(1+sigma)`. Then
`|a|+|c|^(1/(1+sigma))=1` and

`J(B^(-sigma)tau)=integral_0^tau |a+cs|^sigma ds`.

For every tau>0, rescaling the integral to [0,1] gives

`integral_0^tau |a+cs|^sigma ds
 >= c_sigma tau (|a|^sigma+|c tau|^sigma)`.

The normalized endpoint pair lies in a compact set; a nonzero affine
function cannot vanish throughout [0,1]. This proves a strictly
positive minimum, including antiparallel endpoints and a zero inside
the interval. The pair spans at most two dimensions, so no ambient
dimension degeneration is hidden. On tau>=1 the normalized lower
bound is at least c tau, while `|a+c tau|<=1+tau`.
The compact portion 0<=tau<=1 is harmless for every M>=0.

It follows that

`integral_0^infinity exp(-2 nu J(u))|b_0+ku|^M du
 <= C B^(M-sigma)`.

The separate exact derivative identity
`integral_0^U exp(-2nuJ)|b|^sigma du
 =(1-exp(-2nuJ(U)))/(2nu)` is also correct. It is essential for the
large-mark term at a focus and uses no positive lower bound on |b|.

## 2. The PDE sign and the native clock are exact

For the declared phases,
`b_j'(t)=-k_j`, hence
`(partial_t+v dot partial_x)(k_j dot x+b_j(t) dot v)=0`.
The amplitude instead satisfies
`a_j'=m_0 c_(d,sigma)|b_j(t)|^sigma a_j`.
This exactly cancels `m_0 L_sigma` on each cosine. The original
equation is therefore homogeneous on the WHOLE future strip, with
constant original row m_0. The later prescribed native row is a
different, actual selected row, and is retained consistently.

That selected row lies in
`[lambda/2,Lambda+lambda/2]`, not necessarily in the narrower original
comparison interval `[lambda,Lambda]`. This is explicitly stated in
the source, and is a fixed ellipticity tuple. Its full receiving
second differences give the exact nonnegative clock

`K=(Lambda/4)integral delta_w^2 H
       tanh(delta_w^2 H/(alpha^2 min(|w|^2,1))) nu_sigma(dw)`.

Each material, absolute-curvature, and clock term is bounded by
`C alpha^2 sum_j a_j(t)|b_j(t)|^sigma`.
The action estimate bounds the supremum by
`C alpha^2 sum_j c_j B_j^(sigma-2)`; the first-power version of the
exact derivative identity bounds its time integral by
`C alpha^2 sum_j c_j B_j^(-2)`.
These are pointwise phase bounds, so evaluating them on the genuine
selected path introduces no change of law or sampling assumption.

For finite mode families the row is continuous in phase and time and
has the fixed full stable bounds. If an explicit existence construction
is wanted, the same finite-interlacing/small-mark restoration used in
FTM applies, now with continuous time and phase acceptance. The omitted
inner paired-generator contribution on a compact smooth kinetic test
is `O(||D_v^2 phi||_infinity eta^(2-sigma))`, uniformly in phase;
the bounded-row tightness and Euclidean martingale tests identify a
conservative full-row limit. No uniqueness claim is needed for the
occupation estimate, which applies to each existing actual law.

## 3. Small marks: the exponents in the complete square norm

For `w=r omega`, r<=1, the second-difference multiplier is
`2(1-cos(r b dot omega))/r^2`; its angular limit is
`(b dot omega)^2`. Therefore the actual difference of selector
arguments is bounded by

`C sum_j a_j(t)|b_j(t)|^2 min(|b_j(t)|^2r^2,1)`.

Tanh is 1-Lipschitz and bounded, so capping this expression gives a
valid deterministic even envelope of the full row difference.
The scalar radial integral is

`integral_0^1 min(n^2r^2,1)^2 r^(-1-sigma kappa)dr
 <= C_(sigma,kappa) n^(sigma kappa)`.

For n>=1, split at r=1/n. For n<1 its exact value is
`n^4/(4-sigma kappa)`, which is smaller than the stated bound because
`sigma kappa<1<4`. In particular the inequality remains valid at
n=0 by its zero value; there is no omitted focus interval.

One mode's squared time-radial norm is thus at most

`C c_j^2 B_j^(-4) integral_0^T
       exp(-2m_0 c_(d,sigma)J_j(u)) |b_j(u)|^(4+sigma kappa)du
 <= C c_j^2 B_j^(-sigma(1-kappa))`.

The last exponent follows exactly from `M-sigma-4` with
`M=4+sigma kappa`. Minkowski then sums the square roots; it is not
an unjustified orthogonality claim about the different phases.

## 4. Large marks: the focus term has order n^sigma

On r>1 the true denominator is one, whereas the angular coefficient
still has a factor `(b dot omega)^2`. One mode's envelope is bounded
by

`C a(t)[min(1,|b(t)|^2r^2)+|b(t)|^2]`.

The full tail calculation gives

`integral_1^infinity min(1,n^4r^4)r^(-1-sigma)dr
 <= C min(1,n^sigma)`.

For 0<n<1, splitting at 1/n produces an n^sigma term from BOTH
pieces. Replacing this by n^4 would be false. KDM retains the
correct term and thus bounds the integrated squared tail by

`C a(t)^2 [min(1,|b(t)|^sigma)+|b(t)|^4]`.

For its first time-integrated contribution, use
`min(1,|b|^sigma)<=|b|^sigma` and the exact action derivative:
the result is at most `C c_j^2 B_j^(-4)`. For the second use the
action estimate with M=4, obtaining `C c_j^2 B_j^(-sigma)`.
Since B_j>=1 and `sigma(1-kappa)<sigma<2<4`, both are bounded by
the same small-mark allowance
`C c_j^2 B_j^(-sigma(1-kappa))`.
All actual large marks, including those far beyond inverse
instantaneous frequency at a focus, are consequently accounted for.

## 5. The original-law occupation application

Combining the two pieces proves the full deterministic envelope norm

`integral_0^T integral epsilon(t,w)^2
 min(1,|w|^(sigma(1-kappa))) nu_sigma(dw)dt
 <= C [sum_j c_j B_j^(-sigma(1-kappa)/2)]^2`.

The angular reference is bounded structurally by tanh regardless of
the mode amplitudes or their number. It is therefore one admissible
bounded direction-indexed scalar feature in GHR/HBP. The native
ellipticity constants are the fixed selected interval checked above.

GHR's fixed-time Gaussian posterior bound applies to the actual
error with envelope epsilon(t,w). Its age integral is taken before
the physical-time integral, and all bounds are nonnegative. Hence
Tonelli gives precisely the additive time-integrated norm just proved.
There is no need to replace this by a time supremum, or to bound a
coefficient at an independently copied phase. The same genuine law,
all original marks, and the unchanged Gaussian amplitude cascade are
used. The resulting gamma>1 and the structural constant are uniform
in the mode count whenever the displayed norm and the stated mode
sums are uniformly bounded.

The positive conclusion is an actual future damping and occupation
mechanism for this explicit constant-original-row family. It neither
provides the required canonical remainder norm for an arbitrary
original row nor supplies the nontrivial sharp two-anchor family.
Those limitations in the source remain essential.
