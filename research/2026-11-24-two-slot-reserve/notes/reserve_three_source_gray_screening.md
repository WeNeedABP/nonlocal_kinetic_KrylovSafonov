# A common physical sheet can screen the mixed-power gray response

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **TGS38**, version 1.
Status: proved static three-source screening lemma; independent audit
requested. The original-color Fisher/current and assembled parameter
countertest are separate. No actual native history or PDE counterexample
is claimed.

## 1. Exact configuration and statement

Use the actual scalar quadratic envelope of QSE37,
`research/2026-11-23-selected-repair/notes/potential_quadratic_source_envelope_relative_gap_and_current.md`,
blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`. The mixed-power
objective is MGC38,
`transfer_mixed_power_gray_copy_allocation.md`. All source optima below
are for the actual prior and the actual gray feature.

Work in two phase dimensions with physical direction L=e_1. Fix
a,b>0 with b^2>3a^2, and put

    z_0=(0,b), z_+=(a,0), z_-=(-a,0),
    w_0=1/k, w_+=w_-=(1-1/k)/2,
    mu=sum_j w_j delta_(z_j), Gamma=p I,
    k=p^(-alpha), 0<alpha<1/2,
    eta=p k, m=2/eta, c=(k+1)/k.                     (T1)

Take sufficiently small p that k>=2, eta<=1/4 and eta k<=1.
Let 0<delta<=delta_*<1 be fixed or depend on p, and d=sqrt(1-delta^2).
Choose a smooth cutoff chi in [0,1], symmetric under x -> -x,
identically zero on the whole common physical line y=0, and equal
to one on the rare physical line y=b for |x|<=R. It is zero on that
rare line for |x|>=2R, where R>=R_* is a fixed sufficiently large
geometric number. Define the actual original and gray features by

    b_0=delta chi, b_1=0, b_g=sqrt(1-delta^2 chi^2). (T2)

Thus b_0^2+b_1^2+b_g^2=1 globally. The gray feature is positive,
equals one on the entire common physical sheet, and is not compactly
supported. Its exponent is eta, whereas the original color exponent
is p. The original color is not used in the proof below.

Let P_g(z,h) be the COMPLETE actual gray physical current, including
its original material subtraction, and let 0<=q(z,h)<=Q be any row
even in h. For every fixed 0<sigma<2,

    |int sum_j w_j q(z_j,h) P_g(z_j,h) nu_sigma(dh)|
          <= C[delta^2/k+delta^4]+C exp(-c_0/p).     (T3)

The integral is taken in paired/PV form, with every receiving tail
retained. More precisely, the contribution of BOTH common sources
is bounded by C exp(-c_0/p); only the rare sender supplies the first
two algebraic terms. The actual full native energy obeys

    k int sum_j w_j q(z_j,h)|Delta b_g|^2 nu_sigma(dh)
                              <=C delta^4 R^(-sigma). (T4)

Constants may depend on a,b,alpha,delta_*,sigma,Q and fixed smooth
plateau geometry, but are uniform in small p and delta in the
displayed range. They do not depend on R in (T3), provided the fixed
small source neighborhoods remain within the plateau.

The literal gray Fisher is also negligible. If

    V_eta=eta(1-eta) int P R_g^eta |D_x log R_g|^2,

then

    p V_eta <= C k exp(-c_1 k).                       (T5)

In particular there is no common-mass k delta^4 receiving annulus
in this configuration. MQC38's positive annulus requires a physical
line that reaches a region dominated by the low-gray source; the
entire common physical sheet here avoids that region.

## 2. Source symmetry and positive-slot bounds

Write s_0=u and s_+=s_-=t. Equality of the two common source values
follows from uniqueness of the strictly convex source minimization
and reflection symmetry of the prior and source native values.
For K_j(y)=K_(pI)(y-z_j), define

    P=sum_j w_j K_j,
    A=w_0 u^m K_0+t^m(w_+K_++w_-K_-),
    R_g=A/P,
    B(z)=int K_(pI)(y-z)R_g(y)^(eta-1)dy,
    J(z)=int K_(pI)(y-z)R_g(y)^eta dy.

The positive-slot minimum and maximum principles, proved directly
in NPC38, apply for exponent eta and give

    d/c<=u,t<=1/c.                                   (T6)

The canonical continuation s(z), determined by

    s(z)+(B(z)/k)s(z)^(m-1)=b_g(z),                  (T7)

also lies in [d/c,1/c] at every actual receiver. Indeed the output
decision R_g^(1/m) lies between the source minimum and maximum,
so B lies between the corresponding powers 2-m; comparison in
the increasing scalar left side of (T7) gives the same interval.
No receiving value is independently refitted after (T7).

## 3. Uniform screening along the entire common physical line

Put

    A_c(y)=w_+K_+(y)+w_-K_-(y),
    alpha(y)=w_0K_0(y)/A_c(y), beta=(u/t)^m.

The exact normalized likelihood ratio is

    R_g(y)/t^m=[1+alpha(y) beta]/[1+alpha(y)].        (T8)

By (T6), |log beta|<=m|log d|<=C delta^2/(p k).
For either exponent r=eta or r=eta-1,

    |([1+alpha beta]/[1+alpha])^r-1|
       <=C exp(C delta^2/(p k)) min(alpha,1).        (T9)

This follows by differentiation for alpha<=1 and by the range
between 1 and beta for alpha>=1. The constants are uniform because
d>=sqrt(1-delta_*^2)>0 and |r|<=1.

Fix ANY receiving center z=(x,0). Choose j=+ when x>=0 and j=-
when x<0. Since A_c>=w_jK_j and min(alpha,1)<=sqrt(alpha),
the exact Gaussian moment with Y=z+sqrt(p)X gives

    E_z min(alpha(Y),1)
       <=sqrt(w_0/w_j) E_z sqrt(K_0(Y)/K_j(Y))
       =sqrt(w_0/w_j)
          exp[-(b^2-3a^2+4a|x|)/(8p)]
       <=C k^(-1/2) exp[-(b^2-3a^2)/(8p)].         (T10)

The displayed equality uses the specified j, not a pointwise
choice depending on Y. It is valid separately for each center x.
Consequently no differentiability of the choice j at x=0 is needed.
The strict geometric hypothesis b^2>3a^2 makes this uniform over
the UNBOUNDED line. For example a=1,b=2 is admissible.

The factor exp(C delta^2/(p k)) in (T9) is absorbed into a fixed
fraction of the negative exponent in (T10), because k -> infinity
and delta<=delta_*. Thus no condition delta -> 0 is required.

Take up to two x derivatives on the OUTER Gaussian defining B,J.
The Gaussian score is p^(-j/2) times a Hermite polynomial of X.
In the moment in (T10), exponential tilting shifts X by the fixed
vector (z_0-z_j)/(2sqrt(p)); its Hermite moments grow only as a
fixed polynomial in 1/p, uniformly in x. Such factors are absorbed
in a smaller negative exponential. Therefore

    sup_(x in R) sum_(j=0)^2 {
      |D_x^j[B((x,0))/t^(2-m)-1]|
       +|D_x^j[J((x,0))/t^2-1]|}
                                  <=C exp(-c_2/p).  (T11)

For j>=1 the derivative of the constant 1 in this notation is zero.
This is a global receiving-sheet estimate, not merely a source-local
one and not a pointwise likelihood-ratio bound.

## 4. Consequence for every common-source current

At z_+ or z_-, native b_g=1 and source stationarity combined with
(T11) gives

    1=t[1+(1+O(exp(-c_2/p)))/k],
    t=1/c+O(exp(-c_3/p)).                            (T12)

Let x_* be the unique scalar solution of

    x_*+(t^(2-m)/k)x_*^(m-1)=1.

It differs exponentially little from t. The canonical receiver
(T7) along the common sheet has the same native value 1 at EVERY
x. Implicit differentiation, (T6) and (T11) show

    sup_x sum_(j=0)^2 |D_x^j[s((x,0))-x_*]|
                                  <=C exp(-c_4/p).  (T13)

Only fixed powers of k,m and 1/d arise; they are polynomial in 1/p.
For example relative perturbation of B in (T7) is multiplied by
(B/k)s^(m-1)=1-s<=1, while the derivative of its left side in s
is at least one. This avoids treating the exponentially large
unscaled quantity t^(2-m) as an uncontrolled coefficient.

Use the exact stationarity form of the raw test

    Psi_g=c[(1-eta)J+eta k s(b_g-s)+k(b_g-s)^2],
    pi_g=2c k(b_g-s),
    P_g(z,h)=Psi_g(z+hL)-Psi_g(z)-pi_g(z)Delta b_g. (T14)

Along the common sheet Delta b_g=0. Equations (T11)--(T13) imply
that Psi_g differs from a constant in uniform C^2 by C exp(-c_5/p).
For either common sender and every h,

    |P_g(z_j,h)+P_g(z_j,-h)|
              <=C exp(-c_5/p) min(h^2,1), j=+,-.    (T15)

An even bounded physical row preserves this bound after pairing.
Its full stable integral is finite and exponentially small. The
statement includes all common receiving marks, however large.

## 5. Rare-source local control and the full tails

Put e=1-d, so e is comparable to delta^2 uniformly in the declared
delta range. At every phase, (T6)--(T7) give

    s=1/c+O(e), b_g=1+O(e),
    b_g-s=1/(k+1)+O(e), J=1/c^2+O(e).

Expanding (T14) about the constant reference b_g=1, s=1/c yields

    |Psi_g-1|<=C[e+eta k e+k e^2],
    |pi_g|<=C(1+k e).

Since eta k=p k^2<=1 and |Delta b_g|<=e,

    |P_g(z,h)|<=C[e+k e^2]                           (T16)

globally, including the true rare cutoff collar and all exterior
receivers. This bound alone is not integrated through zero.

At the rare source, choose a fixed h_0>0 so that native b_g=d on
|h|<=h_0 and the Gaussian centered at z_0+hL is uniformly closer
to z_0 than to either common atom, with a positive half-moment gap.
For each l=+,-, the same Gaussian moment calculation gives

    E_(z_0+hL) min((w_l/w_0)K_l/K_0,1)
                         <=C sqrt(k) exp(-c_6/p),
                         |h|<=h_0.                 (T17)

The normalized output is a ratio with two common terms. Its
deviation from the constant u^m is bounded, for the exponents
eta and eta-1, by

    C exp(C delta^2/(p k))
       sum_(l=+,-) min((w_l/w_0)K_l/K_0,1).

Thus the same derivative and implicit-function argument gives
source-local C^2 exponential flatness of Psi_g. Pairing the two
marks bounds the rare contribution for |h|<=h_0 by
C exp(-c_7/p)h^2. For |h|>h_0 use (T16). Multiply by its source
mass w_0=1/k. The resulting full stable bound is

    C(e/k+e^2)+C exp(-c_8/p),                        (T18)

which, combined with (T15), proves (T3).

Native b_g is constant along each common physical sheet. At the
rare source its increment vanishes for |h|<=R and has magnitude
at most e thereafter. Hence

    k E_native,g<=C k w_0 e^2 R^(-sigma)
                              <=C delta^4 R^(-sigma),

proving (T4) without discarding the far tails.

## 6. Gray Fisher and scope of the obstruction

FMF38,
`root_finite_mixture_fisher_and_mixed_gray_calibration.md`, blob
`181eaa16c1c0cc34866450934a81d41f59f7b020`, proves for any finite
Gaussian mixture that

    V_eta<=eta(1-eta) sum_(i,j) s_i^2 w_i^eta w_j^(1-eta)
       |L^T Gamma^(-1)(z_i-z_j)|^2
       exp[-eta(1-eta)|Gamma^(-1/2)(z_i-z_j)|^2/2].

There are three fixed distinct centers here, s_i<=1, and Gamma=pI.
Each off-diagonal term after multiplying by p is at most
C k exp(-c k); diagonal terms vanish. This proves (T5). FMF's
independent finite-mixture audit is
`../audits/reserve_audit_finite_mixture_fisher.md`, blob
`e9b952587c51abf759980ce8b54cbc2ba3632e62`.

All conclusions are preserved by adding the GEL positive floor:
replace delta^2 by delta^2/(1+epsilon) in (T2), so

    b_0=delta chi/sqrt(1+epsilon),
    b_g=sqrt(1-delta^2 chi^2+epsilon)/sqrt(1+epsilon).

The common gray value remains exactly one, and the proof applies
uniformly for 0<=epsilon<=1. There is no zero gray coordinate to
regularize in this particular bad block.

TGS38 supplies a missing geometric limitation of the two-source
calibration MQC38. A full conclusion about the remaining mixed
current must also establish the ORIGINAL slot's Fisher, its whole
paired stable current, all declared energy payments, any spectator
separation and the parameter comparison. Those tasks are not hidden
in this lemma. No static construction is identified with a genuine
evolving native optimizer history.
