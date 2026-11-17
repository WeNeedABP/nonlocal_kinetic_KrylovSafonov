# A complete off-resonant decoder has a bounded transport inverse

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: ORT27, version 1.
Status: complete auxiliary common-frequency estimate; independent audit
requested. The result treats an entire bounded spacetime decoder in one
fast temporal cone. It does not assume positivity of its individual Fourier
velocity measures and does not sum absolute Fourier coefficients.

## 1. Actual law and precise decoder class

Use the unchanged full-D natural law of PFM27 on an ordinary physical time
interval J. Keep the original immutable bit I and all already declared
original-birth weights. Write `s_I=2I-1`, so that s_I is not a birth timestamp.
Normalize the total mass once. All original births have occurred before J;
no external renewal source is inserted. The same argument applies directly
to the two colored forward measures, without choosing a Markov solution.

Let P be a fixed m-by-D matrix with `PP^T=Id_m`, and observe `x=PX` with
transport `x'=PV`. Suppose that, for some p>0,

    sup_{t in J} E|V_t|^p <= M_p < infinity.                 (ORT1)

For the actual product-start native cohorts, NML supplies this with any
fixed `p<D+2sigma`. The required bound is for the original full law. There
is no assertion that its projection is a lower-dimensional natural law.

PFM27's full-tail bounded-test argument gives, for every bounded Cb2
function F of V,

    |L_q^g F(t,X,V)| <= C_Q ||F||_{Cb2},                    (ORT2)

uniformly in `(t,X,V)` and in the admitted original increment-even rows.
The canonical small-jump drift and the full large receiving tail are both
included in this estimate. We use ORT2 pointwise with `(t,x)` as parameters.

Let N>=1 and R>=1. Let H(t,x) be a bounded smooth spacetime function,
initially a finite sum of complex exponential functions, whose entire
Fourier support obeys

    |omega| >= N,        R|xi| <= |omega|/16.               (ORT3)

We use the convention `exp(i(omega t+xi.x))`. Real H are allowed by
symmetrizing the support. The position itself remains Euclidean; periodic
exponentials are only bounded tests. Let `A=||H||_infinity` on all spacetime.

## 2. One inverse for the whole cone

Choose a fixed smooth velocity cutoff chi, equal to one on the unit ball,
supported in the ball of radius two, with `0<=chi<=1`. Choose a smooth
frequency cutoff a on R^m which equals one on the ball of radius 1/16 and
vanishes outside the ball of radius 1/8. Choose a smooth even function b
which vanishes on `[-1/2,1/2]` and equals one outside `(-1,1)`.

Define the following multiplier, depending on the ACTUAL full velocity v:

    M_v(omega,xi)
      = chi(v/R) b(omega/N) a(R xi/omega)
            / [i(omega+xi.Pv)].                           (ORT4)

It is zero near omega=0. On the support of chi and a,

    |xi.Pv| <= |omega|/4,

so its denominator never vanishes. For complete smoothness in v, define
ORT4 by the displayed formula on `|v|<3R`, where the same denominator is
still bounded below by `5|omega|/8`, and extend it by zero outside this
region. Since chi already vanishes for `|v|>=2R`, this is a smooth extension.

Let `Psi(t,x,v)=M_v(D_t,D_x)H(t,x)`. On the entire admitted support of H,
the cutoffs a and b equal one. Therefore the exact identity is

    (partial_t+Pv.grad_x)Psi(t,x,v)=chi(v/R)H(t,x).         (ORT5)

We next prove that this inverse is bounded on the WHOLE bounded function H:

    sup_{t,x} ||Psi(t,x,.)||_{Cb2(V)} <= C N^(-1) A.       (ORT6)

In particular, no number of frequencies or Fourier l1 norm occurs.

Take a smooth dyadic partition in the temporal frequency on `|omega|>=N/2`.
For one piece put `lambda=2^j N`, with the first finitely many pieces
adjusted near `N/2`. On its support rescale

    alpha=omega/lambda,       zeta=R xi/lambda,
    u=v/R.

The normalized multiplier has compact support in a fixed set
`c<=|alpha|<=C`, `|zeta|<=|alpha|/8`, and its denominator is
`lambda i(alpha+zeta.Pu)`. Every fixed finite collection of derivatives in
`(alpha,zeta)` is bounded by `C/lambda`, uniformly for `|u|<=3`.
Each v derivative through order two contributes at most another factor
`R^(-1)` per derivative, hence never increases the bound because R>=1.
The same statements hold for derivatives of the velocity cutoff.

A smooth compactly supported multiplier with sufficiently many bounded
frequency derivatives has an integrable inverse Fourier kernel: apply
`(1-Delta_{alpha,zeta})^L` with `L>(m+1)/2`, and integrate the resulting
bound against `(1+|(s,y)|^2)^(-L)`. Thus the kernel L1 norm for each dyadic
piece, and for each of its v derivatives through order two, is
`C/lambda`. The anisotropic change of variables in `(t,x)` preserves this
L1 bound apart from the displayed amplitude. Summing

    sum_{j>=0} C/(2^j N) <= C'/N

proves ORT6, with the harmless initial pieces included. This also defines
Psi directly for bounded H by an absolutely convergent sum of convolution
operators. For finite exponential sums ORT5 is immediate term by term;
smooth spectral approximations retain ORT5 in distributions and ORT6.

## 3. Exact same-law transport test and complete tail payment

Take `zeta in C_c^1(J)`. Test the original signed colored forward equation
with `zeta(t)Psi(t,PX,V)`. Since the bit is immutable and collision changes
V while leaving X fixed, ORT5 gives

    integral_J zeta E[s_I chi(V/R) H(t,PX)]dt
       = -integral_J zeta' E[s_I Psi(t,PX,V)]dt
         -integral_J zeta E[s_I L_q^g Psi(t,PX,V)]dt.      (ORT7)

There is no receiving relabeling and no conditioning on a favorable
velocity. For finite exponential sums the test is smooth, bounded and
compactly supported in V. Spatial cutoffs can be removed: on the support
of Psi its transport velocity is bounded by 2R, while the collision term
is bounded globally by ORT2 and ORT6. For a general smooth bounded spectral
H, use the preceding kernel construction and approximation first, retaining
the same uniform bounds. Thus no spatial or phase density is needed.

By ORT2 and ORT6, the right side of ORT7 has absolute value at most

    (C A/N) [||zeta'||_1+C_Q||zeta||_1].                 (ORT8)

The removed high-velocity part of the ENTIRE H satisfies

    |integral zeta E[s_I(1-chi(V/R))H]dt|
          <= A M_p R^(-p) ||zeta||_1.                   (ORT9)

This is one tail payment for the complete bounded function, not one payment
per frequency or per dyadic block. Combining the two bounds gives

    BOX:
    |integral_J zeta E[s_I H(t,PX)]dt|
       <= A {M_p R^(-p)||zeta||_1
              +(C/N)[||zeta'||_1+C_Q||zeta||_1]}.         (ORT10)

Constants depend only on the fixed dimension, the displayed smooth
cutoffs, P through its normalized operator norm, and the full natural-row
constants in ORT2. They are independent of the number, spacing, or maximal
frequency of the modes of H. Both positive and negative temporal
frequencies are treated by the same construction.

## 4. Macroscopic nearbit consequence and the remaining bounded-split gate

For real `|H|<=1`, put `d_H(t)=E[1-s_I H(t,PX)]>=0`. If zeta is nonnegative
and `integral zeta=1`, ORT10 gives

    1-integral zeta d_H
        <=M_p R^(-p)+(C/N)(||zeta'||_1+C_Q).              (ORT11)

Hence a bounded nearbit on a fixed physical time interval cannot have its
whole spectrum in a cone satisfying ORT3 with R large and N large. More
quantitatively, first fix R so that `M_p R^(-p)<1/4`, and then choose N so
that the remaining term is less than 1/4. Such a decoder has mean deficit
at least 1/2. This is a macroscopic physical-time conclusion for an actual
original bit, not a short-age diagnostic. It does not require a spatial
law or individual Fourier velocity measures to have a density.

The theorem has NOT decomposed an arbitrary bounded native decoder into
uniformly bounded resonant and off-resonant pieces. A degree-zero angular
Fourier cutoff is not automatically an L-infinity bounded multiplier on
spacetime; a separate proof would be needed to use such a decomposition.
Dyadically applying ORT10 to many independently bounded pieces would also
require paying their total size. The inverse in ORT4 has order minus one,
which is why its kernel norms are summable; the corresponding cone
projection has order zero, for which that argument does not apply.

For a general native H, the two material gates therefore remain distinct:
obtain a bounded decomposition with a controlled complete deficit, and
control its genuinely resonant part. DPC27 treats one common material
speed with the exact primitive debit retained. ORT27 pays a full fast
temporal cone by actual velocity tails. Neither result asserts that these
two classes exhaust a bounded native nearbit while preserving their
required bounds.

Inputs: PFM27 v1 (`9fcdd85a97f805e670c945fbc02c61395c7ac308`) for ORT2,
NML's original full-law moment bound for ORT1, and the actual signed forward
equation. DPC27 v1 (`af378f9bd27c6896fff430b0b6e63b94767a63d9`) and BFM27 v1
(`39a1ff4cade45301f1fdc73e7da96d0ac794f923`) supply the surrounding native
decoder problem. No projected natural law, source-to-occupation trace,
general two-color communication, or unrestricted Holder resolution is
claimed here.
