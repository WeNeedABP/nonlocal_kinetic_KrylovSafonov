# A bounded invariant weight and increment evenness pay the velocity form

Date: 2026-11-02. Author: /root/signed_current. The compensated dyadic
argument was independently reconstructed in parallel by /root/direct_contact.
Status: complete auxiliary bilinear-form proof; independent written audit
requested. This supplies a missing form gate for a proper weighted class.
It does not construct the weight for the unrestricted target kernel.

## IWS1. Precise global velocity hypotheses

Fix 0<s<1 and sigma=2s. Suppress the parameters (t,x). Let

 Lf(v)=PV integral [f(v+w)-f(v)]K(v,w)dw,
 K(v,w)=K(v,-w),
 0<=K(v,w)<=Lambda |w|^(-d-2s)                      (IWS1)

for all velocity space, in the usual almost-everywhere sense. Let
omega(v) be measurable with 0<omega_-<=omega<=omega_+<infinity, and
put J(v,w)=omega(v)K(v,w). Assume the distributional adjoint defect

    g0=L^*omega

is represented by an L-infinity function, with ||g0||infinity<=M0.
Precisely, for every g in C_c^infinity,

    integral omega Lg=integral g0 g.                (IWS2)

The invariant case is M0=0. No pointwise principal-value formula for
the adjoint, no uniform cancellation of its hard truncations, no
source/receiver symmetry, and no square-sector integral are assumed.
All bounds below are uniform in (t,x) if these hypotheses are uniform.

The bilinear form initially on Schwartz functions is

    B(f,phi)=integral omega(v)phi(v)Lf(v)dv.

The claim is

    |B(f,phi)|<=C_(d,s)(Lambda omega_++M0)
                              ||f||_(H^s)||phi||_(H^s).        (IWS3)

Consequently omega L extends as a bounded operator H^s to H^(-s).
Multiplication of an arbitrary H^(-s) distribution by omega is not
used to define this operator; the bounded FORM is its definition.

## IWS2. Product identity and exact quadratic energy

The increment-even row gives the absolutely convergent second-difference
formula for smooth functions,

    Lf(v)=(1/2)integral delta_w^2 f(v)K(v,w)dw.

For Schwartz f,phi its exact product rule is

 L(f phi)=f Lphi+phi Lf
                  +integral delta_w f delta_w phi K(v,w)dw.

Every displayed integral is absolutely integrable after the paired
second difference or the product of first differences is used. The
bound integral min(|w|^2,1)|w|^(-d-2s)dw<infinity is the relevant
small/large-mark fact. The identity IWS2 extends from compact tests to
Schwartz products by a cutoff and these same L1 difference estimates.
Therefore

 B(f,phi)+B(phi,f)
       =-integral integral J(v,w)delta_w f delta_w phi dw dv
                                  +integral g0 f phi.          (IWS4)

For f=phi this proves

 -B(f,f)=(1/2)integral integral J|delta_w f|^2
                                         -(1/2)integral g0 f^2. (IWS5)

If also K>=lambda |w|^(-d-2s), the first term controls the usual
fractional H^s seminorm by lambda omega_-/2. Thus bounded adjoint
defect gives coercivity up to a bounded L2 term. Invariance removes
that term exactly. The quadratic identity alone does not prove the
off-diagonal form bound; the next sections do.

## IWS3. Dyadic blocks and the easy frequency orientation

Choose an inhomogeneous smooth Fourier partition f=sum_(k>=0)f_k,
phi=sum_(j>=0)phi_j, with f_0,phi_0 supported in a fixed low-frequency
ball and the other blocks supported at frequencies comparable to
2^k,2^j. Finite overlap and Plancherel give

 sum_k 2^(2sk)||f_k||_2^2 <=C||f||_(H^s)^2,
 sum_j 2^(2sj)||phi_j||_2^2 <=C||phi||_(H^s)^2.      (IWS6)

For each block, Fourier multiplication by exp(iw.xi)-1 gives

 ||delta_w f_k||_2<=C min(2^k|w|,1)||f_k||_2,
 ||delta_w^2 f_k||_2<=C min(2^(2k)|w|^2,1)||f_k||_2. (IWS7)

Minkowski, the global row upper bound and the second-difference formula
therefore show

    ||omega Lf_k||_2<=C Lambda omega_+ 2^(2sk)||f_k||_2. (IWS8)

No regularity of K in v is needed. Its pointwise upper bound is used
before taking the L2 norm. For j>=k, IWS8 implies

 |B(f_k,phi_j)|
   <=C Lambda omega_+ 2^(-s(j-k))
             [2^(sk)||f_k||_2][2^(sj)||phi_j||_2].  (IWS9)

This handles low input and high output even though coefficient
oscillations may generate arbitrarily high output frequencies.

## IWS4. Invariance pays the reverse frequency orientation

For j<k, use the EXACT identity IWS4:

 B(f_k,phi_j)=-B(phi_j,f_k)
       -integral integral J delta_w f_k delta_w phi_j
                              +integral g0 f_k phi_j.          (IWS10)

The reversed first term is paid by IWS8 at the LOW frequency j.
For the middle term, Cauchy--Schwarz in v and IWS7 give

 |integral integral J delta_w f_k delta_w phi_j|
   <=C Lambda omega_+ ||f_k||_2||phi_j||_2 I_(j,k),

 I_(j,k)=integral_0^infinity
             min(2^k r,1)min(2^j r,1) r^(-1-2s)dr. (IWS11)

Split the radial integral at 2^(-k) and 2^(-j). Direct integration
gives

 I_(j,k)<=C_s
   * 2^(2s j),                              if 2s<1;
   * (1+k-j)2^j,                            if 2s=1;
   * 2^(j+(2s-1)k),                         if 2s>1. (IWS12)

For example the middle interval contributes
2^j integral_(2^-k)^(2^-j) r^(-2s)dr; the first and last intervals
give the same displayed upper scales. After division by 2^(s(j+k)),
the three bounds decay respectively as

    2^(-s(k-j)),
    (1+k-j)2^(-(k-j)/2),
    2^(-(1-s)(k-j)).                              (IWS13)

They are summable over the frequency gap for every 0<s<1. This is
the decisive improvement: it uses the product of TWO first differences
after the invariant/bounded-defect identity, not an uncontrolled
first moment of an adjoint jump kernel.

The g0 term in IWS10 costs M0||f_k||_2||phi_j||_2. Summing it directly
is harmless, because

 sum_k ||f_k||_2
    <=[sum_k 2^(-2sk)]^(1/2)
                         [sum_k 2^(2sk)||f_k||_2^2]^(1/2),

and the analogous estimate holds for phi. Equivalently one may center
the form by -(1/2)integral g0 f phi and use its exact antisymmetric
product identity. Either treatment retains only the bounded defect.

## IWS5. Sum and extend the form

Let a_k=2^(sk)||f_k||_2 and b_j=2^(sj)||phi_j||_2. Equations IWS9
and IWS13 bound the non-defect part of the full double sum by

    C Lambda omega_+ sum_(j,k>=0) a_k b_j c_(j-k),

where c is a nonnegative summable sequence. Cauchy--Schwarz and the
elementary convolution inequality on l2 yield

    sum a_k b_j c_(j-k)<=||c||_1 ||a||_2||b||_2.

Together with IWS6 and the defect estimate, this proves IWS3 first
for finite frequency sums. Their H^s convergence gives the unique
bounded form extension to H^s by density. For Schwartz functions it
agrees with the original integral, by the difference estimates and
the resulting absolutely summable bilinear series.

Thus the row-evenness plus bounded distributional adjoint defect
pay BOTH energy coercivity and the H^s to H^(-s) form gate. In the
special invariant case, detailed balance and a finite square-sector
norm are unnecessary for these two gates.

## IWS6. Precise relation to the kinetic research target

If omega is one FIXED function of v for all (t,x), then
(partial_t+v.grad_x)omega=0. The kinetic equation can consequently be
written in the weak weighted form with transport derivative of omega f
and right-hand side defined by IWS3. This is the useful input for the
parallel fixed-weight energy/velocity-averaging route. The actual-law
construction, localization and regularity proof must still use that
route's stated hypotheses; they are not proved by the bilinear lemma
alone.

A weight varying in (t,x) adds a transport derivative and a product
problem. Those terms are not paid here. The unrestricted target supplies
neither a bounded invariant weight nor a uniformly bounded adjoint
defect for one. The current scalar-source construction does not
manufacture such a weight.

Also, hard jump truncations of a distributionally invariant row need
NOT retain invariance or a uniform adjoint-defect bound. IWS2 was used
for the FULL operator on smooth products, never for an unverified
truncated adjoint. A simultaneous translation mollification of both
velocity endpoints preserves the defect by convolution; the separate
actual-evolution construction must justify its own subsequent limits.

## Primary-source check and attribution

The official Imbert--Silvestre paper, *The weak Harnack inequality for
the Boltzmann equation without cut-off*, arXiv:1608.07571v3, Section 4,
studies the velocity bilinear form by a Littlewood--Paley argument
under its specified cancellation hypotheses. Its official PDF was
opened on 2026-11-02: https://arxiv.org/pdf/1608.07571.
That is related background, not a substitute for IWS1--5: the proof
above spells out the exact distributional weighted-defect assumption
and the two frequency orientations used here. No claim of priority
or a theorem of that paper under different hypotheses is made.
