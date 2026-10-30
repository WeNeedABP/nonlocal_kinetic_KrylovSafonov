# Exact reciprocal generator and Fourier-interface audit for RBF

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

CANDIDATE_VERSION: RBF, `root_reciprocal_borel_fourier_holder.md`,
git blob `54ad394e5dbfd4546677819d713429c7a4749ebf`, the version
read with sections RBF0--7 and the explicit receiving-test paragraph
in RBF3.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction of the
complete RBF2--3 generator/Fourier argument, cross-checked against the
complete RCG, BCS and LFC sources. The reviewer also checked RBF5's
test transformation as recorded in ALF5. No formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: reciprocal linear-mark formula, full
principal-value drift, all-mark plane defect, normalization, actual
exit-value approximation, and the LFC analytic comparison. The separate
original classical/PDE-null-set construction, conditional restart/paste
existence, inherited BCS occupation theorem, and both compactness limits
are assigned to the other full-interface audit and are not newly
certified by this note.

VERDICT: NO_GAP_FOUND in RBF2--3 and the checked Fourier/test geometry.

## ARG1. Linear mark, exact mark, and measure factor

At a live original departure v>0 put r=1/v. Set z=-r^2 w. The actual
reciprocal increment is exactly

    1/(v+w)-1/v
       =-r^2 w/(1+rw)
       =z/(1-z/r)=r z/(r-z)=psi_r(z).                  (ARG1.1)

Thus the sign and denominator in RBF2 are correct. In this LINEAR z
variable, original evenness makes the principal row even in z. The
clock factor and Jacobian are

    r |w|^(-1-sigma)dw
       =r^(1+2sigma)|z|^(-1-sigma)dz.

At v=1/r the supplied original factor is g(v)=r^(-1-2sigma), and
the original Fourier mark argument is -w/v^2=-w r^2=z. The phase is
n y+m r. Both prefactors therefore cancel exactly, leaving precisely
RBF2.1 and no extra state multiplier or mark dilation. Chi is one
throughout the live cone by hypothesis.

## ARG2. The principal value and lower-order difference

In the linear z variable, the original symmetric cutoff |w|>epsilon
is EXACTLY the symmetric cutoff |z|>r^2 epsilon. The exact operator
has receiving value g(r+psi_r(z)), while the even principal operator
has receiving value g(r+z), with the SAME coefficient a(s,y,r,z).

For |z|<=c_K, with r in the fixed positive compact cone,

    |psi_r(z)-z|=|z|^2/|r-z|<=C_K |z|^2.

For a bounded plane wave of velocity frequency eta, the difference of
receiving values is at most min(2,C_K|eta||z|^2). Its integral against
|z|^(-1-sigma) is at most C_K|eta|^(sigma/2). The complement |z|>c_K
has finite stable intensity and costs a constant. The pole z=r is
within that finite-intensity region and is a single null mark.

This proves RBF2.2 for arbitrary Borel mark dependence. It never
subtracts two nearby values of Gamma, which would require unavailable
mark regularity. The difference integral is absolutely convergent.

If one instead expresses the exact operator using its NONLINEAR
receiving increment, RCG2's asymmetric-to-symmetric cutoff difference
is O(epsilon^(2-sigma)). Therefore its usual reciprocal PV is equal
to the original-paired value. The coordinate-induced non-even drift
is consequently included in the plane symbol. Setting that drift
to zero would be a different process; RBF does not do so.

## ARG3. Kinetic normalization and the Fourier forcing

A normalized reciprocal velocity plane wave is
g(r)=exp(i eta(r-r0)/ell). It has norm one and Lipschitz constant
|eta|/ell. Multiplying the physical-clock generator by ell^sigma
therefore gives

    |B_ell exp(i eta r')|
       <=C_K[ell^sigma+ell^(sigma/2)|eta|^(sigma/2)].

A spatial plane factor has modulus one and is unchanged at velocity
jumps. No spatial-frequency term is missing from this estimate.
The same calculation holds after a principal-mark truncation, because
it uses only the uniform bound on the principal row.

With an actual target continuation after exit, the remainder is zero
there. LFC then applies with tau=sigma/2 and epsilon of order
ell^(sigma/2). The principal Fourier operator is the SAME deterministic
operator under both laws. Its per-mark variation is <=epsilon_class<a0,
so its inverse bound is (1-epsilon_class/a0)^(-1). The free damping
pays the moving velocity frequency by

    int P0 |eta_u|^(sigma/2)du
       <=sqrt(T int P0 |eta_u|^sigma du)
       <=sqrt(T/(a0 c_sigma)).

This reconstructs RBF3.3 uniformly over all Fourier frequencies.
The actual reciprocal overshoot need not have a first moment; bounded
exponentials and the exact kinetic cancellation are sufficient.

## ARG4. The composed receiving test near original velocity zero

The reciprocal plane wave composed with original velocity is bounded
but oscillatory at v=0. It can be approximated by smooth bounded
functions equal to it for |v|>=1/N and changed only inside |v|<1/N.
For example use a smooth convex cutoff between a constant on
|v|<=1/(2N) and the exact plane wave outside |v|>=1/N. The norms
remain at most one, and the tests agree with all needed local
derivatives on the live departure cone for large N.

For v in that cone and N large, a receiving velocity v+w with
|v+w|<1/N requires |w|>=v_-/2. The original bounded stable density
therefore gives the uniform rate bound

    int_(|v+w|<1/N) K(t,x,v,v+w)dw <= C_K/N.          (ARG4.1)

The generator difference of the bounded approximating tests is thus
O(1/N). The cone-exit jump hits v=0 with probability zero, since this
single receiving mark has zero compensator mass. If the process exits
continuously at a cone boundary, that boundary remains positive and
causes no reciprocal singularity. Accordingly the exit values converge
almost surely and boundedly. Stopped Dynkin passes to the exact
composed test, INCLUDING the actual exit value.

No global smoothness at v=0 and no deletion of a large receiving jump
is used. After exit the independently supplied target continuation
starts from the finite actual reciprocal overshoot; it may have either
sign, which is allowed by the whole-space target law.

## ARG5. Exact scope of the resulting comparison

Fourier inversion yields the fixed-smooth-test comparison of RBF3.4.
ALF5 separately reconstructs that the image of a fixed original test
under the planar map has uniformly bounded Fourier L1 norm: its y'
derivative is ell partial_u-v0 partial_y, and its support is uniformly
compact. Thus the ell-dependent test image is admissible in the inner
limit.

Nothing in these calculations supplies a density at fixed ell or a
total-variation comparison. The eventual local L2 estimate must use
ell_j->0 for fixed tests and the uniform BCS reference L2 bound, in
the order specified in RBF. The full target still lacks the supplied
Fourier class and is not addressed by this scoped audit alone.
