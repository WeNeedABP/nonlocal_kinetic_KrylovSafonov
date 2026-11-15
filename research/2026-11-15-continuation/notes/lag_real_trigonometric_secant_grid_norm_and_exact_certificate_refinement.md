# A sharp real-trigonometric grid norm and exact certificate refinement

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **SGN**, version 1.
Status: self-contained norming inequality and exact postprocessor.
The zero-count proof was independently reconstructed by
/root/independent_route before this version was frozen.

The full Cauchy certificate already evaluates every real Fourier time
control on a complete tensor grid. The following factor is sharper than
the earlier elementary Fejer reconstruction factor, using exactly the
same grid values. It changes neither a source certificate nor a profile.

## 1. Real trigonometric norming inequality

Let p be a REAL trigonometric polynomial of degree at most n. On N
equally spaced points, with N>2n,

    ||p||_infinity
        <=sec(pi n/N) max_(0<=j<N)|p(2pi j/N)|.     (SGN1)

For n=0 the factor is one. Here is a proof without importing a
derivative or sampling theorem. Normalize a nonzero absolute maximum
to p(0)=1 by a phase translation and, if necessary, a change of sign.
Then -1<=p<=1 and p'(0)=0. We first show

    p(delta)>=cos(n delta),       0<=delta<=pi/n.   (SGN2)

The two endpoints are immediate. Suppose instead that (SGN2) fails
at some 0<delta<pi/n. Choose phi<0 sufficiently close to zero that
delta<phi+pi/n and

    q(delta)<0,
    q(theta)=p(theta)-sec(n phi)cos(n(theta-phi)).

This is possible by continuity and the strict assumed inequality.
Also choose |n phi|<pi/2. The comparison cosine has amplitude strictly
greater than one. At its 2n successive extrema around the circle,
q therefore has STRICT alternating signs: negative at its maxima,
positive at its minima. Every intervening extremal interval contains
a zero of q.

In the particular interval (phi,phi+pi/n), we have

    q(0)=0,
    q'(0)=-n tan(n phi)>0,
    q(delta)<0,
    q(phi+pi/n)>0.

Besides the zero at zero, there is a zero in (0,delta) and another
in (delta,phi+pi/n). These three are distinct and strictly inside
that interval. Each of the other 2n-1 extremal intervals contains
its own zero, so q has at least 2n+2 distinct zeros on the circle.
This is impossible for a nonzero trigonometric polynomial of degree
at most n: multiplication by exp(i n theta) gives a polynomial in
exp(i theta) of degree at most 2n. The strict comparison amplitude
also ensures q is not identically zero. This proves (SGN2).

Reflection gives the same bound for negative delta. A grid point
lies within pi/N of the chosen maximum, and pi n/N<pi/2. Thus its
value has absolute value at least ||p|| cos(pi n/N), proving (SGN1).
The phase translation used in the proof shifts the grid, but the
nearest-node property remains identical for every shifted grid.

## 2. Tensor grid and Bernstein time controls

For a real trigonometric polynomial P(u,theta) of separate degrees
K and M, apply (SGN1) at each fixed theta, then again to each sampled
u section. This gives

    ||P||_infinity
       <=sec(pi K/N_u)sec(pi M/N_v)
                                max_tensor_grid |P|,            (SGN3)

provided N_u>2K and N_v>2M. No assertion about arbitrary complex
trigonometric polynomials is required; the input controls are real
because their exact Fourier coefficients have conjugate symmetry.

Every physical-time Bernstein piece is a convex combination of its
control polynomials. Hence (SGN3), followed by the maximum over ALL
control levels in ALL pieces, bounds the full solution supremum on
[0,1] times the complete position and velocity periods. This is also
the required full receiving-velocity norm, since the profiles are
velocity-periodic. No physical-time grid is introduced.

On the actual K=3,M=4,N_u=48,N_v=64 calibration grid, the factor is

    sec(pi/16)^2 approximately 1.0395661299,

in place of the earlier factor 64/49 approximately 1.3061224490.
The exact certificate uses outward cosine intervals and their positive
rational reciprocals, not these printed decimal approximations.

## 3. The exact norm-only postprocessor

The separate code is
`../code/lag_real_trigonometric_secant_norm_refinement.py`.
It accepts the EXACT original profile input and an existing complete
source certificate or its compact summary. It verifies that the
certificate binds those input bytes, checks every Fourier control's
realness and degree, and checks the recorded grid/count scope. It then
uses the already certified grid maximum with (SGN3). The resulting
solution bound is the minimum of this secant-grid bound and the
parent's original solution bound. The source upper bound and target
point values are copied unchanged, and the normalized oscillation
lower bound is recomputed by exact rational division.

This scope is explicit: it is a refinement of an AUDITED PARENT grid
bound, not an independent re-evaluation of the grid or source leaves.
The output binds the exact parent-certificate bytes and input bytes,
records the cosine intervals and rational factor, and includes the
new refiner hash. The complete source payload remains attached to
its own existing certificate. No earlier frozen artifact is edited.

The self-test includes a shifted product cosine that attains the
tensor factor on the calibration grids, the constant-degree case,
and rejection of invalid Nyquist/degree combinations. This checks
outward interval normalization in addition to the proof above.

## 4. Saved refinements and mathematical scope

- `../results/lag_local_support_root_frequency2_secant_norm_refinement.json`
  sharpens the already complete frequency-2 certificate.
- `../results/lag_piecewise_space_f8_order3_secant_norm_refinement.json`
  sharpens the norm of the first complete, but source-coarse, order-3
  piecewise frequency-8 result. Its large source upper bound is not
  improved or hidden by this norm refinement.
- `../results/lag_secant_norm_self_test.json` records the focused test.

Each is a finite-profile calibration. The target remains unresolved;
fixed mark/temporal/velocity-complexity gates are unchanged. The same
factor may be used in later numerical norm objectives, but a floating
search value does not become a continuum source certificate by doing so.
