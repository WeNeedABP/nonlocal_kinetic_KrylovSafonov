# A quantitative velocity-cone gap and its precise contact consequence

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: new auxiliary quantitative consequence of the audited VSG32
criterion. Independent audit requested. This is not a full velocity
Hölder estimate or an alpha-uniform arbitrary-height compactness theorem.

Complete inherited sources used:

- VSG32, `research/2026-11-19-morning-continuation/notes/native_velocity_only_synchronous_small_gap_gate.md`,
  blob `d886512797f8cd866949ad27751d2138b5a099c5`, especially Sections
  3--7 and its explicit NONZERO-birth criterion;
- ZBU32, `native_zero_birth_union_source_budget.md`, blob
  `13364903477669cc33c67f721b252a011b191c57`;
- MAP29, blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, as fully
  recovered and used in ZBU32;
- the fixed-exponent native compactness note, blob
  `a7891e9874695bb812581a646451052eaea9d408`, for the legal
  fixed-dilation original-classical diagonal, now independently audited
  in `challenge_audit_fixed_exponent_native_compactness.md`, blob
  `082882109a0345753ba3b2e51977191f3b2d65d0`.

Write q=1+sigma and

    d0(z,z')=(|v-v'|^8+|x-x'|^(8/q))^(1/8).

All profiles below have the ORIGINAL native classical provenance, the
full future research-time strip, homogeneous reflected equation, global
unit same-time d0^alpha modulus and inherited subcritical growth. Mere
geometric functions with that modulus are not included.

## 1. The nonzero-birth version of the native fields

Let two time-zero anchors have distance one. Subtract the lower anchor
value and change the sign if necessary so that

    U(0,z0)=0,   U(0,z1)=Delta,
    Delta=1-alpha beta,        0<=beta<=1.                (Q1)

MAP's two deterministic comparisons do not require Delta=1. Their
proof compares U with its own value at each original starting anchor.
Thus the same exact smooth opposite-anchor barriers give

    U(t,z)<=B0(t,z)+C alpha t,
    Delta-U(t,z)<=B1(t,z)+C alpha t.

Set, with the same structural choice C_* as in ZBU,

    h0=[U-Delta+B1+C_* alpha t]/alpha,
    h1=[B0-U+C_* alpha t]/alpha.                        (Q2)

These fields are globally nonnegative on the working strip. Both own
anchor births equal beta, since B1(0,z0)=B0(0,z1)=1. Their original
source bounds are the same structural C0 as in ZBU, with exactly the
same full-receiver classical correction. The only changed source-ledger
input is the birth beta, not the row or the source rate.

For two original receiver positions with separation at most D<1 and
the same receiver velocity u, the exact same-time estimate gives

    h0(t,x0,u)+h1(t,x1,u)
       >=[2 exp(-c0 alpha)-1-D^(alpha/q)-2 delta_j]/alpha
                                                      +beta. (Q3)

In particular the positive beta on this LOWER bound can be discarded.
It must still be paid at the two births.

## 2. A uniform near-sharp exclusion

There exist structural constants

    alpha_cone>0, tau_cone>0, beta_cone>0

such that, for 0<alpha<alpha_cone, every profile in the stated class
with normalized spatial anchor gap at most tau_cone satisfies

    |U(0,z1)-U(0,z0)| < 1-beta_cone alpha.             (Q4)

Here all structural dependencies are the same fixed tuple as in VSG,
including its already fixed barrier constants.

Proof. Run VSG with b=H=M=L=1, horizon 2T, interval [T,2T], error
threshold r=T, and initial spatial gap at most T. For the two births
beta, the exact VSG10 estimate gives

    B(2T)<=4 beta+8 A_* T+2(4 K_1 T)^(2/sigma).      (Q5)

The source bound A_* is independent of beta and alpha after the legal
fixed-alpha classical approximation. If beta<=T and 0<T<=1/4, then

    B(2T)<=C_* T,                                    (Q6)

with a structural C_* chosen once. The honest-exit argument is unchanged:
the globally added constant beta has subcritical growth and vanishing
exit expectation under exactly the same moment bound.

VSG13, before taking any alpha limit, then gives a good-time mass at
least T/2 when T is structurally small. Every original contact there
has velocity norm at most three and the two ORIGINAL spatial positions
have separation at most 4T. Thus VSG18 and (Q3) force

    (T/2){[2 exp(-c0 alpha)-1-(4T)^(alpha/q)]/alpha}
        <=[2T+8 K_(3,1)/lambda] C_* T.              (Q7)

First choose T>0 so small that the good-time bound holds and the strict
reverse inequality holds with the bracket replaced by

    log(1/(4T))/q-2c0.

Such a fixed T exists because this logarithm diverges while the right
side divided by T stays bounded. Then fix alpha_cone sufficiently small
that (Q7) is impossible, uniformly for all 0<=beta<=T. Set, for example,

    tau_cone=T,       beta_cone=T/2.

Any contrast at least 1-beta_cone alpha has beta<=T and contradicts
the same argument. The original-classical limit is taken at each fixed
alpha; T and the constants were fixed beforehand. This proves (Q4).

## 3. The scale-invariant cone form

At any common time t0 and any pair z,z', put r=d0(z,z')>0. If

    |x-x'|<=tau_cone r^q,                              (Q8)

then the same class obeys

    |U(t0,z)-U(t0,z')|
        <=(1-beta_cone alpha) r^alpha.                (Q9)

To justify the reuse of VSG, make the ordinary Galilean translation
putting one anchor at zero velocity, translate the research time by
t0, and dilate by r. For EACH fixed choice of these parameters the
original future strip remains available. Choose that dilation before
the original classical index, as in the audited fixed-exponent
compactness note. The original rows, residual scaling and full tails
then have exactly the same legal provenance. The unit modulus and
homogeneous extremal interval are unchanged. The normalized spatial
gap is precisely |x-x'|/r^q. Applying (Q4) proves (Q9).

No almost-sharp profile has been divided by its smaller contrast. Such
a division would enlarge the global modulus and would not prove (Q9).

## 4. An exact structural small-height gate at native birth

Return to the exact ZBU anchors, U(0,z_i)=i. At time zero, for the
field h_i and its OPPOSITE anchor z_(1-i), let

    r=d0(z,z_(1-i)).

If r>=1/2 and the displacement satisfies (Q8), the exact barrier is
B_alpha(z-z_(1-i))=r^alpha. Equation (Q9) gives directly

    h_i(0,z)>=beta_cone r^alpha.                        (Q10)

For example, h1=(r^alpha-U)/alpha and U(z)-U(z0) is bounded above
by (1-beta_cone alpha)r^alpha. The h0 case uses the other sign and
the value U(z1)=1.

Consequently, if H<beta_cone, any native birth competitor of height
at most H in this velocity cone has r<1. For a bounded forecast output
a and bounded forecast coefficient c, the points z=(a-cv,v) lie in
that cone once |v| exceeds a structural bound depending only on those
bounds and the original anchors. Therefore sufficiently small native
BIRTH-height sublevels have a velocity bound uniform as alpha tends
to zero. This is a genuine stronger statement than fixed-alpha
compactness, but its time restriction is part of the conclusion.

## 5. The honest future-time reference term

At t>0 let zbar_i(t) be the original ballistic anchor and let
r=d0(z,zbar_(1-i)(t)). In the corresponding cone and for r>=1/2,
the same argument gives

    h1(t,z)>=beta_cone r^alpha
                       +[C_* alpha t-U(t,zbar_0(t))]/alpha,
    h0(t,z)>=beta_cone r^alpha
                       +[U(t,zbar_1(t))-1+C_* alpha t]/alpha. (Q11)

Those reference values are not automatically O(alpha t) pointwise.
The original zero-birth law controls low-field height in expectation
on its actual history, not at an arbitrarily prescribed ballistic
point. Thus (Q10) cannot simply be repeated at every future time.

One can instead use a low contact of the opposite color. For example,
if h0(t,z')<=H', then ZBU's exact lower barrier bound gives

    U(t,z')<=alpha(H'+c0)-C_* alpha t.                  (Q12)

If z and z' satisfy the cone condition and D=d0(z,z'), then

    h1(t,z)>=beta_cone D^alpha
                 +[B0(t,z)-D^alpha]/alpha-H'-c0.     (Q13)

The omitted 2C_*t is favorable. For a bounded z' and a bounded
forecast fiber z=(a-cv,v), the bracket tends to zero as |v| tends to
infinity, uniformly over bounded parameters and sufficiently small
alpha below the inherited velocity and spatial derivative ceilings.
The corresponding h0 estimate is identical with the signs reversed.

Thus a second low height h1(t,z)<=H gives at large radius only

    beta_cone D^alpha <= H+H'+c0+o(1).                 (Q14)

The real c0, the negative minimum of the smooth exact-anchor barrier,
has NOT been hidden in a multiple of H. In particular, an arbitrary
future-time uniform small-height gate would need a separate bound on
the reference term or an improved barrier/source construction. For
general fixed H, (Q14) permits radii exponential in 1/alpha.

## 6. Remaining source comparison

The positive conclusions are a quantitative structural cone gap and
the stated uniform small-height confinement at native birth. They may
be combined with the full receiving reserves in the pure-Y law, but
they do not justify subtracting a global O(T) high-height probability
from a common cohort of mass O(T^(1+sigma)). A relative killed-cohort
estimate, or a source reserve that pays all unsuccessful attempts on
the same history, remains necessary for that proposed closure.
