# Zero births force spatial separation and pay a common initial velocity law

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **BSS35**.
Status: **proved corollary of the audited initial receiving tangent; independent audit requested**.

This removes a possible degeneracy in the scalar native meeting setup:
for sufficiently small native exponent, the two unit-sharp zero-birth
anchors have a STRUCTURAL positive spatial separation. Their difference
cannot be confined to velocity. The same receiving estimate permits a
single prescribed bounded receiving velocity law for both populations,
with structural unscaled initial height. Neither conclusion is a later
receiving trace or a spatial communication estimate.

## 1. Exact inherited native data

Use ZBT32,
`research/2026-11-19-morning-continuation/notes/native_zero_birth_initial_receiver_tangent.md`,
exact blob `2d3abdf135c44a4660e00e345c87c8d1b40096fd`, and its audit
`84fdcb138153eed52a6b35c9cb846bc412ac9469`.
Its original zero-birth fields are the SCALED slacks

    R_i(t,x,v)=i+(1-2i)W(t,x,v)+B_i(t,x,v),
    R_i>=0,                 R_i(0,x_i,v_i)=0,
    W(0,x_0,v_0)=0,          W(0,x_1,v_1)=1.             (BS1)

Here B_i are MAP29's additive opposite-anchor barriers. Their global
lower bound at birth is

    B_i(0,x,v)>=exp(-c_0 alpha)-1>=-c_0 alpha.           (BS2)

The exact same-time coefficient-one modulus is

    |W(0,x,v)-W(0,y,w)|
       <= (|v-w|^8+|x-y|^(8/(1+sigma)))^(alpha/8),
    d_0((x_0,v_0),(x_1,v_1))=1.                         (BS3)

After a common Galilean translation the two anchor velocities lie in a
fixed ball, say |v_i|<=R_0. Constants below may depend on that fixed
structural R_0. The unit normalization also gives |x_1-x_0|<=1.

ZBT32, proved using the ACTUAL original full-row laws and true exits,
gives for each i

    ell int R_i(0,x_i,v_i+w)|w|^(-d-sigma) dw
       <= A alpha.                                    (BS4)

Both ell>0 and A<infinity are structural. We use this already proved
birth-only estimate; we do not evaluate the classical source at a
limiting nonsmooth anchor or differentiate the sharp modulus.

## 2. A prescribed common receiving velocity

Let psi be a fixed probability density satisfying, simultaneously for
the two anchor velocities,

    psi(u)<=C_psi |u-v_i|^(-d-sigma) for a.e. u.         (BS5)

For example any bounded probability density supported in |u|<=L has
C_psi=||psi||_infinity(R_0+L)^(d+sigma). The possible point u=v_i is
irrelevant; the stable density diverges there and causes no upper-bound
failure. A fixed Gaussian also satisfies BS5 with a finite structural
constant when |v_i|<=R_0.

Changing variables in BS4 and using NONNEGATIVITY on every receiver,

    int psi(u) [R_0(0,x_0,u)+R_1(0,x_1,u)] du
       <= (2 A C_psi/ell) alpha=:C_rec alpha.            (BS6)

In particular for the UNSCALED native heights F_i=R_i/alpha,

    E[F_0(0,x_0,U)+F_1(0,x_1,U)]<=C_rec,
    U has the SAME prescribed law psi in both populations.              (BS7)

The two velocities may be coupled to be literally equal to one U.
This is a paid new initial law, not an assertion that an original
trajectory instantaneously performs this reset at no cost. Any later
source construction must include BS7 as its initial-height term.
The physical source field and all its receiving values remain unchanged.

For a bounded compactly supported psi, BS7 passes to the complete
classical ZBU heights at each fixed alpha by their locally uniform
convergence, with an error tending to zero as the classical index tends
to infinity. The entire receiving support lies in the legal growing
source box for all sufficiently late classical stages. Thus this
version can be used directly to initialize HSC35/NHC35.

The Gaussian assertion above is an assertion for the EXACT native
height in BS7. Using an untruncated Gaussian already at a classical
stage requires the corresponding uniform tail passage; it is not
inferred from compact convergence. Fixed truncated Gaussians give the
direct finite-stage version without that extra premise.

## 3. Structural spatial separation of the exact anchors

Set D=|x_1-x_0|. At EVERY common receiver u, BS1--3 give

    R_0(0,x_0,u)+R_1(0,x_1,u)
       =1+W(0,x_0,u)-W(0,x_1,u)+B_0+B_1
       >=1-D^(alpha/(1+sigma))-2c_0 alpha.             (BS8)

Integrate against any one fixed psi from Section 2 and use BS6. With

    C_*=C_rec+2c_0,

we obtain the exact inequality

    1-D^(alpha/(1+sigma))<=C_* alpha.                 (BS9)

Choose alpha sufficiently small that C_* alpha<=1/2. If C_*=0,
BS9 and D<=1 already give D=1. Otherwise D>0, and

    log D >= ((1+sigma)/alpha) log(1-C_* alpha)
           >=-2(1+sigma)C_*.

Consequently

    |x_1-x_0|>=delta_*:=exp[-2(1+sigma)C_*]>0.          (BS10)

All constants are independent of alpha and the later classical stage.
This calculation uses the exact power and the inequality
log(1-s)>=-2s for 0<=s<=1/2. It does NOT expand alpha log D while
assuming that this product is already small.

In particular D=0 is impossible for small alpha. In dimension one the
anchors can therefore be ordered strictly, with a quantitative gap,
before applying the completed scalar spatial-meeting consequence of
NHC35. The two zero-height starts themselves remain available; no
initial refresh is needed for this consequence.

## 4. A useful choice of a deterministic common velocity

BS7 also implies that for every epsilon>0 there is a receiving velocity
u_epsilon in the support of psi with

    F_0(0,x_0,u_epsilon)+F_1(0,x_1,u_epsilon)
       <=C_rec+epsilon.                              (BS11)

This is only the elementary average-value conclusion. No pointwise
bound is claimed at every receiver. Alternatively the common law psi
gives, for H>0,

    P(F_0(0,x_0,U)+F_1(0,x_1,U)>H)<=C_rec/H.          (BS12)

The fixed common receiving law is often preferable because it retains
an actual velocity density and does not select an exceptional receiver.
The deterministic option is legitimate for later explicit constant-row
reference pieces, whose positive-age densities legalize an a.e. source.

## 5. Provenance and exact limitation

SBB32 (`f5401f8c96399cd869676458e39f58be575f96b9`) already pays
classical sharp-birth curvature; ZBT32 extends that birth resource to
the continuous native limit with all receivers. TFB32
(`6b3eee5199fa3404e09793c487084ae1192520f5`) shows that unequal
original rows can support nonconstant velocity fibers at a static
pure-spatial sharp configuration; BS10 does not contradict it.
ZLC32 (`d23872f480152c99aa8d4c422cbd7185b41868a7`), Section 6,
already gives a product-receiver height and logarithmic spatial
comparison on PAID ORDINARY-TIME occupation. The present corollary
uses the exact zero-birth tangent instead and makes the anchor
separation and common initial-velocity consequences explicit.

Nothing here propagates BS4 to a positive-height meeting point.
Its proof divided a zero entrance by a short time; that argument fails
after a positive entrance. The unresolved step remains a genuine
same-calendar phase/occupation communication or a paid receiving
comparison at the spatial meeting. The exact kinetic Holder target
has not been resolved by this corollary.
