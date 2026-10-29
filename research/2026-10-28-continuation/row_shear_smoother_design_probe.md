# What changing the shear smoother can and cannot make positive

Date: 2026-10-28. Author: `/root/audit_new`, following the root's
request to test stronger auxiliary coercivity. Status: exact auxiliary
identities and a countertest, not a target resolution.

## SSD1. General positive mixtures of past shears

Write `L_r w=(-rw,w)` and let A_r have Fourier symbol `-psi_r`.
Consider deterministic smoothing exponents

    Phi_h=integral_0^infinity a(h,r) psi_r dr,

where a is nonnegative, C1 away from the corner, and sufficiently
decaying (compact r support suffices). Assume its h=0 trace is zero
for r>0. Let `S_h=exp(-Phi_h)` in Fourier variables. Integration by
parts in r gives

    xi partial_eta Phi_h
       =a(h,0) psi_0+integral_0^infinity partial_r a psi_r dr.

Consequently the physical commutator subtracts `a(h,0) A0` from
the actual stable operator and adds

    M_h=integral (-partial_r a) A_r dr,

while the auxiliary derivative is

    partial_h S_h=B_h S_h,
    B_h=integral (partial_h a) A_r dr.                 (SSD1.1)

The sufficient positive-measure condition for M-minus-B is

    partial_h a+partial_r a<=0.                       (SSD1.2)

Within this precise shear-mixture class it is also necessary for the
Lévy measure to be nonnegative: the parametrization `(r,w)->(-rw,w)`
is injective for nonzero w, so different r fibers cannot cancel a
negative density into a positive measure on the same fiber.

Along characteristics of SSD1.2, nonnegativity and the zero initial
trace imply

    a(h,r)=0 for r>h,
    0<=a(h,r)<=a(h-r,0) for 0<r<h.                   (SSD1.3)

If the boundary subtraction must leave at least half of the original
ellipticity, then `a(h,0)<=lambda/2`. Hence the spatial and velocity
stable exponents satisfy respectively

    integral a(h,r) r^sigma dr <= C lambda h^(1+sigma),
    integral a(h,r) dr <= (lambda/2) h.              (SSD1.4)

Thus a positive balance of this kind cannot retain fixed macroscopic
shears while its full noise tends to zero. This is a statement about
the specified positive shear-mixture mechanism, not all possible
smoothers, signed operators, or proof methods.

## SSD2. Strict B-versus-M coercivity is available but reparametrizes scale

For `0<epsilon<1`, choose

    a(h,r)=c(1-r/(epsilon h))_+.

Then `S_h` is exactly SE's old `S_(epsilon h)`. Its physical correction
is `M_SE(epsilon h)`, whereas its auxiliary derivative is
`epsilon B_SE(epsilon h)`. Therefore, as Lévy measures,

    B_h<=epsilon M_h,
    M_h-B_h >= (epsilon^(-1)-1) B_h.                 (SSD2.1)

This does give an arbitrarily strong coefficient in front of B. The
binary covariance estimate, however, becomes `C D_h/(epsilon h)`.
Changing variables to `s=epsilon h` recovers exactly the original
physical identity and its scale budget. No additional negative power
of smoothing scale follows from SSD2.1 alone.

More generally, if `M_h-B_h>=theta B_h` is enforced pointwise at
the shear-measure level, then

    (1+theta) partial_h a+partial_r a<=0.

The same characteristic argument restricts the support further to
`r<=h/(1+theta)`. Stronger auxiliary positivity in this class reduces
the available shear range; it does not create stronger spatial noise.

## SSD3. Keeping macroscopic velocity noise changes the balance

A spatial tag remains readable if the limiting observation retains
velocity noise but has exact position. This suggests a genuinely
different family:

    a(h,r)=(c/h)(1-r/h)_+,
    Phi_h=c integral_0^1 (1-u) psi_(hu) du.

Its kernel has the scaling `g_h(x,v)=h^(-d)g_1(x/h,v)` and tends,
as h decreases to zero, to a purely vertical stable convolution.
For a spatial tag its conditional entropy still tends to zero.
The relative velocity scores are O(1), by the same constant-reference
kernel argument as BDC, so the binary covariance error is `C D_h`
instead of `C D_h/h`.

But now the physical boundary subtraction is `c A0/h`, too large to
leave a positive residual actual coefficient. Keeping this subtraction
explicitly gives

    M_h=(c/h^2) integral_0^h A_r dr,
    B_h=(c/h^2) integral_0^h (2r/h-1) A_r dr,
    G_h=(c/h) integral_0^h (1-r/h) A_r dr,
    M_h-B_h=(2/h)G_h.                               (SSD3.1)

B itself is signed. Linearity in the jump measure is still valid for
the positive-scale binary perspective calculation, with its two finite
nonnegative parts. The physical/auxiliary entropy identity therefore
contains the signed information combination

    Q_h=(2/h) J_Gh-(c/h) J_A0,                       (SSD3.2)

in addition to the actual vertical information, the coefficient
covariance, and any stopping sink. Dropping the negative vertical term
would be incorrect. The improvement of the covariance bound alone does
not pay it.

## SSD4. Spatial-tag structure alone does not make Q nonnegative

Take a static prior supported on V=0, with two positive spatial masses
at distinct locations, carrying their different binary tags. This is
an exact solution of the FREE transport equation: X'=V=0. Its smoothed
binary entropy H(h) has no physical-time dependence. Integrating the
physical commutator against binary entropy gives exactly

    J_Mh=(c/h) J_A0.                                (SSD4.1)

Indeed the transport term integrates to zero, and there is no physical
velocity generator in this free example. Combining SSD4.1 with the
auxiliary derivative and SSD3.1 yields

    Q_h=-J_Bh=-partial_h H(h).                       (SSD4.2)

The entropy tends to zero at h=0 because position reveals the tag,
while it is strictly positive at every h>0 because the two translated
reference kernels overlap everywhere. It is absolutely continuous on
positive h intervals. Therefore its derivative is positive on a set
of positive measure in some interval, and Q is negative there.
No global monotonicity assertion about H is needed for this conclusion.

The prior has compact phase support and an exact spatial tag. It is not
an actual stable kinetic law, so it does not disprove a favorable
inequality that also uses that physical dynamics. It does rule out a
universal nonnegativity claim for SSD3.2 based only on the smoother and
spatial-tag structure. An additional physical-time argument would have
to pay this specific signed vertical deficit.
