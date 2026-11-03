# Local dyadic additive smoothing improves the quadratic-reference Holder exponent

Date: 3 November 2026. Author: /root.
Status: complete proper-class strengthening; independent audit requested.

QHT's exact full-row comparison already proves Holder regularity under
its EXTRA uniform quadratic additive-reference budget. This note improves
the exponent by a local dyadic semigroup argument. The spatial cutoff
error is paid with a weighted derivative tail of the SAME additive kernel;
no whole-space equation or unpriced off-diagonal estimate is assumed.

## QHD1. Strengthened conclusion and an abstract local input

Under exactly QHT1's coefficient hypothesis and classical convention,
the conclusion QHT3 holds with the larger exponent

    alpha_* = sigma/[2(1+sigma)],                    (QHD1)

and the same type of constant C(d,sigma,lambda,Lambda)(1+sqrt(B)).
The equal-time intermediate exponents are

    beta_v=sigma/2,      beta_x=sigma/[2(1+sigma)].  (QHD2)

Both lie strictly below one because 0<sigma<2. No optimality claim
is made, and the added budget B remains absent from the full target.

More generally, suppose a bounded local function u has one globally
bounded phase extension G(t,.) agreeing with u on a larger fixed
interior, and the SAME time-dependent additive evolution R satisfies

    |u(t,z)-R_(t,h)G(t-h,.)(z)| <= A h^delta,
                       0<delta<=1/2,                (QHD3)

uniformly on that larger interior for all sufficiently small h and
the required slightly enlarged time interval. Assume |G|<=M<=A.
Then the local conclusion has exponents

    beta_v=delta sigma,
    beta_x=delta sigma/(1+sigma),                   (QHD4)

and full Euclidean exponent beta_x, with constant C_delta A.
The proof below establishes this local smoothing principle. For QHT,
take delta=1/2 and A=C(1+sqrt(B))(M+H), using its exact approximation.

## QHD2. The weighted derivative estimate that pays localization

Let p_(t,h) be the normalized full-phase additive endpoint density,
with velocity scale h^(1/sigma) and position scale h^(1+1/sigma).
For EVERY fixed 0<p<sigma,

 integral_(R^(2d)) (1+|y|^p)|grad p_(t,h)(y)|dy <= C_p. (QHD5)

The constant is uniform over time, duration and all deterministic
measurable even reference profiles between lambda and Lambda.
Here |y| is the ordinary Euclidean norm in the normalized phase.

To verify QHD5, use QHT4's split at normalized marks |w|=1.
The small-mark density has uniform Schwartz seminorms, as proved
there from the exponential Fourier bound and all polynomially
bounded exponent derivatives. The large-mark endpoint is compound
Poisson with a uniformly bounded intensity. An endpoint mark has
form (-r w,w), r in [0,1], so its p-th moment is uniformly finite
precisely for p<sigma. The Poisson sum also has a uniform p-moment.
For p<=1 this follows by subadditivity; for p>1 use

    |sum_(j=1)^n Y_j|^p <= n^(p-1) sum_(j=1)^n |Y_j|^p

and the finite Poisson moments. No symmetry or density of the
large-mark endpoint itself is required. Finally convolution and

    1+|y+z|^p <= C_p(1+|y|^p+|z|^p)

give QHD5. This argument works with the time-dependent normalized
coefficient under the time integral. In particular it needs no
physical first velocity moment when sigma<=1.

Let U_1=B_(5/8)xB_(5/8) and U_0=B_(9/16)xB_(9/16). For a starting
phase z in U_0 and sufficiently small h, an endpoint z' outside U_1
has normalized displacement at least c h^(-1/sigma) from the
backward deterministic center (x-hv,v). The velocity gap is fixed;
the position gap is also fixed and h|v| is smaller than half its
margin. A position-only exit has the even larger normalized scale
h^(-1-1/sigma), which implies the stated weaker lower bound.

If K_(t,h)(z,z') is the additive transition density, QHD5 therefore
implies, uniformly for z in U_0,

 integral_(z' outside U_1) |grad_x K_(t,h)(z,z')|dz'
       <= C_p h^(-1-1/sigma) h^(p/sigma),

 integral_(z' outside U_1) |grad_v K_(t,h)(z,z')|dz'
       <= C_p h^(-1/sigma) h^(p/sigma).             (QHD6)

For the second line differentiate the initial-state translation:
the derivative is the terminal velocity derivative minus h times
the terminal position derivative. Both terms have exactly the
displayed velocity scaling. These are estimates of absolute
derivative tails, not probability tails substituted for derivatives.

## QHD3. Local dyadic differences have a paid derivative bound

Use QHT's fixed cutoff extension G. Its approximation proof works
unchanged for physical times in (3/8,1): the comparison horizon can
be chosen below 1/64 and remains a fixed positive distance from
time zero. All constants and true exit estimates are the same.
For the abstract principle, retain the corresponding slightly
enlarged time interior in its hypothesis.

Fix a coarse H_*=1/256 and a physical t in (7/16,1), and define

    F_h(t,z)=R_(t,h)[G(t-h,.)](z),       0<h<=H_*.

The time-dependent additive process has the exact evolution
composition property. Hence for 2h<=H_* (and also for the first
dyadic comparison after reducing H_* if necessary),

    F_h(t)-F_(2h)(t)=R_(t,h)e_h(t-h),
    e_h(s)=G(s)-R_(s,h)G(s-h).                     (QHD7)

On U_1, G=u, so QHD3 gives |e_h|<=A h^delta. Globally, the Markov
contraction and |G|<=M give |e_h|<=2M. The extension's equation
outside U_1 is irrelevant.

Choose p with delta sigma<p<sigma. Differentiate the outer additive
kernel in QHD7. On U_1 use the small local bound and the global L1
derivative estimate QHT9. On the complement use 2M and the actual
derivative tail QHD6. Thus on U_0,

    |grad_v(F_h-F_(2h))| <= C A h^(delta-1/sigma),
    |grad_x(F_h-F_(2h))| <= C A h^(delta-1-1/sigma). (QHD8)

Indeed h^(p/sigma)<=h^delta for h<=1. Separately, the two local
approximations to u give

    |F_h-F_(2h)| <= C_delta A h^delta              (QHD9)

on U_0. All derivative estimates concern the additive-smoothed
functions F_h. No derivative of u, of its cutoff, or of the local
error e_h was used to estimate these differences.

The smoothness and differentiation are justified by the L1 kernel
derivatives; a bounded Borel terminal extension is sufficient.
Measurability of the reference in physical time causes no additional
term in QHD7 because the exact evolution composition already uses
the two adjacent absolute-time intervals.

## QHD4. Summing the two phase directions separately

Put h_j=2^(-j)H_*. The local approximation makes F_(h_j) converge
uniformly to u on U_0. Therefore

    u=F_(H_*)+sum_(j>=1)[F_(h_j)-F_(h_(j-1))]      (QHD10)

locally uniformly. For either phase direction let kappa be its
kernel derivative exponent:

    kappa_v=1/sigma,       kappa_x=1+1/sigma.

QHD8--9 bound the contribution to a coordinate difference of length
r, along a segment in U_0, by

    C A min(h_j^delta, r h_j^(delta-kappa)).

Here kappa>delta: sigma<2 and delta<=1/2 ensure it for velocity,
and position is even stronger. Split the dyadic sum at h_j
comparable to r^(1/kappa). Finer terms are summed by their size
bound, giving C A r^(delta/kappa). Coarser terms are summed by
their derivative bound, a convergent geometric sum with the same
value. The coarse F_(H_*) itself has a bounded structural gradient
by QHT9, and its O(Mr) contribution is absorbed by this Holder
power. Large r are paid by 2M.

Thus on U_0 at equal physical time,

 |u(t,x,v)-u(t,x',v')|
     <= C_delta A[|x-x'|^(delta sigma/(1+sigma))
                                  +|v-v'|^(delta sigma)]. (QHD11)

The two coordinate comparisons pass through (x',v); product balls
are convex and this intermediate phase remains in U_0. Formula
QHD11 proves both exponents in QHD4.

## QHD5. Time and true local margins

For t'=t-h in the final time interior and z in
B_(1/2)xB_(1/2), use QHD3 and compare the additive endpoint payoff
G(t',Z_h) to u(t',z). The reference endpoint leaves U_0 with
probability at most C h by the fixed velocity/position margins
and the stable upper-row maximal estimate. Its contribution is
at most C M h. On the retained event G=u and QHD11 applies.

Let beta_v=delta sigma and beta_x=delta sigma/(1+sigma). Both are
less than min(1,sigma), so the actual additive moment estimates give

    E|V_h-v|^beta_v <= C h^delta,

    E|X_h-x|^beta_x
        <= C[h^beta_x+h^((1+1/sigma)beta_x)]
         = C[h^beta_x+h^delta].                     (QHD12)

The first position term retains the bounded initial ballistic
velocity. Combining these bounds with QHD3 gives

    |u(t,z)-u(t',z)| <= C_delta A h^beta_x,          (QHD13)

since beta_x<delta<=1/2 and h<=1. Larger time differences are
again bounded using 2M. Together with QHD11 this proves the full
Euclidean local Holder conclusion with exponent beta_x.

For the exact QHT solution, delta=1/2 and
A=C(1+sqrt(B))(M+H). The extension G and the original-row true exit
comparison have already been justified in QHT5. Consequently the
estimate holds on exactly the requested final cylinder, with the
explicit extra quadratic coefficient budget and the improved
exponent QHD1. No global solution or artificial boundary value has
been used.

## QHD6. What this does and does not change

The original QHT exponent remains valid; QHD strengthens it using
a further proved local analytic estimate. The uniform action
hypothesis has not weakened. The abstract delta-version can be
used with a separately proved shorter-time error A h^delta, but
such an error is an additional premise, not a consequence of
bounded measurable ellipticity alone.

The full target still permits infinite unweighted reference action
and arbitrary microscopic feedback. PPL's profile-invisible freedom
and the remaining signed PGC/current obligations are unchanged.

Exact sources read and used:

- QHT, `root_quadratic_reference_classical_holder.md`,
  `a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5`.
- Its independent complete audits:
  `communication_audit_quadratic_reference_holder.md`,
  `6271a236199587abe9b19985e4d8fc89f0e492a2`, and
  `pairing_audit_quadratic_reference_classical_holder.md`,
  `71b5e896f7132f6ba8903bc71ecb5d3be33a866f`.
- AR/TR exact versions listed in QHT, for the uniform additive
  Fourier split. QHD2 explicitly reconstructs the stronger weighted
  Euclidean derivative estimate needed for local tails.
