# One triangular smoother pays angular and Hilbert coefficient structure together

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete auxiliary candidate; separate reconstruction requested.
This extends the saved ARE entropy statement. The new step is the
Hilbert-valued version of AE4 on the SAME angular triangular smoother.
No comparison between different smoothers is assumed.

## AHE1. Integrated directional energy for a Hilbert posterior

Use AE's triangular convolution family S_h for all h>0, with a fixed
positive reference parameter. Let mu be a probability on phase space,
H a real separable Hilbert space, and b a bounded strongly measurable
H-valued label. Define

    p_h=S_h mu,  B_h=S_h(b mu)/p_h,
    R_h=integral p_h ||B_h||_H^2.

For a direction theta set

    N_theta^H(p_h,B_h)=integral_0^infinity integral
       min(p_h(z),p_h(z+(0,r theta)))
       ||B_h(z+(0,r theta))-B_h(z)||_H^2 dz dr/r^(1+sigma).

Then, uniformly in theta,

    integral_0^1 N_theta^H(p_h,B_h)dh
                         <=C integral ||b||_H^2 dmu.  (AHE1.1)

Only the constant-reference smoothing parameters, d and sigma enter C.
The statement allows signed coordinates and arbitrary Hilbert dimension.

### Short increments

AE4.2's vertical density ratio holds for p_h independently of the label.
The two-edge path estimate AE2 and the minimum-weight shear-path estimate
SE11 use only

    ||u+v||^2<=2||u||^2+2||v||^2

and nonnegative density weights, so they apply in H. Hence AE4.3 becomes

    N_theta^(H,short)(p_h,B_h)<=C F_(B_h-generator)^H(p_h,B_h).

To avoid a notation ambiguity, B_h on the left is the POSTERIOR VECTOR;
the generator in the right-hand subscript is AE's auxiliary smoothing
generator. Its posterior variance identity gives

    integral_0^1 F_(B_h-generator)^H dh <= R_(0+)-R_1
                                      <=integral ||b||^2 dmu.

For a direct infinite-dimensional justification, project b onto the
first N vectors of an orthonormal basis, sum the scalar variance identities,
and pass N->infinity by monotone convergence of squared norms and of the
nonnegative energy integrands. Conditional Jensen bounds every R_h by
the original second moment. This introduces no sum of coordinate suprema.

### Common-observation variance

For a probability convolution q, let tilde p=q*p and
tilde B=q*(p B)/tilde p. The exact Hilbert conditional-variance identity is

    integral integral p(z)q(w)||B(z)-tilde B(z+w)||^2 dz dw
                   = integral p||B||^2-integral tilde p||tilde B||^2.

Insert tilde B(z+w) between B(z) and B(z+u), square with the Hilbert
two-term inequality, and integrate against the two minimum weights,
exactly as in AE4.4. This proves

    alpha_q(u) integral min(p(z),p(z+u))||B(z+u)-B(z)||^2 dz
       <=4[integral p||B||^2-integral tilde p||tilde B||^2].
                                                       (AHE1.2)

The identity and inequality follow first for finite-dimensional projections
and then by monotone convergence; bounded Bochner labels justify all
convolutions. No scalar ordering or positivity of the label is needed.

### Long increments and telescoping

AE4.5--4.6's common-observation overlap is entirely a property of the
same S_h convolution family. Apply it to AHE1.2 at the dyadic scales
ell_j=4 times 2^(j sigma) h. The unchanged computation gives

    N_theta^(H,long)(p_h,B_h)
       <=(C/h) sum_(j>=0) 2^(-j sigma)(R_h-R_(ell_j)).

The posterior second moment R_h is nonincreasing and lies between zero
and E||b||^2. For each A>=1, AE4.8's change of variables therefore yields

    integral_0^1 (R_h-R_(Ah)) dh/h <= E||b||^2 log A.

Tonelli and summability of 2^(-j sigma)(1+j) finish AHE1.1. This proof
retains AE4's cross-scale argument and does not claim an instantaneous
directional comparison, which AE3 refutes.

## AHE2. Actual coefficient theorem

Let an actual conservative kinetic law have X'=V, no continuous velocity
martingale, zero symmetric-truncation drift, and predictable even actual
multiplier k_t(w) in [lambda0,Lambda0]. Assume

    k_t(w)=A_t(w/|w|)+<b_t,c(t,w)>_H+d(t,w)+r_t(w),   (AHE2.1)

where:

- A_t(theta) is a predictable even angular field with |A_t(theta)|<=C_A;
- b_t is strongly predictable, c(t,w) deterministic strongly jointly
  measurable and even in w, with ||b_t||,||c(t,w)||<=sqrt(R);
- d(t,w) is deterministic measurable even and bounded;
- the actual remainder energy

    E_R=E integral_0^T integral |r_t(w)|^2
                   min(1,|w|^sigma)nu_sigma(dw)dt

  is finite.

Under the same finite-initial-moment convention as EAD/ARE, the actual
phase-spacetime occupation has a density rho and

    integral_0^T integral rho log_+rho
        <=C[1+T(1+C_A^2+R^2)+E_R].                   (AHE2.2)

The structural constant may depend on d,sigma,lambda0,Lambda0, horizon,
initial moment and the fixed deterministic-correction bound. There are
no derivatives or continuity norms of A,b,c,d,r. Separate summands need
not be elliptic; only the full k supplies positivity.

## AHE3. All three posterior payments use ONE smoother

At each fixed physical time use p_h=S_h rho_t from AE/ARE, with reference
coefficient c0=lambda0/2. After conditional averaging of history labels
given the current phase (which preserves bounds and reduces E_R), set

    A_(theta,h)=S_h[(A(.,theta)-c0)rho_t]/p_h,
    B_h=S_h[b rho_t]/p_h,
    R_(w,h)=S_h[r(.,w)rho_t]/p_h.

The posterior of the FULL coefficient k-c0 is exactly

    A_(theta,h)+<B_h,c(t,w)>+d(t,w)+R_(w,h),
    theta=w/|w|.

The deterministic d has zero displacement in the observation variable.
The adverse scalar entropy pair term is therefore bounded by three
times the sum of:

1. The angular posterior displacement energy. AE4 (or AHE1 for real
   labels) pays its h integral by C(C_A+c0)^2 per direction. Sphere
   integration is finite.
2. The Hilbert displacement energy. Pointwise,

       |<B_h(z+(0,w))-B_h(z),c(t,w)>|^2
                        <=R||B_h(z+(0,w))-B_h(z)||^2.

   Polar integration and AHE1.1 pay its h integral by
   C R E||b_t||^2<=C R^2. The increment factor may vary arbitrarily with
   radius and direction; it is bounded OUTSIDE the posterior norm.
3. The remainder energy. ARE4/EAD3's vertical-score proof on this SAME
   S_h gives C min(1,|w|^2 h^(-2/sigma)) E|r_t(w)|^2. Integrating h
   gives C min(1,|w|^sigma), hence the exact energy E_R.

The full-kernel forward identity and scalar pair inequality are unchanged
from ARE2: the posterior of k-c0 remains between lambda0/2 and
Lambda0-c0. The split is used only AFTER that exact full-kernel identity.
All coefficient labels are bounded; at positive h, small jumps use L1
second derivatives of the smoothing density and large jumps use their
finite rate, just as in ARE2.

Integrate the resulting bound in physical time and smoothing scale.
ARE5's entropy rectangle has the same initial, terminal, and h=1 edges
and the same positive smoothing dissipation. Its approximate-identity
and convex lower-semicontinuity passage proves AHE2.2 for the ACTUAL
occupation, including absolute continuity. No new auxiliary reference
process is used for any coefficient summand.

## AHE4. Global mixed row budgets give actual communication

If the remainder obeys the pathwise global bound

    integral |r_t(w)|^2 dmu_log(w)<=B,

then E_R<=C T B. Conditional restart preserves C_A,R,B; state averaging
preserves angular radius independence, the deterministic increment factor,
and the remainder bound by Jensen. Kinetic dilation changes c(t,w) and
d(t,w) by deterministic composition, keeps all their bounds, preserves
directions, and preserves dmu_log. Thus the normalized actual occupation
modulus is uniform at every density cylinder.

RGL's density/confinement and open-box support argument, equivalently
ARE6's communication argument, excludes every nontrivial initial label
I=chi(t,X_t) under these hypotheses. LSP's removed channel is the
deterministic correction d=-J/nu_sigma, with no remainder cost.

This is the analytic input for a combined angular-plus-Hilbert window
approximation class. It does not assert that an arbitrary coefficient
admits fixed C_A,R,B on sufficiently long logarithmic windows.

Sources read in full: angular_entropy.md (AE4--AE5),
research/2026-10-28-window/entropy_approximation_angular_remainder_entropy.md
(ARE), and entropy_approximation_square_dini.md (EAD). The new vector
argument uses the original second moment, not dimension-dependent
coordinate suprema; this is the key interface to audit.
