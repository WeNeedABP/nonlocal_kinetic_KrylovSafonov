# A total-variation translation modulus for time-erased actual occupations

Date: 2026-10-30. Author: /root/fixed_cutoff, developing /root's
bounded-primitive/velocity-cutoff proposal.
Status: complete norm estimate; author reconstructed; independent audit
requested. It concerns one-dimensional spatial projections after erasing
physical time, not the joint dt dx occupation.

## BWT1. Actual law, weights, and statement

Let (X,V) be an existing conservative kinetic law on [0,T], in any
dimension d, with X'=V, no continuous velocity martingale, zero
symmetric-truncation drift, and an arbitrary predictable increment-even
jump multiplier k_t(w) in [lambda,Lambda] at order 0<sigma<2. No
initial phase moment or Markov property is assumed.

Fix a deterministic unit vector e and any real c. Put

    Y_t=e.X_t-c t,       U_t=e.V_t-c.

Let a be a deterministic real or complex BV function on [0,T], extended
by zero outside this interval. Its variation includes the two endpoint
jumps. Write

    A(a)=||a||_(L1(0,T))+|Da|(R).

Let b be a fixed bounded C2 scalar velocity test with bounded first and
second derivatives; b=1 is allowed. Define a finite complex measure on R

    m_(a,H,b)(E)=E[H integral_0^T a(t)b(V_t)1_E(Y_t)dt],
                                                               (BWT1.1)

where H is ANY F_T-measurable variable with |H|<=1. In particular H
may select a full future-path event. No changed compensator is asserted
under that selection.

Choose a structural PTC exponent

    0<theta<min(1,sigma),
    sup_z P(|e.V_t-z|<=r)<=C min(1,r^theta t^(-theta/sigma)),
                    0<t<=T, 0<r<=1.                 (BWT1.2)

Such a choice is obtained by decreasing the positive exponent in PTC.
Put

    epsilon=theta/(theta+1+sigma)>0.

Then m has an L1 density and, uniformly in e,c and the actual row,

    ||translation_z m-m||_TV
          <=C_T ||b||_(C_b^2) A(a) |z|^epsilon,
                    0<|z|<=1.                      (BWT1.3)

Also, for Borel E subset R with |E|<=1,

    |m|(E)<=C_T ||b||_(C_b^2) A(a) |E|^epsilon.       (BWT1.4)

Thus its density has a uniform weak-L^(1+theta/(1+sigma)) bound,
and belongs to the translation-definition Besov class
B^epsilon_(1,infinity). On a positive time buffer one can instead
use the unreduced PTC exponent; the reduction theta<sigma above
pays the initial layer and removes the need for that buffer.

There is a second weight version. Replace H in (BWT1.1) by an adapted
cadlag finite-variation process B_t with |B_t|<=1 and
E TV_[0,T](B)<=C_B. Then (BWT1.3)--(BWT1.4) hold with their right side
multiplied by 1+C_B. This includes the geometric receiver weights W_t
and 1-W_t, whose pathwise variation is at most one.

## BWT2. The off-slab current and its small approximation error

Choose one smooth even cutoff chi, zero on [-1,1], one outside [-2,2],
and between zero and one. For 0<r<=1 define

    psi_r(u)=chi(u/r)/u,
    f_r(v)=b(v)psi_r(e.v-c),

with the smooth value zero near u=0. Then

    (e.v-c)f_r(v)=b(v)chi((e.v-c)/r),
    ||f_r||_infinity<=C||b||_(C_b^2)r^(-1),
    ||D^2 f_r||_infinity<=C||b||_(C_b^2)r^(-3).

The actual even generator and squared jump increment satisfy

    |L_t f_r(v)|<=C||b||_(C_b^2)r^(-1-sigma),
    int |f_r(v+w)-f_r(v)|^2 k_t(w)nu(dw)
                  <=C||b||_(C_b^2)^2 r^(-2-sigma).  (BWT2.1)

For the first bound split the centered second difference at |w|=r.
For the second use the first-derivative bound C r^(-2) below r and
the supremum C r^(-1) above r. The powers are respectively
r^(-3)r^(2-sigma) and r^(-2)r^(-sigma), and
r^(-4)r^(2-sigma) and r^(-2)r^(-sigma). All constants are uniform in
the shift c and projection e. No derivative of k is taken.

Let M_t=E[H|F_t]. Define the off-slab current measure

    j_r(E)=E integral_0^T a(t)M_t b(V_t)
                     chi(U_t/r)1_E(Y_t)dt.          (BWT2.2)

Since Y_t,V_t are adapted, m is unchanged when H is replaced by M_t
inside the time integral. Moreover |M_t|<=1. Thus

    ||m-j_r||_TV
       <=||b||_infinity int_0^T |a(t)|P(|U_t|<=2r)dt
       <=C_T ||b||_(C_b^2) A(a) r^theta.             (BWT2.3)

For the last inequality, use ||a||_infinity<=|Da|(R) and
int_0^T t^(-theta/sigma)dt<infinity. This explicitly pays a possibly
atomic initial velocity law. On [t_0,T], the simpler bound by
C_(t_0,T)||a||_1 r^theta suffices.

## BWT3. The future weight has a paid original-law cross term

Use the exact Hilbert projection from MWP2: there is a predictable
integrand H_t(w) for the actual compensated velocity jumps such that

    E integral_0^T int |H_t(w)|^2 k_t(w)nu(dw)dt
                    <=E|H-EH|^2<=1.                (BWT3.1)

This is the orthogonal projection of the terminal martingale increment;
it is not a representation theorem for the whole filtration. For a
bounded smooth velocity/spatial test, its expected product with M has
exactly the cross compensator involving H_t(w) times that test's jump.
Continuous martingale randomness in M contributes no extra cross term
because the test has no continuous martingale part.

First let a be smooth and compactly supported in (0,T), and test the
product with f_r(V_t)phi(Y_t), where phi is compactly supported C1.
Since Y is continuous, the transport derivative is exactly

    U_t f_r(V_t)phi'(Y_t)
          =b(V_t)chi(U_t/r)phi'(Y_t),

which is bounded even when V has no first moment. The weak product
identity gives

    int phi' dj_r
       =-E integral_0^T M_t phi(Y_t)
                     [a'(t)f_r(V_t)+a(t)L_t f_r(V_t)]dt
        -E integral_0^T a(t)phi(Y_t)
             int H_t(w)[f_r(V_(t-)+w)-f_r(V_(t-))]
                                      k_t(w)nu(dw)dt.          (BWT3.2)

These right sides are finite complex measures in Y. Their total
variations, using (BWT2.1), are at most

    C||b||_(C_b^2)[r^(-1)||a'||_1
                 +r^(-1-sigma)||a||_1
                 +r^(-1-sigma/2)||a||_2].           (BWT3.3)

For the final term apply Cauchy--Schwarz in the FULL actual jump
measure and time, then (BWT3.1). This pays an arbitrary future H on
the original law; it does not condition the generator on H.

Since a is zero-extended BV, ||a||_infinity<=|Da|(R), and therefore
||a||_2<=C A(a). With r<=1, (BWT3.3) gives

    |D j_r|(R)<=C||b||_(C_b^2) A(a)r^(-1-sigma).     (BWT3.4)

General BV a follows by L1 approximation with smooth interior time
weights of uniformly bounded zero-extension variation. The original
measure and j_r converge in TV for fixed r. The derivative estimate
passes distributionally and by lower semicontinuity. This also
accounts for endpoint values without assuming away deterministic
time atoms of an unrelated martingale in the filtration.

## BWT4. From a current measure to a density and translations

A finite complex measure on R whose distributional derivative is a
finite measure has a BV L1 density. For completeness, mollify j_r.
Its L1 norm is bounded by ||j_r||_TV and its derivative L1 norm by
|D j_r|(R). Local BV compactness gives a density representing the
weak measure limit; the global L1 and variation bounds pass by
lower semicontinuity. Apply the argument to real and imaginary parts.

Consequently j_r satisfies

    ||translation_z j_r-j_r||_TV
          <=|z||D j_r|(R),
    ||dj_r/dx||_infinity<=C|D j_r|(R).              (BWT4.1)

The latter follows because an L1 BV function has zero limits along
sequences at infinity, and its oscillation is bounded by its total
variation. From (BWT2.3), j_r converges to m in TV as r decreases to
zero, so m too has an L1 density. Combining the two estimates gives

    ||translation_z m-m||_TV
      <=C_T||b||_(C_b^2)A(a)
                  [r^theta+|z|r^(-1-sigma)].        (BWT4.2)

Choose r=|z|^(1/(theta+1+sigma)). This proves (BWT1.3).

For any Borel E, use (BWT2.3) and the L-infinity bound in (BWT4.1):

    |m|(E)<=C_T||b||_(C_b^2)A(a)
                  [r^theta+|E|r^(-1-sigma)].        (BWT4.3)

The same optimization proves (BWT1.4). Standard level-set testing of
the latter bound yields weak-L^p with
p=1/(1-epsilon)=1+theta/(1+sigma); no strong endpoint Lp is claimed.

## BWT5. Adapted finite-variation weights and the geometric source

For an adapted FV weight B_t, use the ordinary product formula with
a(t)B_t f_r(V_t)phi(Y_t). The extra weight variation, including its
jump cross with f_r, is exactly f_r evaluated after the corresponding
physical jump times Delta B. Its expected total variation is bounded
by

    C||b||_(C_b^2)r^(-1)||a||_infinity E TV(B).

The continuous part has the same bound. The main collision and
transport terms are unchanged with B in place of M, and |B|<=1
still pays the resonant approximation by PTC. This proves the FV
version stated in BWT1. It needs no martingale representation for B.

Take B=W or 1-W from GRS, and b=h for its smooth bounded velocity
weight or b=1 for its actual population. Their expected variations
are at most one. Thus the time-erased original, weighted, positive-
source, and source-prior spatial measures have the uniform translation
modulus above, with any fixed BV physical-time envelope. The estimate
has no growing count cap and no terminal-event conditioning error.

Uniform masses and these translation bounds give local L1 compactness
of the resulting one-dimensional densities. If the family is spatially
tight, they give global L1 compactness. No tightness is inferred from
an arbitrary initial law without the corresponding initial tightness
premise; the sharp families supply their own compact containment.

Normalizing an age-at-most-epsilon population by 1/epsilon is a different
operation. Its variation/source constants may grow like 1/epsilon.
This theorem does not assert uniform compactness for those normalized
recent-birth densities as epsilon decreases to zero.

## BWT6. Inheritance, Fourier consequences, and exact scope

The following exact sources were checked before claiming the norm gain.

- PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
- GFD, `../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md`,
  blob `efcc403996c11ec64ed7254e4ba93ea088fe686f`.
- MWP, `../2026-10-29-window/trace_martingale_weighted_packet_energy.md`,
  blob `243e24d2ecc429604d9060bf42de09c87aa242f2`.
- PGB, `../2026-10-29-window/trace_actual_focal_packet_gram_budget.md`,
  blob `d03ddbfbb973168b3098cf975434200fb04d8062`.
- TPD, `../../time_erased_projection_density_20261027a.md`,
  blob `2f18035b5d5d50bea2a50e4a7326f9326bd9c693`.

GFD already proves the same off-resonance Fourier exponent, uniform in
the temporal frequency, for initial-event weights and fixed smooth
time/velocity tests. It uses the centered denominator appearing here.
LDB/LDN and the packet estimates supply different inherited information;
none is replaced by a false novelty claim for individual Fourier decay.
TPD already proves time-erased scalar-projection density bounds under
its bounded-initial/stopped-velocity hypotheses.

The new assertion here is the total-variation translation/Besov norm
estimate, with arbitrary initial law, BV time weights, full future
bounded path weights through MWP's paid cross term, and the adapted
FV-weighted GRS source/populations. In d>1 it concerns scalar projections,
not a full d-dimensional spatial density.

Uniformity in c recovers the GFD type pointwise spacetime Fourier
bound by taking c=-tau/|xi| and e=xi/|xi|. For the new terminal bounded
weight version it also gives, by choosing the bounded complex sign of
the resulting path integral,

    E |integral_0^T a(t)b(V_t)
                     exp(i[tau t+xi.X_t])dt|
       <=C_T ||b||_(C_b^2)A(a)|xi|^(-epsilon),       (BWT6.1)

for |xi|>=1, uniformly in tau. This is an L1 path-oscillation statement;
MWP's independently proved L2 packet rate has its own stronger squared-
norm exponent and is not relabeled as this result.

Finally, time-erased projection densities and translation bounds do
not imply absolute continuity of the joint physical spacetime measure.
Nor do they retain a decoder after its observation time is erased.
Those distinctions, and the recent-birth normalization noted in BWT5,
remain necessary in any application to the exact target.
