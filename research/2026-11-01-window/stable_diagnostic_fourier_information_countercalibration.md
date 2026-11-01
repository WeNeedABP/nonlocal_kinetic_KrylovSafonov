# Uniform conditional Fourier decay does not control raw/noisy information loss

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: a rigorous abstract probability countercalibration, with one explicitly
cited Salem-measure existence input. This is **not an actual kinetic-law
construction**, and is not a counterexample to the target theorem or to TGI.
It isolates why the conditional Fourier bounds in CFA/MSF cannot, alone, supply
the missing information-continuity estimate.

## FIC1. Statement

There are a compactly supported real random variable U, a standard normal B
independent of U, and Borel maps s_j:R->R with the following properties.
For some fixed exponent delta>0 and constant C, let R_j=U+s_j(B). Then

    |E[exp(i xi R_j) | B=b]| <= C (1+|xi|)^(-delta)

for every j, every real xi and every b (with the displayed explicit conditional
version). Nevertheless

    I(B;R_j)=infinity                         for every j.

There are eta_j decreasing to zero such that, for an independent standard
Cauchy variable Z,

    I(B;R_j+eta_j Z) -> 0.

The conditional Fourier bound has the **same constant and physical frequency
scale for every j**. The example has a fixed additive noise law U; the coding
maps s_j vary. No changing background measure or rescaled Fourier constant is
hidden in the statement.

## FIC2. The only external existence input, and real-frequency localization

Use Theorem A in Pablo Shmerkin, *Salem sets with no arithmetic progressions*,
arXiv:1510.07596v3, page 3, published in IMRN 2017(7), 1929--1941:

- https://arxiv.org/pdf/1510.07596
- https://doi.org/10.1093/imrn/rnw097

For any t in (0,1), that theorem gives a probability mu_0 on the unit circle
whose Fourier coefficients decay with every exponent delta<t/2, and whose
mass in radius-r balls is bounded above and below by constant multiples of
r^t at support points. Its additional arithmetic-progression conclusion is
not used here. The theorem and both mass inequalities were checked directly
in the primary paper on 2026-11-01.

Fix t in (0,1/2), and fix 0<delta<t/2. Rotate circle coordinates if needed and
choose a nonnegative smooth bump chi, supported strictly inside a real
coordinate interval of length less than one, with integral chi dmu_0>0. View

    mu = chi mu_0 / integral chi dmu_0

as a compactly supported probability on R, and write C=supp(mu). To upgrade
integer Fourier decay to real Fourier decay, write xi/(2pi)=n+theta with
n integer and |theta|<=1/2. The function

    x -> chi(x) exp(-2pi i theta x)

extends smoothly and periodically across the coordinate cut. Its Fourier
coefficients c_theta(k) satisfy, for every N,

    |c_theta(k)| <= C_N (1+|k|)^(-N)

uniformly in theta. Expanding this smooth function, integrating against
mu_0, and using the convolution estimate for a rapidly decreasing sequence
gives

    |mu_hat(xi)| <= C (1+|xi|)^(-delta).                 (FIC2)

For completeness, split the convolution sum into |k|<=|n|/2 and its
complement. On the first part, the original coefficient at n-k contributes
O((1+|n|)^(-delta)); on the second part rapid decay of c_theta, with
N>delta+1, gives the same bound. This argument does not assume a
real-frequency theorem that the cited circle statement did not provide.

## FIC3. C-C is compact and nowhere dense

The lower mass bound for mu_0 implies that its support has covering number
O(r^(-t)): select a maximal r-separated family of support points; disjoint
balls of radius r/3 centered there each have mass at least c r^t. Their
number is at most C r^(-t), and maximality supplies an r-cover. The localized
support C is a subset, so it satisfies the same covering bound, with changed
constants.

Consequently D=C-C can be covered by O(r^(-2t)) real intervals of length O(r).
Its Lebesgue outer measure is at most O(r^(1-2t)), which tends to zero. Since
C is compact, D is compact; since D is null, it has empty interior and is
nowhere dense. This step uses the covering consequence of Ahlfors regularity.
Hausdorff dimension alone would not justify the difference-set assertion.

## FIC4. A perfect translation selector, proved directly

There is a compact perfect Cantor set S in any prescribed nonempty open
interval such that

    (S-S) intersect D = {0}.                           (FIC4)

Construct closed binary intervals I_w recursively, with nonempty interiors,
children strictly inside their parent, disjoint siblings, and diameters
at most 2^(-|w|). At each level choose all child centers in their prescribed
parent interiors. They can be chosen one at a time so that every difference
of distinct centers lies outside D: at a finite selection step the forbidden
centers belong to a finite union of translates of D, which is nowhere dense.
The symmetry of D makes the ordered-pair requirement automatic. After all
centers are chosen, compactness of D and finiteness of the level allow all
intervals to be shrunk so that

    (I_w-I_w') intersect D is empty,   w != w', |w|=|w'|.

Set S=intersection_n union_{|w|=n} I_w. Nested binary construction makes S
compact and homeomorphic to {0,1}^N. If two points of S are distinct, they
belong to distinct intervals at some finite level; the interval-difference
condition proves (FIC4).

The addition map

    C x S -> R,       (c,s) -> c+s

is injective. Indeed two representations imply s-s'=c'-c in D; (FIC4)
then gives s=s' and c=c'. It is a continuous injection from a compact space
into a Hausdorff space, so its inverse on C+S is continuous. In particular
S is exactly and measurably recoverable from U+S whenever U lies in C.

## FIC5. Tiny coding sets and infinite raw information

Choose positive eps_j decreasing to zero. Every sufficiently deep cylinder
of S has diameter at most eps_j and is itself homeomorphic to binary sequence
space. Call one such cylinder S_j, and choose s_j^0 in S_j. Map B into S_j as
follows: Phi(B) is uniform on (0,1); take its binary digits using a fixed
convention at dyadic rationals and then the Cantor homeomorphism onto S_j.
This defines s_j(B), and its inverse recovers B outside a null set. Also

    |s_j(B)-s_j^0| <= eps_j.                           (FIC5)

Since S_j is a subset of S, FIC4 shows that R_j=U+s_j(B) recovers s_j(B), hence
B almost surely. Quantize Phi(B) into m equiprobable subintervals. The
resulting discrete variable is a measurable function of both B and R_j,
so data processing gives

    I(B;R_j) >= log m.

Letting m tend to infinity proves infinite raw mutual information. On the
other hand, conditionally on B=b the law of R_j is just mu translated by
s_j(b); (FIC2) gives the claimed uniform conditional Fourier estimate.

## FIC6. Arbitrarily small noise can erase this coding uniformly

Let p_eta(z)=eta/[pi(eta^2+z^2)] be the Cauchy density. For any shift d,

    KL(p_eta(. - d) || p_eta) <= d^2/eta^2.             (FIC6)

Indeed the second derivative of -log p_eta is bounded above by 2/eta^2,
and the first derivative integrates to zero against the centered Cauchy
density. Taylor's formula with the bounded second derivative proves the
inequality; all first-derivative integrals are absolutely integrable.

Fix j and use Q_j=Law(U+s_j^0+eta_j Z) as a common reference probability.
For every b, compare the two joint distributions of (U, observation), using
the same U and the Cauchy kernels shifted by s_j(b) and s_j^0. Data processing
and (FIC5)--(FIC6) yield

    KL(Law(R_j+eta_j Z | B=b) || Q_j) <= eps_j^2/eta_j^2.

The relative-entropy chain rule, or its inequality form with an arbitrary
reference output law, now gives

    I(B;R_j+eta_j Z) <= eps_j^2/eta_j^2.                (FIC7)

Choose eps_j/eta_j -> 0 while eta_j -> 0, for example eps_j=2^(-2j),
eta_j=2^(-j), choosing the cylinders in FIC5 accordingly. This proves FIC1.

## FIC7. Consequence and precise limitation

Uniform polynomial decay of every conditional characteristic function,
even pointwise in the hidden label and with the same constants, does not
imply uniform continuity of mutual information under vanishing additive
noise. It does not even imply finiteness of the raw information. The
construction also tolerates an independent visible label or time parameter,
so averaging these same channels against a bounded time density cannot
repair this purely analytical implication.

The R_j here are an abstract sequence of channels. No kinetic trajectory,
compensator, selected-clock mechanism, fixed field producing this sequence,
or occupation domination is constructed. Actual CFA/MSF has additional
dynamical structure that this example does not address. Thus the next
actual-law obligation remains an information/overlap estimate exploiting
that structure, beyond the established Fourier bounds.

## FIC8. Simpler version: absolutely continuous marginal, any delta<1/2

The perfect selector supplies exact decoding in FIC5, but it is unnecessary
for infinite raw information. The following shorter variant is stronger in
its permitted Fourier exponent and its output-marginal regularity.

Fix ANY delta in (0,1/2), choose 2delta<t<1 in Theorem A, and perform the
localization in FIC2. The support C is compact and Lebesgue null: its covering
number O(r^(-t)) proves this directly. Let U have this fixed law mu, let B be
standard normal independent of U, and put

    R_j = U + eps_j Phi(B).

Since Phi(B) is uniform on (0,1), R_j has the absolutely continuous density

    f_j(x) = eps_j^(-1) mu([x-eps_j,x]),

up to the immaterial convention at endpoints; in particular f_j<=1/eps_j.
Every conditional law R_j|B=b is a translate of singular mu, and has the
same real-frequency bound C(1+|xi|)^(-delta), uniformly j,b.

Here is a direct proof that I(B;R_j)=infinity, without a decoding assertion.
The closed set

    H_j = {(b,x): x-eps_j Phi(b) belongs to C}

has probability one under the joint law. Under the product of the Gaussian
B law and the AC marginal law of R_j it has probability zero, by Fubini,
because every section C+eps_j Phi(b) is Lebesgue null. The joint law is
therefore singular relative to the product law, and its relative entropy
is infinite. This is exactly the definition of mutual information.

Use Law(U+eta_j Z) as the common reference output. The same Cauchy coupling
as FIC6 gives

    I(B;R_j+eta_j Z) <= eps_j^2/eta_j^2 -> 0

when eps_j/eta_j->0 and eta_j->0. Thus a fixed additive background, uniform
conditional Fourier decay with ANY exponent strictly below 1/2, and an AC
output marginal still do not give the desired uniform information stability.
The constants in the marginal density bound are not uniform in j.

## FIC9. A bounded unconditional density does not pay a conditional gate

Let L be uniform on [0,1] and independent of (U,B,Z), and retain L as a visible
label. Define Y_j=L+R_j using the FIC8 channel. Its UNCONDITIONAL density is
bounded by one, uniformly in j, because it is the convolution of a probability
with the indicator of [0,1]. Its support is uniformly compact before adding
Cauchy noise. Given L, subtraction of that known shift recovers the preceding
channel, so

    I(B;Y_j | L)=infinity,
    I(B;Y_j+eta_j Z | L)<=eps_j^2/eta_j^2 -> 0.

Moreover the conditional Fourier bound holds uniformly given BOTH B and L,
with the same real-frequency constant. This rules out using a uniform bound
for the unconditioned output density as a replacement for a bound on the
actual conditional experiment. It does not rule out estimates on conditional
output densities or relative entropies strong enough to force uniform
integrability; those estimates are precisely additional information.

An independent time variable with any fixed bounded probability density may
be adjoined to L in FIC8 or FIC9. The identities then hold after time averaging
without change. Again, this gives no kinetic path realizing these channels.

## FIC10. The selector version also defeats every fixed finite quantization

For the exact-decoding channels of FIC1--6, let Q(B) be ANY fixed finite-valued
quantization of B. Since B is recovered from R_j,

    I(Q(B);R_j)=H(Q(B))

for every j. By data processing and FIC7,

    I(Q(B);R_j+eta_j Z)<=eps_j^2/eta_j^2 -> 0.

Thus the failure is not merely an infinity-minus-infinity issue. A fixed
binary equiprobable label already loses log(2) information under this
vanishing-noise sequence, despite a common polynomial conditional Fourier
bound; the construction has exponent delta<1/4 for this exact-decoding
version. FIC8 permits the larger exponent range delta<1/2, but makes no
claim that any one fixed finite quantization is exactly decoded.

## FIC11. Finite raw information can also diverge: no selector is needed

A final elementary variant avoids both infinite information at each index
and the restriction delta<1/4. Use FIC8's fixed singular mu, with ANY
0<delta<1/2, and write C=supp(mu). Fubini gives

    integral_R mu(C+d) dd = |C| = 0.

Thus for almost every d, both mu(C+d) and mu(C-d) vanish. Translates of mu
by two shifts whose difference has this property are mutually singular:
one translated support has full measure for its own law and zero measure
for the other. Given any finite M and eps>0, choose M shifts in [0,eps]
sequentially avoiding the finitely many translated exceptional null sets.
The resulting M translated probabilities are pairwise mutually singular.
A finite family of pairwise mutually singular probabilities admits disjoint
Borel sets of full measure for its respective members (remove the finitely
many null intersections from chosen separating sets).

For any M_j>=2, let Q_j=floor(M_j Phi(B)), which is equiprobable on M_j
values, choose those M_j shifts in [0,eps_j], and put

    R_j=U+s_(j,Q_j).

The output exactly recovers Q_j. Conversely its conditional law given B
only depends on Q_j, so B -> Q_j -> R_j is a Markov chain and

    I(B;R_j)=log M_j < infinity.

The SAME uniform real-frequency Fourier bound holds given B, and the Cauchy
reference comparison still gives I(B;R_j+eta_j Z)<=eps_j^2/eta_j^2. Thus M_j
may tend to infinity at any rate, with eps_j/eta_j->0 and eta_j->0. Taking
M_j=2 instead gives a fixed binary information loss log(2), for ANY
conditional Fourier exponent delta<1/2. An independent visible uniform L,
as in FIC9, additionally makes the unconditional output density bounded by
one without changing these conditional-information conclusions.

This variant is the shortest calibration for the finite-information version
of the proposed shortcut. The perfect-selector version remains useful only
for its stronger exact recovery of the entire Gaussian hidden variable.
