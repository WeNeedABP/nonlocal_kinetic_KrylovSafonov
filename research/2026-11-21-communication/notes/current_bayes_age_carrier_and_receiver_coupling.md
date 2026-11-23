# RAC36 — Bayes risk carriers overlap across ages with comparable risk

Date: 2026-11-21 UTC. Author: `/root/contact_current`.
**Auxiliary comparison on one fixed original source law; independent
audit requested. No complete time-current estimate is claimed.**

SRJ36 retains the cost of using one actual receiving height at several
observation ages. This note gives a quantitative common source carrier
for two such ages when their Brier risks are comparable. The estimate
uses only the actual frozen prior and the positive convolution ordering
of the causal copy. It does not require uniform integrability of the
normalized risk carriers. Their common carrier over an entire sequence
of ages, the moderate-ratio mass, and the physical-time transport work
remain separate obligations.

## 1. A general Bayes projection lemma

Let mu be a finite positive measure on a latent variable omega carrying
an immutable bit I in {0,1}, its physical phase, height H, and every
retained original history label. Freeze one physical source time. Let
g(H)>0 be a fixed bounded weight at that time and use the finite weighted
prior `g(H)mu(domega)`.

Two observations Y_1,Y_2 are related by a Markov degradation:
conditionally on Y_1, the law of Y_2 is independent of omega. Write

    p_j(Y_j)=P_g(I=1 | Y_j),
    e_j=I-p_j(Y_j),
    D_j=E_g e_j^2,
    W_j(omega)=g(H) E[e_j^2 | omega],                 (R1)

where the outer expectations are integrals against the finite prior;
normalizing its total mass makes no difference to the posteriors.
Assume D_1,D_2>0. The normalized latent Euler risk measures are

    nu_j(domega)=W_j(omega)mu(domega)/D_j.             (R2)

They are probability measures on the SAME original latent space.
For a convolution observation, W_j is exactly `g(H)B_(I,hj)(z)`
with B_i the frozen integrated Brier first variation. No physical
population is selected or reweighted in its dynamics by R2.

The projection identities are

    E_g(e_1 e_2)=D_1,
    D_2-D_1=E_g[p_1(Y_1)-p_2(Y_2)]^2>=0.             (R3)

Indeed `p_2=E_g[p_1|Y_2]`. Also, conditional on Y_1,Y_2, the bit's
mean is p_1 because Y_2 is a degradation of Y_1. Thus e_1 is
orthogonal to `p_1-p_2`, while `e_2=e_1+(p_1-p_2)`. This proves
both identities, including the exact mass normalization.

The two normalized source carriers have affinity bounded below by

    Aff(nu_1,nu_2):=integral sqrt(dnu_1 dnu_2)
                      >=sqrt(D_1/D_2).               (R4)

For each omega, conditional Cauchy--Schwarz gives

    sqrt(W_1 W_2)
       >=g(H) E[|e_1 e_2| | omega].

Both errors have the same sign determined by I, so their product is
nonnegative. Integrate and use R3 to obtain
`integral sqrt(W_1W_2)dmu>=D_1`, which is R4.

With total variation defined as half the L1 distance, the elementary
affinity bound gives

    TV(nu_1,nu_2)<=sqrt(1-D_1/D_2),
    mass(nu_1 wedge nu_2)>=1-sqrt(1-D_1/D_2).          (R5)

Here the wedge is the maximal common submeasure, obtained by taking
the minimum of the two densities relative to mu. For completeness,
Cauchy--Schwarz applied to
`|p-q|=|sqrt(p)-sqrt(q)|(sqrt(p)+sqrt(q))` gives
`TV<=sqrt(1-Aff^2)`, proving R5 from R4.

In particular, if `D_2/D_1<=1+delta`, the common source mass is at
least `1-sqrt(delta/(1+delta))`. This is a real common latent carrier,
not merely a comparison of the two total risks.

## 2. The exact causal observer supplies the degradation

Use CBF32's SAME phase convolution family. In its notation

    b(r,w)=a phi(|w|/(c r^(1/sigma))),
    0<=phi<=1, phi nonincreasing,
    M_h=integral_(-h)^0 (D_u)_*[b(h+u,w)nu(dw)]du,
    D_u w=(u w,w), nu(dw)=|w|^(-d-sigma)dw.            (R6)

For h_2>h_1, the measure `M_(h2)-M_(h1)` is nonnegative. On the
old slope interval [-h_1,0], its profile increases because b is
nondecreasing in its age argument. The added slope interval has
nonnegative mass as well. The difference is a symmetric Levy measure:
its Levy integrability follows by domination by M_(h2).

Therefore there is an independent, infinitely divisible probability
increment J_(h1,h2) such that

    K_(h2)=K_(h1)*J_(h1,h2).                           (R7)

This is the unamplified factor, requiring no large intensity and no
large horizon ratio. It is already implicit in CBF's positive age
generator. It must not be confused with NQF's harder factor for an
amplified fine convolution power, which can be non-infinitely-divisible.

At one fixed original source time, couple
`Y_1=Z+N_(h1)` and `Y_2=Y_1+N_extra` with the independent increment
from R7. The latent weighted prior is unchanged, and R1--R5 apply.
The phase coordinate convention is exactly CBF's convolution
convention; no independent terminal forecast is inserted in this
degradation statement.

The copy has TWO different generators that must remain distinct:
`partial_h S_h=A_h S_h` is the positive age generator, while the
physical transport commutator is `(A_h-B_h)S_h`, with B_h the
vertical boundary row. R7 and risk monotonicity concern A_h.
They do not identify it with the vertical B_h that remains in the
complete physical-time receiving current.

## 3. The same actual mark and height at both ages

Fix the physical source time and original source law above, and retain
its full physical joint receiver kernel. For a true physical mark w,
write the actual receiving height as Y and the receiving phase as z'.
Its conditional law, including any simultaneous true height increment,
is the SAME for both artificial observer ages.

For the integrated frozen Brier tests at those two ages put

    B_j=B_(I,hj)(z)>0,
    B'_j=B_(I,hj)(z')>0,
    r_j=B'_j/B_j,
    W_j=g(H)B_j,
    R_j(Y)=B'_j g(Y)-g'(H)B_jY
             -inf_(y>=0)[B'_j g(y)-g'(H)B_jy].       (R8)

The tests are positive whenever both weighted colours have positive
mass and the copy kernels are strictly positive. They are bounded by
one. Sending W_j in R8 agrees with R1.

Use the DHC Phi_Q from SRJ36. For EVERY Y>=0,

    R_1(Y)/W_1+R_2(Y)/W_2
       >=G_Q(r_1,r_2),
    G_Q(r_1,r_2)
       :=2Phi_Q((r_1+r_2)/2)-Phi_Q(r_1)-Phi_Q(r_2)
       >=0.                                          (R9)

To prove this, add the two actual objectives divided by W_j. The
height tangent coefficients are now the SAME b_H. Their sum is
twice the objective with ratio `(r_1+r_2)/2`, evaluated at the SAME Y.
Its infimum is twice Phi_Q at that ratio. Subtracting the separate
minima proves R9. If one minimized the two Y's independently before
adding, the entire right side would be lost.

On the declared moderate-ratio region

    Q>=2e,       |log r_1|,|log r_2|<=Q/2,

SRJ's curvature comparison gives the explicit bound

    G_Q(r_1,r_2)
      >=(4/3) log cosh((log r_1-log r_2)/2).           (R10)

Indeed twice the log Jensen gap of the two equally weighted ratios
is `2 log cosh((log r_1-log r_2)/2)`. The constant 2/3 in SRJ gives
R10. Outside this region R9 remains exact and nonnegative; R10 is
not used there.

## 4. A normalized actual-current lower bound on the common carrier

Let `pi=nu_1 wedge nu_2`, or any submeasure of this common measure.
At the same source omega use its ACTUAL original physical row
`k_omega(w)nu(dw)` and actual conditional post-height law. Then

    sum_(j=1,2) integral mu(domega)
         integral E[R_j(Y)|omega,w] k_omega(w)nu(dw)/D_j
      >=integral pi(domega)
         integral G_Q(r_1,r_2) k_omega(w)nu(dw).       (R11)

The left side is the sum of `integral dnu_j E[R_j/W_j] k nu`.
Restrict its nonnegative integrands to the dominated common carrier
and apply R9. This proves R11 without differentiating a reweighted
law, conditioning on a future event, or replacing the physical row.
All denominators are the true D_j of the same frozen source law.

The actual joint post-height kernel is retained. It is legitimate to
first restrict to finite physical annuli and pass by monotonicity.
If one side is infinite the inequality is a nonnegative extended
statement; subtracting infinities in a signed balance would still
require the established current integrability. The full scalar
conjugate lower bound continues to use the ENTIRE even original row.
There is no evenness assertion for the source common-part restriction.

For a fixed finite mark annulus A and an original row with k>=lambda,
the untruncated source/mark common measure has mass at least

    lambda nu(A) [1-sqrt(1-D_1/D_2)].                  (R12)

Restricting additionally to the moderate-ratio region in R10 can
decrease that mass; its loss is not bounded here. Any declared actual
exit or non-elliptic stopped part must also be excluded with its real
loss retained before R12 is used. No new stopping is introduced by
the comparison.

R11 uses the excess for the INTEGRATED tests B_j. SRJ's exact identity
splits each outputwise excess into this integrated excess plus its
within-output Jensen gap. Thus those two disjoint parts may both be
retained. In contrast, two different estimates of the same integrated
R_j cannot each spend it in full. For a finite adjacent-age chain,
one may allocate half of each interior-age reserve to either neighbor;
the resulting sum of R11's right sides has the corresponding factor
one half. There is no free infinite reuse of one physical mark.

## 5. Scope of the new bridge and the remaining gate

The common-carrier estimate R5 is automatic for observations related
by R7. In particular an arbitrary uniform-integrability premise is
not needed to compare TWO ages whose risks are sufficiently close.
Adaptive age partitions by successive risk ratios can therefore
supply large common carriers at each individual step.

This does not give one positive common carrier across arbitrarily
many ages. A sequence of probability measures can have large overlap
at neighboring steps while escaping globally. Nor does R5 lower-bound
the log-ratio VARIATION in R10. A rare-output saddle may have a large
copy clock but almost constant relevant ratios at nearby risk levels.

The genuinely unresolved comparison is now explicit: on enough of
these paid common source/mark carriers, obtain sufficient variation
of the integrated ratios across ages, or retain a physical-time
transport identity that pays the complementary selection. This must
be compared to the exact vertical B_h current, not simply to the
positive age generator A_h. The actual lower-row rate, the moderate
region, all source and age faces, and true exits remain in that task.

## Exact inputs and provenance

* CBF32 `research/2026-11-19-morning-continuation/notes/root_nonstable_causal_birth_observer.md`,
  blob `5a96f340370216b76984fd1ae61193d06bb373ba`. Its definition,
  positive age generator, and transport commutator were reread.
  The independent NQF audit `6b48c9cec1c7ad7e96d0db59697733f9356059bc`
  and root audit `1fc7d13b593a42fbb70728f798305c1857c2ea85` were read
  in full; both also reconstruct the positive age/transport identities.
  R6--R7 give a direct proof of the particular unamplified factor used here.
* SRJ36 v2 `current_same_receiver_observer_jensen_gap.md`, blob
  `91938dc8f0d3c5d7d19e9561bda0be3855fd001d`; independent audit
  `47095a74bbf543fa3d43495f4666992af98ab750`.
* SMH36 `current_scalar_minimum_rate_hellinger_excess.md`, blob
  `f4dd134705fffd3a8ce2d75289a15a527539f608`; independent audit
  `51136084b67939299f4aa34bd57adab54221d4a2`.

The Bayes projection/common-carrier estimate and its application to
the exact same physical receiving height are the new calculations in
this note. No generic density theorem or physical-law change is used.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
