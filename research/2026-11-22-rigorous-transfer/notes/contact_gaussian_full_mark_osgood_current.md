# A Gaussian full-mark current with an Osgood ambiguity modulus

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **GOC35-contact**.
Status: **proved same-prior auxiliary estimate; independent audit requested**.

This note optimizes the actual mark cutoff in the binary Gaussian
current. It keeps the complete receiving tails and does not compare
two different posterior populations. The resulting loss is

    C r^(-sigma) B [log(e M/B)]^(sigma/2),

where M is the prior mass and B its observed Brier uncertainty. The
power sigma/2 is strictly below one. Thus at a nondegenerate fixed
observation scale it is an Osgood, rather than a square-root, loss.
The exact Gaussian horizontal Stein current is still present in a
kinetic application. No macroscopic communication theorem follows
from this estimate alone.

## 1. Same actual prior and Gaussian observation

Let mu be a finite measure of mass M>0 on a latent space. Each latent
point z carries a bit I(z) in {0,1}, a center m(z) in R^N, and an even
row q(z,w), w in R^d, satisfying

    0<=q(z,w)=q(z,-w)<=Lambda.                         (G1)

Hidden source/history indices can be retained in z. No moments,
density or source regularity of mu are assumed. Let C be a positive
definite N by N covariance, let J:R^d->R^N be linear, and suppose

    ||C^(-1/2)J||_op<=1/r,       r>0.                (G2)

Write k_z(y)=g_C(y-m(z)), with g_C the N(0,C) density, and define

    u(y)=int k_z(y)mu(dz),
    u_1(y)=int I(z) k_z(y)mu(dz),
    p(y)=u_1(y)/u(y),
    B=int u p(1-p)dy
      =int mu(dz)int k_z(y)(I(z)-p(y))^2dy.          (G3)

Then 0<=B<=M/4. The zero-mass and B=0 cases have the zero convention.
An additional unobserved base variable is allowed: all the formulas
are read on its fibers and then integrated, with the same C,J,r.

Use nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. The exact frozen-row Brier
first variation is

    Q_q=int mu(dz)int q(z,w)nu(dw)
             int [k_z(y-Jw)-k_z(y)](I(z)-p(y))^2dy. (G4)

At zero, G4 is read with the original even pairing. It is absolutely
integrable in this paired form: the L1 norm of a Gaussian paired
increment is at most C min(1,|w|^2/r^2), and the square is at most one.
At infinity both incoming and outgoing integrals are finite. Thus
G4 is a literal full-mark expression, not a formal small-mark limit.

The same-prior identity G4 follows from the derivatives p^2 and
(1-p)^2 of int u_0 u_1/(u_0+u_1). Equivalently, add the conserved
I^2 mass to the usual two-moment first variation, exactly as in
NPC35. This operation is source-by-source and preserves hidden rows.

## 2. Weighted Gaussian ambiguity at a risk-dependent shift

Set

    L=log(e M/B),           delta=L^(-1/2)             (G5)

when B>0. In the joint representation y=m(z)+C^(1/2)xi, the noise
xi is standard Gaussian and independent of z. Put
D(z,xi)=(I(z)-p(y))^2. Then 0<=D<=1 and int D=B.
For a constant depending only on N,

    int D(1+|xi|^2)exp(delta|xi|) <= C B L.          (G6)

For completeness, split at |xi|=A_N sqrt(L). The bounded part is
at most C_N L exp(A_N) B. On the complement use D<=1. Gaussian
tails, with A_N fixed sufficiently large, bound the remaining
integral by C_N M exp(-2L)<=C_N B. This proof does not condition
the Gaussian tail on the bit or the output. Such conditioning would
be invalid. It only uses the unconditional noise marginal and the
actual joint deficit D.

The more general weighted-defect inequality is already BGR27 v2,
`research/2026-11-17-morning-continuation/notes/alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
exact **bd492bf2be595774ac9e6634a668012f8a67462c**, BGR1--2.
The present use takes its second-order weight and chooses the mark
cutoff from the SAME B, before retaining the full outgoing tail.
The Gaussian moment lemma itself is not claimed as new.

## 3. The full current bound

Whiten the Gaussian and put a=C^(-1/2)Jw. For |a|<=delta<=1,
the paired second derivative formula gives pointwise

    |k_z(y-Jw)+k_z(y+Jw)-2k_z(y)|
       <=C |a|^2(1+|xi|^2)exp(delta|xi|) k_z(y).     (G7)

Indeed the second derivative along a, evaluated at xi+theta a,
is [(a.(xi+theta a))^2-|a|^2] times that shifted Gaussian. Its
ratio to the original density is exp(-theta a.xi-|theta a|^2/2).
The integral second derivative formula, |a|<=1, proves G7.

For |w|<=delta r, use G2, G6 and G7 inside the ORIGINAL row integral.
The small-mark negative part is bounded by

    C Lambda B L r^(-2) int_(|w|<=delta r)|w|^2nu(dw)
      <=C Lambda r^(-sigma) B L delta^(2-sigma).     (G8)

For |w|>delta r retain the incoming square in G4, which is
nonnegative. Only the outgoing term is discarded. Its absolute
mass is at most

    Lambda B int_(|w|>delta r)nu(dw)
      <=C Lambda r^(-sigma) B delta^(-sigma).       (G9)

The true large receiver has not been replaced by a source value or
a cutoff field. Substituting delta=L^(-1/2) in G8--9 proves

    Q_q >= -C Lambda r^(-sigma)
                         B [log(e M/B)]^(sigma/2). (G10)

All constants in G10 depend only on d,N,sigma and Lambda. They do
not depend on the latent prior, a lower density bound, the covariance
condition number beyond G2, or a finite coefficient representation.

If q>=c_*>=0, split q=c_*+(q-c_*). The constant part commutes with
the observation as a translation by Jw. Its exact Brier identity is

    Q_(c_*)=c_* int u(y)int |p(y+Jw)-p(y)|^2nu(dw)dy. (G11)

For example, substitute the two variational derivatives p^2 and
(1-p)^2 and use the original output mean p(y). The integrand after
summing the two colors is exactly u(y)|p(y+Jw)-p(y)|^2.
Finite annuli first, followed by the absolutely convergent paired
current, prove the full identity and the finiteness of the displayed
energy. Consequently

    Q_q >= c_* D_J(p;u)
       -C (Lambda-c_*) r^(-sigma)
                         B [log(e M/B)]^(sigma/2). (G12)

When Lambda=c_* the loss is zero. This is the full constant floor,
not a floor restricted to small marks.

## 4. Fixed-scale Osgood consequence and its exact scope

Let beta=sigma/2<1. The function

    omega_M(b)=b[log(e M/b)]^beta,       0<b<=M/4,

is increasing and concave on this interval, and

    int_(0+) db/omega_M(b)=infinity.                (G13)

The latter follows from y=log(e M/b), giving int^infinity y^(-beta)dy.
If an independently proved balance has

    E'(s)<=A omega_M(E(s)),

then until the trivial mass cap becomes relevant it implies

    log(e M/E(s))^(1-beta)
      >= log(e M/E(0))^(1-beta)-(1-beta)A s.        (G14)

In particular an initial error tending to zero stays small on every
fixed interval with bounded A. A vanishing total positive forcing
has the same conclusion by replacing the initial error by its sum
with that forcing and using the integral comparison inequality.

For pure velocity Gaussian observation of the exact classifier in
SCP35, at a fixed width r, MVC35 supplies B=O(alpha r^sigma).
Thus G10 gives an actual O(alpha log(1/alpha)^(sigma/2)) current
loss at that fixed width. It permits Gaussian observations without
assuming a false uniform Gaussian shift likelihood ratio. The exact
same-carrier Gaussian Stein horizontal identity remains available.

However, acquiring nonzero spatial covariance while following a
kinetic observation generally makes the inverse-covariance jump
scale r depend on age. For a usual intrinsic kinetic Gaussian,
r^(-sigma) is comparable to inverse age. G13 does not make that
nonintegrable age coefficient disappear. Likewise the horizontal
mixed posterior current is not controlled by G10. This note makes
neither inference and supplies no unrestricted Holder resolution.

## 5. Provenance and next check

Read and retained:

- NPC35, `contact_native_feature_posterior_full_mark_current.md`,
  exact **215895212b035ea72f3ebee7ce3910887cafc093**, for the exact
  source-square cancellation and full receiving-tail sign.
- VCC, `research/2026-11-04-window/core_velocity_observation_colored_current.md`,
  exact **73692896ea51051c34296cea82fb197c2dc4f5b7**, especially
  VCC9--12, for the still-present horizontal current and the difference
  between Gaussian and Student Stein identities.
- BGR27 v2, exact **bd492bf2be595774ac9e6634a668012f8a67462c**,
  Sections 1--3 and 5--8, for actual Gaussian-noise weighted ambiguity
  and the previously retained logarithms in fourth-order remainders.
- EGR, `research/2026-11-03-window/root_even_jump_gaussian_information_remainder.md`,
  exact **4db0612314b36aa0beba4dd8837a298f26f0f699**, for the
  same-prior paired Gaussian generator comparison.

The specific new deduction is G8--12: the SECOND-order full current,
with its risk-dependent cutoff optimized against the actual complete
outgoing tail. Next: test a genuine kinetic balance that keeps this
same posterior and either pays the inverse-age factor or controls
the horizontal work by the all-scale native vertical budget.
