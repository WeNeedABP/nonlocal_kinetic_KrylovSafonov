# Vanishing additive martingale replacement from color mass and a sharp Holder modulus

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: complete scoped theorem; fresh independent audit requested.
This strengthens AMB's L2 estimate by using an exponent below two.
It rules out actual replacement saturation in the additive Haar test
class proposed after AMB. It does not prove the variable-coefficient,
two-tag sharp-profile replacement needed by the unrestricted target.

## AMV1. Exact theorem

Fix d>=1, 0<sigma<2, stable constants 0<lambda<=Lambda, a finite
physical horizon T, and a bound c_+ for a predictable scalar comparison.
Let k(w) be ONE deterministic even multiplier in [lambda,Lambda].
Its additive real Levy velocity law starts uniformly on one torus
fundamental cube, independently of its increments; set X'=V as in
AMB. Thus velocity modulo the torus is Haar at every time. All norms
below use normalized Haar measure on T^d.

For a smooth periodic terminal field g put U(t,v)=P_(T-t)g(v), so
U(t,V_t) is a true bounded martingale. Let c_t be any predictable
scalar with |c_t|<=c_+, with arbitrary state/history dependence. Fix
1<p<2 and 0<alpha<=alpha_0<1, and define

    m=||g-i||_1,     K=[g]_(C^alpha),

where i is any constant. Then

    E int_0^T |(c_t L_1-L_k)U(t,V_t)|dt
           <=C_p alpha^(-1/2) m^(1/p) K^(1-1/p).      (AMV1.1)

The constant is uniform as alpha decreases to zero. A constant g has
zero replacement and is interpreted separately when K=0. In particular,
if m<=C alpha and K<=C, choosing p=4/3 gives

    replacement <=C alpha^(1/4) ->0.                  (AMV1.2)

Nonnegativity is not required for this inequality. For the intended
near-binary terminal test 0<=g<=1 and i in {0,1}, m is its actual
terminal color deficit under the Haar law, and its full actual
martingale energy is at most m. Thus AMV1.2 pays both the nonnegative
and the signed versions of that additive one-color calibration.

## AMV2. Dyadic Lp bounds require no rough-symbol multiplier theorem

Choose smooth dyadic nonconstant Fourier blocks Delta_j, j>=0, on
the torus. The zero mode is annihilated by every generator considered.
Let tildeDelta_j be a slightly enlarged smooth annular multiplier equal
to one on the support of Delta_j. The finitely many lowest nonzero
frequencies are included in Delta_0.

Split the actual Levy measure into lambda times the isotropic stable
measure and the nonnegative remainder. The corresponding commuting
convolution semigroups give

    P_s=P_s^0 R_s,

where P_s^0 has symbol exp(-a s|n|^sigma), a>0 structural, and R_s
is a probability convolution, hence an Lp contraction. This is an
actual deterministic additive splitting, not a claim about a
phase-dependent remainder process.

Write Q_(s,j) for the convolution kernel of P_s^0 tildeDelta_j.
Its Euclidean unperiodized kernel is the dilation of the inverse
Fourier transform of

    exp(-a tau|xi|^sigma) tildephi(xi),
    tau=s 2^(j sigma),

with tildephi smooth and supported in a fixed annulus away from zero.
Every fixed number of derivatives of this multiplier is bounded by
C(1+tau)^N exp(-c tau). Integrating by parts more than d times in
Fourier inversion and absorbing polynomial factors into a weaker
exponential gives

    ||Q_(s,j)||_1<=C exp(-c' s2^(j sigma)),
    ||D^2 Q_(s,j)||_1<=C 2^(2j) exp(-c' s2^(j sigma)). (AMV2.1)

Periodization does not increase these L1 bounds, up to the fixed
normalization factor. The same proof covers the fixed low-frequency
block.

For either D=L_k or D=L_1, its even integral representation and its
stable upper bound give

    ||D Q_(s,j)||_1
      <=C int min(4||Q_(s,j)||_1,
                         |w|^2||D^2Q_(s,j)||_1) |w|^(-d-sigma)dw
      <=C 2^(j sigma) exp(-c' s2^(j sigma)).           (AMV2.2)

The radial integral is split at 2^(-j); it converges precisely for
0<sigma<2. The derivatives in (AMV2.1) act on the smooth kernel,
never on the measurable actual multiplier k.

Commutation, Young's convolution inequality, and contraction of R_s
therefore give, for EVERY 1<=p<=infinity,

    ||D P_s Delta_j g||_p
       <=C 2^(j sigma) exp(-c' s2^(j sigma))
                                              ||Delta_jg||_p.    (AMV2.3)

In particular no unjustified Lp boundedness of the rough ratio
psi_1/psi_k is being inferred from its bounded symbol.

As in AMB, first bound the adaptive scalar pointwise by c_+ times the
isotropic term plus the actual term. Haar averaging, L1<=Lp on the
probability torus, summation and time integration now yield

    replacement <=C sum_(j>=0)||Delta_jg||_p.          (AMV2.4)

## AMV3. The Lp tail has a square-summability gain

Use smooth low-pass S_J with mass one, uniformly bounded L1 kernel
norm and uniformly bounded scaled alpha moments. Subtracting the
constant i and integrating Holder increments gives

    ||g-S_Jg||_1<=C m,
    ||g-S_Jg||_infinity<=C K 2^(-alpha J).

Interpolation implies

    ||g-S_Jg||_p
        <=C m^(1/p) K^(1-1/p) 2^(-alpha J(1-1/p)).   (AMV3.1)

For 1<p<=2 the mixed-norm direction is

    (sum_j ||f_j||_p^2)^(1/2)
              <=||(sum_j |f_j|^2)^(1/2)||_p.          (AMV3.2)

Indeed Minkowski in ell^(2/p), applied to the vector (|f_j|^p),
gives (AMV3.2) after taking the p-th root. This is the direction
needed here; no false interchange of Lp and ell2 is used.

The smooth Littlewood--Paley upper square-function estimate is

    ||(sum_j |Delta_j h|^2)^(1/2)||_p<=C_p||h||_p.    (AMV3.3)

It is the standard Lp estimate for 1<p<infinity. A precise checked
primary lecture source is Herbert Koch, *Harmonic and real analysis*,
Winter 2014--2015, Theorem 7.5, printed pp. 113--114:
https://www.math.uni-bonn.de/ag/ana/WiSe1415/V4B5_notes.pdf .
Its Calderon--Zygmund Theorem 5.4 is stated for a doubling metric
measure space. To obtain the torus version used here, periodize the
Schwartz annular kernels. The ell2 norm of their kernel is bounded by
C dist(x,0)^(-d), and its gradient by C dist(x,0)^(-d-1), by splitting
dyadic scales at dist(x,0). Bounded frequency overlap gives the L2
bound. The vector-valued Calderon--Zygmund argument in that source
therefore applies on the compact torus. Equivalently this proves
(AMV3.3) directly, with constants independent of the number of blocks.
Only the upper square-function estimate is used here.

For j beyond J by a fixed index offset, Delta_j g=Delta_j(g-S_Jg).
Combining (AMV3.1)--(AMV3.3) gives

    (sum_(j>=J)||Delta_j g||_p^2)^(1/2)
       <=C_p m^(1/p) K^(1-1/p)
                              2^(-alpha J(1-1/p)).   (AMV3.4)

The fixed index offset changes the right side only by a uniform
constant. The finitely many lowest blocks are covered by
||g-mean(g)||_1<=2m and ||g-mean(g)||_infinity<=C K.

## AMV4. Packets and vanishing

Fix p strictly between one and two. Put N=ceil(1/alpha). Cauchy over
the ell-th packet of N bands and (AMV3.4) imply

    sum_(ell N<=j<(ell+1)N)||Delta_jg||_p
       <=C_p alpha^(-1/2) m^(1/p)K^(1-1/p)
                                         2^(-ell(1-1/p)).

The geometric series converges because p>1 is fixed. Summation and
(AMV2.4) prove (AMV1.1). Constants may deteriorate as p decreases
to one, but no such limit is taken. For p=4/3 and m=O(alpha),
K=O(1), the exponent is 1/p-1/2=1/4, proving (AMV1.2).

This improves AMB's actual response conclusion in precisely this
additive class. AMB's B^0_(2,1) certificate can still be order one;
that does not force the actual L1 response to be order one. In
particular disjoint tiny plateau populations can have much larger
L2 than Lp or L1 contributions. They cannot saturate a nonvanishing
actual response under the hypotheses of AMV1.2.

## AMV5. Extensions and exact limits of the conclusion

If the initial velocity density modulo the torus is bounded by D,
later densities retain that bound. Holder's inequality gives
E|F(V_t)|<=D^(1/p)||F||_p, so the same proof adds a factor D^(1/p).
The quantities m and K remain HAAR norms; a small actual color deficit
under a prior with only an upper density bound does not imply small
m. Arbitrary rare tag-conditioned priors are not silently replaced by
Haar or by a uniformly bounded density.

A fixed bounded-jump version also follows, with constants depending on
the retained radius and T. For its lower truncated stable channel,
write the full stable semigroup as the product of the truncated one
and its finite-tail compound-Poisson semigroup. The latter has a
convolution inverse of total variation at most exp(2qT): expand the
exponential of the negative finite jump convolution. Thus the
truncated lower-channel semigroup is the full stable smoothing
semigroup followed by this bounded signed convolution. The rest of
AMV2 is unchanged, including the stable upper bound for each retained
comparison generator. This proves the same finite-horizon result for
the genuine bounded-jump additive law.

The argument does not apply to a phase-dependent actual multiplier,
because the free lower-channel factorization and all convolution
commutations would fail. The position variable is inactive in the
terminal field. No theorem for a true two-tag sharp-profile law is
claimed. The positive conclusion is nevertheless substantive: exact
additive martingality plus the actual Haar color deficit O(alpha) and
uniform C^alpha seminorm DO imply vanishing scalar replacement, at
every order, despite the unrestricted source-budget counterexamples
LRO/ARO. The surviving unrestricted research obligation is to obtain
an analogous actual-law estimate without the additive/Haar/velocity-
only structure, or to show why the full sharp-profile data fail to
provide it.
