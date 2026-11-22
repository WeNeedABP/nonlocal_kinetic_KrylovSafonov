# A second exact exclusion: the contact decoder violates the native sharp modulus

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **SCM35**.
Status: **written quantitative exclusion; independent audit requested**.

SCE35 and SNC35 have an explicit failure of the normalized native
same-time sharp modulus, independently of the global-source failure
proved in DSC35/SCF35. This does not exclude every possible encoding.
It identifies the precise defect in the periodic contact constructions
already supplied and audited during this run.

Exact construction inputs:

* SCE35, `challenge_smooth_contact_embedding_of_two_dimensional_decoder.md`,
  `97f0597103c6fe766f2757bd6a01f643a15a941e`;
* SNC35, `challenge_strict_noncontact_caps_and_minimum_variance.md`,
  `a41c7a0512074cbad2e149b703d8aaf1fd68ce36`;
* SJD35, `communication_two_dimensional_single_jump_decoder.md`,
  `21d4b5d5544e53241a024fea876662a9eb2d7ad1`.

The native comparison used below is the exact coefficient-one same-time
modulus recorded in ZBU32, `native_zero_birth_union_source_budget.md`,
`13364903477669cc33c67f721b252a011b191c57`, inherited there from the
sharp native construction. Its gauge is

    d_0((x,v),(y,w))
       =(|v-w|^8+|x-y|^(8/(1+sigma)))^(1/8),
    |U(t,z)-U(t,z')|<=d_0(z,z')^alpha.             (SM1)

The bounded decoder-derived field tested here is explicitly U=alpha F_0,
with F_i=-2 log(G_i)/alpha. Since the decoder product is exp(-1/2),
alpha(F_0+F_1)=1. No identification with a different native barrier
formula is silently made. The claim is that these displayed fields
cannot themselves supply the coefficient-one normalized sharp field
with bounded own entrance heights.

## 1. Two unused nearby peaks remain present even for distant cohorts

Use the initial mesh time t=0 and the two phases

    z_0=(0,0),       z_1=(L a_1,0),
    a_1=(1/2,sqrt(2)/4),       L=Delta^2.          (SM2)

At either point y=v/r=0. Its own clean and forecast planes agree, and
the opposite plane is separated by the fixed offset. Thus the exact
decoder has chi(z_0)=1 and chi(z_1)=0. The mesh cap's two arguments are
zero modulo r at its own point. Put

    b=1-2 q_0 psi(0).

The own cap value at both points is exactly b. In SNC the extra gap
bump vanishes at the lattice nodes, so this value is unchanged. The
exact complementary-field construction gives

    G_0(z_0)=b,        G_1(z_1)=b,
    G_0(z_1)=exp(-1/2)/b.                         (SM3)

Consequently

    U(z_0)=-2 log b,
    U(z_1)=1+2 log b,
    U(z_1)-U(z_0)=1+4 log b.                     (SM4)

The fixed-width far-velocity attachment of the decoder is irrelevant
here because v=0. Translating the second actual cohort by an integer
multiple of the spatial period does not remove z_1 from the globally
defined field. The same nearby test phases therefore remain available
in SCE's fixed initial spatial separation variant.

## 2. Bounded own entrance heights force a fixed minimum peak spacing

Suppose the common own entrance height

    H_0=-2 log b/alpha

is at most a constant C_H independent of Delta and alpha. This is much
weaker than the displayed SCE/SNC own-height conclusions, where this
entrance height tends to zero. For alpha C_H<=1/4, SM4 gives

    U(z_1)-U(z_0)=1-2 alpha H_0>=1-2 alpha C_H>0. (SM5)

At equal velocities the gauge in SM1 is
`d_0(z_0,z_1)=|L a_1|^(1/(1+sigma))`. If SM1 held at these two
points, necessarily

    1-2 alpha C_H
       <=exp[-alpha log(1/(L|a_1|))/(1+sigma)].    (SM6)

For `0<=u<=1/2`, `-log(1-u)<=2u`. Taking logarithms of SM6 therefore
forces

    log(1/(L|a_1|))<=4(1+sigma) C_H.              (SM7)

This contradicts L->0. The conclusion does not rely on a relation
between alpha and log(1/L), and it applies to any parameter choice
for these exact periodic cap peaks with uniformly bounded own initial
height. If C_H=0, SM6 is already impossible for L|a_1|<1.

The exclusion is stable under a bounded native barrier correction at
these two fixed compact phases. If a different candidate normalized
field U_tilde satisfies `|U_tilde(z_i)-U(z_i)|<=C_B alpha`, its two
values still differ by at least `1-2 alpha(C_H+C_B)`. The same proof
gives SM7 with C_H+C_B. Thus an O(alpha) compact barrier correction
cannot repair the microscopic opposite peaks. This does not permit
arbitrary unbounded or alpha-dependent corrections to be ignored.

## 3. Verification for the published parameters and exact scope

SCE's mollified parabolic cap has `0<=psi(0)<=C r eta`. Hence
`H_0<=C q_0 r eta/alpha` for large N. With

    q_0=Delta^(1/8), r=Delta, eta=Delta^1000,
    alpha=Delta^(1/4),

the latter bound is `C Delta^(8007/8)`, which tends to zero. The same
formula holds for SNC because its strict bump is zero on the contact
bands. Thus SM7 gives an immediate quantitative contradiction for the
actual fields in both notes.

This is separate from SCF's source obstruction: a sufficiently large
velocity Lipschitz norm could invalidate that particular collision
bound, whereas it would not remove the exact peak comparison SM3--7.
Conversely, changing the periodic peak heights, removing the nearby
opposite peaks during initialization, or changing the normalized field
would require a fresh analysis. No universal impossibility theorem for
all fine encodings is asserted.

The result confirms that the source and the native sharp field are both
substantive additional inputs. The audited contact countertests refute
closure from their displayed actual-law resources; they do not satisfy
the full set of hypotheses of the repository's native contradiction
family or the exact original target.

