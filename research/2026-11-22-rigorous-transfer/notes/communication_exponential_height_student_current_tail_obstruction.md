# Exponential height weights: exact log current and the Student tail limit

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **EST35**.
Status: **proved diagnostic for the pointwise relative-kernel route;
independent audit requested**.

The fixed-beta weights exp(-beta F_i) have a favorable relative source
potential and a useful native fine-height gap. They cannot simply be
assigned the original even stable row. A full-phase Student observer
does make the scalar logarithmic current integrable over every mark.
This note computes the associated constants and shows why a proof that
uses only its pointwise relative-copy bound cannot beat its own
observation tails. It does not rule out a stronger weighted current.

## 1. Keep the exact weighted operator

Let an actual live population have original even row q in [lambda,Lambda]
and a complete nonnegative original height F satisfying

    A_q F=YF+L_q F<=C0.

Fix beta>0, independent of the native alpha, and put g=exp(-beta F).
The exact positive remainder gives

    A_q g/g
      =-beta A_q F+
          int q(w)[exp(-beta Delta_w F)-1+beta Delta_w F]nu(dw)
      >=-beta C0.                                    (E1)

At finite classical stages the combined full-tail expression is read
with the original receiving conventions. Nonnegativity of F and its
declared sub-stable growth make the negative linear height part
integrable; no separate divergent first increment is used at the origin.

The weighted weak equation for g mu can alternatively be written with
the Doob row

    q^g(z,w)=q(z,w)g(z+w)/g(z).                      (E2)

This row is generally NOT even and has no structural positive lower
bound, despite q being even and g positive. E1 is a favorable potential
term, but it does not restore the missing hypotheses of a current
estimate for E2. A homogeneous entropy charges the negative potential
relatively, by beta C0 times that entropy, rather than by an arbitrary
total-variation error.

For sigma>=1, E2 is read in the original principal-value convention.
Writing it with the usual small-mark subtraction also introduces its
actual drift int_(|w|<=1) w q(z,w)[g(z+w)/g(z)-1]nu(dw), which is
finite at a fixed classical source. That drift is not declared zero.

For the direct product current let k_z(y)>0 be one observation kernel,
r=k_(z+w)(y)/k_z(y), and y_F=beta(F(z+w)-F(z)). After subtracting the
sender linear height tangent that cancels with beta A_q F, the exact
one-mark scalar factor is

    g(z)k_z(y)[r exp(-y_F)-1+y_F].                   (E3)

For every real y_F and r>0,

    r exp(-y_F)-1+y_F>=log r,                       (E4)

with equality at y_F=log r. This is an algebraic lower bound, not a
choice of an output-dependent receiver field. Spending the entire
convex height remainder in E4 leaves only the logarithm of the kernel
ratio. For a Gaussian its paired value is a negative quadratic with no
remaining Fisher reserve; the full stable integral of that quadratic
also diverges at infinity. This motivates the Student test below.

## 2. Full stable logarithmic current for an elliptic Student kernel

In n=2d phase dimensions take m>d and

    k_Gamma(z)=c_(m,n) det(Gamma)^(-1/2)
                              (1+z^T Gamma^(-1)z)^(-m). (E5)

For a rank-d jump injection J set

    ||Gamma^(-1/2)J||<=kappa.

At whitened centre xi, write a=Gamma^(-1/2)Jw and S=1+|xi|^2.
The paired logarithmic ratio is

    -(m/2)log{[(S+|a|^2)^2-4(xi.a)^2]/S^2}
                   >=-m log(1+|a|^2)
                   >=-m log(1+kappa^2|w|^2).        (E6)

The bound includes every outer receiver. For any source-even row
q<=Lambda it gives

    L_q log k_Gamma >=-m Lambda C_(d,sigma) kappa^sigma,
    C_(d,sigma)=|S^(d-1)|pi/[sigma sin(pi sigma/2)].   (E7)

Indeed radial integration by parts gives

    int_0^infinity log(1+r^2)r^(-1-sigma)dr
                       =pi/[sigma sin(pi sigma/2)].

When the paired log ratio is positive, discarding it is favorable;
when negative, E6 and the upper row bound apply. Thus E7 does not
silently replace a signed q-weighted integral by an unsigned one.

## 3. Exact relative-copy constant for the kinetic Gramian

Use the SAME kinetic clock as SGF35, exact
**144ecb4610425a0fbb61dff2f32cc7a01dec2863**, audited at
**0e44cf6d3d957e174705eb826e3dc5e178808239**:

    tau=T-t, a0=2/sigma-1,
    J_t=(-t Id,Id)^T,
    Gamma_T(t)=2theta int_t^T (T-u)^a0 J_u J_u^Tdu.

Its exact inverse gives

    J_t^T Gamma^(-1)J_t=kappa^2 Id,
    kappa^2=(a0+2)theta^(-1)tau^(-2/sigma).           (E8)

Keep a free-coordinate centre fixed while differentiating the kernel.
With xi=Gamma^(-1/2)z and P the rank-d orthogonal projection onto
the whitened jump subspace, one obtains

    partial_t log k_Gamma(z)
      =theta tau^a0 kappa^2
                    [d-2m |P xi|^2/(1+|xi|^2)].     (E9)

Consequently its EXACT global lower bound is

    partial_t log k_Gamma >=-C_copy/tau,
    C_copy=(a0+2)(2m-d).                             (E10)

The infimum is approached along large whitened vectors in the jump
subspace. The factor two in E10 comes from Gamma'=-2theta tau^a0 JJ^T;
it cannot be dropped. The positive normalization contribution is
d(a0+2)/tau, consistent with det Gamma proportional to
tau^(2d(a0+2)).

Combining only E4, E7 and E10, a degree-one entropy with positive first
variations can have at best the displayed lower differential bound

    dE/dt>=-[C_copy+C_row]/tau *E-beta C0 E,
    C_row=m Lambda C_(d,sigma)
                         [(a0+2)/theta]^(sigma/2).  (E11)

Here E11 states the outcome of this PARTICULAR pointwise strategy;
it does not assert that all other weighted terms of an application
have already been justified. Taking theta large reduces C_row but
does not change C_copy.

## 4. The observer alone has a slower two-atom tail

Consider two distinct unit source atoms with equal positive own weights.
After whitening E5, their Brier overlap depends only on their separation
D. If p_m(z)=c(1+|z|^2)^(-m), then

    B(D)=int p_m(z)p_m(z-De)/[p_m(z)+p_m(z-De)]dz
                         asymp D^(n-2m),   D->infinity. (E12)

This follows by z=D y and dominated convergence. The limiting integrand
is the positive harmonic mean of |y|^(-2m) and |y-e|^(-2m); it is
integrable near both centres because the other term is finite, and at
infinity because 2m>n. Equivalently B lies between one half and one
times the overlap integral of the two minimum densities.

Take a fixed free-coordinate source separation in the terminal velocity
direction J_T e. Its squared whitened length is a fixed positive
multiple of theta^(-1)tau^(-2/sigma). Therefore

    B_T(t) asymp tau^eta_tail,
    eta_tail=(2m-2d)/sigma.                           (E13)

Both atoms may have their OWN original height zero. Their weights
exp(-beta F_i) then equal one for every beta. Making the opposite
height arbitrarily large does not remove either atom's polynomial
observation tail. This is an observer diagnostic, not a claim that
these atoms form an actual source-valid kinetic PDE solution.

Already the copy constant exceeds this tail exponent:

    C_copy-eta_tail
      =(2m-d)+(2m)/sigma>0.                          (E14)

The negative stable log-row term adds C_row>=0. Thus no choice of beta
can make the true fine observation overlap decay faster than the
integrating-factor exponent obtained from E11 for this Student family.
The native opposite-height product may be exponentially small in
1/alpha at the SAME phase, but the polynomial observer mixes distinct
own-low source phases before that product can be used.

## 5. A general pointwise relative-copy limitation

There is a short family-independent version of this diagnosis. Suppose
positive kernels K_tau satisfy, at every fixed source and output,

    -partial_tau log K_tau >=-C/tau,
                         0<tau<=tau0.               (E15)

Integrating gives the literal kernel minorant

    K_tau >=(tau/tau0)^C K_tau0.                    (E16)

Any coordinatewise increasing degree-one overlap of two source measures
therefore obeys the same minorant. In particular a nonzero coarse
overlap produces an observation-tail floor of order tau^C. If the
source measures vary but retain positive mass in one common compact
set, assume additionally a UNIFORM positive coarse-kernel minorant on
the relevant source/output compact sets (for example, continuity plus
strict positivity there). This gives a uniform version of the floor
by the same compact minorization argument as SGC35. Pointwise
positivity alone for an arbitrary kernel would not suffice.

Thus a proof based only on a pointwise relative-copy bound cannot also
claim an observation-tail estimate o(tau^C) for two nonvanishing
separated source populations. More optimized anisotropic polynomial
families may improve E10, but their own E16 must still be respected.
Adding a further negative log-row cost cannot create the strict
fine/coarse exponent gap that this bound lacks.

The conclusion is limited: the exact weighted source E1 remains useful,
and an integrated current exploiting the actual receiver field, a
positive derivative reserve, or a correlated observation may do better
than E4 plus E15. This note rules out only the proposed closure that
discards all such structure and tries to beat polynomial tails by
increasing beta.

Scope clarification after independent review: predecessor
**09109b92a78b3531658cddeabf4fef1b1a4cef4e** is preserved at
`communication_est_predecessor_09109b92.md`. Section 5 now explicitly
requires a uniform coarse compact minorant for its varying-source
corollary. The fixed-source identity and all Student formulas are unchanged.
