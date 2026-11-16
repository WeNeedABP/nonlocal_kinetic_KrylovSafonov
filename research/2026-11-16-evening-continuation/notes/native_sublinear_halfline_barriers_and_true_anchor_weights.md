# Sublinear half-line barriers preserve the actual native collision estimate

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **SPH**, version 2 (SAO reference synchronized).
Status: written auxiliary theorem; independent audit requested.
Scope: d=1 original-even stable rows, OAH's exact e-ground source laws
and true anchors. No reference-row or terminal-prior gate is closed.

## 1. A robust sublinear barrier

Fix 0<sigma<2 and 0<lambda<=Lambda. There exists p_* in (0,1),
depending only on sigma and Lambda/lambda, with the following property.
Let a(w)=a(-w) satisfy lambda<=a<=Lambda. Let A>0 be C2 on R with

    |A'|+|A''|<=M A.                                (SPH1)

Assume the positive large-mark receiving integral of the test below
is finite. For every p in [p_*,1], every l in R, every delta>0, and
every e in R, set

    F_(p,l)(e)=A(e)(e-l)_+^p,
    L_(a,delta)F(e)=int_(w>delta) a(w)
            [F(e+w)+F(e-w)-2F(e)] w^(-1-sigma)dw.

Then

    L_(a,delta) F_(p,l)(e)>=-C F_(p,l)(e),           (SPH2)

where C depends only on sigma,lambda,Lambda,M and can be chosen
uniformly for p in [p_*,1]. The location l, the size of A, the
physical cutoff and any derivatives of a do not enter C.

Unlike OAH's convex hinge, the power is concave on its positive
half-line when p<1. The proof retains the positive marks crossing
the half-line boundary; they dominate that small concavity. It does
not differentiate a or assume source-receiver symmetry.

## 2. Pure-power crossing calculation

For p in [3/4,1] put

    D_p(u)=(1+u)^p+(1-u)_+^p-2,      u>0.

For u>=2,

    D_p(u)>=(1+u)^(3/4)-2>=3^(3/4)-2>0.

There is a finite C_sigma such that

    int_0^2 (D_p(u))_- u^(-1-sigma)du
                                      <=C_sigma(1-p).          (SPH3)

Here is the small-u detail needed for sigma>=1. For u<=1/2 the
p derivative of D_p is uniformly O(u^2): the constant and first
u derivatives at u=0 vanish, while its second u derivative is
bounded on [0,1/2] x [3/4,1]. Since D_1=0 there, the mean value
theorem gives |D_p|<=C(1-p)u^2. On [1/2,1], the p derivative
(1+u)^p log(1+u)+(1-u)^p log(1-u) is uniformly bounded.
On [1,2], D_1=u-1>=0 and the same mean value bound controls
the negative part. These bounds are integrable for sigma<2.

Define the strictly positive number

    P_sigma=(3^(3/4)-2) int_2^3 u^(-1-sigma)du.

Choose p_*>=3/4, p_*<1, so close to one that

    Lambda C_sigma(1-p_*) <= lambda P_sigma/4.     (SPH4)

For every positive multiplier b in [lambda,Lambda], every
p>=p_*, and every lower cutoff v<=2, SPH3--4 give

    int_v^3 b(u) D_p(u)u^(-1-sigma)du
                                            >=3lambda P_sigma/4. (SPH5)

Only the negative part below two is charged to Lambda. The whole
positive interval [2,3] is retained and charged to lambda. No
integrability of the pure power at u=infinity is needed. In
particular the proof works when p>=sigma.

## 3. A variable smooth amplitude near the boundary

Let t=e-l>0. Choose r0 in (0,1] sufficiently small, depending only
on M and p_*, that

    exp(-M r0) 3^(p_*) >=2.                        (SPH6)

For 2t<=w<=r0, the positive receiver alone gives

    F(e+w)+F(e-w)-2F(e)
       >=A(e)[exp(-M r0)(t+w)^p-2t^p]>=0.          (SPH7)

The estimate uses |(log A)'|<=M. It remains valid if the other
receiver is outside the positive half-line.

On 0<w<=3t<=r0, Taylor's formula gives

    A(e+w)=A(e)+A'(e)w+O(C_M A(e)w^2),
    A(e-w)=A(e)-A'(e)w+O(C_M A(e)w^2).

Therefore the centered test increment is

    A(e)t^p D_p(w/t)
      +A'(e)w[(t+w)^p-(t-w)_+^p]
      +O(C_M A(e)w^2[(t+w)^p+(t-w)_+^p]).          (SPH8)

The first amplitude-derivative term has an integrable paired
small-mark bound. After w=tu,

    int_0^(3t) w |(t+w)^p-(t-w)_+^p|
                          w^(-1-sigma)dw <=C t^(p+1-sigma),

uniformly in p>=p_*. Near u=0 the difference in brackets is O(u),
so the rescaled integrand is O(u^(1-sigma)). The second remainder
has bound C t^(p+2-sigma). Thus the complete integrated error in
SPH8, with any cutoff and multiplier a<=Lambda, is at most

    C A(e)t^(p+1-sigma),                           (SPH9)

for t<=1.

Choose t0>0 sufficiently small that 3t0<=r0 and the error in SPH9
is at most one half of the positive lower bound in SPH5 after
rescaling. If 0<t<=t0 and delta<=2t, SPH5 then makes the total
contribution of retained marks below 3t nonnegative. Marks from
3t to r0 are nonnegative by SPH7. If delta>2t, all retained marks
below r0 are already nonnegative by SPH7.

The remaining marks w>r0 have negative part at most

    2 Lambda F(e) int_r0^infinity w^(-1-sigma)dw.

This proves SPH2 for 0<t<=t0. The argument includes every retained
receiving mark: positive tails are never bounded above or discarded
from the definition of the generator.

## 4. Interior points and zero-side points

For t>=t0, use only w<=t0/2 in the paired Taylor estimate.
The points e+theta w stay a fixed distance from the hinge.
Differentiating A(e)(e-l)^p there gives

    |F''(e+theta w)|<=C F(e),   |theta|<=1,

with C uniform in p in [p_*,1]. Relative derivatives of A and
comparability of t+theta w with t justify this bound. The small-mark
negative part is therefore at most C F(e)w^2, whose stable integral
is finite for sigma<2. All larger marks are bounded below by their
finite outgoing term. This proves SPH2 in the interior for every
cutoff.

If t<=0, F(e)=0 and every receiving contribution is nonnegative.
Its assumed finiteness gives SPH2 directly. This completes the
proof, including cutoff configurations which remove the helpful
crossing interval.

## 5. Ground conjugation

For G(e)=g_*(v+e), with the original Student ground, the frozen-row
bound |L_(a,delta)G/G|<=C_g is uniform in v,delta,a. If B=A(e)
(e-l)_+^p, then the exact conjugation identity is

    L_(a,delta)^G(B/G)
       =[L_(a,delta)B-(B/G)L_(a,delta)G]/G.

SPH2 therefore implies

    L_(a,delta)^G(B/G)>=-(C+C_g)B/G.               (SPH10)

This uses the ORIGINAL even frozen multiplier a. The natural
ground-transformed row itself is generally non-even; no drift
component of that natural law has been removed.

## 6. Legal sublinear true-anchor family

Retain OAH's literal sources B_i(ds,dz), its e-ground laws, its
source ground factors and the entire original physical mark range.
Fix p in [p_*,1]. Integrate all true anchors s<T<B with weight

    (B-T)^p,
    pi_p(e)=e^(p+1) chi(e) 1_(e>0),                (SPH11)

where chi>0 is smooth with bounded relative first two derivatives
and decays faster than <e>^(-4-sigma). No normalization is necessary;
normalizing the finite shear measure changes only fixed constants.

At time r>=s put L=B-r and xi=(T-r)e. The exact Jacobian is

    pi_p(e)(B-T)^p de dT
       =chi(e)(Le-xi)_+^p de dxi,      xi>0.       (SPH12)

The original prefix weight W_r^e is independent of T. With
G(e)=g_*(v+e), OAH3 writes

    W_r^e=G(e) C_r(e)/g_*(v),
    m_(r,xi)(e)=chi(e)W_r^e(Le-xi)_+^p,
    m/G^2=L^p [chi(e)C_r(e)/g_*(v)](e-xi/L)_+^p/G(e).

The bracketed positive amplitude has the uniform relative derivative
bounds required in SPH1. Apply SPH10 with the actual row frozen at
the original state. It gives the pointwise same-weight adjoint bound

    L_(a,delta)^G(m/G^2)>=-C_p m/G^2,              (SPH13)

uniformly in the physical cutoff, native index, hinge location and
actual velocity. C_p may be chosen uniform in p in [p_*,1].

Detailed balance against G^2de now gives, for every bounded
nonnegative observed test phi_i(e,xi),

    int m L_a^G phi_i de >=-C_p int m phi_i de.    (SPH14)

For live Bayes scores this yields Collision_eta^p>=-C_p R_eta^p.
For OAH's negative pure-bit log score it yields the corresponding
same-entropy upper bound. These are literal actual-row estimates;
a row evaluated at a varying sheared reference state is not covered.

The source floor remains positive by restricting the same true
anchors and positive compact shears used in OAH. The fine face
remains the actual face r=T, with zero spatial offset. The choice
of chi ensures pi_p<=C p_age for one fixed stable density, uniformly
in p in this interval. GSL19/FCL's native terminal payment therefore
applies after multiplication by the bounded weight (B-T)^p. The
cutoff and native limits retain the inherited order, with all
auxiliary profiles fixed first.

## 7. Exact cap current and the remaining obstruction

Let n_i^tau be the original source-descendant/shear observation at
offset tau, and n_i^(tau,1) its e-weighted version. The same law is
used at every anchor and is independent of tau. Hence

    partial_tau n_i^tau=partial_y n_i^(tau,1).

At a fixed r define

    g_i^p=int_0^L (L-tau)^p n_i^tau d tau,
    (g_i^p)^(1)=int_0^L (L-tau)^p n_i^(tau,1)d tau,
    K_i^p=p int_0^L (L-tau)^(p-1)n_i^tau d tau,
    l_i^p=L^p n_i^0.

Since p>0, the upper endpoint vanishes and the derivative of the
weight is integrable. Exact integration by parts gives

    partial_y (g_i^p)^(1)=K_i^p-l_i^p.             (SPH15)

Thus the same live-entropy identity is

    (R_eta^p)'=BirthScore+Collision_eta^p
                       +ShearPriorFlux-KScore_eta^p.           (SPH16)

The cap score still uses the LIVE posterior. Neither SPH13 nor the
native fine-face estimate pays its exit-prior Bregman part.

The mass of the anchor kernel is L^(p+1)/(p+1), while its derivative
mass is L^p. Its critical normalized cap rate is therefore

    (p+1)/L.                                      (SPH17)

For this power profile, SAO's exact scalar hazard modulus is
constant times R^(p/(p+1)). It fails the Osgood condition for every
finite p>0. The sublinear extension is a valid new auxiliary family,
but decreasing p does not remove the cap debit and makes that
particular scalar modulus farther from the Osgood threshold.

## Sources and review boundary

- OAH v1, research/2026-11-16-continuation/notes/native_one_sided_anchor_hinge_and_actual_logarithmic_current.md,
  blob eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87.
- GSL v1, research/2026-11-15-continuation/notes/spatial_ground_conjugated_galilean_shear_and_native_row_defect.md,
  blob 03a0b2b480ae49193e12665f8cb1baeb61fc7044.
- LBE v1, blob be9aeab9a924aa015c31f7709c6ef603f539b709, and
  CAP v1, blob 3cc6a19cd1c4e4781da03a492b925853fb9af1dd, for the
  exact perspective and true-anchor flux conventions.
- The independent OAH/LBE audits already recorded in the inherited
  source index cover those frozen inputs, not this new proof.
- SAO v2 in this window provides the separate profile-level
  non-Osgood obstruction. Its examples are not native sequences.

This is a direct barrier calculation, not an imported regularity
theorem. The next step must use actual native dynamic information
to control the remaining prior mismatch; further scalar cap choices
alone cannot supply it.
