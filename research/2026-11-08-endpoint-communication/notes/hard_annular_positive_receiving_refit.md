# An exact constant core with positive annular receiving jumps

Date: 2026-11-09 UTC. Author: /root. Abbreviation: HAR.
Status: **constructive full-action receiving lemma; independent audit
requested.** The receiving structural box is enlarged. No replacement
physical law, common colored row, or target solution is asserted.

This strengthens LAR's finite-rate receiving representation: the new
nonconstant part has a HARD inner cutoff. Thus the full receiving row
is exactly constant on a ball of marks. MCG's obstruction requires the
original, unchanged structural box and is not contradicted.

## 1. A one-dimensional annular inverse with a positive leading mass

Fix once and for all an even nonnegative smooth probability density J
with compact support in {1<|r|<2}, positive on some open interval.
Let jhat(xi)=int exp(-i xi r)J(r)dr and

    mu_2=int r^2 J(r)dr,             c_J=2/mu_2>0.

The real Fourier multiplier

    khat(xi)=xi^2 jhat(xi)/(1-jhat(xi))                 (HAR1)

has its removable value c_J at zero. Its inverse Fourier transform K
is real, even, and has an exponential absolute bound

    |K(r)|<=C exp(-c|r|),             int K(r)dr=c_J.   (HAR2)

K itself need NOT be nonnegative. Positivity will be proved for the
actual receiving rate below, not inferred for this intermediate kernel.

Here is a direct justification of HAR2. For real xi!=0, |jhat(xi)|<1:
equality in the triangle inequality for its probability integral would
require exp(-i xi r) to be constant on an open interval. At zero,
1-jhat(xi)=mu_2 xi^2/2+O(xi^4), giving the removable value in HAR1.
The entire function jhat extends to a horizontal complex strip and,
on each bounded imaginary substrip, decays faster than every inverse
power of the real part. This follows by repeated integration by parts
against the compactly supported smooth density e^(eta r)J(r).

Choose a small disk about zero where the only zero of 1-jhat is its
double zero at zero. On a large compact real interval outside that
disk there are no zeros; compactness gives a narrow zero-free strip.
For sufficiently large real part, uniform decay gives |jhat|<1/2 in
the same strip. These three regions give a horizontal strip in which
HAR1 is analytic, after removal at zero, and decreases faster than
every inverse power along horizontal lines. Fourier inversion and
shifting the contour up or down by a fixed smaller strip width give
HAR2. The vertical contour edges vanish by that uniform decay.
The same argument applies to derivatives. In particular K is integrable
with an exponential weight. Its integral is khat(0)=c_J.

For R>0 define

    J_R(r)=R^(-1)J(r/R),       K_R(r)=R^(-3)K(r/R).

For a positive C2 function a on the real line, define

    Q_R[a]=-a''+K_R*a.                                 (HAR3)

Whenever the displayed convolutions and derivatives are integrable,
Fourier multiplication gives the exact distributional identity

    J_R*Q_R[a]-Q_R[a]=a''.                             (HAR4)

Indeed the multiplier of Q_R is

    xi^2+R^(-2)khat(R xi)
                   =xi^2/(1-jhat(R xi)),

so multiplication by jhat(R xi)-1 gives -xi^2. Both sides of HAR4
are integrable in the applications below; the distributional identity
therefore identifies their ordinary densities as well.

## 2. Positivity for slowly varying positive amplitudes

Suppose, for fixed constants C_0,C_1,

    |a''(v)|<=C_0 H^(-2)a(v),
    a(v+r)<=exp(C_1|r|/H)a(v),                         (HAR5)

and a is integrable. The second condition follows, for example, from
|a'|<=C_1 a/H. By evenness of K_R,

    K_R*a-c_J R^(-2)a
       =(1/2)int K_R(r)[a(v+r)+a(v-r)-2a(v)]dr.

Taylor's integral remainder and HAR5 imply

    |a(v+r)+a(v-r)-2a(v)|
                 <=C_0 H^(-2) r^2 exp(C_1|r|/H)a(v).

For R/H sufficiently small, the exponential moment in HAR2 therefore
gives

    |Q_R[a]-c_J R^(-2)a|<=C H^(-2)a.                  (HAR6)

The constant is independent of R,H,a in the stated class. Notice that
evenness cancels the first-order error; no sign of K was used.
Choose R/H<=epsilon_0 so that C(R/H)^2<=c_J/2. Then

    (c_J/2)R^(-2)a <= Q_R[a]
                              <=(3c_J/2)R^(-2)a.       (HAR7)

Thus Q_R is an actual positive finite receiving rate. Since a'' is
integrable and K_R is integrable, all convolutions are well defined.
Integration gives int Q_R=c_J R^(-2)int a; the derivative term has
zero integral, justified by the stated relative derivative bounds and
integrability, or by distributional cutoffs.

## 3. Apply the inverse to the exact all-dimensional core tensor

Use the exact setup of LAR, frozen source
`positive_laplace_angular_receiving_refit.md`,
Git blob `172a5475a8568ade81dfd2e820f3d086007c6761`.
For clarity, the essential inputs are restated here. An actual tagged
population rho_i and its entire even jump multiplier k_i in [lambda,Lambda]
are copied by the SAME positive velocity observation p_H. The observation
has relative derivatives through order two bounded by C H^(-j), and
bounded shifts of size H are comparable. Student observations in LAR
and the Bessel observations in BYR satisfy these requirements. Other
joint observation variables are retained throughout.

Let P_i=rho_i*_v p_H and fix 0<a_0<lambda. After a further common
observation, if any, the same notation denotes the resulting copied
populations and actions. LAR's exact segment formula gives

    F_i=a_0 L_nu P_i+div_v div_v A_i+F_i^out,           (HAR8)

where F_i is the full original colored collision distribution,
F_i^out is the complete action of the copied marks |w|>R, and

    A_i approximately R^(2-sigma) P_i Id,
    |D_v^j A_i|<=C H^(-j)R^(2-sigma)P_i, j<=2.         (HAR9)

The tensor is made from k_i-a_0 on |w|<=R, using the exact symmetric
second-difference segment weights. No old population is substituted
for a receiving population and no tail is discarded.

The explicit positive angular amplitude is

    a_i(z,e)=d/|S^(d-1)| (det A_i)^(-1/2)
                         (e^T A_i^(-1)e)^(-(d+2)/2),
    int_S a_i(z,e) e tensor e dS(e)=A_i(z).            (HAR10)

It is even in e. The uniform condition number and HAR9 give

    a_i approximately R^(2-sigma)P_i,
    |D_v^j a_i|<=C H^(-j)a_i, j=1,2.                  (HAR11)

For each e, apply HAR3 along the e direction:

    Q_i(z,e)=-D_e^2 a_i(z,e)
                    +int K_R(r)a_i(z-(0,re),e)dr.      (HAR12)

The constants in HAR5 are uniform in e and z. For R=epsilon H with
one fixed sufficiently small epsilon>0, HAR7 gives

    Q_i approximately R^(-sigma)P_i,      Q_i>=0.      (HAR13)

This remains even in e. If a color is absent on an unchanged spatial
fiber, all its amplitudes are zero there. Otherwise the positive
observation makes its velocity density positive; the construction can
be made after disintegration over that common spatial marginal.

Define an actual Lebesgue jump density at a receiving phase z by

    j_i(z,w)=2 Q_i(z,w/|w|)J_R(|w|)|w|^(1-d), w!=0.    (HAR14)

Its support is R<|w|<2R. The factor two is necessary: integrating
over the whole sphere counts both signs of the one-dimensional even
kernel. Polar coordinates and e-evenness give, for every test phi,

    int j_i(z,w)[phi(z+(0,w))-phi(z)]dw
      =int_S Q_i(z,e)int_R J_R(r)
                              [phi(z+(0,re))-phi(z)]dr dS(e).

Consequently the FORWARD action of j_i is

    int_S [J_R*_e Q_i-Q_i]dS(e)
       =int_S D_e^2 a_i dS(e)=div_v div_v A_i.         (HAR15)

This is an exact full colored distributional identity. Positivity is
proved for j_i itself by HAR13, and its rate is finite.

## 4. Exact constant inner row in an enlarged structural box

Let bar k_i be the conditional copied multiplier of the original
complete row, as in LAR; lambda<=bar k_i<=Lambda. Define

    k_i^rec(z,w)=a_0+(bar k_i(z,w)-a_0)1_(|w|>R)
                              +j_i(z,w)/[P_i(z)nu(w)]. (HAR16)

Then its forward action on P_i is exactly F_i. Moreover

    k_i^rec(z,w)=a_0                     for 0<|w|<=R,
    a_0<=k_i^rec(z,w)<=C_*,             for all w!=0,  (HAR17)

up to irrelevant choices on zero-mass fibers and annular boundaries.
C_* depends only on the original structural constants and the fixed
observation/annular-kernel choices. It is independent of H and R when
R/H is the selected fixed small epsilon.

To verify the upper bound on the additional term, on its annulus
HAR13--14 give

    j_i/P_i <= C R^(-sigma-1)|w|^(1-d).

Dividing by nu(w)=|w|^(-d-sigma) gives
C R^(-sigma-1)|w|^(1+sigma)<=C. Outside the annulus this term is
zero. The total nonconstant rate and its relative quadratic action are
bounded by C R^(-sigma); the outer full stable tail has the same rate.
The row is increment-even because all three terms in HAR16 are even.

Thus the exact represented action admits a genuinely CONSTANT
inner stable core with a hard mark cutoff, once the receiving box is
enlarged. In particular a phase-dependent coefficient on arbitrarily
small marks is not intrinsically required by the copied full action.

## 5. What this does and does not remove

MCG, frozen `matched_gaussian_copy_constant_core_feasibility_guard.md`,
`1ff7af8174a4b6f4a0dac77789d7b38c1969324b`, forbids this constant-core
repair only when the representative must remain in the SAME original
box. HAR pays for it by the structural enlargement in HAR17. It neither
weakens that result nor changes its assumptions silently.

The representation is separate for each color. A common receiving row
for all colors is not proved. The original physical law remains the one
which produced rho_i; its spatial transport commutator is still present.
In particular the receiving action must not be substituted for a
physical kinetic path in an overlap or Girsanov argument.

For information estimates the same elementary receiving calculation as
LAR still gives only

    T_k<=C R^(-sigma)r_P
                    -(a_0-A)int P int(Delta_w b)^2nu(dw),

when the additive reference core satisfies A<a_0. At a critical
observation scale R proportional to tau^(1/sigma), the positive rate
is C/tau. The hard cutoff by itself does not make that clock integrable.
BYR may pay the separate mixed transport and scale terms, but this
remaining original collision obligation is unchanged.

The useful new interface is exact feasibility of a constant inner core
with positive annular remainder. Any future full-action quotient or
collision comparison may use it only with the enlarged box, distinct
colored rows, complete outer action and retained native physical law.

