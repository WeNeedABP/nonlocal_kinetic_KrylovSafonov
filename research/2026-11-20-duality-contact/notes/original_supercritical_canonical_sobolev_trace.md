# SCT35 — A genuine canonical Sobolev trace in d=1 and sigma>1

20 November 2026. Author: `/root/original_law`; the exposed-contact
identification in section 6 was proposed by `/root` and checked here.
**New scoped auxiliary theorem; independent audit requested.**
The unrestricted target remains open.

In one space dimension, a paid full-normal contact-curvature budget gives
strictly sub-H1 traces on the actual canonical contact image when
`1<sigma<2`. Consequently bounded, strongly L2-convergent centre fields
with a uniform H1 phase bound remain strongly convergent on changing
canonical image measures. The conclusion is stronger than generic weak
convergence of those measures and uses the actual nonlocal curvature.

The measure here is the full-normal image from DKN35/NMC35, not an arbitrary
PFK barycentric image. The theorem supplies a compatible carrier on which
a PFK/NLR centre moment can be read, provided it is built from the SAME
convex envelope. It does not supply a kinetic law or receiver trace.

## 1. Exact hypotheses and the original curvature payment

Write phase points `z=(x,v) in R^2` and normals `p=(p_x,p_v)`. The variable
a below can be time, or the joint pair of time and feature parameters; it
ranges over a finite measure space `(A,da)`. At each stage n suppose:

1. `Gamma_(n,a)` is a finite, superlinear convex phase function, with
   Legendre dual `Phi_(n,a)`. All contacts selected from a fixed bounded
   normal rectangle `J=J_x x J_v` lie in one physical compact K.
2. The canonical map is

       Z_(n,a)(p)=grad_p Phi_(n,a)(p),
       mu_(n,a)=(Z_(n,a))#(1_J dp).                       (S1)

   Convex differentiability defines it for almost every p. In applications
   these are genuine original contacts. In particular `mu_(n,a)(K)=|J|`.
3. For some fixed `r_0>0`, the nonnegative local convex velocity curvature

       A_(n,a)(z)
          =(1/2) integral_(|w|<r_0)
              delta_w^2 Gamma_(n,a)(x,v)|w|^(-1-sigma)dw

   obeys

       E_n(a):=integral_J A_(n,a)(Z_(n,a)(p))dp,
       integral_A E_n(a)da <= E_* < infinity.            (S2)

All functions and kernels are measurable in a. One may restrict to smaller
normal and physical compacts as necessary; constants retain those choices.

This is a literal consequence of an existing DKN/SRD positive contact
curvature budget. If `Gamma=q+Kenv`, `D_v^2 q<=Q_*`, and the true row at
the contact is at least lambda, then

       A_Gamma(z) <=lambda^(-1) P_Kenv(z)
                            +C_sigma Q_* r_0^(2-sigma),  (S3)

because `delta^2 Gamma=delta^2 Kenv+q_vv w^2` and the negative part of
`delta^2 Kenv` can be discarded in this upper bound. Here P_Kenv is the
full original positive paired curvature already paid on the SAME normal
carrier. No full stable integral of a quadratic tail is taken. Original
receiver gaps need not be dropped to obtain S3; they simply are not needed
for this particular trace consequence.

Set

       kappa=sigma-1 in (0,1),       beta=kappa/2.        (S4)

## 2. Slice the normal map without inventing a Jacobian

For fixed a,n,p_x define the partial primal function

       h_(p_x)(v)=inf_x [Gamma_(n,a)(x,v)-p_x x].         (S5)

It is a finite convex function of v. Its one-dimensional conjugate is
`p_v -> Phi_(n,a)(p_x,p_v)`. For almost every p_x the velocity part of
the canonical image of `1_(J_v)dp_v` is therefore a measure

       nu_(p_x)=(partial_(p_v)Phi(p_x,.))#(1_(J_v)dp_v)
                  <=D_v^2 h_(p_x)                     (S6)

on the velocity line. This is the one-dimensional convex normal-image
identity: the full normal image is the distributional second derivative,
and restricting normals gives a submeasure. It includes atoms of the
second derivative and flat intervals of the dual gradient. No change of
variables by an unproved physical-velocity density is being made.

At a genuine canonical contact `(x,v)=Z(p_x,p_v)`, x minimizes S5 and

       h(v)=Gamma(x,v)-p_x x,
       h(v+w)<=Gamma(x,v+w)-p_x x.

Consequently

       delta_w^2 h(v)<=delta_w^2 Gamma(x,v),
       A_h(v)<=A_Gamma(x,v).                            (S7)

This comparison uses the same physical x at both true velocity receivers.

## 3. Positive Riesz energy and a phase-ball mass estimate

For any convex one-dimensional h, its second derivative is a positive
measure and

       delta_w^2 h(v)
          =integral_(|y-v|<w) (w-|y-v|) D^2h(dy),
                  w>0.

Tonelli's theorem gives

       A_h(v)=integral K_(sigma,r_0)(|v-y|) D^2h(dy),
       K_(sigma,r_0)(r)
          =integral_r^(r_0) (w-r)w^(-1-sigma)dw,          (S8)

with the kernel set to zero for `r>=r_0`. For `0<r<=r_0/2`,

       K_(sigma,r_0)(r)>=c_sigma r^(1-sigma).             (S9)

For example, substitute `w=ru` and retain `1<=u<=2`. At r=0 both sides
are infinite when sigma>1. Thus S8 also correctly detects a velocity
corner at a source charged by its normal image.

Let I be any velocity interval of length `2r`, with `r<=r_0/4`. By S6--9,

       nu_(p_x)(I)^2
           <=C_sigma r^kappa
                integral A_h(v)nu_(p_x)(dv)
           <=C_sigma r^kappa
                integral_(J_v) A_Gamma(Z(p_x,p_v))dp_v. (S10)

Equivalently, on each velocity interval of diameter at most `r_0/2`,
the paid curvature controls the genuine Riesz energy

       integral integral |v-v'|^(-kappa)
                        nu_(p_x)(dv)nu_(p_x)(dv').       (S11)

For a phase ball `B_r(z_0)`, discard its spatial restriction and apply
Cauchy--Schwarz in the ordinary normal p_x:

       mu_(n,a)(B_r(z_0))
          <=integral_(J_x)nu_(p_x)((v_0-r,v_0+r))dp_x
          <=C |J_x|^(1/2) r^(kappa/2) E_n(a)^(1/2).

Using the fixed total mass for larger r proves the uniform local Morrey
bound

       mu_(n,a)(B_r(z_0))
          <=C[1+sqrt(E_n(a))] r^beta,       0<r<=1.       (S12)

The positive exponent beta is the decisive gain. Spatial atoms times
ordinary velocity measure are consistent with S12; a full phase atom is
not. No absolute continuity of mu is claimed.

## 4. A strict sub-H1 trace inequality

Choose any

       1-(sigma-1)/4 < s < 1.                           (S13)

For every compactly supported smooth phase function u,

       integral |u(z)|^2 mu_(n,a)(dz)
          <=C_s[1+sqrt(E_n(a))] ||u||_(H^s(R^2))^2.      (S14)

Here is a direct justification. Write `u=G_s*f` using the Bessel potential
kernel, so `||f||_2=||u||_(H^s)`. The TT* kernel of its restriction to
`L2(mu)` is `G_(2s)(z-z')`. Near zero this is bounded by
`C|z-z'|^(2s-2)`; away from zero it is bounded. By S12 and dyadic annuli,

       sup_z integral G_(2s)(z-z')mu(dz')
          <=C_s[1+sqrt(E_n(a))],

because `beta+2s-2>0`, exactly S13. Schur's test and duality give S14.
Equivalently the same conclusion follows by truncating the positive
Bessel kernels first and taking monotone limits. This proof applies to
singular measures, not merely to densities.

S14 extends to H^s functions with their capacity-defined representatives.
In particular these canonical measures do not charge H^s-capacity-zero
sets on the declared compact. A cutoff equal to one near K makes the same
estimate local for fields defined on a slightly larger phase domain.

## 5. Strong trace transfer on changing canonical carriers

Suppose `b_n,b` are bounded phase fields on that larger domain, with

       sup_n ||b_n||_infty+||b||_infty<=B,
       sup_n integral_A ||b_n(a,.)||_(H^1)^2 da<infinity,
       b_n -> b strongly in L2(da dz).                  (S15)

The weak H1 limit supplies the same H1 bound for b. Then

       integral_A integral |b_n(a,z)-b(a,z)|^2
                              mu_(n,a)(dz)da ->0.       (S16)

This does NOT assume a uniform pointwise-in-a curvature bound. To prove
it, fix M>=1 and split the base into `{E_n(a)>M}` and its complement.
The former has measure at most E_*/M. Since each mu has mass |J| and the
fields are bounded, its contribution to S16 is at most `4B^2|J|E_*/M`.
On the complement apply S14 and the interpolation inequality

       ||u||_(H^s)^2<=||u||_2^(2(1-s))||u||_(H^1)^(2s).

Hölder's inequality in a gives

       integral |b_n-b|^2 dmu_n da
          <=C B^2 E_*/M
             +C_s(1+sqrt M)
                  ||b_n-b||_(L2(da dz))^(2(1-s))
                  ||b_n-b||_(L2(da;H^1))^(2s).          (S17)

First n tends to infinity at fixed M, then M tends to infinity. This
proves S16. The estimate also applies to approximations of one fixed
bounded H1 field by bounded smooth fields. It therefore passes its trace
to any weak subsequential limit of the joint measures `da mu_(n,a)`.
For time/feature base spaces, use continuous cylindrical approximations
in the feature variables and the ordinary L2 approximation in time; the
fixed base mass and S17 pay the approximation. No parameter has to be
selected before the native sequence.

Thus the conclusion is genuinely stronger than an H1 weak limit paired
with an arbitrary singular measure. It uses both the special canonical
normal image and its source-paid nonlocal curvature.

## 6. At exposed contacts the centre moment trace is the actual label

Assume now that `Gamma_n=conv(g_n)` for a continuous, coercive classical
obstacle, with all active measures in one compact, and let `W_n` be a
continuous phase label at that finite stage. A PFK-type optimal kernel
at centre y represents

       Gamma_n(y)=integral g_n(z')dPi_(n,y)(z'),
       integral z' dPi_(n,y)(z')=y,
       b_n(y)=integral W_n(z')dPi_(n,y)(z').              (S18)

It suffices for b_n to be defined this way at ordinary almost every
centre; exceptional centres can be assigned any optimal representation.

For almost every full normal p, differentiability of Phi_n implies that
the exposed face of Gamma_n at p is the singleton `z=grad Phi_n(p)`.
Every optimal measure at that centre is `delta_z`: its atoms must attain
the same supporting affine equality, and there is only this one exposed
contact. This uses the actual obstacle, since `Gamma_n^*=g_n^*`.

Moreover, if centres y_j tend to z, every sequence of their optimal
measures converges weakly to `delta_z`. Indeed compactness gives a
subsequential limit; continuity of g_n and Gamma_n passes both the mean
constraint and optimal cost to z; the preceding uniqueness then identifies
that limit. Consequently

       b_n(y) -> W_n(z) as y->z through regular centres. (S19)

This is an essential continuity statement at each such exposed contact,
not a claim that b_n is globally continuous. Its Sobolev trace agrees with
this essential limit: phase mollifications converge to W_n(z) at these
points by S19 and boundedness, while S14 makes the same mollifications
converge in L2(mu_n) to the Sobolev trace. Combining S1, S18--19 gives
the exact identity

       Tr_(mu_n) b_n(z)=W_n(z)       for mu_n-a.e. z.    (S20)

Therefore, if the same-envelope native label moments satisfy S15 and
the same normal carrier has the paid curvature S2, S16 becomes

       integral_A integral |W_n(z)-Tr_(mu_n)b(z)|^2
                                      mu_(n,a)(dz)da->0. (S21)

This passes the ACTUAL label at original canonical contacts, rather than
an invented label at a filled-face centre. If an independent native
height estimate also makes `dist(W_n,{0,1})` tend to zero on these same
contacts, the limiting trace of b is binary on the limiting canonical
measure. It is not thereby binary on ordinary centre Lebesgue measure.

## 7. Thresholds and exact remaining obligations

At sigma=1, S8 gives a logarithmic kernel. A finite logarithmic energy
conclusion survives on normal slices, but the strict positive power in
S12 and the strict sub-H1 trace S14 do not follow from this proof. A
critical energy bound alone is not a uniform compact trace theorem for
changing measures. For sigma<1, S8 has a finite value at zero and permits
phase atoms; CPO35,
`original_canonical_image_sobolev_capacity_obstruction.md`, exact blob
`a1ced1f4994f33c42bf5464e57945157e856a6e1`, realizes that issue by a
separate velocity-cusp extension of RZA.

The argument is specific to one spatial dimension. In higher dimension
the canonical image can have a positive spatial-atom component times
velocity Lebesgue measure, even for actual zero-source solutions and
zero receiving gap, as proved by the multidimensional construction in
the same CPO35 note. For d>=2 that component charges a full-phase
H1-polar set. Generic H1 trace transfer is therefore false in that scope.

Even in d=1,sigma>1, S21 does not identify b at arbitrary original-law
sources, off-contact velocity receivers, or a distinct PFK image. It does
not prove a transport equation for b under mu, give a trace of its weak
gradient, or justify renormalizing the positive matrix current by b.
Those are separate possible uses to test. The concrete supported bridge
is strong compactness of bounded H1 centre labels on the SAME canonical
contact image, with its true label identified by exposed-contact geometry.
